"""Check the AQS-W03-MF package for internal consistency and claim safety.

Run from any directory:
    python deliverables/week-03/mf/tools/check_w03_mf_package.py

Exit code is 0 when FAIL=0; WARN entries are documented data limitations, not
package failures.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
MF = ROOT / "deliverables/week-03/mf"
DATA = MF / "data"
MANIFEST_PATH = MF / "manifest/AQS-W03-MF-cleaning-manifest.v1.0.0.json"

CORE = {"Baghpat", "Shamli", "Muzaffarnagar"}
CONTEXT = {"Meerut", "Saharanpur"}
C1 = CORE | CONTEXT
MONTHS = [f"2023-{i:02d}" for i in range(1, 13)]
MONTH_NAMES = ["jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec"]
GW_SEASONS = {"MAY23", "AUG23", "NOV23", "JAN24"}
ALLOWED_VARIABLES = {"rainfall_monthly_mm", "gwl_sampling_locations_count", "gwl_deep_ge20_share_pct"}

COUNTS = Counter()
FAILURES: list[str] = []
WARNINGS: list[str] = []


def record(status: str, check: str, detail: str = "") -> None:
    COUNTS[status] += 1
    COUNTS["TOTAL"] += 1
    line = f"{status:<4} | {check}"
    if detail:
        line += f" | {detail}"
    print(line)
    if status == "FAIL":
        FAILURES.append(f"{check}: {detail}")
    elif status == "WARN":
        WARNINGS.append(f"{check}: {detail}")


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest().upper()


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def header(path: Path) -> list[str]:
    with path.open(encoding="utf-8", newline="") as handle:
        return next(csv.reader(handle))


def normalise(value: str) -> str:
    return re.sub(r"[^a-z]", "", value.lower())


def main() -> int:
    print("=== AQS-W03-MF package check ===")
    print(f"root: {ROOT}")
    print()

    try:
        manifest = json.loads(MANIFEST_PATH.read_text(encoding="utf-8"))
        record("PASS", "manifest parses", MANIFEST_PATH.name)
    except Exception as exc:
        record("FAIL", "manifest parses", str(exc))
        return finish()

    required = [
        "manifest_schema", "manifest_id", "manifest_version", "task_id", "owner",
        "inputs", "derived_files", "transformations", "boundary_alignment",
        "reference_series_rule", "claim_boundary", "verification",
    ]
    missing = [key for key in required if key not in manifest]
    record("PASS" if not missing else "FAIL", "manifest required keys", "all present" if not missing else str(missing))
    record(
        "PASS" if manifest.get("manifest_version") == "1.0.0" and manifest.get("task_id") == "AQS-W03-MF" else "FAIL",
        "manifest identity", f"{manifest.get('task_id')} v{manifest.get('manifest_version')}",
    )
    claim = " ".join(manifest.get("claim_boundary", []))
    claim_ok = all(term in claim for term in ("No approved pilot", "C1-A", "C1-D", "InSAR displacement"))
    record("PASS" if claim_ok else "FAIL", "claim boundary present", "no approved pilot; C1-A/C1-D open; head is not displacement")

    input_failures = []
    for item in manifest.get("inputs", []):
        path = ROOT / item["path"]
        if not path.is_file():
            input_failures.append(f"{item['input_id']}: missing")
        elif sha256(path) != item["sha256"].upper():
            input_failures.append(f"{item['input_id']}: hash changed")
    record(
        "PASS" if not input_failures and manifest.get("inputs") else "FAIL",
        "received inputs unchanged",
        f"{len(manifest.get('inputs', []))} files" if not input_failures else "; ".join(input_failures),
    )

    derived_failures = []
    for item in manifest.get("derived_files", []):
        path = ROOT / item["path"]
        if not path.is_file():
            derived_failures.append(f"{path.name}: missing")
        elif sha256(path) != item["sha256"].upper():
            derived_failures.append(f"{path.name}: hash changed")
    record(
        "PASS" if not derived_failures and manifest.get("derived_files") else "FAIL",
        "declared outputs match hashes",
        f"{len(manifest.get('derived_files', []))} files" if not derived_failures else "; ".join(derived_failures),
    )

    gw_path = DATA / "AQS-W03-MF-groundwater-clean.v1.0.0.csv"
    rn_path = DATA / "AQS-W03-MF-rainfall-clean.v1.0.0.csv"
    wi_path = DATA / "AQS-W03-MF-well-inventory-clean.v1.0.0.csv"
    sr_path = DATA / "AQS-W03-MF-reference-series.v1.0.0.csv"
    cv_path = DATA / "AQS-W03-MF-coverage-summary.v1.0.0.csv"
    expected_headers = {
        gw_path: "record_id,candidate_id,district,district_role,boundary_status,source_dataset,source_record,observation_date,timestamp_basis,season_code,season_label,depth_unit,depth_min_m_bgl,depth_max_m_bgl,depth_bins_pct_json,wells_analysed,station_id,station_id_status,crs,crs_status,source_id,source_table,source_page,source_line,transformation_ids,quality_flags",
        rn_path: "record_id,candidate_id,district,district_role,boundary_status,observation_date,timestamp_basis,observation_month,variable,value,unit,data_status,missing_reason,season_group,station_id,station_id_status,crs,crs_status,source_id,source_table,source_page,source_line,source_value_note,transformation_ids,quality_flags",
        wi_path: "record_id,candidate_id,district,district_role,boundary_status,station_category,station_count,count_basis,count_unit,as_of_date,station_id,station_id_status,crs,crs_status,source_id,source_table,source_page,source_line,source_note,transformation_ids,quality_flags",
        sr_path: "record_id,series_id,variable,value,unit,district,district_role,boundary_status,observation_date,observation_interval,timestamp_basis,source_dataset,source_record,source_line,data_status,missing_reason,transformation_ids,quality_flags",
        cv_path: "district,district_role,boundary_status,gw_seasons,gw_records,gw_depth_min_m_bgl,gw_depth_max_m_bgl,rainfall_months_available,rainfall_months_missing,rainfall_annual_total_mm,rainfall_monthly_sum_mm,dw_stations,pz_stations,total_stations,hist_campaigns,hist_first_campaign,hist_last_campaign,station_metadata_status,crs_status,boundary_geometry_status,quality_flags",
    }
    expected_rows = manifest.get("verification", {}).get("expected_rows", {})
    tables = {}
    for path, expected_header in expected_headers.items():
        if not path.is_file():
            record("FAIL", f"{path.name} exists", "missing")
            tables[path.name] = []
            continue
        actual = ",".join(header(path))
        record("PASS" if actual == expected_header else "FAIL", f"{path.name} header", "matches" if actual == expected_header else "schema drift")
        rows = read_csv(path)
        tables[path.name] = rows
        expected = expected_rows.get(path.name)
        record("PASS" if expected is None or len(rows) == expected else "FAIL", f"{path.name} row count", f"{len(rows)} rows")
        ids = [r.get("record_id", "") for r in rows if "record_id" in r]
        record("PASS" if not ids or len(ids) == len(set(ids)) else "FAIL", f"{path.name} unique record IDs", f"{len(ids)} IDs")
        widths_bad = [r for r in rows if None in r or any(value is None for value in r.values())]
        record("PASS" if not widths_bad else "FAIL", f"{path.name} row widths", "all rows match header")

    gw = tables.get(gw_path.name, [])
    rn = tables.get(rn_path.name, [])
    wi = tables.get(wi_path.name, [])
    sr = tables.get(sr_path.name, [])
    cv = tables.get(cv_path.name, [])

    for name, rows in (("groundwater", gw), ("rainfall", rn), ("wells", wi), ("reference series", sr), ("coverage", cv)):
        districts = {r["district"] for r in rows}
        ok = districts <= C1 and districts
        record("PASS" if ok else "FAIL", f"{name} C1 alignment", ", ".join(sorted(districts)))
        role_bad = [r["district"] for r in rows if r["district_role"] != ("core" if r["district"] in CORE else "envelope_context")]
        record("PASS" if not role_bad else "FAIL", f"{name} boundary roles", "core/context labels consistent")

    gw_bad = []
    bins_bad = []
    for r in gw:
        if float(r["depth_min_m_bgl"]) > float(r["depth_max_m_bgl"]):
            gw_bad.append(r["record_id"])
        if int(r["wells_analysed"]) <= 0:
            gw_bad.append(r["record_id"])
        total = sum(float(v) for v in json.loads(r["depth_bins_pct_json"]).values())
        if abs(total - 100.0) > 0.5:
            bins_bad.append(r["record_id"])
    record("PASS" if not gw_bad else "FAIL", "groundwater depths and counts", f"{len(gw)} rows")
    record("PASS" if not bins_bad else "FAIL", "groundwater depth bins sum to 100", f"{len(gw)} rows")

    seasons = {r["season_code"] for r in gw}
    record("PASS" if seasons == GW_SEASONS else "FAIL", "groundwater seasonal coverage", ", ".join(sorted(seasons)))
    stations_bad = [r["record_id"] for r in gw if r["station_id"] or r["crs"] or r["station_id_status"] == "" or r["crs_status"] == ""]
    record("PASS" if not stations_bad else "FAIL", "groundwater has no invented station/CRS", f"{len(gw)} rows")

    raw_path = ROOT / "deliverables/week-02/raw/AQS-W02-MF-cgwb-up-yearbook-2023-24.extracted-text.txt"
    raw_lines = raw_path.read_text(encoding="utf-8").splitlines()
    trace_fail = []
    for r in gw + [row for row in rn if row["data_status"] == "Available"]:
        try:
            index = int(r["source_line"]) - 1
            snippet = " ".join(raw_lines[max(0, index - 1):index + 1])
            if normalise(r["district"]) not in normalise(snippet):
                trace_fail.append(r["record_id"])
        except (ValueError, IndexError):
            trace_fail.append(r["record_id"])
    record("PASS" if not trace_fail else "FAIL", "source lines trace to raw extract", f"{len(gw) + sum(1 for r in rn if r['data_status'] == 'Available')} rows")

    months_bad = []
    for district in C1:
        rows = [r for r in rn if r["district"] == district]
        if [r["observation_month"] for r in rows] != MONTHS:
            months_bad.append(district)
    record("PASS" if not months_bad else "FAIL", "rainfall monthly grid", f"{len(rn)} rows, 12 months per district")

    w02_rain = read_csv(ROOT / "deliverables/week-02/data/AQS-W02-MF-rainfall-2023.v1.0.0.csv")
    source_by_district = {r["district"]: r for r in w02_rain if r["district"] in C1}
    sum_bad = []
    for district, source in source_by_district.items():
        rows = [r for r in rn if r["district"] == district and r["data_status"] == "Available"]
        if not rows:
            continue
        monthly_sum = sum(float(r["value"]) for r in rows)
        source_sum = sum(float(source[name + "_mm"]) for name in MONTH_NAMES)
        if abs(monthly_sum - source_sum) > 0.05:
            sum_bad.append(district)
    record("PASS" if not sum_bad else "FAIL", "rainfall values reconcile to W02", f"{len(source_by_district) - 1} districts with source rows")

    shamli = [r for r in rn if r["district"] == "Shamli"]
    shamli_ok = (
        len(shamli) == 12
        and all(r["data_status"] == "Missing" and r["value"] == "" and r["missing_reason"] for r in shamli)
    )
    record("PASS" if shamli_ok else "FAIL", "Shamli rainfall not fabricated", "12 explicit Missing rows")

    well_bad = []
    by_district = defaultdict(dict)
    for r in wi:
        by_district[r["district"]][r["station_category"]] = r
    for district, categories in by_district.items():
        dw = int(categories["dug_well"]["station_count"])
        pz = int(categories["piezometer"]["station_count"])
        source = next(r for r in read_csv(ROOT / "deliverables/week-02/data/AQS-W02-MF-well-inventory.v1.0.0.csv") if r["district"] == district)
        if dw + pz != int(source["total_stations"]):
            well_bad.append(district)
        if any(r["as_of_date"] != "2023-03-31" for r in categories.values()):
            well_bad.append(district)
    record("PASS" if not well_bad else "FAIL", "well counts reconcile and are dated", f"{len(wi)} rows")
    blank_pz = [r for r in wi if r["count_basis"] == "blank_cell_total_equals_dw_inferred_zero"]
    record("PASS" if len(blank_pz) == 2 else "FAIL", "blank PZ cells explicitly derived", f"{len(blank_pz)} districts")

    vars_bad = [r["record_id"] for r in sr if r["variable"] not in ALLOWED_VARIABLES]
    record("PASS" if not vars_bad else "FAIL", "reference series variables restricted", ", ".join(sorted(ALLOWED_VARIABLES)))
    rain_series = [r for r in sr if r["variable"] == "rainfall_monthly_mm"]
    hist_series = [r for r in sr if r["variable"] != "rainfall_monthly_mm"]
    record(
        "PASS" if len(rain_series) == 48 and {r["district"] for r in rain_series} == C1 - {"Shamli"} else "FAIL",
        "rainfall series only where supported", f"{len(rain_series)} rows, Shamli excluded",
    )
    record(
        "PASS" if len(hist_series) == 724 and {r["district"] for r in hist_series} == C1 else "FAIL",
        "historical campaign series coverage", f"{len(hist_series)} rows, 5 districts",
    )
    hist_lines = {}
    with (ROOT / "software/historical_model/history.csv").open(encoding="utf-8", newline="") as handle:
        for number, row in enumerate(csv.DictReader(handle), start=2):
            hist_lines[number] = row
    share_bad = []
    for r in hist_series:
        if r["variable"] != "gwl_deep_ge20_share_pct":
            continue
        source = hist_lines.get(int(r["source_line"]))
        if source is None:
            share_bad.append(r["record_id"])
            continue
        expected = round(100.0 * int(source["locations_ge20"]) / int(source["locations"]), 2)
        if abs(float(r["value"]) - expected) > 0.02:
            share_bad.append(r["record_id"])
    record("PASS" if not share_bad else "FAIL", "deep-share series recomputed from source", f"{len(hist_series) // 2} campaigns")
    no_head = all("depth" not in r["variable"] and "displacement" not in r["variable"] for r in sr)
    record("PASS" if no_head else "FAIL", "no head/displacement time series invented", "series are counts, shares and rainfall only")

    coverage_bad = []
    for row in cv:
        district = row["district"]
        if int(row["gw_records"]) != sum(1 for r in gw if r["district"] == district):
            coverage_bad.append(district)
        if int(row["rainfall_months_available"]) != sum(1 for r in rn if r["district"] == district and r["data_status"] == "Available"):
            coverage_bad.append(district)
        if int(row["hist_campaigns"]) != sum(1 for r in hist_lines.values() if r["district"] == district):
            coverage_bad.append(district)
    record("PASS" if not coverage_bad else "FAIL", "coverage summary matches tables", f"{len(cv)} districts")

    declared_transforms = {t["id"] for t in manifest.get("transformations", [])}
    used = set()
    for rows in (gw, rn, wi, sr):
        for r in rows:
            used.update(r.get("transformation_ids", "").split(";"))
    used.discard("")
    record("PASS" if used <= declared_transforms else "FAIL", "all transformation IDs declared", ", ".join(sorted(used)))

    geometry_files = [p for p in MF.rglob("*") if p.suffix.lower() in {".geojson", ".shp", ".gpkg", ".tif", ".tiff"}]
    record("PASS" if not geometry_files else "FAIL", "no unverified geometry added", f"{len(geometry_files)} geometry files")
    boundary = manifest.get("boundary_alignment", {})
    record(
        "PASS" if boundary.get("status") == "provisional_not_frozen" and not boundary.get("geometry_file") else "FAIL",
        "boundary remains provisional", str(boundary.get("status")),
    )

    link_fail = []
    for md in sorted(MF.glob("*.md")):
        text = md.read_text(encoding="utf-8")
        for target in re.findall(r"\]\(([^)]+)\)", text):
            if target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            clean = target.split("#")[0].split("?")[0]
            if not clean:
                continue
            if not (md.parent / clean).resolve().exists():
                link_fail.append(f"{md.name}:{target}")
    record("PASS" if not link_fail else "FAIL", "local markdown links resolve", f"{len(list(MF.glob('*.md')))} documents")

    single = [r["record_id"] for r in gw if "SINGLE_WELL" in r["quality_flags"]]
    if single:
        record("WARN", "single-well seasonal snapshots", f"{len(single)} rows: " + ", ".join(single))
    exceed = [r["record_id"] for r in gw if "ANALYSED_EXCEEDS_TABLE1_INVENTORY" in r["quality_flags"]]
    if exceed:
        record("WARN", "analysed wells exceed Table 1 inventory", f"{len(exceed)} rows")
    record("WARN", "station-level metadata not supplied", "C1-A remains open; station_id and coordinates are empty")
    record("WARN", "boundary geometry not supplied", "C1-D remains open; core/context districts are names only")
    record("WARN", "Shamli rainfall unavailable", "no source row; 12 Missing months, no substitution")
    record("WARN", "four seasonal depth snapshots are not a head time series", "excluded from the reference series")

    return finish()


def finish() -> int:
    print()
    print(
        f"PASS={COUNTS['PASS']} WARN={COUNTS['WARN']} FAIL={COUNTS['FAIL']} TOTAL={COUNTS['TOTAL']}"
    )
    if FAILURES:
        print("FAILURES:")
        for item in FAILURES:
            print("  - " + item)
    if WARNINGS:
        print("WARNINGS are recorded data limitations, not package failures.")
    return 1 if FAILURES else 0


if __name__ == "__main__":
    sys.exit(main())
