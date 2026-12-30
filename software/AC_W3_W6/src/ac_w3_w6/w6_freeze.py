"""W6: freeze versioned inputs, configuration, evaluation and output layer."""

from __future__ import annotations

import hashlib
import json
import platform
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from . import __version__ as PACKAGE_VERSION
from .common import (
    CORE_DISTRICTS,
    HISTORY,
    HISTORY_EVALUATION,
    MF_GROUNDWATER,
    MF_RAINFALL,
    MF_REFERENCE,
    PACKAGE_ROOT,
    ROOT,
    W2_CONTRACT,
    read_csv,
    sha256_file,
    write_csv,
    write_json,
)
from .w4_baseline import load_historical_train_module, load_series

OUTPUT_FIELDS = [
    "output_id", "district", "district_role", "year", "season", "campaign_date",
    "locations", "target_deep_share_pct", "carry_forward_pct", "baseline_estimate_pct",
    "signed_error_pp", "abs_error_pp", "uncertainty_band_pp", "uncertainty_basis",
    "quality_flag", "deformation_status", "warning_status", "claim_level",
    "source_history", "source_baseline",
]


def build_output_layer() -> list[dict[str, Any]]:
    module = load_historical_train_module()
    series, _ = load_series()
    examples = module.examples(series)
    early = [r for r in examples if r.time // 4 <= 2018]
    valid = [r for r in examples if 2019 <= r.time // 4 <= 2021]
    weights = module.train(early + valid, False)[0]
    selected = [r for r in examples if r.time >= 2022 * 4]
    scores = module.scored(selected, [weights] * 4)

    abs_errors = sorted(
        abs(r["actual"] - r["estimate"]) for r in scores
        if not (r["year"] == 2024 and r["season"] == "Pre-monsoon")
    )
    p90 = round(abs_errors[int(0.90 * (len(abs_errors) - 1))], 2)
    rows = []
    for index, r in enumerate(scores, start=1):
        error = r["actual"] - r["estimate"]
        season_code = module.SEASONS.index(r["season"])
        months = {0: "01", 1: "05", 2: "08", 3: "11"}
        rows.append({
            "output_id": f"AC-W6-{index:04d}",
            "district": r["district"],
            "district_role": "core" if r["district"] in CORE_DISTRICTS else "envelope_context",
            "year": r["year"],
            "season": r["season"],
            "campaign_date": f"{r['year']}-{months[season_code]}-01",
            "locations": r["locations"],
            "target_deep_share_pct": r["actual"],
            "carry_forward_pct": r["previous"],
            "baseline_estimate_pct": round(r["estimate"], 4),
            "signed_error_pp": round(error, 4),
            "abs_error_pp": round(abs(error), 4),
            "uncertainty_band_pp": p90,
            "uncertainty_basis": "historical p90 abs error on 2022-2024 holdout; not a prospective interval",
            "quality_flag": "EXPLORATORY_BASELINE_ONLY",
            "deformation_status": "NOT_AVAILABLE",
            "warning_status": "NOT_SUPPORTED",
            "claim_level": "Associated (retrospective district-campaign benchmark)",
            "source_history": "software/historical_model/history.csv",
            "source_baseline": "software/AC_W3_W6/src/ac_w3_w6/w4_baseline.py",
        })
    return rows


def _svg_bar(path: Path, title: str, values: list[tuple[str, float]], y_label: str) -> None:
    if not values:
        return
    width, height = 720, 320
    left, right, top, bottom = 60, width - 20, 50, height - 60
    max_y = max(v for _, v in values) * 1.15 or 1
    step = (right - left) / len(values)
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}">',
        '<rect width="100%" height="100%" fill="white"/>',
        f'<text x="{left}" y="28" font-size="15" font-family="sans-serif">{title}</text>',
        f'<line x1="{left}" y1="{bottom}" x2="{right}" y2="{bottom}" stroke="#333"/>',
        f'<line x1="{left}" y1="{top}" x2="{left}" y2="{bottom}" stroke="#333"/>',
        f'<text x="12" y="{top}" font-size="11" font-family="sans-serif">{y_label}</text>',
    ]
    for index, (name, value) in enumerate(values):
        x = left + index * step + step * 0.15
        bar_width = step * 0.7
        bar_height = (value / max_y) * (bottom - top)
        parts.append(
            f'<rect x="{x:.1f}" y="{bottom-bar_height:.1f}" width="{bar_width:.1f}" '
            f'height="{bar_height:.1f}" fill="#1f77b4"/>'
            f'<text x="{x+bar_width/2:.1f}" y="{bottom+14}" font-size="9" '
            f'font-family="sans-serif" text-anchor="middle">{name[:10]}</text>'
            f'<text x="{x+bar_width/2:.1f}" y="{bottom-bar_height-4:.1f}" font-size="9" '
            f'font-family="sans-serif" text-anchor="middle">{value:.1f}</text>'
        )
    parts.append("</svg>")
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(parts) + "\n", encoding="utf-8")


