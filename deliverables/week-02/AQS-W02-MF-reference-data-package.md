# Reference-Data Package for the Pilot Region (Selection-Neutral Draft)

**Task:** AQS-W02-MF — Reference-data package for selected region  
**Owner:** MF — Groundwater Research Scientist  
**Version:** 1.0.0  
**Date:** 2026-12-06  
**Review gate:** 2026-12-06  
**Status:** Draft for review — selection-neutral; no pilot region selected  
**Depends on:** AQ-01 region decision (SJ) and the Week 1 source inventory  
**Manifest:** [`manifest/AQS-W02-MF-dataset-manifest.v1.0.0.json`](manifest/AQS-W02-MF-dataset-manifest.v1.0.0.json)  
**Data-quality note:** [`AQS-W02-MF-data-quality-note.md`](AQS-W02-MF-data-quality-note.md)  
**Verification:** [`AQS-W02-MF-verification-results.md`](AQS-W02-MF-verification-results.md)

## 1. Purpose and selection dependency

The task asks for a reference-data package **for the selected region**. As of 2026-12-06 no pilot is approved: AQ-01 has a **conditional C1 draft** in SJ's open PR #10 (decision `AQ-01-2026-12-03`, dated 2026-12-03). It selects the rural, over-exploited blocks of **Baghpat, Shamli and Muzaffarnagar** but leaves conditions C1-A to C1-E open, and the PR is unmerged.

This package therefore uses a **selection-neutral design**: it extracts and manifests the same reference-data layers for all four Week 1 candidates (C1–C4). It is aligned to the conditional C1 draft — the C1 districts and blocks are recorded, and the rows can be filtered to Baghpat, Shamli and Muzaffarnagar. It does **not** close C1-A (station-level well metadata are absent) or C1-D (no block geometry), and it does not make C1 an approved pilot. Once the gate result is recorded, MF filters the rows to the approved candidate and districts, replaces `[REGION]` with the versioned boundary, and confirms station-level records.

`Target region TBD — conditional C1 draft; placeholders used until the gate result is recorded.`

This package does not score or rank the candidates. Source availability is not groundwater stress, and a district aggregate is not a block value.

## 2. What is in the package

| File | Role | Contents |
|---|---|---|
| [`data/AQS-W02-MF-groundwater-level-summary.v1.0.0.csv`](data/AQS-W02-MF-groundwater-level-summary.v1.0.0.csv) | Data | 60 district–season rows (56 candidate + 4 adjacent context) from CGWB Tables 4–7 |
| [`data/AQS-W02-MF-rainfall-2023.v1.0.0.csv`](data/AQS-W02-MF-rainfall-2023.v1.0.0.csv) | Data | 15 district rows of 2023 monthly/annual rainfall; two explicit missing rows (Shamli and Hapur) |
| [`data/AQS-W02-MF-well-inventory.v1.0.0.csv`](data/AQS-W02-MF-well-inventory.v1.0.0.csv) | Data | 15 district rows plus the statewide 1,194-station cross-check from CGWB Table 1 |
| [`manifest/AQS-W02-MF-dataset-manifest.v1.0.0.json`](manifest/AQS-W02-MF-dataset-manifest.v1.0.0.json) | Manifest | Dataset IDs, versions, source links, variables, units, coverage, CRS notes, permissions, provenance, quality gaps |
| [`AQS-W02-MF-data-quality-note.md`](AQS-W02-MF-data-quality-note.md) | Quality note | Missing periods, sample-size limits, count inconsistencies, aliases, units, access, claim boundary |
| [`tools/check_w02_mf_package.py`](tools/check_w02_mf_package.py) | Checker | Standard-library verification of schema, hashes, arithmetic, coverage and labels |
| [`raw/AQS-W02-MF-cgwb-up-yearbook-2023-24.extracted-text.txt`](raw/AQS-W02-MF-cgwb-up-yearbook-2023-24.extracted-text.txt) | Raw input | Unchanged extracted text of the CGWB yearbook used for transcription, with SHA-256 in the manifest |
| [`AQS-W02-MF-verification-results.md`](AQS-W02-MF-verification-results.md) | Results | Recorded checker output and interpretation |

## 3. Candidate coverage (MF-01 and MF-02)

### 3.1 Candidate districts

| Candidate | Screening area | Districts used in this package |
|---|---|---|
| C1 | Western UP sugarcane / intensive-irrigation belt | Baghpat, Meerut, Muzaffarnagar, Saharanpur, Shamli |
| C2 | Delhi–NCR UP rural fringe | Gautam Buddha Nagar, Ghaziabad, Hapur |
| C3 | Central UP alluvial agricultural belt | Hardoi, Kanpur Dehat, Lucknow, Unnao |
| C4 | Bundelkhand hard-rock contrast | Jhansi, Lalitpur |
| C3 adjacent context | Kanpur Nagar only | Kanpur Nagar — **not** a C3 district and excluded from C3 totals |

