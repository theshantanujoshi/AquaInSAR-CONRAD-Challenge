# AQS-W03-MF Verification Results

**Task:** AQS-W03-MF · **Owner:** MF · **Date:** 2026-12-17 · **Status:** In Review<br>
**Command:** `python deliverables/week-03/mf/tools/check_w03_mf_package.py` from the repository root.<br>
**Result:** `PASS=56 WARN=5 FAIL=0 TOTAL=61`

The checker is pure standard library. It exits 0 when `FAIL=0`; warnings are recorded data limitations and are described in the [quality log](AQS-W03-MF-quality-log.md).

## Checks performed

- Manifest parses, has required keys and a claim boundary.
- All nine received inputs are unchanged by SHA-256 and byte count.
- All five declared outputs exist and match their manifest hashes.
- Exact CSV headers, row counts, unique IDs and row widths.
- C1 alignment and core/envelope-context roles in every table.
- Groundwater depth arithmetic, depth-bin sums, seasonal coverage and absence of invented station/CRS values.
- Source-line traceability of 68 groundwater and available-rainfall rows to the preserved raw extract.
- Rainfall monthly grid, reconciliation to W02 source values and 12 explicit `Missing` Shamli rows.
- Well-count arithmetic, snapshot date and explicit blank-PZ-cell derivation.
- Reference-series variable restriction, rainfall and historical coverage, and deep-share recomputation from source lines.
- Coverage-summary agreement, declared transformation IDs, no unverified geometry, provisional boundary status and local link resolution.

## Full checker output

```text
=== AQS-W03-MF package check ===
root: C:\Users\marya\AppData\Local\Temp\opencode\mf-week3-review

PASS | manifest parses | AQS-W03-MF-cleaning-manifest.v1.0.0.json
PASS | manifest required keys | all present
PASS | manifest identity | AQS-W03-MF v1.0.0
PASS | claim boundary present | no approved pilot; C1-A/C1-D open; head is not displacement
PASS | received inputs unchanged | 9 files
PASS | declared outputs match hashes | 5 files
PASS | AQS-W03-MF-groundwater-clean.v1.0.0.csv header | matches
PASS | AQS-W03-MF-groundwater-clean.v1.0.0.csv row count | 20 rows
PASS | AQS-W03-MF-groundwater-clean.v1.0.0.csv unique record IDs | 20 IDs
PASS | AQS-W03-MF-groundwater-clean.v1.0.0.csv row widths | all rows match header
PASS | AQS-W03-MF-rainfall-clean.v1.0.0.csv header | matches
PASS | AQS-W03-MF-rainfall-clean.v1.0.0.csv row count | 60 rows
PASS | AQS-W03-MF-rainfall-clean.v1.0.0.csv unique record IDs | 60 IDs
PASS | AQS-W03-MF-rainfall-clean.v1.0.0.csv row widths | all rows match header
PASS | AQS-W03-MF-well-inventory-clean.v1.0.0.csv header | matches
PASS | AQS-W03-MF-well-inventory-clean.v1.0.0.csv row count | 10 rows
PASS | AQS-W03-MF-well-inventory-clean.v1.0.0.csv unique record IDs | 10 IDs
PASS | AQS-W03-MF-well-inventory-clean.v1.0.0.csv row widths | all rows match header
PASS | AQS-W03-MF-reference-series.v1.0.0.csv header | matches
PASS | AQS-W03-MF-reference-series.v1.0.0.csv row count | 772 rows
PASS | AQS-W03-MF-reference-series.v1.0.0.csv unique record IDs | 772 IDs
PASS | AQS-W03-MF-reference-series.v1.0.0.csv row widths | all rows match header
PASS | AQS-W03-MF-coverage-summary.v1.0.0.csv header | matches
PASS | AQS-W03-MF-coverage-summary.v1.0.0.csv row count | 5 rows
PASS | AQS-W03-MF-coverage-summary.v1.0.0.csv unique record IDs | 0 IDs
PASS | AQS-W03-MF-coverage-summary.v1.0.0.csv row widths | all rows match header
PASS | groundwater C1 alignment | Baghpat, Meerut, Muzaffarnagar, Saharanpur, Shamli
PASS | groundwater boundary roles | core/context labels consistent
PASS | rainfall C1 alignment | Baghpat, Meerut, Muzaffarnagar, Saharanpur, Shamli
PASS | rainfall boundary roles | core/context labels consistent
PASS | wells C1 alignment | Baghpat, Meerut, Muzaffarnagar, Saharanpur, Shamli
PASS | wells boundary roles | core/context labels consistent
PASS | reference series C1 alignment | Baghpat, Meerut, Muzaffarnagar, Saharanpur, Shamli
PASS | reference series boundary roles | core/context labels consistent
PASS | coverage C1 alignment | Baghpat, Meerut, Muzaffarnagar, Saharanpur, Shamli
PASS | coverage boundary roles | core/context labels consistent
PASS | groundwater depths and counts | 20 rows
PASS | groundwater depth bins sum to 100 | 20 rows
PASS | groundwater seasonal coverage | AUG23, JAN24, MAY23, NOV23
PASS | groundwater has no invented station/CRS | 20 rows
PASS | source lines trace to raw extract | 68 rows
PASS | rainfall monthly grid | 60 rows, 12 months per district
PASS | rainfall values reconcile to W02 | 4 districts with source rows
PASS | Shamli rainfall not fabricated | 12 explicit Missing rows
PASS | well counts reconcile and are dated | 10 rows
PASS | blank PZ cells explicitly derived | 2 districts
PASS | reference series variables restricted | gwl_deep_ge20_share_pct, gwl_sampling_locations_count, rainfall_monthly_mm
PASS | rainfall series only where supported | 48 rows, Shamli excluded
PASS | historical campaign series coverage | 724 rows, 5 districts
PASS | deep-share series recomputed from source | 362 campaigns
PASS | no head/displacement time series invented | series are counts, shares and rainfall only
PASS | coverage summary matches tables | 5 districts
PASS | all transformation IDs declared | T02, T03, T04, T05, T06, T07, T08, T09, T10, T11
PASS | no unverified geometry added | 0 geometry files
PASS | boundary remains provisional | provisional_not_frozen
PASS | local markdown links resolve | 4 documents
WARN | single-well seasonal snapshots | 2 rows: W03-GW-Shamli-202305, W03-GW-Shamli-202308
WARN | station-level metadata not supplied | C1-A remains open; station_id and coordinates are empty
WARN | boundary geometry not supplied | C1-D remains open; core/context districts are names only
WARN | Shamli rainfall unavailable | no source row; 12 Missing months, no substitution
WARN | four seasonal depth snapshots are not a head time series | excluded from the reference series

PASS=56 WARN=5 FAIL=0 TOTAL=61
WARNINGS are recorded data limitations, not package failures.
```

## Independent checks

- The builder was run from a clean output directory and produced the recorded row counts: 20 groundwater, 60 rainfall, 10 well inventory, 772 reference series and 5 coverage rows.
- The deterministic `record_id` values were checked for uniqueness within every table.
- No file in `deliverables/week-03/mf/` has a `.geojson`, `.shp`, `.gpkg` or raster extension; no boundary was invented.
- `AQS-W03-MF-cleaning-manifest.v1.0.0.json` parses as JSON and records all nine input hashes and five output hashes.

## Limitations of this verification

These are internal consistency, provenance and claim-safety checks. They do **not** validate measurements, close C1-A/C1-D, establish a groundwater trend, demonstrate deformation or validate any model. The five warnings are substantive gaps, not formatting defects.
