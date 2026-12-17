# AQS-W03-MF: Clean Reference Records and Hydrogeology Note

**Task:** AQS-W03-MF-01 to AQS-W03-MF-04<br>
**Owner:** MF — Groundwater Research Scientist<br>
**Version:** v1.0.0 · **Date:** 2026-12-17 · **Status:** In Review<br>
**Gate context:** [SJ W03 feasibility gate](../AQS-W03-SJ-feasibility-gate-2026-12-11.md) — **No-go/Defer** for a measured C1 pilot; reduced evidence-linked demonstration only.<br>
**Companions:** [Hydrogeology note](AQS-W03-MF-pilot-hydrogeology-note.md) · [Quality log](AQS-W03-MF-quality-log.md) · [Verification results](AQS-W03-MF-verification-results.md) · [Cleaning manifest](manifest/AQS-W03-MF-cleaning-manifest.v1.0.0.json)

## 1. Scope and decision context

This package cleans and aligns the reference records MF already received and versioned. It does **not** select or approve a pilot region. SJ's 2026-12-11 gate recommends No-go/Defer for the measured C1 pilot because C1-A to C1-E were not closed. C1 (the rural blocks of Baghpat, Shamli and Muzaffarnagar) remains a **candidate for recovery work**, not an approved pilot.

Alignment is therefore to the **C1 screening envelope** recorded in `AQ-01-2026-12-03`, with two explicit tiers:

| Tier | Districts | Meaning |
|---|---|---|
| `core` | Baghpat, Shamli, Muzaffarnagar | Districts named in SJ's conditional C1 decision |
| `envelope_context` | Meerut, Saharanpur | Other C1 screening districts, retained for context and excluded from core-only summaries |

No district/block polygon, station coordinate or well identifier was received. The [cleaning manifest](manifest/AQS-W03-MF-cleaning-manifest.v1.0.0.json) records `boundary_alignment.status = provisional_not_frozen` and `geometry_file = null`. **B03-01 and C1-D remain open.**

## 2. Received inputs kept unchanged

The following files were read only. Their SHA-256 values and byte counts are recorded in the [cleaning manifest](manifest/AQS-W03-MF-cleaning-manifest.v1.0.0.json) and re-verified by the checker on every run.

| ID | Received file | Role |
|---|---|---|
| I01 | [CGWB UP Year Book 2023-24 extracted text](../../week-02/raw/AQS-W02-MF-cgwb-up-yearbook-2023-24.extracted-text.txt) | Raw source extract; original PDF not committed (redistribution terms unstated) |
| I02 | [W02 groundwater-level summary v1.0.0](../../week-02/data/AQS-W02-MF-groundwater-level-summary.v1.0.0.csv) | 60 district-season rows |
| I03 | [W02 rainfall 2023 v1.0.0](../../week-02/data/AQS-W02-MF-rainfall-2023.v1.0.0.csv) | 15 district rows; Hapur `Missing` after the 2026-12-11 correction |
| I04 | [W02 monitoring-well inventory v1.0.0](../../week-02/data/AQS-W02-MF-well-inventory.v1.0.0.csv) | 16 rows including statewide cross-check |
| I05 | [Week 1 candidate matrix and source inventory](../../week-01/AQS-W01-MF-candidate-matrix-source-inventory.md) | [S8] NAQUIM aquifer descriptions and claim boundary |
| I06 | [Historical CGWB district-campaign aggregates](../../../software/historical_model/history.csv) | Derived by another owner from five pinned CGWB PDFs |
| I07 | [Historical PDF provenance and hashes](../../../software/historical_model/sources.json) | URLs, SHA-256, page and extraction counts for I06 |
| I08 | [SJ W03 feasibility gate](../AQS-W03-SJ-feasibility-gate-2026-12-11.md) | No-go/Defer decision and B03-01 |
| I09 | [W02 MF dataset manifest](../../week-02/manifest/AQS-W02-MF-dataset-manifest.v1.0.0.json) | Source access, permissions and inherited claim boundary |

No received file was edited. All new files are under `deliverables/week-03/mf/`.

## 3. Versioned working copies

| File | Rows | Content |
|---|---:|---|
| [groundwater-clean.v1.0.0.csv](data/AQS-W03-MF-groundwater-clean.v1.0.0.csv) | 20 | Five C1 districts × four 2023-24 seasons, normalized units/timestamps, source lines, quality flags |
| [rainfall-clean.v1.0.0.csv](data/AQS-W03-MF-rainfall-clean.v1.0.0.csv) | 60 | Five districts × 12 calendar months of 2023, long format, explicit missingness |
| [well-inventory-clean.v1.0.0.csv](data/AQS-W03-MF-well-inventory-clean.v1.0.0.csv) | 10 | Five districts × dug-well/piezometer counts, as on 2023-03-31 |
| [reference-series.v1.0.0.csv](data/AQS-W03-MF-reference-series.v1.0.0.csv) | 772 | Only the records that support a series (see §6) |
| [coverage-summary.v1.0.0.csv](data/AQS-W03-MF-coverage-summary.v1.0.0.csv) | 5 | Per-district coverage, gaps and metadata status |

The deterministic builder is [build_w03_mf_package.py](tools/build_w03_mf_package.py); the checker is [check_w03_mf_package.py](tools/check_w03_mf_package.py).

## 4. Transformations

All eleven transformations are declared with rules in the [cleaning manifest](manifest/AQS-W03-MF-cleaning-manifest.v1.0.0.json) and expanded in the [quality log](AQS-W03-MF-quality-log.md). Summary:

