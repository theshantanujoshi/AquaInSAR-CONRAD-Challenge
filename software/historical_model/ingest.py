"""Extract district/campaign aggregates from pinned CGWB unconfined-water tables."""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime
import hashlib
import json
from pathlib import Path
import re
from statistics import median
import subprocess
from urllib.request import urlopen
import shutil

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
BASE = "https://cgwb.gov.in/sites/default/files/inline-files/"
# Campaign number, accepted measurement months, SHA-256 of the original PDF.
SOURCES = {
    "january_wl_1994-2024-compressed.pdf": (0, (1,), "b951a7636af717775f31d0da15e9f7a7aac8f80aee862e40ad25d027384410fa"),
    "pre-monsoon_2004-2013.pdf": (1, (4, 5, 6), "75991f8404d329f65dfde3702ab7ece6bc9b01e89bea8f31d08401fce8ecc9da"),
    "pre-monsoon_2014-2024.pdf": (1, (4, 5, 6), "6b87f88f79caa2c09eb352f073c65bf9f75e678e668d6007991e224de262594e"),
    "august_wl_1994-2023_compressed.pdf": (2, (8,), "5cfcbc264a11110e6f4104f5176c1091c56023d6945dadcca597596ea64000ce"),
    "post-monsoon_wl_1994-2023_compressed.pdf": (3, (10, 11, 12), "0100c932290c72f1f689bb5e87e73a240ca62bbf784e103c4722123f8c1707b9"),
}
# Form-feed counts for the pinned PDFs with Xpdf pdftotext 4.00.
PAGE_COUNTS = (10242, 3245, 5323, 8647, 9681)
NUM = r"-?\d+(?:\.\d+)?"
TAIL = re.compile(rf"\s({NUM})\s+({NUM})\s+(\d{{2}}-\d{{2}}-\d{{2}})\s+({NUM})$")


def aggregate(text, pattern, season, months, measurements):
    counts = Counter()
    for line in text.splitlines():
        district = pattern.match(line.strip())
        if not district:
            continue
        counts["matched_prefix"] += 1
        tail = TAIL.search(line.strip())
        if not tail:
            counts["incomplete_row"] += 1
            continue
        lat, lon, date, depth = tail.groups()
        day = datetime.strptime(date, "%d-%m-%y")
        if not (2004 <= day.year <= 2024 and (day.year, season) <= (2024, 1)):
            counts["outside_study_window"] += 1
            continue
        if day.month not in months:
            counts["off_campaign_month"] += 1
            continue
        if not (23 <= float(lat) <= 31 and 76 <= float(lon) <= 85 and 0 <= float(depth) <= 200):
            counts["outside_coordinate_or_depth_bounds"] += 1
            continue
        measurements[district[1], day.year, season][float(lat), float(lon)].append(float(depth))
        counts["accepted_measurements"] += 1
    return dict(counts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path, help="directory for downloaded PDFs and extracted text")
    parser.add_argument("--pdftotext", default="pdftotext")
    args = parser.parse_args()
    args.cache.mkdir(exist_ok=True, parents=True)
    sample = next((ROOT / "deliverables/week-02/data").glob("*groundwater-level-summary*.csv"))
    with sample.open(encoding="utf-8") as f:
        districts = sorted({r["district"] for r in csv.DictReader(f) if r["district_role"] == "candidate"})
    pattern = re.compile("^Uttar Pradesh (" + "|".join(map(re.escape, districts)) + r")\s")
    measurements = defaultdict(lambda: defaultdict(list))
    manifest = {}
    for (name, (season, months, digest)), expected_pages in zip(SOURCES.items(), PAGE_COUNTS):
        path = args.cache / name
        if not path.exists():
            tmp = path.with_suffix(".part")
            with urlopen(BASE + name, timeout=240) as response, tmp.open("wb") as dest:
                shutil.copyfileobj(response, dest)
            if hashlib.sha256(tmp.read_bytes()).hexdigest() != digest:
                raise ValueError(f"Downloaded source checksum mismatch: {name}")
            tmp.replace(path)
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError(f"Source checksum mismatch: {name}")
        raw = path.with_suffix(".raw")
        subprocess.run([args.pdftotext, "-raw", "-enc", "UTF-8", str(path), str(raw)], check=True)
        text = raw.read_text(encoding="utf-8")
        if text.count("\f") != expected_pages or not text.endswith("\f"):
            raise ValueError(f"Incomplete or incompatible PDF extraction: {name}")
        counts = aggregate(text, pattern, season, months, measurements)
        if not counts.get("accepted_measurements"):
            raise ValueError(f"No usable rows from {name}")
        manifest[name] = {"url": BASE + name, "sha256": digest, "pages": expected_pages, "counts": counts}
    with (HERE / "history.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(("district", "year", "season", "locations", "locations_ge20", "measurements"))
        for (district, year, season), sites in sorted(measurements.items()):
            writer.writerow((district, year, season, len(sites),
                             sum(median(values) >= 20 for values in sites.values()),
                             sum(map(len, sites.values()))))
    (HERE / "sources.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
