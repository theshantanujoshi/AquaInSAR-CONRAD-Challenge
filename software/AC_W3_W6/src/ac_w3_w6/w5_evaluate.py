"""W5: evaluation design, uncertainty and error-mode analysis.

The evaluated object is the W4 groundwater-only seasonal district baseline, not
a risk classifier. A 50% deep-share threshold diagnostic is reported only as an
exploratory confusion summary; warning lead time is not estimable because no
well-failure events or dates exist.
"""

from __future__ import annotations

from typing import Any

from .common import PACKAGE_ROOT, write_json
from .w4_baseline import evaluate_baseline, load_historical_train_module, load_series

THRESHOLD_PP = 50.0


def confusion(scores: list[dict[str, Any]], key: str, threshold: float = THRESHOLD_PP) -> dict[str, Any]:
    tp = fp = fn = tn = 0
    for row in scores:
        predicted = row[key] >= threshold
        observed = row["actual"] >= threshold
        if predicted and observed:
            tp += 1
        elif predicted and not observed:
            fp += 1
        elif not predicted and observed:
            fn += 1
        else:
            tn += 1
    precision = tp / (tp + fp) if tp + fp else None
    recall = tp / (tp + fn) if tp + fn else None
    fpr = fp / (fp + tn) if fp + tn else None
    return {
        "threshold_pp": threshold,
        "tp": tp, "fp": fp, "fn": fn, "tn": tn, "n": len(scores),
        "precision": round(precision, 4) if precision is not None else None,
        "recall": round(recall, 4) if recall is not None else None,
        "false_positive_rate": round(fpr, 4) if fpr is not None else None,
    }


def evaluate_indicator() -> dict[str, Any]:
    baseline = evaluate_baseline()
    module = load_historical_train_module()
    series, _ = load_series()
    examples = module.examples(series)
    early = [r for r in examples if r.time // 4 <= 2018]
    valid = [r for r in examples if 2019 <= r.time // 4 <= 2021]
    weights = module.train(early + valid, False)[0]
    holdout = [r for r in examples if 2022 * 4 <= r.time <= 2024 * 4]
    scores = module.scored(holdout, [weights] * 4)

    h = baseline["holdout_2022_2024"]
    extreme = [r for r in scores if abs(r["actual"] - r["estimate"]) > 20.0]
    minus_extreme = [abs(r["actual"] - r["estimate"]) for r in scores
                     if abs(r["actual"] - r["estimate"]) <= 20.0]
    return {
        "evaluation_design": {
            "object": "W4 groundwater-only seasonal district deep-share baseline",
            "sample_size": len(scores),
            "split": "chronological: fit through 2021, holdout 2022-2024; plus 14-case forward pre-monsoon 2024",
            "horizon": "one CGWB survey campaign ahead",
            "target": "share of sampled locations >=20 m bgl (percentage points)",
            "labels_available": "continuous district-campaign deep share only; no well-failure or risk-class labels",
            "no_shuffled_split": True,
        },
        "continuous_performance": {
            "seasonal_baseline": h["seasonal_baseline"],
            "carry_forward": h["carry_forward"],
            "mae_bootstrap_95ci_pp": h["seasonal_mae_bootstrap_95ci"],
            "paired_abs_error_diff_bootstrap_95ci_pp": h["paired_abs_error_diff_bootstrap_95ci"],
        },
        "error_modes": {
            "by_district_mae_pp": h["by_district_mae_pp"],
            "by_campaign_mae_pp": h["by_campaign_mae_pp"],
            "sample_size_slices": h["sample_size_slices"],
            "extreme_errors_gt_20pp": {
                "count": len(extreme),
                "cases": [{"district": r["district"], "year": r["year"], "season": r["season"],
                           "locations": r["locations"], "actual": r["actual"],
                           "estimate": round(r["estimate"], 2),
                           "error_pp": round(r["actual"] - r["estimate"], 2)} for r in extreme],
                "mae_excluding_extreme_pp": round(sum(minus_extreme) / len(minus_extreme), 4),
                "note": "Extreme cases are retained in headline metrics; the trimmed value is diagnostic only.",
            },
        },
        "exploratory_threshold_diagnostic": {
            "status": "EXPLORATORY_ONLY_NOT_A_VALIDATED_CLASSIFIER",
            "definition": "predicted/observed deep share >= 50% labelled positive",
            "seasonal_baseline": confusion(scores, "estimate"),
            "carry_forward": confusion(scores, "previous"),
            "warning_lead_time": "NOT_ESTIMABLE: no well-failure event dates or event definitions exist",
        },
        "uncertainty_summary": [
            "Bootstrap 95% CI of holdout MAE quantifies sampling variability on this fixed holdout, not prospective uncertainty.",
            "District and campaign MAE ranges show uneven coverage; some district-campaigns have 1-2 sampled locations.",
            "The 50% threshold is a post-hoc descriptive cut of a continuous deep-share estimate, not an approved alert rule.",
            "Telemetry sign convention and measurement datum remain provisional (reports/phase3_assumptions.md).",
        ],
        "verdict": {
            "risk_classification_justified": False,
            "forecasting_justified": False,
            "operational_alert_justified": False,
            "retained_output": "exploratory groundwater-only seasonal district baseline with uncertainty and coverage masks",
            "reason": "No paired InSAR deformation data, no station-level ground reference, no failure labels and no independent displacement validation.",
        },
    }


def write_w5_outputs() -> dict[str, Any]:
    results = evaluate_indicator()
    write_json(PACKAGE_ROOT / "data/w5_evaluation.json", results)
    return results
