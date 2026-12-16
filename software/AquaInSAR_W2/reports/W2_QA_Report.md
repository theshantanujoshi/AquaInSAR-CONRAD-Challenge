# W2 QA Report — AC ingest/check package

**Execution date:** 2026-12-05
**Package:** `AquaInSAR_W2` · **Contract:** `AQS-DC` v1.0.0 · **Tool:** `aquainsar_w2.ingest` v1.0.0
**Executor of record:** AI-assisted work directed for AC; independent reviewer (SJ) review not yet recorded.

All commands were run from `<repo-root>` with Python 3.13.5. `PYTHONPATH` was set to `software/AquaInSAR_W2\src` (plus `software/AquaInSAR_W2\tests` for CLI fixture commands). CI runs the same checks on Python 3.12. No network access and no real AquaInSAR data were used.

## 1. Executed checks and actual results

| # | Test performed | Command | Expected outcome | Actual outcome | Status | Remaining issue |
|---|---|---|---|---|---|---|
| 1 | Contract JSON syntax | `python -m json.tool <repo-root>/AquaInSAR_W2/contracts/AquaInSAR_Data_Contract_v1.0.0.json` | Valid JSON, exit 0 | `JSON_TOOL_EXIT=0` | **PASS** | None |
| 2 | Contract internal consistency | `python -m aquainsar_w2.ingest check-contract --contract ...` | `PASS`, 0 issues | `{"contract_id":"AQS-DC","contract_version":"1.0.0","status":"PASS","issues":[]}`, `EXITCODE=0` | **PASS** | Internal checks, not an external JSON Schema |
| 3 | Full unittest suite | `python -m unittest discover -s software/AquaInSAR_W2\tests -v` | All tests pass | `Ran 42 tests ... OK`, `EXITCODE=0` | **PASS** | Includes docs, batch, contract negatives and CSV rules |
| 4 | Independent runner | `python -m pytest -q software/AquaInSAR_W2\tests` | All tests pass | `42 passed, 96 subtests passed in 0.16s`, `EXITCODE=0` | **PASS** | pytest is optional; stdlib unittest is canonical |
| 5 | Python syntax compile | `python -m py_compile ...` | Exit 0 | `PY_COMPILE_EXIT=0` | **PASS** | Generated caches are ignored/removed after testing |
| 6 | CLI valid CSV | `check-csv --dataset AQS-GW-CGWB-WELL --csv <SYNTHETIC_TEST valid>` | `PASS`, 0 issues, exit 0 | `rows_read: 1`, `status: PASS`, `issue_count: 0`, `EXITCODE=0` | **PASS** | Fixture is software test data, not an observation |
| 7 | CLI invalid CSV | Same command with bad date + duplicate id | `FAIL`, correct rule IDs, exit 1 | `status: FAIL`, `VR-004` (date), `VR-008` (duplicate), `EXITCODE=1` | **PASS** | Detection behaviour verified |
| 8 | Sample report generation | `python software/AquaInSAR_W2\scripts\generate_sample_report.py` | Report written, synthetic flagged, redacted paths | `status=FAIL, synthetic=True`; 4 inputs with `<synthetic-fixture>` paths | **PASS** | Overall FAIL is expected: one fixture is deliberately invalid |
| 9 | Sample report contents | Parse `reports/W2_Ingest_Sample_Report.json` | Schema 1.0, 4 inputs, FAIL | `report_schema_version=1.0`, `synthetic=true`, 4 inputs, statuses PASS/PASS/PASS/FAIL | **PASS** | No scientific result is present |
| 10 | Human/machine agreement | `test_docs_consistency.py` | IDs, fields, rules, provisional decisions in MD | All 8 doc-consistency tests pass | **PASS** | Prose equivalence is not formally verified |
| 11 | Input immutability | `test_input_file_is_not_modified` | SHA-256 unchanged after validation | Hash identical before/after | **PASS** | Validator opens inputs read-only |

## 2. Defect history

| Cycle | Failure observed | Root cause | Correction | Re-test |
|---|---|---|---|---|
| 1 | `setUpClass` error in `test_docs_consistency.py` | `software/AquaInSAR_W2/README.md` did not exist yet | Authored the package README | 42/42 pass |
| 1 | `test_empty_file_is_warning` expected 0 rows but got 1 | Test helper used `rows or [row]`, so an empty list fell back to one row | Changed to `rows if rows is None else [row]` | 42/42 pass |
| 1 | Four `test_provisional_decisions_are_documented` failures | Adopted-provisional decision IDs existed in JSON but not Markdown | Added the four-row adopted-provisional table to contract §0 | 42/42 pass |
| 2 | First CLI invalid-CSV attempt returned “file not found” | The fixture-creation and validation commands ran in parallel; validation started before creation finished | Re-ran validation after fixture creation | `VR-004` + `VR-008`, `EXITCODE=1` |