Fourteen candidate districts are covered. Kanpur Nagar is retained only as adjacent urban context because the Week 1 matrix uses it that way.

### 3.2 Groundwater-level records

**Source:** CGWB, *Ground Water Year Book of Uttar Pradesh 2023-24*, publication 1730, Tables 4–7 (printed pp. 58–75).

**What was extracted:** for each candidate district and each season, the number of analysed wells, minimum and maximum depth to water level in the unconfined aquifer, and the share of wells in each printed depth bin (0–2, 2–5, 5–10, 10–20, 20–30, 30–45, >45 mbgl).

**Seasons:** May 2023, August 2023, November 2023 and January 2024 — four snapshots, not a continuous series.

**Units:** metres below ground level (mbgl) for depth; count for wells; percent for shares. No CRS or geometry is included.

**Illustrative values (not a stress ranking):**

- Baghpat depth range across seasons: **8.86–29.53 mbgl**; analysed wells 6–7.
- Lucknow depth range across seasons: **0.73–43.28 mbgl**; analysed wells 16–22.
- Jhansi depth range across seasons: **0.26–22.30 mbgl**; analysed wells 20–21.
- Lalitpur depth range across seasons: **0.72–16.08 mbgl**; analysed wells 19–21.

These are district summary ranges. They do not show a trend, a block-level condition, or a rural-only condition.

### 3.3 Rainfall records

**Source:** CGWB, *Ground Water Year Book of Uttar Pradesh 2023-24*, Table 2 (printed pp. 42–44). The chapter text states that district monthly gridded rainfall data were collected from the **India Meteorological Department (IMD)** and **India WRIS**.

**What was extracted:** January–December 2023 monthly rainfall, annual total, monsoon total (June–September) and non-monsoon total for 12 candidate districts with a verified source row, plus Kanpur Nagar as adjacent context (13 available rows in total). Shamli and Hapur are recorded as `Missing`. The former assignment of the Mahamaya Nagar row to Hapur had no evidenced crosswalk and was removed in review on 2026-12-11.

**Units:** millimetres (mm). District-level gridded product, not a rain-gauge station series.

**Coverage:** 2023 annual totals range from **446.88 mm** (Gautam Buddha Nagar) to **1,313.1 mm** (Saharanpur). This is one year of context, not a climatology or a trend.

### 3.4 Monitoring-well inventory

**Source:** CGWB, *Ground Water Year Book of Uttar Pradesh 2023-24*, Table 1 (printed pp. 36–38).

**What was extracted:** district counts of dug/open monitoring wells (DW), piezometers (PZ) and total stations as on **2023-03-31**. A blank printed PZ cell is recorded as 0 under a documented transcription rule.

**Statewide cross-check:** **838 DW + 356 PZ = 1,194 stations**. This matches the printed grand total.

The counts are whole-district station totals, not candidate-block totals, and do not distinguish rural from urban stations.

### 3.5 Geology and aquifer context

**Source:** CGWB NAQUIM district reports, linked but not packaged.

| Candidate | Report coverage and setting recorded in Week 1 |
|---|---|
| C1 | Muzaffarnagar 2017, Shamli 2023, Saharanpur 2022, Baghpat 2024; Quaternary alluvium, unconfined to confined multilayer aquifers |
| C2 | NCR/UP multi-district report (records 1334–1339); Quaternary alluvium, shallow unconfined and deeper semi-confined/confined groups |
| C3 | Hardoi 2021, Lucknow 2021, Unnao 2022; Gangetic alluvium; Kanpur Nagar 2020 is adjacent context |
| C4 | Jhansi 2017, Lalitpur 2017; Bundelkhand granite-gneiss with weathered/fractured zones around 10–40 m and minor alluvium |

The reports were not downloaded into this package, and their maps were not digitized or georeferenced. Report vintages differ from 2017 to 2024.

### 3.6 Block-level extraction context

**Source:** CGWB, *Dynamic Ground Water Resources of Uttar Pradesh, 2024*, publication 1534.

This source supplies block/urban assessment-unit categories and stage-of-extraction values. It is linked, not packaged. A category is a water-balance classification, not a measured water-level trend. The block values and examples are recorded in the Week 1 candidate matrix; this package does not re-digitize the block polygons.

## 4. Manifest and provenance (MF-03)

The manifest records, for every dataset:

- stable dataset ID and version;
- publisher, source title, publication ID and URL;
- access date and extraction date;
- printed tables, pages and extracted-text line references (in the CSV rows);
- variable names, units and descriptions;
- spatial coverage, native resolution and whether geometry is included;
- temporal coverage, observation dates and cadence;
- CRS status (explicitly “not applicable” where no geometry is packaged);
- access and redistribution status;
- provenance and extraction method;
- quality notes and gaps.

