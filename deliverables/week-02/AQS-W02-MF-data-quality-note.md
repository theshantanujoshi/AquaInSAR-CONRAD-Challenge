# Data-Quality Note — AQS-W02-MF Reference-Data Package

**Task:** AQS-W02-MF (subtask AQS-W02-MF-04)  
**Owner:** MF — Groundwater Research Scientist  
**Version:** 1.0.0  
**Date:** 2026-12-06  
**Manifest:** [`manifest/AQS-W02-MF-dataset-manifest.v1.0.0.json`](manifest/AQS-W02-MF-dataset-manifest.v1.0.0.json)  
**Package report:** [`AQS-W02-MF-reference-data-package.md`](AQS-W02-MF-reference-data-package.md)  
**Status:** Draft for review — selection-neutral; no pilot region selected

## 1. Scope of this note

This note records the quality checks applied to the first reference-data package for AQS-W02-MF. The package covers candidates C1–C4 because no pilot is approved: AQ-01 has a conditional C1 draft in SJ's open, unmerged PR #10 (decision `AQ-01-2026-12-03`). The note does **not** select a region, score a candidate, validate a method, or interpret deformation. It also does not close C1-A (station-level metadata) or C1-D (block boundary).

The package packages three CGWB-derived tables:

1. district groundwater-level summary for May 2023, August 2023, November 2023 and January 2024;
2. district rainfall for calendar year 2023;
3. district monitoring-well inventory as on 31 March 2023.

It also links — but does not package — the CGWB 2024 block-level resource assessment and the NAQUIM aquifer/geology reports.

## 2. Verification performed

The package is checked by:

```text
python deliverables/week-02/tools/check_w02_mf_package.py
```

The script is Python standard library only. It verifies the manifest, file hashes, CSV schemas, row counts, arithmetic, coverage, units by table, and the adjacent-context labelling. The full recorded output is in [`AQS-W02-MF-verification-results.md`](AQS-W02-MF-verification-results.md).

| Check group | Result |
|---|---|
| Manifest parses; required keys, dataset count and claim boundary present | PASS |
| Conditional draft candidate and core districts are consistent with the candidate map | PASS |
| Declared files exist and SHA-256 hashes match | PASS |
| Raw input extract is declared and its SHA-256 matches | PASS |
| CSV headers, row widths and expected row counts (60 / 15 / 16) | PASS |
| Groundwater depth minima ≤ maxima; wells analysed > 0 | PASS |
| Groundwater depth-bin percentages sum to 100 ± 0.5 | PASS |
| Candidate district–season coverage complete (14 districts × 4 seasons) | PASS |
| No duplicate candidate/district/season rows | PASS |
| Adjacent context (Kanpur Nagar) labelled and excluded | PASS |
| Groundwater spot checks against source rows | PASS |
| Rainfall monthly sums reconcile to annual total within 0.05 mm | PASS |
| Rainfall monsoon and non-monsoon components reconcile | PASS |
| Well totals equal dug wells + piezometers | PASS |
| Statewide total equals 838 DW + 356 PZ = 1,194 | PASS |
| Analysed-well counts versus Table 1 inventory | **WARN** (7 district-seasons exceed) |
| Single-well district-seasons | **WARN** (5 cases) |

No blocking check failed after the package documents were added. The two warnings are substantive data limitations, not script errors.

## 3. Findings

### 3.1 Missing periods and temporal gaps

- Groundwater is represented by **four seasonal snapshots only** (May 2023, August 2023, November 2023, January 2024). The package cannot support a continuous seasonal decomposition, a multi-year trend, or an annual rate of change.
- Rainfall is **one calendar year (2023)**, monthly, at district level. It is not a climatology, not a station series, and not yet matched to groundwater or satellite dates.
- The monitoring-well inventory is a **single snapshot as on 2023-03-31**.
- The yearbook states that station-wise values for the four seasons are in Annexure-I. That annexure is **not extracted** in this package; only district summaries are.
- Missingness within a season (which stations were not measured and why) is **not reported** in the summary tables.

### 3.2 Sample size and unstable percentages

The number of analysed wells changes by district and season, from 1 to 24. Percentages computed on one or two wells are not stable district estimates.

| District | Analysed wells (May / Aug / Nov / Jan) | Concern |
|---|---:|---|
| Ghaziabad | 1 / 2 / 1 / 1 | Three seasons rest on a single well. |
| Shamli | 1 / 1 / 2 / 2 | Very small sample; also no rainfall row. |
| Hardoi | 23 / 16 / 21 / 21 | May analysed count exceeds the Table 1 total (22). |
| Kanpur Dehat | 6 / 9 / 11 / 11 | November and January exceed the Table 1 total (9). |
| Kanpur Nagar (adjacent) | 16 / 17 / 17 / 17 | All seasons exceed the Table 1 total (15). |