No validation expectation was weakened. All product-code behaviour passed after the documentation/test-harness defects were corrected.

## 3. Contract QA detail

- **Syntax:** valid JSON; `json.load` and `json.tool` exit 0.
- **Version/status:** `AQS-DC` / `1.0.0` / `FINAL_FOR_W2_SCOPE`; supersedes v0.9.0; revision history has four entries.
- **Schemas:** 5 dataset entries; 3 active tabular schemas; 20 validation rules with unique IDs and valid severities.
- **W2 decisions:** exchange CRS `EPSG:4326`, analysis CRS `EPSG:32643`, study period 2017–2026, canonical units `mm`/`m_bgl`/`mm`, all explicitly `ADOPTED_PROVISIONAL` with confirmation owners.
- **Validation coverage:** schema, types, finite numbers, ranges, coordinate bounds, allowed CRS, canonical units, timestamps with UTC offsets, study-period warnings, quality-flag/value consistency, reasons, dataset-id match, period order, duplicate keys and provenance.
- **Read-only behaviour:** all issues reported; no mutation, filtering, imputation or repair.
- **Human/machine agreement:** dataset IDs, field names, rule IDs/severities, version/status and provisional decision IDs appear in the Markdown companion.

## 4. Implementation QA detail

- Imports verified under Python 3.13.5; stdlib only (`csv`, `json`, `hashlib`, `re`, `datetime`, `decimal`, `dataclasses`, `argparse`, `logging`).
- 42 tests cover contract-structure negatives, valid rows for all three datasets, malformed rows, CRS/unit rules, UTC-offset datetime handling, study-period warnings, reason maps, no-value flags, duplicate keys, batch redaction, input immutability and documentation agreement.
- CLI subcommands: `check-contract`, `check-csv`, `run-checks`; exit codes 0/1/2.
- Structured reports include run id, UTC timestamp, contract/tool versions, operator, config hash, input hashes, per-input issues and overall status.
- Synthetic fixtures live only in temporary directories; generated sample paths are redacted.

## 5. Sample report interpretation

`reports/W2_Ingest_Sample_Report.json` was produced by the real checker from synthetic fixtures:

| Input | Status | Meaning |
|---|---|---|
| `gw_valid.csv` | PASS | Required groundwater fields present and valid |
| `insar_valid.csv` | PASS | Required InSAR geometry and value fields valid |
| `rain_valid.csv` | PASS | Explicit rainfall interval and canonical unit valid |
| `gw_invalid.csv` | FAIL | `VR-004`, `VR-005`, `VR-020`, `VR-014`, `VR-008` detected |

The overall `FAIL` is correct detector behaviour. It is **not** a finding about AquaInSAR data quality. No correlation, trend, risk score or well-failure forecast is computed.

## 6. Overall QA status

**All executed checks pass.** This is a PASS of structural, documentation and software checks only. It is **not** scientific validation and **not** approval of the deliverable: AC/SJ review is still required, and the contract remains final only for the W2 ingest scope with adopted-provisional values.

## 7. Remaining issues

1. No real MF/AV manifests exist in the checked-out tree; real-input validation is deferred to W3 (GAP-01…GAP-07).
2. No external JSON Schema validator used; consistency is checked by the project tool.
3. Adopted-provisional CRS, units and study period require MF/AV confirmation.
4. Methodological and task-closure review by SJ is not recorded; deliverables are draft submitted - pending review.
5. `Project_Details.pdf` is still absent (AQ-11).
6. CI workflow now runs both W1 and W2 checks; enabling it as a required status check remains a repository-settings action for the team.

## PR review verification - 2026-12-11

Five new regression tests reproduced duplicate-header/row-overflow data loss, rejection of valid no-value reason maps, invalid batch-config handling, and report output overwriting input/config/contract files. The tests failed before the fixes and pass afterward. Current unittest results: **47 W2 tests passed; 58 W1 tests passed**. Contract check passes with no issues. These are software checks on synthetic fixtures only; real station/scene ingestion remains unevidenced.
