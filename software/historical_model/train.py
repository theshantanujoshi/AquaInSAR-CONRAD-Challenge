"""Fit and evaluate a seasonal district model using only prior campaigns."""
import argparse
import csv
from dataclasses import dataclass
import hashlib
import json
from math import fsum
from pathlib import Path
from statistics import mean, median

HERE = Path(__file__).resolve().parent
SEASONS = ("January", "Pre-monsoon", "August", "Post-monsoon")
FEATURES = ("previous_campaign", "previous_year", "season_adjusted_previous", "recent_season_median")


@dataclass(frozen=True)
class Example:
    district: str
    time: int
    n: int
    target: float
    features: tuple


def examples(history):
    rows = []
    for district, series in sorted(history.items()):
        for t, (target, n) in sorted(series.items()):
            # Require actual adjacent campaigns. Never bridge an unobserved season.
            if t-1 not in series or t-4 not in series:
                continue
            lag = series[t-1][0]
            seasons = [series[k][0] for k in range(t-4, t-21, -4) if k in series]
            changes = [series[k][0] - series[k-1][0] for k in range(t-4, t-21, -4)
                       if k in series and k-1 in series]
            adjusted = min(100, max(0, lag + (median(changes) if changes else 0)))
            rows.append(Example(district, t, n, target, (lag, series[t-4][0], adjusted, median(seasons))))
    return rows


def fit(rows):
    """Minimize training MAE over convex combinations in increments of 0.1."""
    best_loss = float("inf")
    for a in range(11):
        for b in range(11-a):
            for c in range(11-a-b):
                weights = (a/10, b/10, c/10, (10-a-b-c)/10)
                loss = fsum(abs(row.target - predict(row, weights)) for row in rows)
                if loss < best_loss:
                    best_loss, best = loss, weights
    return best


def predict(row, weights):
    return fsum(x*w for x, w in zip(row.features, weights))


def train(rows, separate):
    if separate:
        return [fit([r for r in rows if r.time % 4 == s]) for s in range(4)]
    return [fit(rows)] * 4


def scored(rows, weights):
    return [{"district": r.district, "year": r.time//4, "season": SEASONS[r.time%4],
             "locations": r.n, "actual": r.target, "previous": r.features[0],
             "yearAgo": r.features[1], "estimate": predict(r, weights[r.time%4])} for r in rows]


def metrics(rows):
    return {key: round(mean(abs(r["actual"]-r[key]) for r in rows), 4)
            for key in ("previous", "yearAgo", "estimate")}


