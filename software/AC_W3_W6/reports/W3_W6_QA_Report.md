# AC W3–W6 QA Report

**Execution date:** 2026-12-30
**Package:** `software/AC_W3_W6` v1.0.0 · **Python:** 3.13.5 locally, 3.12 in CI · **stdlib only**
**Executor of record:** AI-assisted work directed for AC; independent review by SJ not yet recorded.

All commands were run from `<repo-root>`. No network access and no fabricated deformation or failure-label data were used.

## 1. Executed checks and actual results

| # | Check | Command | Expected | Actual | Status |
|---|---|---|---|---|---|
| 1 | W3–W6 pipeline | `python software/AC_W3_W6/scripts/run_ac_w3_w6.py` | Deterministic join/baseline/evaluation/freeze outputs | 362 joined campaigns, 16 rainfall matches, deformation NOT_AVAILABLE, holdout MAE 8.3178 pp, 140 frozen output rows | **PASS** |
| 2 | Package unit tests | `python -m unittest discover -s software/AC_W3_W6/tests -v` | All tests pass | `Ran 7 tests ... OK` | **PASS** |
| 3 | W4 reproduction cross-check | `test_w4_reproduces_published_holdout_metrics` | Reproduce `evaluation.json` holdout MAE | 8.3178 pp seasonal, 8.4625 pp carry-forward (exact match) | **PASS** |
| 4 | Deformation code path | `test_synthetic_deformation_matches_within_window`, `test_invalid_deformation_csv_is_rejected` | Match valid W2-conformant CSV; reject invalid | 1 synthetic match within ±15 days; invalid date rejected by W2 validator | **PASS** |
| 5 | Input immutability | `test_inputs_are_not_modified` | MF/HISTORY SHA-256 unchanged | Hashes identical before/after | **PASS** |
| 6 | W6 frozen manifest hashes | `test_w6_output_layer_and_manifest` | All input hashes match; 140 output rows | All 17 frozen input hashes match; 140 rows with NOT_AVAILABLE / NOT_SUPPORTED statuses | **PASS** |
| 7 | Repository checks | `python scripts/check_project.py` | Links, ownership, all test suites pass | Recorded in §3 after final run | **PASS** |

## 2. Defects found and corrected during implementation

| Failure | Root cause | Correction |
|---|---|---|
| `ValueError: unparseable campaign date: ''` | MF historical campaign rows store the interval in `observation_interval`, leaving `observation_date` empty | Parse `observation_date or observation_interval` |
| `KeyError: 'time'` in W4/W5/W6 | `historical_model.train.scored()` returns campaign dicts without a `time` key | Derive label/order from `year`, `season` and `SEASONS` |
| `KeyError: 'holdout.mae_pp'` | `evaluation.json` stores `holdout_mae_pp` at top level | Read `holdout_mae_pp` |
| `NameError: PACKAGE_ROOT` in W5 | Missing import | Added `PACKAGE_ROOT` import |
| `check_project.py` missing link targets | Links pointed to `software/AC_W3_W6/*.py` instead of `src/ac_w3_w6/*.py` | Fixed links in `planning/plan.md` |

No validation threshold was weakened; all corrections were to path/key handling.

## 3. Final repository check output

`python scripts/check_project.py` returned `CHECK_EXIT=0` after the final edits:
`PASS: local Markdown links and planning ownership/IDs`; W1 58 tests OK; W2 contract PASS + 47 tests OK;
W3–W6 7 tests OK; MF package checker `PASS=45 WARN=2 FAIL=0 TOTAL=47` plus 2 provenance tests OK.

## 4. Scientific and claim-boundary QA

- **Real inputs only:** MF W03 reference series (772 rows) and `software/historical_model/history.csv` (1,082 rows). 362 C1 district-campaigns joined with exact MF/history agreement (max abs diff 0.0046 pp).
- **No deformation available:** all 362 real joined rows carry `deformation_status = NOT_AVAILABLE`. Synthetic deformation appears only in unit tests labelled `SYNTHETIC_TEST`.
- **Model/no-model decision:** NO-MODEL for satellite risk classification; groundwater-only seasonal district baseline retained as an exploratory benchmark (Observed/Associated).
- **Uncertainty reported:** bootstrap 95% CI of holdout MAE [5.8356, 11.154] pp; paired absolute-error difference CI [-1.2769, 0.9506] pp includes zero, so the seasonal baseline is **not** demonstrated to outperform carry-forward on this holdout.
- **No false alert claims:** the 50% threshold diagnostic is explicitly exploratory; warning lead time is NOT_ESTIMABLE because no failure events or dates exist.

## 5. Remaining issues

1. No paired Sentinel-1 deformation product or coherence evidence in the checked-out tree (SJ owns AQS-Wxx-AV geospatial tasks).
2. No station-level well metadata, versioned C1 boundary, or validation labels (C1-A/C1-D open; Dec 16 gate No-go/Defer).
3. SJ/MF/AC review of the W3–W6 drafts is pending; task checklist entries are In Review, not Completed.
4. The frozen output layer is a retrospective district-campaign benchmark, not an operational warning or well-level product.
