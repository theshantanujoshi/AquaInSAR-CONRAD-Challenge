# AC Week 3–6: Exploratory Join, Baseline, Evaluation and Frozen Package

**Owner:** AC (Aishwary) · **Version:** 1.0.0 · **Prepared:** 2026-12-30
**Tasks:** AQS-W03-AC, AQS-W04-AC, AQS-W05-AC, AQS-W06-AC
**Status:** Draft submitted - pending AC/SJ review. Task checklists are updated to **In Review**, not Completed.

## What this package delivers

| Week | Deliverable | Implementation | Report |
|---|---|---|---|
| W3 | Reproducible exploratory joined-data workflow + join-quality report + plots | `src/ac_w3_w6/w3_join.py` | [W3_Join_Quality_Report.md](reports/W3_Join_Quality_Report.md) |
| W4 | Simple defensible baseline + model/no-model rationale | `src/ac_w3_w6/w4_baseline.py` | [W4_Baseline_and_Model_Decision.md](reports/W4_Baseline_and_Model_Decision.md) |
| W5 | Evaluation design, uncertainty and error modes | `src/ac_w3_w6/w5_evaluate.py` | [W5_Evaluation_and_Uncertainty.md](reports/W5_Evaluation_and_Uncertainty.md) |
| W6 | Frozen versioned analysis, manifest and output layer | `src/ac_w3_w6/w6_freeze.py` | [W6_Frozen_Package.md](reports/W6_Frozen_Package.md) |

Supporting: [QA report](reports/W3_W6_QA_Report.md), [frozen manifest](reports/manifest.json), [activity log](logs/AishwaryLogW3_W6.txt), [W3 coverage JSON](data/w3_join_coverage.json), [W4 baseline results](data/w4_baseline_results.json), [W5 evaluation](data/w5_evaluation.json), [W6 output layer](data/w6_output_layer.csv) and SVG plots under `plots/`.

## Evidence boundary (read first)

This package uses **only data tracked in this repository**:

- `deliverables/week-03/mf/data/AQS-W03-MF-reference-series.v1.0.0.csv` (MF clean reference series)
- `software/historical_model/history.csv` and `train.py` (CGWB historical district-campaign aggregates)
- `software/historical_model/evaluation.json`, `reports/phase1_audit.md`, `reports/phase3_*.md`

**No Sentinel-1/InSAR displacement product exists in the repository.** The W3 join therefore reports `deformation_status = NOT_AVAILABLE` on all 362 real campaign rows. The deformation matching code path is exercised only by clearly labelled `SYNTHETIC_TEST` fixtures in unit tests; no synthetic result is reported as an AquaInSAR finding.

Consequently:
- Satellite risk classification: **NO-MODEL**.
- Forecasting / operational alerts / well-failure prediction: **NOT JUSTIFIED**.
- Retained output: an **exploratory groundwater-only seasonal district baseline** with uncertainty, coverage and unavailable-data masks (claim level: Observed/Associated retrospective benchmark).

## Reproduce

From `<repo-root>`, Python 3.10+ (stdlib only):

```powershell
python software/AC_W3_W6/scripts/run_ac_w3_w6.py
python -m unittest discover -s software/AC_W3_W6/tests -v
python scripts/check_project.py
```

When SJ provides a quality-checked displacement CSV that passes the W2 ingest contract:

```powershell
python software/AC_W3_W6/scripts/run_ac_w3_w6.py --deformation-csv path\to\displacement.csv --window-days 15
```

The join uses exact district-name matching until a versioned C1 boundary and station coordinates exist. Source IDs are preserved on every row. Inputs are never modified; all reports and data outputs are regenerated deterministically.

## Key results (real data)

- **W3:** 362 C1 district-campaigns joined (2004–2024); MF/history deep-share agreement max abs diff **0.0046 pp**; 2023 rainfall matched on 16 campaign months; deformation **NOT_AVAILABLE**.
- **W4/W5:** seasonal district baseline holdout (2022–2024, n=126) MAE **8.3178 pp** vs carry-forward **8.4625 pp**; paired absolute-error difference 95% bootstrap CI **[-1.2769, 0.9506] pp** (includes zero — no demonstrated superiority). Forward pre-monsoon 2024 retained and reported.
- **W6:** frozen output layer of **140 rows** with provenance, uncertainty band, quality flag, `deformation_status = NOT_AVAILABLE`, `warning_status = NOT_SUPPORTED`, and SHA-256 input/output manifest.

## Handover

- **SJ:** provide deformation product, C1-B/C1-E evidence and review the claim boundary before any radar-feature comparison.
- **MF:** confirm hydrogeological interpretation and station-level reference data.
- **AP:** consume `data/w6_output_layer.csv` only with its quality and unavailable-data fields; do not display it as a warning or forecast layer.