The three packaged CSVs also have SHA-256 hashes in the manifest. The checker verifies them.

**Raw input.** The unchanged extracted text of the CGWB yearbook is committed at [`raw/AQS-W02-MF-cgwb-up-yearbook-2023-24.extracted-text.txt`](raw/AQS-W02-MF-cgwb-up-yearbook-2023-24.extracted-text.txt) with its SHA-256 in the manifest. The original 266-page PDF is **not** committed because the document states no redistribution license; its URL and publication ID are recorded so a reviewer can retrieve the same document. The committed extract is the exact file used for transcription, so every numeric value can be traced to a preserved input.

**Not recorded because it was not available:** station identifiers, station coordinates, screen depths, tapped aquifer, datum, station-level time series, block polygons and a verified CRS for the tabular sources.

## 5. Data-quality summary (MF-04)

The full analysis is in the [data-quality note](AQS-W02-MF-data-quality-note.md). The main findings are:

| ID | Severity | Finding |
|---|---|---|
| QF-01 | Blocker | No pilot is approved; the conditional C1 draft is in an unmerged PR. The package stays selection-neutral and does not close C1-A or C1-D. |
| QF-02 | High | All packaged groundwater and rainfall values are district aggregates, not block or station values. |
| QF-03 | High | Groundwater coverage is four seasonal snapshots in one monitoring year, not a continuous or multi-year series. |
| QF-04 | High | Analysed sample sizes range from 1 to 24; some district percentages rest on one well. |
| QF-05 | High | Analysed-well counts exceed the Table 1 inventory in seven district-seasons. |
| QF-06 | Medium | Shamli and Hapur have no verified rainfall rows; the unsupported Mahamaya Nagar-to-Hapur assignment was removed. |
| QF-07 | Medium | Rainfall is one year of district gridded data, not a station series or climatology. |
| QF-08 | Medium | Units are consistent within tables but differ across datasets; no CRS or geometry is included. |
| QF-09 | Medium | Access is public but redistribution terms are not stated; station-level routes remain unverified. |
| QF-10 | High | The package contains no deformation, validation, risk or prediction result. |
| QF-11 | Medium | The Week 1 matrix printed Saharanpur rainfall as 863.35 mm; verified Table 2 value is 1,313.1 mm. Week 1 cell corrected with a dated note. |

## 6. Verification results

Run:

```text
python deliverables/week-02/tools/check_w02_mf_package.py
```

The recorded run produced **0 blocking failures**. It confirmed:

- the manifest parses and contains the required fields;
- all declared files exist and the three data files match their SHA-256 hashes;
- the CSV headers and row counts match the declared schemas (60 groundwater, 15 rainfall, 16 well-inventory rows), and every row has the declared field count;
- groundwater depth minima do not exceed maxima, and depth-bin percentages sum to 100 ± 0.5;
- all 56 candidate district–season rows are present with no duplicates;
- Kanpur Nagar is labelled adjacent context and excluded from candidate totals;
- the conditional C1 draft's selected candidate and core districts are consistent with the package's candidate map;
- monthly rainfall sums reconcile to annual totals within 0.05 mm, including the monsoon and non-monsoon components;
- well totals equal DW + PZ, and the statewide total is 838 + 356 = 1,194;
- three groundwater and three rainfall spot checks match the transcribed source rows.

The original numeric-only cross-check reported 90 matching records (60 groundwater, 14 rainfall, 16 inventory), but did not establish the Hapur district identity. The 2026-12-11 review removed that unsupported assignment. Current coverage is 89 available numeric records; the checker now verifies source district identity for all 13 available rainfall rows alongside internal consistency and spot checks.

Two warnings were recorded and are treated as data limitations, not failures:

1. analysed-well counts exceed the Table 1 inventory in seven district-seasons;
2. five district-seasons rest on a single analysed well (Ghaziabad in May, November and January; Shamli in May and August).

The full output is in [`AQS-W02-MF-verification-results.md`](AQS-W02-MF-verification-results.md).

## 7. How to use this package after the gate

If the conditional C1 decision is ratified, the filter set is **Baghpat, Shamli and Muzaffarnagar**; the blocks named by SJ are Binauli, Khekra, Pilana, Shamli, Unn and Bhaghara, but this package has **no block assignment** for them.

1. **Filter** the three CSVs to the approved candidate and its districts (for C1: Baghpat, Shamli, Muzaffarnagar); drop the adjacent-context row.
2. **Replace** `[REGION]` with the versioned boundary supplied by MF/SJ; record the boundary CRS separately.
3. **Confirm station-level records** in Annexure-I for the selected districts before making any station-level or block-level statement. This is what C1-A requires and this package does not supply.
4. **Reconcile** the analysed-count versus inventory-total discrepancies for the selected districts.
5. **Version** the filtered package as `1.1.0` (or the next agreed version) and update the manifest, hashes and changelog.
6. **Hand off** the filtered manifest and quality note to AC for contract v1 and to AV for temporal matching with Sentinel-1 acquisitions.

