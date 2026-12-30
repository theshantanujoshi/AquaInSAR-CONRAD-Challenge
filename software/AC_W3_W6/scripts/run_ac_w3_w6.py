"""Run the AC W3-W6 reproducible analytics chain and write dated reports.

Usage (from <repo-root>)::

    python software/AC_W3_W6/scripts/run_ac_w3_w6.py
    python software/AC_W3_W6/scripts/run_ac_w3_w6.py --deformation-csv path/to/displacement.csv

The default run uses only real data tracked in this repository and reports
deformation inputs as NOT_AVAILABLE. No synthetic science result is produced.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE_ROOT / "src"))

from ac_w3_w6 import __version__  # noqa: E402
from ac_w3_w6.common import ROOT, write_json  # noqa: E402
from ac_w3_w6.w3_join import build_join, write_w3_outputs  # noqa: E402
from ac_w3_w6.w4_baseline import write_w4_outputs  # noqa: E402
from ac_w3_w6.w5_evaluate import write_w5_outputs  # noqa: E402
from ac_w3_w6.w6_freeze import write_w6_outputs  # noqa: E402


def _fmt(value, digits=4):
    return f"{value:.{digits}f}" if isinstance(value, (int, float)) else str(value)


def write_reports(coverage, w4, w5, outputs) -> None:
    reports = PACKAGE_ROOT / "reports"
    reports.mkdir(parents=True, exist_ok=True)

    (reports / "W3_Join_Quality_Report.md").write_text(
        "# AQS-W03-AC: Exploratory Joined-Data Workflow\n\n"
        "**Owner:** AC (Aishwary) · **Package:** `software/AC_W3_W6` v" + __version__ +
        " · **Status:** Draft submitted - pending review\n\n"
        "## Spatial and temporal matching rules\n\n"
        f"- Spatial: `{coverage['spatial_rule']}`.\n"
        f"- Temporal: `{coverage['temporal_rule']}`.\n"
        "- Source IDs are preserved on every row (`mf_record_id_share`, `mf_record_id_count`, "
        "`rain_record_id`, `history_district/year/season`, `deformation_observation_id`).\n\n"
        "## Coverage before interpretation\n\n"
        f"- Campaign rows: **{coverage['campaign_rows']}**, period {coverage['date_range'][0]} to {coverage['date_range'][1]}, "
        f"districts: {', '.join(coverage['districts'])}.\n"
        f"- MF reference series matched campaigns: {coverage['sources']['mf_reference_series']['matched_campaigns']} "
        f"(unmatched {coverage['sources']['mf_reference_series']['unmatched_campaigns']}).\n"
        f"- Historical model campaigns matched: {coverage['sources']['historical_model_history']['matched_campaigns']} "
        f"(unmatched {coverage['sources']['historical_model_history']['unmatched_campaigns']}).\n"
        f"- Rainfall: {coverage['sources']['mf_rainfall_2023']['campaign_matches']} campaign matches; "
        + coverage["sources"]["mf_rainfall_2023"]["note"] + ".\n"
        f"- Deformation: **{coverage['sources']['deformation']['status']}** "
        f"(rows read: {coverage['sources']['deformation']['rows_read']}, matched: {coverage['sources']['deformation']['matched']}).\n"
        "- MF/history deep-share agreement: "
        f"{coverage['mf_vs_history_share_agreement']['paired_campaigns']} paired campaigns, "
        f"max abs diff {_fmt(coverage['mf_vs_history_share_agreement']['max_abs_diff_pp'])} pp, "
        f"count >1 pp: {coverage['mf_vs_history_share_agreement']['count_gt_1pp']}.\n\n"
        "## Outputs\n\n"
        "- `data/w3_joined_reference.csv` — joined rows with source IDs and join notes.\n"
        "- `data/w3_join_coverage.json` — full coverage, missingness and agreement statistics.\n"
        "- `plots/w3_historical_deep_share.svg` — descriptive district trajectories.\n"
        "- `plots/w3_rainfall_vs_deep_share_2023.svg` — exploratory 2023 rainfall vs seasonal deep share.\n\n"
        "## Claim boundary\n\n"
        + coverage["claim_boundary"] + "\n",
        encoding="utf-8",
    )

    h = w4["holdout_2022_2024"]
    decision = w4["model_no_model_decision"]
    (reports / "W4_Baseline_and_Model_Decision.md").write_text(
        "# AQS-W04-AC: Simple Baseline and Model/No-Model Decision\n\n"
        "**Owner:** AC (Aishwary) · **Status:** Draft submitted - pending review\n\n"
        "## Baseline definition\n\n"
        f"- Target: {w4['baseline_definition']['target']}.\n"
        f"- Frozen pooled weights: `{json.dumps(w4['baseline_definition']['weights'])}` "
        "(fit through 2021 using `software/historical_model/train.py`, imported unmodified).\n"
        f"- Split sizes: {json.dumps(w4['baseline_definition']['splits'])}.\n\n"
        "## Chronological holdout results (2022-2024)\n\n"
        f"- Seasonal baseline MAE: **{h['seasonal_baseline']['mae']} pp** "
        f"(95% bootstrap CI {h['seasonal_mae_bootstrap_95ci']}), RMSE {h['seasonal_baseline']['rmse']}, "
        f"bias {h['seasonal_baseline']['bias_signed']} pp.\n"
        f"- Carry-forward MAE: **{h['carry_forward']['mae']} pp**.\n"
        f"- Paired absolute-error difference 95% CI: {h['paired_abs_error_diff_bootstrap_95ci']} pp.\n"
        f"- Forward pre-monsoon 2024: seasonal {w4['forward_premonsoon_2024']['seasonal_baseline']['mae']} pp, "
        f"carry-forward {w4['forward_premonsoon_2024']['carry_forward']['mae']} pp.\n"
        f"- Cross-check with `evaluation.json`: {json.dumps(w4['cross_check_against_existing_evaluation'])}.\n\n"
        "## Sensitivity and uncertainty\n\n"
        f"- By district MAE (pp): {json.dumps(h['by_district_mae_pp'])}.\n"
        f"- Sample-size slices: {json.dumps(h['sample_size_slices'])}.\n\n"
        "## Decision\n\n"
        f"- Satellite risk classification: **{decision['satellite_risk_classification']}**.\n"
        f"- Groundwater-only seasonal baseline: **{decision['groundwater_only_seasonal_baseline']}**.\n"
        f"- Claim level: {decision['claim_level']}.\n"
        "- Reasons:\n" + "".join(f"  - {reason}\n" for reason in decision["reasons"]) + "\n",
        encoding="utf-8",
    )

    design = w5["evaluation_design"]
    perf = w5["continuous_performance"]
    threshold = w5["exploratory_threshold_diagnostic"]
    extreme = w5["error_modes"]["extreme_errors_gt_20pp"]
    (reports / "W5_Evaluation_and_Uncertainty.md").write_text(
        "# AQS-W05-AC: Evaluation, Uncertainty and Error Modes\n\n"
        "**Owner:** AC (Aishwary) · **Status:** Draft submitted - pending review\n\n"
        "## Evaluation design\n\n"
        f"- Object: {design['object']}; sample size **{design['sample_size']}**.\n"
        f"- Split: {design['split']}; horizon: {design['horizon']}.\n"
        f"- Labels: {design['labels_available']}.\n\n"
        "## Performance (percentage points)\n\n"
        f"- Seasonal baseline: MAE {perf['seasonal_baseline']['mae']}, RMSE {perf['seasonal_baseline']['rmse']}, "
        f"bias {perf['seasonal_baseline']['bias_signed']}, p90 abs {perf['seasonal_baseline']['p90_abs_error']}.\n"
        f"- Carry-forward: MAE {perf['carry_forward']['mae']}, RMSE {perf['carry_forward']['rmse']}.\n"
        f"- MAE bootstrap 95% CI: {perf['mae_bootstrap_95ci_pp']}; paired difference CI: {perf['paired_abs_error_diff_bootstrap_95ci_pp']}.\n\n"
        "## Error modes\n\n"
        f"- By district MAE: {json.dumps(w5['error_modes']['by_district_mae_pp'])}.\n"
        f"- By campaign MAE: {json.dumps(w5['error_modes']['by_campaign_mae_pp'])}.\n"
        f"- Small-sample slice (<=2 locations): {json.dumps(w5['error_modes']['sample_size_slices']['locations_le_2'])}.\n"
        f"- Extreme errors >20 pp: {extreme['count']} cases retained in headline metrics; "
        f"MAE excluding them (diagnostic only): {extreme['mae_excluding_extreme_pp']} pp.\n\n"
        "## Exploratory threshold diagnostic (not a validated classifier)\n\n"
        f"- Seasonal baseline at >=50% deep share: {json.dumps(threshold['seasonal_baseline'])}.\n"
        f"- Carry-forward: {json.dumps(threshold['carry_forward'])}.\n"
        f"- Warning lead time: {threshold['warning_lead_time']}.\n\n"
        "## Uncertainty and verdict\n\n"
        + "".join(f"- {item}\n" for item in w5["uncertainty_summary"]) + "\n"
        + f"- Risk classification justified: {w5['verdict']['risk_classification_justified']}; "
        f"forecasting justified: {w5['verdict']['forecasting_justified']}; "
        f"operational alert justified: {w5['verdict']['operational_alert_justified']}.\n"
        f"- Retained output: {w5['verdict']['retained_output']}.\n"
        f"- Reason: {w5['verdict']['reason']}.\n",
        encoding="utf-8",
    )

    manifest = outputs["manifest"]
    (reports / "W6_Frozen_Package.md").write_text(
        "# AQS-W06-AC: Frozen Justified Baseline and Evaluation Package\n\n"
        "**Owner:** AC (Aishwary) · **Version:** " + __version__ +
        " · **Status:** " + manifest["status"] + "\n\n"
        "## Frozen configuration\n\n"
        + "".join(f"- `{key}`: {value}\n" for key, value in manifest["config"].items()) + "\n"
        "## Frozen outputs\n\n"
        f"- `data/w6_output_layer.csv`: **{outputs['output_rows']}** rows, each with source, campaign date, "
        "target, baseline estimate, error, uncertainty band, quality/deformation/warning status and claim level.\n"
        "- `reports/manifest.json`: SHA-256 of all frozen inputs and outputs, Python version and UTC freeze time "
        f"({manifest['frozen_utc']}).\n"
        "- `plots/w5_mae_by_district.svg`, `plots/w3_*.svg`: reproducible dependency-free SVG plots.\n\n"
        "## Unsupported claims\n\n"
        + "".join(f"- `{key}`: {value}\n" for key, value in manifest["claims"].items()) + "\n"
        "## Reproduction\n\n"
        "```powershell\npython software/AC_W3_W6/scripts/run_ac_w3_w6.py\n"
        "python -m unittest discover -s software/AC_W3_W6/tests -v\n```\n",
        encoding="utf-8",
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--deformation-csv", type=Path, default=None,
                        help="optional AQS-DC v1.0.0 displacement CSV passing W2 ingest checks")
    parser.add_argument("--window-days", type=int, default=15)
    args = parser.parse_args()

    rows, coverage = build_join(args.deformation_csv, args.window_days)
    output_paths = write_w3_outputs(rows, coverage)
    w4 = write_w4_outputs()
    w5 = write_w5_outputs()
    frozen = write_w6_outputs()
    write_reports(coverage, w4, w5, frozen)
    print(json.dumps({
        "w3": output_paths,
        "w4_holdout_mae_pp": w4["holdout_2022_2024"]["seasonal_baseline"]["mae"],
        "w5_verdict": w5["verdict"],
        "w6_output_rows": frozen["output_rows"],
    }, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
