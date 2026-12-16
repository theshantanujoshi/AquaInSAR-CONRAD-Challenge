# AquaInSAR_W1 — AC deliverable package

**Current ownership (2026-12-16):** SJ now owns geospatial inputs and all outstanding work formerly assigned to AV. Dated contracts, reports, and logs retain their original evidence and attribution. See [current team ownership](../../docs/team-and-ownership.md).

**Owner:** AC (Aishwary) · **Week:** W1 · **Prepared:** 2026-11-24 · **Review gate:** 2026-11-29
**Task:** AQS-W01-AC — data contract and exploratory satellite-to-ground comparison protocol.

## What this package is

A provisional, reviewable research-engineering foundation:

- a **versioned data contract** (`v0.9.0`, draft) in human-readable and machine-readable form;
- an **exploratory comparison protocol** (`v0.9.0`, draft) that specifies *how* comparisons may be done, without reporting any result;
- a small **stdlib-only validator** that checks contract consistency and CSV schema/quality;
- offline deterministic **tests**, a **QA report**, a **project-context map**, and an **activity log**.

This package is **not** a processing pipeline, a validated model, a dashboard, or a forecast. No real data, Sentinel-1 scene, deformation product, groundwater series or validation label exists in the repository. Synthetic records in tests are software fixtures labelled `SYNTHETIC_TEST` and are never presented as observations.

## Why the contract is v0.9.0

AQ-01 (pilot), AQ-03 (reference data), AQ-04 (Sentinel-1 feasibility) and AQ-05 (CRS, grid, units, exchange formats, vocabularies) are unresolved. Declaring v1.0 would assert a coherence the evidence does not support. Promotion to `1.0.0` is a recorded decision at the 2026-12-06 gate. See contract §0.

## Directory

```text
software/AquaInSAR_W1/
├── README.md                          this file
├── contracts/
│   ├── AquaInSAR_Data_Contract_v0.9.0.md          human-readable contract
│   └── AquaInSAR_Data_Contract_v0.9.0.json        canonical machine-readable contract
├── protocols/
│   └── AquaInSAR_Exploratory_Comparison_Protocol_v0.9.0.md
├── src/aquainsar_w1/
│   ├── __init__.py
│   └── contract_tools.py              contract + CSV validation, stdlib only
├── tests/
│   ├── test_contract_tools.py         schema/quality validation tests
│   └── test_docs_consistency.py       human/machine doc agreement tests
├── reports/
│   ├── W1_QA_Report.md                executed checks and results
│   └── W1_Project_Context_Map.md      classified findings and gap register
└── logs/
    └── AishwaryLogW1.txt              plain-text chronological engineering log
```

## Run the checks

From the repository root (`AquaInSAR-CONRAD-Challenge`), Python 3.10+:

```powershell
$env:PYTHONPATH = "software/AquaInSAR_W1\src"
python -m aquainsar_w1.contract_tools check-contract --contract software/AquaInSAR_W1\contracts\AquaInSAR_Data_Contract_v0.9.0.json
python -m unittest discover -s software/AquaInSAR_W1\tests -v
python -m pytest -q software/AquaInSAR_W1\tests
```

Validate a real CSV once one exists (the fixture below is not scientific data):

```powershell
python -m aquainsar_w1.contract_tools validate-csv `
  --contract software/AquaInSAR_W1\contracts\AquaInSAR_Data_Contract_v0.9.0.json `
  --dataset AQS-GW-CGWB-WELL --csv path\to\table.csv
```

The validator exits `0` for PASS / PASS_WITH_WARNINGS, `1` for FAIL, `2` for contract errors. It prints a JSON report with rule IDs, severities, data-row numbers and field names. It never edits, filters, imputes or repairs input data.

The repository CI workflow `.github/workflows/validate.yml` runs the same contract check, unittest suite and compile check on pull requests and on pushes to `main`, so these checks can be used as a required status check. It uses no third-party Python dependencies.

## Validation behaviour at a glance

`VR-001` required columns · `VR-002` unexpected columns / empty file (warning) · `VR-003` empty non-nullable field · `VR-004` type/non-finite/range · `VR-005` coordinate range · `VR-006` categorical values · `VR-007` string pattern · `VR-008` unique constraints · `VR-009` value/unit pairing · `VR-010` provenance completeness · `VR-011` contract internal consistency · `VR-012` value/quality flag consistency · `VR-013` no-value reason · `VR-014` row dataset id match · `VR-015` rainfall period order · `VR-016` reason reporting (shared reason or exact reason map).

Passing validation means "structurally consistent with the provisional contract", not "scientifically valid" and not "comparable to another dataset".

## Status against W1 acceptance criteria

| Criterion | Status |
|---|---|
| Project context inspected | Draft submitted - pending review — `reports/W1_Project_Context_Map.md` |
| Confirmed requirements distinguished from assumptions | Draft submitted - pending review — classified map and contract PENDING fields |
| Versioned data contract exists | Draft submitted - pending review — v0.9.0 draft (not v1.0, see above) |
| Machine-readable contract valid | Draft submitted - pending review — see `reports/W1_QA_Report.md` |
| Human and machine representations agree | Draft submitted - pending review — automated consistency tests |
| Exploratory comparison protocol documented | Draft submitted - pending review — v0.9.0 draft |
| Methodological limitations addressed | Draft submitted - pending review — protocol §§4.5–4.7 |
| Supporting implementation where justified | Draft submitted - pending review — stdlib validator, no science performed |
| Tests executed and recorded | Draft submitted - pending review — see `reports/W1_QA_Report.md` |
| QA report exists | Draft submitted - pending review |
| Activity log accurate | Draft submitted - pending review — `logs/AishwaryLogW1.txt` |
| README explains package | Draft submitted - pending review |
| Files organised for review | Draft submitted - pending review |

Reviewers should treat all deliverables as **draft pending AC/SJ review**, not as accepted task completion.

## Handover to W2

W2 (`AQS-W02-AC`) requires contract v1.0 after AQ-05 and a runnable ingest/quality-check workflow. Needed inputs: pilot boundary (AQ-01/SJ), real source schemas and manifests (AQ-03/MF), Sentinel-1 acquisition metadata (AQ-04/SM), and dashboard consumption needs (AP). No W2 work is performed here.
