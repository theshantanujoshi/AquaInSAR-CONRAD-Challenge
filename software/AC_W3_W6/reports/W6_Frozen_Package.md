# AQS-W06-AC: Frozen Justified Baseline and Evaluation Package

**Owner:** AC (Aishwary) · **Version:** 1.0.0 · **Status:** FROZEN_DRAFT_PENDING_REVIEW

## Frozen configuration

- `spatial_join`: exact district name (no boundary geometry or station coordinates)
- `temporal_join`: exact campaign date for reference series; +/-15 days for optional deformation
- `baseline`: pooled seasonal weights from software/historical_model/train.py fitted through 2021
- `holdout`: 2022-2024 chronological campaigns (126) plus pre-monsoon 2024 (14)
- `threshold_diagnostic_pp`: 50.0
- `deformation_inputs`: NOT_AVAILABLE

## Frozen outputs

- `data/w6_output_layer.csv`: **140** rows, each with source, campaign date, target, baseline estimate, error, uncertainty band, quality/deformation/warning status and claim level.
- `reports/manifest.json`: SHA-256 of all frozen inputs and outputs, Python version and UTC freeze time (2026-12-30T16:26:41.739769Z).
- `plots/w5_mae_by_district.svg`, `plots/w3_*.svg`: reproducible dependency-free SVG plots.

## Unsupported claims

- `claim_level`: Observed/Associated exploratory benchmark only
- `predictive_model_justified`: False
- `risk_classification_justified`: False
- `operational_warning_justified`: False
- `deformation_association_tested`: False

## Reproduction

```powershell
python software/AC_W3_W6/scripts/run_ac_w3_w6.py
python -m unittest discover -s software/AC_W3_W6/tests -v
```