def yearbook_check(history, weights):
    """Replay January on the original atlas labels and preceding atlas survey values."""
    root = HERE.parents[1]
    old = json.loads((root / "website/evaluation.json").read_text(encoding="utf8"))["holdout"]["districts"]
    bands = ("pct_20_30_mbgl", "pct_30_45_mbgl", "pct_gt_45_mbgl")
    periods = {"2023-05": 1, "2023-08": 2, "2023-11": 3, "2024-01": 0}
    hybrid = {d: s.copy() for d, s in history.items()}
    audit = []
    with next((root / "deliverables/week-02/data").glob("*groundwater-level-summary*.csv")).open(encoding="utf8") as f:
        for r in csv.DictReader(f):
            d, month = r["district"], r["observation_month"]
            if d in old:
                share = min(100, round(fsum(float(r[b]) for b in bands), 2))
                t = 4*int(month[:4])+periods[month]
                published_n = int(r["wells_analysed"])
                archive_share, archive_n = history[d][t]
                audit.append({"district": d, "month": month, "yearbook_n": published_n,
                              "archive_n": archive_n, "share_difference_pp": round(archive_share-share, 3)})
                hybrid[d][t] = (share, published_n)
    result = scored([r for r in examples(hybrid) if r.time == 2024*4], weights)
    errors = metrics(result)
    errors["original_ols"] = round(mean(abs(old[r["district"]]["estimated"]-r["actual"]) for r in result), 4)
    return {"mae_pp": errors, "district_count": len(result),
            "excluded": sorted(set(old)-{r["district"] for r in result}), "districts": result,
            "source_crosscheck": audit}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    history = {}
    source = HERE / "history.csv"
    readings = 0
    with source.open(encoding="utf8") as f:
        for r in csv.DictReader(f):
            t = 4*int(r["year"]) + int(r["season"])
            series = history.setdefault(r["district"], {})
            n, deep = int(r["locations"]), int(r["locations_ge20"])
            if t in series or not 0 <= deep <= n or not n:
                raise ValueError(f"Invalid aggregate: {r}")
            series[t] = (100*deep/n, n)
            readings += int(r["measurements"])
    rows = examples(history)
    early = [r for r in rows if r.time//4 <= 2018]
    valid = [r for r in rows if 2019 <= r.time//4 <= 2021]
    test = [r for r in rows if 2022*4 <= r.time <= 2024*4]
    # An additional campaign held aside after freezing the preprocessing and fitted model.
    forward = [r for r in rows if r.time == 2024*4+1]
    validation = {name: metrics(scored(valid, train(early, separate)))
                  for name, separate in (("pooled", False), ("seasonal", True))}
    winner = min(validation, key=lambda k: validation[k]["estimate"])
    weights = train(early + valid, winner == "seasonal")
    scores = scored(test, weights)
    forward_scores = scored(forward, weights)
    by_campaign = {}
    for t in sorted({r.time for r in test}):
        key = f"{t//4} {SEASONS[t%4]}"
        subset = [r for r in scores if r["year"] == t//4 and r["season"] == SEASONS[t%4]]
        by_campaign[key] = metrics(subset)
    report = {
        "history_sha256": hashlib.sha256(source.read_bytes()).hexdigest(),
        "source_measurements": readings, "districts": len(history),
        "district_campaigns": sum(map(len, history.values())),
        "unscored_missing_lags": sum(map(len, history.values())) - len(rows),
        "split_counts": {"through_2018": len(early), "2019_2021": len(valid), "2022_2024": len(test)},
        "validation_mae_pp": validation, "selected": winner,
        "holdout_weights_by_season": {s: dict(zip(FEATURES, w)) for s, w in zip(SEASONS, weights)},
        "holdout_mae_pp": metrics(scores),
        "by_campaign": by_campaign,
        "by_sample_size": {
            label: {"count": len(group), "mae_pp": metrics(group)}
            for label, group in (("1-2 locations", [r for r in scores if r["locations"] <= 2]),
                                 ("3+ locations", [r for r in scores if r["locations"] > 2])) if group
        },
        "forward_pre_monsoon_2024": {"count": len(forward_scores), "mae_pp": metrics(forward_scores),
                                     "districts": forward_scores},
        "yearbook_january_2024_check": yearbook_check(history, weights),
        "by_year": {year: metrics([r for r in scores if r["year"] == year]) for year in (2022, 2023, 2024)},
        "by_district": {d: metrics([r for r in scores if r["district"] == d])
                        for d in sorted({r["district"] for r in scores})},
        "holdout": scores,
    }
    summary = {
        "measurements": readings, "campaigns": report["district_campaigns"],
        "cases": len(scores), "holdout": metrics(scores), "forward": metrics(forward_scores),
        "january": report["yearbook_january_2024_check"]["mae_pp"],
        "estimates": {r["district"]: round(r["estimate"], 2)
                      for r in report["yearbook_january_2024_check"]["districts"]},
    }
    outputs = {
        HERE / "evaluation.json": json.dumps(report, indent=2, allow_nan=False) + "\n",
        HERE.parents[1] / "website/history.js": "const HISTORY = " + json.dumps(summary, allow_nan=False) + ";\n",
    }
    for out, content in outputs.items():
        if args.check:
            if out.read_text(encoding="utf8") != content:
                raise SystemExit(f"Regenerate {out.name} with historical_model/train.py")
        else:
            out.write_text(content, encoding="utf8", newline="\n")
    print(json.dumps({k: report[k] for k in ("source_measurements", "district_campaigns", "split_counts",
                                            "validation_mae_pp", "selected", "holdout_mae_pp", "by_year")}, indent=2))


if __name__ == "__main__":
    main()