| ID | Transformation | Rule in brief |
|---|---|---|
| T01 | Input freeze | Hash received files; write only under `week-03/mf` |
| T02 | C1 scope filter | Keep C1; label core vs envelope context; drop C2–C4 |
| T03 | Identifier normalization | Mint deterministic `record_id`; retain source line; never invent a station ID |
| T04 | Depth units | Keep m bgl positive-down; no head/elevation conversion; preserve depth bins |
| T05 | Timestamps | `YYYY-MM` → `YYYY-MM-01` with `month_start_proxy`; keep source label |
| T06 | Rainfall reshape | Wide months → long rows, `rainfall_monthly_mm`, unit mm |
| T07 | Blank PZ cell | Encode 0 only when the printed total equals the dug-well count, and flag the derivation |
| T08 | Campaign decode | Season codes 0–3 → January/pre-monsoon/August/post-monsoon windows; compute deep share |
| T09 | Missingness | Empty value + reason; no substitution, no gap filling |
| T10 | CRS/geometry | No CRS applied; no geometry created; W02 EPSG proposal recorded as unconfirmed |
| T11 | Series inclusion | Only supported series enter the reference-series file |

## 5. Alignment, coverage and seasonal context

| District | Tier | GW seasons | Depth range (m bgl) | Rain months available | Rain annual total (mm) | Stations (DW/PZ/total) | Historical campaigns |
|---|---|---:|---|---:|---:|---|---:|
| Baghpat | core | 4 | 8.86–29.53 | 12/12 | 797.08 | 13 / 0 / 13 | 68 |
| Shamli | core | 4 | 5.36–24.90 | 0/12 | no source row | 3 / 0 / 3 | 56 |
| Muzaffarnagar | core | 4 | 0.93–20.60 | 12/12 | 1029.7 | 2 / 5 / 7 | 79 |
| Meerut | envelope_context | 4 | 5.88–22.33 | 12/12 | 1101.1 | 1 / 11 / 12 | 80 |
| Saharanpur | envelope_context | 4 | 1.04–16.42 | 12/12 | 1313.1 | 7 / 6 / 13 | 79 |

Notes:

- The depth range is the minimum of the four seasonal minima and the maximum of the four seasonal maxima. It is a **snapshot envelope**, not a water-level time series.
- Printed annual rainfall totals for Meerut (1101.1), Muzaffarnagar (1029.7) and Saharanpur (1313.1) are rounded to one decimal; the monthly sums are 1101.14, 1029.73 and 1313.07 mm respectively.
- Station counts are whole-district counts as on 2023-03-31, not block or station records.
- Historical campaigns span 2004–2024. Their counts and deep-share values are district aggregates; exact survey dates are not retained in I06.

## 6. Reference time series: what is supported

The task permits a reference time series **only where the records support one**. Two series qualify:

1. **2023 monthly rainfall** (`rainfall_monthly_mm`, mm) for Baghpat, Muzaffarnagar, Meerut and Saharanpur — 48 rows. Shamli is excluded entirely because no source row exists. One calendar year is seasonal context, not a climate trend.
2. **2004–2024 campaign sampling and deep-share** (`gwl_sampling_locations_count`, count; `gwl_deep_ge20_share_pct`, percent) for all five C1 districts — 724 rows. The deep share is `100 × locations_ge20 / locations`, recomputed from I06 and checked against each source line. It measures how many sampled locations were at least 20 m bgl in that campaign; it is **not** a head series at a well.

Explicitly excluded: the four seasonal 2023-24 depth snapshots are not a multi-year series, and no station-level head series exists because no station identifiers, coordinates or repeated station values were received. No deformation, compaction or risk variable was added.

## 7. Verification

The runnable checker reports:

`PASS=56 WARN=5 FAIL=0 TOTAL=61`

It verifies received-input hashes, derived-file hashes, five exact schemas and row counts, unique IDs, C1 alignment, depth and bin arithmetic, rainfall reconciliation to W02, Shamli non-fabrication, well-count arithmetic, series-variable restrictions, deep-share recomputation, coverage agreement, declared transformations, absence of unverified geometry, provisional boundary status and local links. Full output: [verification results](AQS-W03-MF-verification-results.md).

The five warnings are recorded limitations: single-well Shamli seasonal snapshots, absent station metadata (C1-A open), absent boundary geometry (C1-D open), absent Shamli rainfall and the non-series status of the four seasonal depth snapshots.

## 8. Claim boundary and handoff

This package **does not** establish an approved pilot, a frozen boundary, station-level records, block values, a groundwater-level trend, a compaction or deformation measurement, InSAR validation, a risk score, a forecast or an operational alert. Depth below ground level is not hydraulic head and is not line-of-sight displacement.

Handoff:

- **AC:** use the five versioned CSVs through AQS-DC v1.0.0; treat empty `station_id`/`crs` as missing with reason, not as geometry. Do not relabel district aggregates as station records.
- **SJ (geospatial owner since 2026-12-16):** the C1 core/context district list is provisional; no geometry is supplied, so no scene coverage intersection can be closed from this package. See [current ownership](../../../docs/team-and-ownership.md).
- **SJ (project lead):** B03-01 remains open. This package documents the source and cleaning state; it does not close C1-A or C1-D or reverse the No-go/Defer gate.

## 9. Subtask traceability

| Subtask | Evidence | Status |
|---|---|---|
| AQS-W03-MF-01 | §2 received inputs, SHA-256 manifest, unchanged-file check | In Review |
| AQS-W03-MF-02 | §4 transformations T01–T11; [quality log](AQS-W03-MF-quality-log.md) | In Review |
| AQS-W03-MF-03 | §5 alignment and coverage summary | In Review |
| AQS-W03-MF-04 | [Hydrogeology note](AQS-W03-MF-pilot-hydrogeology-note.md), [quality log](AQS-W03-MF-quality-log.md), §6 reference series | In Review |