**Rule for use:** every district percentage must be reported with its analysed count. Do not compare districts as if they shared a common sample size.

### 3.3 Analysed counts exceed the inventory total

This is the most important internal inconsistency found.

| District | Season | Analysed | Table 1 stations | Difference |
|---|---|---:|---:|---:|
| Hardoi | May 2023 | 23 | 22 | +1 |
| Kanpur Dehat | November 2023 | 11 | 9 | +2 |
| Kanpur Dehat | January 2024 | 11 | 9 | +2 |
| Kanpur Nagar (adjacent) | May 2023 | 16 | 15 | +1 |
| Kanpur Nagar (adjacent) | August 2023 | 17 | 15 | +2 |
| Kanpur Nagar (adjacent) | November 2023 | 17 | 15 | +2 |
| Kanpur Nagar (adjacent) | January 2024 | 17 | 15 | +2 |

Possible explanations include different vintages, different station sets, or a table/printing inconsistency. **None is confirmed here.** Until reconciled, do not use Table 1 as a denominator for coverage, representativeness, or data-gap percentages. Report the analysed count directly from Tables 4–7.

### 3.4 District aliases and missing rows

- **Shamli** has no separate row in the 2023 rainfall table. The package records it as `Missing`; it does not substitute another district.
- **Hapur** has no verified rainfall row. The row labelled **Mahamaya Nagar** is excluded because no authoritative crosswalk establishes that it represents Hapur.
- The groundwater tables include **Kanpur Nagar** as adjacent urban context. It is labelled `adjacent_context`, excluded from C3 candidate totals, and must not be counted as a C3 district.

### 3.5 Units, CRS and geometry

- Units are internally consistent within each table: groundwater depth in **mbgl**, rainfall in **mm**, well counts as integers, depth-bin shares in **percent**.
- The package does not mix units inside a dataset. Across datasets, units differ by design and must be declared in the AC data contract.
- **No CRS is stated** for the tabular extracts, and no geometry is packaged. District aggregates are non-spatial records. The yearbook does not state a CRS for the Annexure-I station coordinates.
- The block-level resource assessment has no packaged polygon layer; a block polygon source and CRS remain unresolved.
- NAQUIM reports contain maps at report-specific scales; no map was digitized or georeferenced for this package.

### 3.6 Access and redistribution

- CGWB PDFs are publicly downloadable without login.
- The retrieved yearbook does **not** state a redistribution license. Treat redistribution as unconfirmed until CGWB terms are checked.
- The unchanged extracted text actually used for transcription is committed with its SHA-256. The original PDF is not committed, because committing it would redistribute a document with unstated terms; its URL and publication ID are recorded instead.
- Station-level access routes remain unverified: India WRIS, the UP Ground Water Department, and GSI Bhukosh were not successfully exported during the Week 1 check.
- Sentinel-1 access belongs to AV and is outside this package.

### 3.7 Network-count consistency across sources

The repository contains three different network figures from different sources and dates:

| Figure | Source / period | Meaning |
|---:|---|---|
| 1,007 wells | 2022-23 UP yearbook (per `docs/research/uttar-pradesh-groundwater.md`) | Statewide manual monitoring network in that year. |
| 1,194 stations | 2023-24 UP yearbook, Table 1 (this package) | 838 dug wells + 356 piezometers as on 2023-03-31. |
| 1,464 operational wells | Later CGWB bulletin, May 2024 (per `docs/independent-research.md`) | Later operational count. |

These are **not interchangeable**. This package uses 1,194 because it matches the 2023-24 yearbook tables it extracts. Do not mix counts across years.

### 3.8 Correction to the Week 1 rainfall value

The Week 1 candidate matrix printed Saharanpur's 2023 rainfall as **863.35 mm**. Re-checking CGWB Table 2 shows that 863.35 mm is **Sant Kabir Nagar's** printed total (extracted line 1597). Saharanpur is **1,313.1 mm** (line 1596), with monthly sum 1,313.07 mm, monsoon 1,110.71 mm and non-monsoon 202.36 mm. The Week 1 cell has been corrected and a dated correction note added. The earlier numeric-only review missed the unsupported Hapur identity; that assignment is removed in the 2026-12-11 review below.

### 3.9 Claim boundary

- A district extraction-stage category is **not** a measured water-level trend.
- Groundwater head is **not** InSAR displacement, and neither is a subsidence measurement.
- These tables contain **no** deformation, compaction, validation, risk or prediction result.
- The package cannot support a well-failure forecast, a "days-to-failure" estimate, or an operational alert.

## 4. District coverage table

The table combines the packaged inventory, seasonal analysed counts, depth range and 2023 rainfall. It is descriptive; it does not rank candidates.

