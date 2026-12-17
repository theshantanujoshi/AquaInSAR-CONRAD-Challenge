# AQS-W03-MF Quality and Transformation Log

**Task:** AQS-W03-MF-01 to AQS-W03-MF-04<br>
**Owner:** MF<br>
**Version:** v1.0.0 · **Date:** 2026-12-17 · **Status:** In Review<br>
**Companions:** [Clean reference records](AQS-W03-MF-clean-reference-records.md) · [Cleaning manifest](manifest/AQS-W03-MF-cleaning-manifest.v1.0.0.json)

This log records every cleaning decision, the data-quality findings that constrain use, and the explicit claim boundary. Received inputs were read only; hashes are in the [manifest](manifest/AQS-W03-MF-cleaning-manifest.v1.0.0.json).

## 1. Transformation log

| ID | Input → output | Before | After | Rule / evidence |
|---|---|---|---|---|
| T01 | All received files → manifest | 9 files across W01/W02/history/SJ | SHA-256 and byte counts recorded; no edits | Deterministic builder writes only under `deliverables/week-03/mf/` |
| T02 | W02 CSVs → C1 tables | 60 GW rows, 15 rain rows, 16 well rows across C1–C4 | 20 GW, 60 rain, 10 well rows for five C1 districts | `core` = Baghpat/Shamli/Muzaffarnagar; `envelope_context` = Meerut/Saharanpur |
| T03 | Source rows → cleaned rows | `source_line` only | Deterministic `record_id` minted; source line retained | No station ID invented; `station_id_status` explains the gap |
| T04 | Depth columns | `depth_min_mbgl`, `depth_max_mbgl`, seven percentage bins | `m_bgl_positive_down`; bins preserved as JSON | No head/elevation conversion; datum not supplied |
| T05 | `observation_month` / month columns | `2023-05`, `May 2023` | `2023-05-01`, `month_start_proxy`, source label kept | Exact observation day is not claimed |
| T06 | W02 wide rainfall | `jan_mm` … `dec_mm` | 12 long rows per district, `rainfall_monthly_mm`, mm | Printed annual total retained in coverage summary |
| T07 | Blank PZ cells | printed blank, total = dug wells | `station_count = 0`, `count_basis = blank_cell_total_equals_dw_inferred_zero` | Baghpat and Shamli; flagged, not silently treated as missing |
| T08 | `history.csv` season codes | 0/1/2/3 | January / pre-monsoon (Apr–Jun) / August / post-monsoon (Oct–Dec) windows | Campaign months from [I07](../../../software/historical_model/sources.json) |
| T09 | Missing values | blank rainfall row for Shamli | 12 rows with `data_status=Missing` and reason `no_separate_row_in_cgwb_table_2` | No zero or neighbouring-district substitution |
| T10 | CRS / geometry | none received | Empty `crs`, `crs_status=not_supplied_no_geometry` | W02 EPSG:4326/32643 recorded as an unconfirmed proposal only |
| T11 | Reference-series inclusion | candidate series | 48 rainfall rows + 724 campaign rows | Four seasonal depth snapshots excluded; no head or deformation series created |

## 2. Quality findings

| ID | Severity | Finding | Consequence / action |
|---|---|---|---|
| QL-01 | Blocker | No station identifiers, coordinates, datum, screen interval, aquifer tapped, record length or missingness reason per station. | C1-A remains open. Station matching, interpolation and validation are not possible. |
| QL-02 | Blocker | No versioned boundary geometry, block polygons or station-to-block mapping. | C1-D remains open. Only district-name alignment is supplied; no spatial join can be closed. |
| QL-03 | High | Four groundwater readings in one monitoring year (May/Aug/Nov/Jan) are not a trend series. | Excluded from the reference series; used only as seasonal context. |
| QL-04 | High | Shamli has no separate CGWB Table 2 rainfall row. | 12 explicit `Missing` months; no monthly series for Shamli; no substitution. |
| QL-05 | Medium | Shamli's May and August 2023 groundwater snapshots each rest on one analysed well. | Flagged `SINGLE_WELL`; percentages from those rows are unstable. |
| QL-06 | Medium | Baghpat and Shamli printed piezometer cells are blank; totals equal dug-well counts. | Encoded zero with derivation flag and total-count check; not a generic missing code. |
| QL-07 | Medium | Depth is below ground level, positive down; no reference elevation was supplied. | No conversion to hydraulic head above datum; no cross-datum comparison. |
| QL-08 | Medium | Source timestamps are months or campaign windows, not exact days. | `month_start_proxy` and campaign windows used; no exact acquisition day asserted. |
| QL-09 | Medium | All spatial units are whole-district aggregates, including station counts. | Not block-level or station-level; urban and rural stations cannot be separated. |
| QL-10 | Medium | No CRS applies to any received table; no geometry was created. | CRS fields empty with reason; EPSG values remain proposals, not applied transformations. |
| QL-11 | Medium | Historical campaign deep share is derived from sampled locations whose membership changes over time. | Treated as sampling/deep-share context only; not a head trend or an independent validation label. |
| QL-12 | Medium | Source PDFs and NAQUIM reports have unconfirmed redistribution terms; report map scale and CRS are unverified. | Raw PDFs not committed; report descriptions remain linked, not packaged as vector data. |

## 3. Disposition

**Usable now, with limits:** C1 district groundwater depth snapshots with units and dates; district monthly rainfall for four districts; district station counts as on 2023-03-31; 2004–2024 district sampling/deep-share series; a documented list of missing metadata.

**Not usable:** station-level or block-level statements; hydraulic-head or drawdown trends; spatial interpolation; InSAR-to-well validation; deformation or compaction attribution; risk scores; forecasts or operational alerts.

## 4. Verification record

The checker output is in [verification results](AQS-W03-MF-verification-results.md):

`PASS=56 WARN=5 FAIL=0 TOTAL=61`

The five warnings correspond to QL-01, QL-02, QL-03, QL-04 and QL-05. All are data limitations recorded rather than package failures.

## 5. Change control

Increment the working-copy version when schema, units, boundary tiering, timestamps, missing-value rules, transformation rules or quality flags change. Any such change requires AC to re-run ingest checks and SJ to review scope, because it alters the interface used downstream. No received input may be edited to absorb a change.
