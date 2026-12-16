# AquaInSAR_W2 — AC Week 2 deliverable package

**Current ownership (2026-12-16):** SJ now owns geospatial inputs and all outstanding work formerly assigned to AV. Dated contracts, reports, and logs retain their original evidence and attribution. See [current team ownership](../../docs/team-and-ownership.md).

**Owner:** AC (Aishwary) · **Week:** W2 · **Prepared:** 2026-12-05
**Task:** AQS-W02-AC — Final data contract and ingest quality checks
**Acceptance deliverable:** Versioned schema and runnable ingest/check script with a sample report.

## What this package is

- `AQS-DC` **v1.0.0**, final for the W2 ingest/quality-check scope, in Markdown and JSON.
- A stdlib-only, read-only `aquainsar_w2.ingest` module that validates CSV schema, types, units, timestamps, spatial bounds, missing-value reporting, provenance and quality flags.
- Offline deterministic tests and a **synthetic-only sample report** produced by the real checker.
- A gap register and a QA report recording actual commands and outcomes.

This package is **not** a processing pipeline, deformation product, validation, dashboard, or forecast. The checker sample uses no real MF/AV station or scene inputs. MF's separately packaged district aggregates cannot be relabelled as well observations. Synthetic fixtures are labelled `SYNTHETIC_TEST` and are never presented as AquaInSAR observations.

## Contract status: v1.0.0 with adopted-provisional values

v1.0.0 is final for schema structure, validation rules, report format and dataset identities. Where evidence is unavailable, values are explicitly labelled `ADOPTED_PROVISIONAL` or `PENDING`:

| Decision | Value | Basis | Confirmation owner |
|---|---|---|---|
| Exchange CRS | `EPSG:4326` | SJ W02 pilot decision `AQ-01-2026-12-03` | MF/AV |
| Analysis CRS | `EPSG:32643` | SJ W02 pilot decision | AV |
| Study period | `2017-01-01..2026-12-31`, min 24 months | SJ W02 pilot decision | AV with MF |
| Canonical units | `mm`, `m_bgl`, `mm` | W1 proposal adopted for W2 | AC with MF/AV |

The SJ pilot decision is integrated, but its provisional values are not confirmed facts. MF's integrated Week 2 package supplies district summaries, not the missing station-level records or boundary geometry required for the well schema. Pending items (C1 boundary geometry, MF station manifest, AV scene manifest, validation route) are listed in `reports/W2_Data_Availability_Gap_Register.md`.

## Directory

```text
software/AquaInSAR_W2/
├── README.md
├── contracts/
│   ├── AquaInSAR_Data_Contract_v1.0.0.md
│   └── AquaInSAR_Data_Contract_v1.0.0.json
├── src/aquainsar_w2/
│   ├── __init__.py
│   └── ingest.py
├── scripts/generate_sample_report.py
├── tests/test_ingest.py
├── tests/test_docs_consistency.py
├── reports/W2_Ingest_Sample_Report.json
├── reports/W2_QA_Report.md
├── reports/W2_Data_Availability_Gap_Register.md
└── logs/AishwaryLogW2.txt
```

## Run the checks

From `<repo-root>`, Python 3.10+ (stdlib only for the tool):

```powershell
$env:PYTHONPATH = "software/AquaInSAR_W2\src"
python -m json.tool software/AquaInSAR_W2\contracts\AquaInSAR_Data_Contract_v1.0.0.json > $null
python -m aquainsar_w2.ingest check-contract --contract software/AquaInSAR_W2\contracts\AquaInSAR_Data_Contract_v1.0.0.json
python -m unittest discover -s software/AquaInSAR_W2\tests -v
python -m pytest -q software/AquaInSAR_W2\tests
```

Regenerate the synthetic sample report:

```powershell
python software/AquaInSAR_W2\scripts\generate_sample_report.py
```

Validate a real CSV once MF/AV provide one:

```powershell
python -m aquainsar_w2.ingest check-csv `
  --contract software/AquaInSAR_W2\contracts\AquaInSAR_Data_Contract_v1.0.0.json `
  --dataset AQS-GW-CGWB-WELL --csv path\to\table.csv
```

Batch runs accept a JSON config:

```json
{
  "synthetic": false,
  "operator": "AC",
  "inputs": [
    {"dataset_id": "AQS-GW-CGWB-WELL", "path": "path/to/wells.csv"},
    {"dataset_id": "AQS-INSAR-S1-DISPLACEMENT", "path": "path/to/displacement.csv"}
  ]
}
```

```powershell
python -m aquainsar_w2.ingest run-checks `
  --contract software/AquaInSAR_W2\contracts\AquaInSAR_Data_Contract_v1.0.0.json `
  --config path\to\config.json --output path\to\report.json
```

The batch config must be an object with a non-empty inputs list, non-empty string dataset IDs/paths, and a boolean `synthetic` when supplied. The report output must differ from every input, the config, and the contract; collisions return exit 2 without overwriting those files.

Exit codes: `0` PASS / PASS_WITH_WARNINGS, `1` FAIL, `2` contract/config/dataset error.

## Validation behaviour at a glance

`VR-001` required columns · `VR-002` unexpected columns / empty file (warning) · `VR-003` empty non-nullable field · `VR-004` type/non-finite/range · `VR-005` coordinate range · `VR-006` allowed values · `VR-007` pattern · `VR-008` duplicate key · `VR-009` value/unit pairing · `VR-010` provenance · `VR-011` contract consistency · `VR-012` value/quality semantics · `VR-013` no-value reason · `VR-014` dataset id match · `VR-015` rainfall period order · `VR-016` reason reporting · `VR-017` datetime UTC offset · `VR-018` study-period warning · `VR-019` allowed CRS · `VR-020` canonical unit.

Passing validation means “structurally consistent with AQS-DC v1.0.0”, not scientifically valid, comparable, or validated.

## Evidence boundary

The sample report was generated from synthetic fixtures, deliberately includes one invalid CSV, and ends with overall `FAIL`. That FAIL is correct detector behaviour. It is **not** an AquaInSAR data-quality finding. No correlation, trend, risk score, well-failure forecast or validation claim is produced here.

## Status

All package artifacts are **draft submitted - pending AC/SJ review**. The W2 task is not complete until the named evidence is reviewed. No W3–W7 work is performed here.

## Handover to W3

W3 (`AQS-W03-AC`) needs real joined data: MF's station-level records, AV's displacement observations, and the final C1 boundary. The ingest tool can then be applied to those manifests before any exploratory comparison is attempted.