| Cand. | District | DW / PZ / total | Analysed May/Aug/Nov/Jan | Depth range (mbgl) | 2023 rainfall (mm) | Quality flag |
|---|---|---:|---|---:|---:|---|
| C1 | Baghpat | 13 / 0 / 13 | 6 / 7 / 7 / 7 | 8.86–29.53 | 797.08 | — |
| C1 | Meerut | 1 / 11 / 12 | 6 / 7 / 7 / 7 | 5.88–22.33 | 1,101.1 | — |
| C1 | Muzaffarnagar | 2 / 5 / 7 | 6 / 4 / 7 / 7 | 0.93–20.60 | 1,029.7 | — |
| C1 | Saharanpur | 7 / 6 / 13 | 9 / 12 / 13 / 12 | 1.04–16.42 | 1,313.1 | — |
| C1 | Shamli | 3 / 0 / 3 | 1 / 1 / 2 / 2 | 5.36–24.90 | Missing | Single-well; no rainfall row |
| C2 | Gautam Buddha Nagar | 5 / 0 / 5 | 5 / 4 / 5 / 4 | 2.08–43.18 | 446.88 | Deep outlier (43.18 mbgl) |
| C2 | Ghaziabad | 3 / 0 / 3 | 1 / 2 / 1 / 1 | 5.46–21.25 | 533.97 | Single-well in three seasons |
| C2 | Hapur | 3 / 0 / 3 | 3 / 2 / 2 / 2 | 3.09–20.00 | Missing | No verified rainfall source row |
| C3 | Hardoi | 14 / 8 / 22 | 23 / 16 / 21 / 21 | 0.15–16.57 | 732.14 | May analysed > inventory |
| C3 | Unnao | 19 / 5 / 24 | 19 / 21 / 23 / 24 | 0.29–14.74 | 556.34 | — |
| C3 | Kanpur Dehat | 8 / 1 / 9 | 6 / 9 / 11 / 11 | 1.26–20.39 | 485.92 | Nov/Jan analysed > inventory |
| C3 | Lucknow | 6 / 16 / 22 | 16 / 19 / 22 / 20 | 0.73–43.28 | 1,121.2 | Deep outlier (43.28 mbgl) |
| C3 | Kanpur Nagar (adjacent) | 14 / 1 / 15 | 16 / 17 / 17 / 17 | 0.23–19.63 | 584.03 | Excluded; analysed > inventory |
| C4 | Jhansi | 20 / 1 / 21 | 20 / 20 / 21 / 20 | 0.26–22.30 | 721.45 | — |
| C4 | Lalitpur | 19 / 3 / 22 | 19 / 21 / 21 / 21 | 0.72–16.08 | 940.87 | — |

Depth range is the minimum and maximum printed depth across the four seasons, not a well-level time series. Rainfall totals marked with one decimal are the printed totals; the monthly sums are recorded in the CSV.

## 5. Disposition

**Usable now, with limits:** district-level groundwater-level snapshot ranges, 2023 monthly rainfall, and monitoring-well station counts for candidate screening and data-availability discussion.

**Not usable yet:** trend estimation, block-level assignment, rural/urban separation, station-level matching to InSAR, validation, risk scoring, and prediction.

**Next actions:**

1. SJ records the AQ-01 gate result on the conditional C1 draft; if ratified, MF filters this package to Baghpat, Shamli and Muzaffarnagar.
2. MF extracts Annexure-I station identifiers, coordinates, screen depths, aquifer and season values for the selected districts (C1-A). This is not supplied by the current package.
3. MF reconciles the analysed-count versus inventory-total discrepancies.
4. MF obtains a multi-year IMD rainfall product and documents its grid, CRS and method.
5. MF confirms access and redistribution terms for every source; AC freezes canonical units and missing-value codes in contract v1.
6. AV supplies the Sentinel-1 scene manifest so rainfall and groundwater dates can be matched to acquisition dates.
7. MF/SJ produce the versioned block boundary and name-matching table (C1-D). This is not supplied by the current package.

**End state:** this note records what the package can and cannot support. It does not select a region, validate deformation, or support a well-failure claim.

## PR review correction - 2026-12-11

The saved Table 2 line 1574 is labelled **Mahamaya Nagar**, not Hapur. No authoritative crosswalk supports assigning its 873.29 mm total or monthly values to Hapur. Those derived values have been removed; Hapur and Shamli are explicitly Missing. The package now has 13 available rainfall rows and 89 available numeric records overall (60 groundwater, 13 rainfall, 16 inventory). The raw extract is unchanged and the rainfall CSV hash has been updated. A new checker verifies rainfall district identity against preserved source lines; two regression tests prevent the unsupported assignment from returning. Earlier numeric-only verification did not establish district identity.
