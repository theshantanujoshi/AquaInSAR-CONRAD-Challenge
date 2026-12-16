"""Build the offline district explorer and its reproducible holdout evaluation."""
import argparse
import csv
import hashlib
import json
from math import fsum
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "deliverables/week-02/data"
SITE = ROOT / "website"
PERIODS = ("2023-05", "2023-08", "2023-11", "2024-01")
BANDS = ("pct_0_2_mbgl", "pct_2_5_mbgl", "pct_5_10_mbgl", "pct_10_20_mbgl",
         "pct_20_30_mbgl", "pct_30_45_mbgl", "pct_gt_45_mbgl")
WELLS = DATA / "AQS-W02-MF-groundwater-level-summary.v1.0.0.csv"
RAIN = DATA / "AQS-W02-MF-rainfall-2023.v1.0.0.csv"


def records(path):
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def districts():
    rainfall = {r["district"]: r for r in records(RAIN)}
    areas = {}
    for row in records(WELLS):
        if row["district_role"] != "candidate":
            continue
        name = row["district"]
        rain = rainfall[name]
        area = areas.setdefault(name, {
            "region": row["candidate_label"], "surveys": {},
            "rain": float(rain["annual_total_mm"]) if rain["data_status"] == "Available" else None,
            "rainPage": rain["source_page"],
        })
        period = row["observation_month"]
        bands = [float(row[k]) for k in BANDS]
        if (period in area["surveys"] or abs(sum(bands) - 100) > 0.5
                or not all(0 <= b <= 100 for b in bands)):
            raise ValueError(f"Invalid depth distribution or duplicate survey: {name} {period}")
        area["surveys"][period] = {
            "bands": bands, "deep": min(100, round(fsum(bands[4:]), 2)),
            "n": int(row["wells_analysed"]), "min": float(row["depth_min_mbgl"]),
            "max": float(row["depth_max_mbgl"]), "table": row["source_table"],
            "page": row["source_page"], "line": row["source_line"],
        }
    for name, area in areas.items():
        if set(area["surveys"]) != set(PERIODS):
            raise ValueError(f"Incomplete survey sequence: {name}")
    return dict(sorted(areas.items()))


def evaluate(areas, test_index):
    """Estimate t from t-1. All fitted pairs end before the test survey."""
    pairs = []
    for area in areas.values():
        surveys = area["surveys"]
        for i in range(1, test_index):
            pairs.append((surveys[PERIODS[i-1]]["deep"], surveys[PERIODS[i]]["deep"]))
    xs, ys = zip(*pairs)
    x_mean, y_mean = mean(xs), mean(ys)
    variance = fsum((x - x_mean) ** 2 for x in xs)
    slope = fsum((x - x_mean) * (y - y_mean) for x, y in pairs) / variance if variance else 0
    intercept = y_mean - slope * x_mean
    results = {}
    for name, area in areas.items():
        surveys = area["surveys"]
        previous = surveys[PERIODS[test_index-1]]["deep"]
        actual = surveys[PERIODS[test_index]]["deep"]
        estimate = max(0, min(100, intercept + slope * previous))
        results[name] = {"estimated": estimate, "previous": previous, "actual": actual}
    return {
        "targetMonth": PERIODS[test_index], "fitThrough": PERIODS[test_index-1],
        "trainingPairs": len(pairs), "intercept": intercept, "slope": slope,
        "modelMAE": mean(abs(r["estimated"] - r["actual"]) for r in results.values()),
        "persistenceMAE": mean(abs(r["previous"] - r["actual"]) for r in results.values()),
        "districts": results,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify checked-in outputs")
    args = parser.parse_args()
    areas = districts()
    report = {
        "target": "Combined reported percentage in 20-30, 30-45 and >45 m bgl bands",
        "feature": "Previous survey's combined percentage", "method": "OLS, clipped to [0,100]",
        "sourceSha256": {p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in (WELLS, RAIN)},
        "validation": evaluate(areas, 2), "holdout": evaluate(areas, 3),
    }
    outputs = {
        SITE / "evaluation.json": json.dumps(report, indent=2) + "\n",
        SITE / "snapshot.js": "const SURVEY = " + json.dumps({
            "periods": PERIODS, "areas": areas, "holdout": report["holdout"]
        }, separators=(",", ":"), allow_nan=False) + ";\n",
    }
    for path, content in outputs.items():
        if args.check:
            if not path.exists() or path.read_text(encoding="utf-8") != content:
                raise SystemExit(f"Regenerate {path.name} with train.py")
        else:
            path.write_text(content, encoding="utf-8", newline="\n")
    for key in ("validation", "holdout"):
        fold = report[key]
        print(f"{key} {fold['targetMonth']}: {len(areas)} districts; "
              f"model MAE {fold['modelMAE']:.2f}, persistence {fold['persistenceMAE']:.2f} pp")


if __name__ == "__main__":
    main()