def write_w6_outputs() -> dict[str, Any]:
    rows = build_output_layer()
    output_path = PACKAGE_ROOT / "data/w6_output_layer.csv"
    write_csv(output_path, rows, OUTPUT_FIELDS)

    w5 = json.loads((PACKAGE_ROOT / "data/w5_evaluation.json").read_text(encoding="utf-8"))
    by_district = w5["error_modes"]["by_district_mae_pp"]
    _svg_bar(
        PACKAGE_ROOT / "plots/w5_mae_by_district.svg",
        "Holdout baseline MAE by district (2022-2024)",
        sorted(by_district.items(), key=lambda item: -item[1]),
        "MAE (percentage points)",
    )

    inputs = {
        "mf_reference_series": MF_REFERENCE,
        "mf_groundwater_clean": MF_GROUNDWATER,
        "mf_rainfall_clean": MF_RAINFALL,
        "historical_model_history": HISTORY,
        "historical_model_evaluation": HISTORY_EVALUATION,
        "historical_model_train": ROOT / "software/historical_model/train.py",
        "w2_contract": W2_CONTRACT,
        "phase1_audit": ROOT / "reports/phase1_audit.md",
        "phase3_modeling_report": ROOT / "reports/phase3_modeling_report.md",
        "phase3_assumptions": ROOT / "reports/phase3_assumptions.md",
    }
    for source in sorted((PACKAGE_ROOT / "src/ac_w3_w6").glob("*.py")):
        inputs[source.name] = source
    manifest = {
        "package": "software/AC_W3_W6",
        "version": PACKAGE_VERSION,
        "frozen_utc": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "python_version": platform.python_version(),
        "owner": "AC (Aishwary)",
        "status": "FROZEN_DRAFT_PENDING_REVIEW",
        "config": {
            "spatial_join": "exact district name (no boundary geometry or station coordinates)",
            "temporal_join": "exact campaign date for reference series; +/-15 days for optional deformation",
            "baseline": "pooled seasonal weights from software/historical_model/train.py fitted through 2021",
            "holdout": "2022-2024 chronological campaigns (126) plus pre-monsoon 2024 (14)",
            "threshold_diagnostic_pp": 50.0,
            "deformation_inputs": "NOT_AVAILABLE",
        },
        "inputs": {
            name: {"path": str(path.relative_to(ROOT)), "sha256": sha256_file(path)}
            for name, path in inputs.items()
        },
        "outputs": {
            "output_layer": {
                "path": str(output_path.relative_to(ROOT)),
                "rows": len(rows),
                "sha256": sha256_file(output_path),
            },
            "w3_join_coverage": {"path": "software/AC_W3_W6/data/w3_join_coverage.json",
                                 "sha256": sha256_file(PACKAGE_ROOT / "data/w3_join_coverage.json")},
            "w4_baseline_results": {"path": "software/AC_W3_W6/data/w4_baseline_results.json",
                                    "sha256": sha256_file(PACKAGE_ROOT / "data/w4_baseline_results.json")},
            "w5_evaluation": {"path": "software/AC_W3_W6/data/w5_evaluation.json",
                              "sha256": sha256_file(PACKAGE_ROOT / "data/w5_evaluation.json")},
        },
        "claims": {
            "claim_level": "Observed/Associated exploratory benchmark only",
            "predictive_model_justified": False,
            "risk_classification_justified": False,
            "operational_warning_justified": False,
            "deformation_association_tested": False,
        },
    }
    write_json(PACKAGE_ROOT / "reports/manifest.json", manifest)
    return {"manifest": manifest, "output_rows": len(rows)}