Do not relabel the package as “selected region” before steps 1–3 are complete. Do not state that this package closes C1-A or C1-D.

## 8. Claim boundary

This package does **not** establish:

- that the conditional C1 decision is an approved pilot;
- that this package closes C1-A or C1-D;
- that any candidate area is under groundwater stress;
- that groundwater levels are declining over a multi-year period;
- that land is subsiding or that an aquifer is compacting;
- that InSAR and groundwater records agree;
- that a well will fail, or when;
- that an operational alert or risk score is possible.

It establishes only that specific CGWB district tables were located, extracted, versioned and checked, and that their coverage, units and gaps are now documented.

## 9. Open items and handoff

| Item | Owner | Needed by | What is missing |
|---|---|---|---|
| AQ-01 — ratify or reject the conditional C1 decision | SJ; MF and AV supply evidence | 2026-12-06 | Gate result; C1-A to C1-E status; versioned boundary |
| C1-A — station-level reference records | MF | 2026-12-06 | Station coordinates, datum, screen depth, aquifer, record length, missingness; not supplied by this district package |
| C1-D — versioned block boundary | MF | 2026-12-06 | Block polygons, CRS and name-matching table; not supplied by this package |
| AQ-03 — confirm accessible groundwater, rainfall, geology and aquifer records | MF | 2026-12-06 | Station-level series, coordinates, screen depth, aquifer, access terms |
| AQ-05 — freeze contract fields, units, CRS and missing-value rules | AC, with MF/AV/AP | 2026-12-06 | Canonical units, CRS, missing-value vocabulary |
| AQ-06 — decide whether ground data support validation | MF | 2026-12-20 | Station-level matching and uncertainty assessment |
| Sentinel-1 scene manifest | AV | 2026-12-13 | Acquisition dates, orbit/look geometry, coherence test |

## Appendix A — Source references

- CGWB, *Ground Water Year Book of Uttar Pradesh 2023-24*, publication 1730: <https://cgwb.gov.in/cgwbpnm/public/publication-detail/1730>
- CGWB, *Dynamic Ground Water Resources of Uttar Pradesh, 2024*, publication 1534: <https://cgwb.gov.in/cgwbpnm/public/publication-detail/1534>
- CGWB NAQUIM reports (district IDs in the manifest): <https://cgwb.gov.in/cgwbpnm/public/publications>
- IMD rainfall information: <https://mausam.imd.gov.in/responsive/rainfallinformation_swd.php>
- India WRIS: <https://indiawris.gov.in/wris/>
- Week 1 candidate matrix and source inventory: [`../week-01/AQS-W01-MF-candidate-matrix-source-inventory.md`](../week-01/AQS-W01-MF-candidate-matrix-source-inventory.md)

## Appendix B — Extraction and versioning method

1. The CGWB yearbook PDF was converted to text; that unchanged text extract is committed under `raw/` and is the input for all transcription.
2. Candidate-district rows were transcribed into CSV with the printed table, printed page and extracted-text line number recorded on every row.
3. Rainfall monthly values were summed and compared with the printed annual, monsoon and non-monsoon totals.
4. Groundwater depth-bin percentages were summed and checked against 100 within printed rounding.
5. Well counts were checked as DW + PZ = total, and the statewide row was checked against 838 + 356 = 1,194.
6. The manifest was written with dataset IDs, versions, variables, units, coverage, provenance and SHA-256 hashes.
7. The checker was run to verify schema, hashes, arithmetic, coverage and labels; its output is recorded separately.
8. Raw source values were preserved as printed; missing values were recorded explicitly, not imputed. The only transcription rule is that a blank printed PZ cell is recorded as 0, and that rule is stated in the manifest and data-quality note.

**End state:** this is a reviewable, selection-neutral reference-data package for the 2026-12-06 gate. It does not select a region, validate deformation, or support a well-failure claim.

## PR review correction ? 2026-12-11

The saved Table 2 line 1574 is labelled **Mahamaya Nagar**, not Hapur. No authoritative crosswalk supports assigning its 873.29 mm total or monthly values to Hapur. Those derived values have been removed; Hapur and Shamli are explicitly Missing. The package now has 13 available rainfall rows and 89 available numeric records overall (60 groundwater, 13 rainfall, 16 inventory). The raw extract is unchanged and the rainfall CSV hash has been updated. A new checker verifies rainfall district identity against preserved source lines; two regression tests prevent the unsupported assignment from returning. Earlier numeric-only verification did not establish district identity.
