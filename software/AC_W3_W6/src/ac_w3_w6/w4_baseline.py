"""W4: simple defensible baseline and model/no-model decision.

Uses the tracked historical CGWB district-campaign aggregates and the existing
historical_model feature/evaluation logic without modification. Chronological
holdouts only (2022-2024, plus pre-monsoon 2024). No radar features or
well-failure labels exist, so satellite risk classification is explicitly
rejected (NO-MODEL) while an interpretable groundwater-only seasonal baseline
is retained as an exploratory benchmark.
"""

from __future__ import annotations

import importlib.util
import json
import math
import random
from collections import defaultdict
from pathlib import Path
from typing import Any

from .common import HISTORY, HISTORY_EVALUATION, PACKAGE_ROOT, ROOT, percentile, read_csv, write_json


def load_historical_train_module():
    path = ROOT / "software/historical_model/train.py"
    spec = importlib.util.spec_from_file_location("historical_model_train", path)
    if spec is None or spec.loader is None:
        raise RuntimeError(f"cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def load_series(path: Path = HISTORY) -> tuple[dict, int]:
    series: dict[str, dict[int, tuple[float, int]]] = {}
    row_count = 0
    for row in read_csv(path):
        row_count += 1
        t = 4 * int(row["year"]) + int(row["season"])
        n, deep = int(row["locations"]), int(row["locations_ge20"])
        if n <= 0 or not 0 <= deep <= n:
            raise ValueError(f"invalid district-campaign aggregate: {row}")
        series.setdefault(row["district"], {})[t] = (100.0 * deep / n, n)
    return series, row_count


def _numeric(values: list[float]) -> list[float]:
    return sorted(values)


def error_stats(errors: list[float]) -> dict[str, float]:
    absolute = _numeric([abs(value) for value in errors])
    return {
        "n": len(errors),
        "mae": round(sum(absolute) / len(absolute), 4),
        "rmse": round(math.sqrt(sum(value * value for value in errors) / len(errors)), 4),
        "bias_signed": round(sum(errors) / len(errors), 4),
        "median_abs_error": round(percentile(absolute, 0.50), 4),
        "p90_abs_error": round(percentile(absolute, 0.90), 4),
        "p95_abs_error": round(percentile(absolute, 0.95), 4),
        "max_abs_error": round(max(absolute), 4),
    }


def bootstrap_ci(values: list[float], seed: int = 20261230, iterations: int = 2000) -> list[float]:
    if not values:
        raise ValueError("empty sample")
    rng = random.Random(seed)
    means = []
    for _ in range(iterations):
        sample = [values[rng.randrange(len(values))] for _ in values]
        means.append(sum(sample) / len(sample))
    means.sort()
    return [round(percentile(means, 0.025), 4), round(percentile(means, 0.975), 4)]


def evaluate_baseline() -> dict[str, Any]:
    module = load_historical_train_module()
    series, row_count = load_series()
    examples = module.examples(series)
    early = [r for r in examples if r.time // 4 <= 2018]
    valid = [r for r in examples if 2019 <= r.time // 4 <= 2021]
    weights = module.train(early + valid, False)[0]
    holdout = [r for r in examples if 2022 * 4 <= r.time <= 2024 * 4]
    forward = [r for r in examples if r.time == 2024 * 4 + 1]

    scores = module.scored(holdout, [weights] * 4)
    forward_scores = module.scored(forward, [weights] * 4)
    estimate_errors = [r["actual"] - r["estimate"] for r in scores]
    carry_errors = [r["actual"] - r["previous"] for r in scores]
    paired_diff = [abs(a) - abs(b) for a, b in zip(estimate_errors, carry_errors)]

    by_district: dict[str, list[float]] = defaultdict(list)
    by_campaign: dict[str, list[float]] = defaultdict(list)
    small_sample: list[float] = []
    larger_sample: list[float] = []
    for r, error in zip(scores, estimate_errors):
        label = f"{r['year']}-{r['season']}"
        by_district[r["district"]].append(abs(error))
        by_campaign[label].append(abs(error))
        (small_sample if r["locations"] <= 2 else larger_sample).append(abs(error))

    existing_eval = json.loads(HISTORY_EVALUATION.read_text(encoding="utf-8"))
    return {
        "inputs": {
            "history_csv": str(HISTORY.relative_to(ROOT)),
            "history_rows": row_count,
            "existing_evaluation": str(HISTORY_EVALUATION.relative_to(ROOT)),
            "feature_logic": "software/historical_model/train.py (imported, unmodified)",
        },
        "baseline_definition": {
            "target": "share of sampled monitoring locations with groundwater >=20 m bgl, next district-campaign, in percentage points",
            "weights": dict(zip(module.FEATURES, weights)),
            "carry_forward_reference": "previous campaign share",
            "splits": {"fit_through_2021": len(early) + len(valid),
                       "chronological_holdout_2022_2024": len(holdout),
                       "forward_premonsoon_2024": len(forward)},
        },
        "holdout_2022_2024": {
            "seasonal_baseline": error_stats(estimate_errors),
            "carry_forward": error_stats(carry_errors),
            "seasonal_mae_bootstrap_95ci": bootstrap_ci([abs(v) for v in estimate_errors]),
            "paired_abs_error_diff_bootstrap_95ci": bootstrap_ci(paired_diff),
            "by_district_mae_pp": {d: round(sum(v) / len(v), 4) for d, v in sorted(by_district.items())},
            "by_campaign_mae_pp": {c: round(sum(v) / len(v), 4) for c, v in sorted(by_campaign.items())},
            "sample_size_slices": {
                "locations_le_2": {"n": len(small_sample), "mae_pp": round(sum(small_sample) / len(small_sample), 4)},
                "locations_gt_2": {"n": len(larger_sample), "mae_pp": round(sum(larger_sample) / len(larger_sample), 4)},
            },
        },
        "forward_premonsoon_2024": {
            "seasonal_baseline": error_stats([r["actual"] - r["estimate"] for r in forward_scores]),
            "carry_forward": error_stats([r["actual"] - r["previous"] for r in forward_scores]),
        },
        "cross_check_against_existing_evaluation": {
            "published_holdout_mae_pp": existing_eval["holdout_mae_pp"],
            "reproduced_holdout_mae_pp": {
                "carry_forward": error_stats(carry_errors)["mae"],
                "seasonal_estimate": error_stats(estimate_errors)["mae"],
            },
        },
        "model_no_model_decision": {
            "satellite_risk_classification": "NO-MODEL",
            "reasons": [
                "No paired Sentinel-1/InSAR deformation observations exist in the repository.",
                "Phase 1 audit reports only 1.09% of C1 passing the provisional dual-frame quality screen and no well crosswalk.",
                "No station-level well metadata, versioned boundary or validation labels exist (C1-A, C1-D open; Dec 16 gate No-go/Defer).",
                "No well-failure events, warning lead-time labels or operational outcome definitions exist.",
            ],
            "groundwater_only_seasonal_baseline": "RETAIN_AS_EXPLORATORY_BENCHMARK",
            "claim_level": "Observed/Associated for district-campaign retrospective benchmark only; not Validated or Predicted for operational use.",
            "forecasting_supported": False,
        },
    }


def write_w4_outputs() -> dict[str, Any]:
    results = evaluate_baseline()
    write_json(PACKAGE_ROOT / "data/w4_baseline_results.json", results)
    return results
