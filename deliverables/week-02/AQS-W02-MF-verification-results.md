# Verification Results — AQS-W02-MF Reference-Data Package

**Package:** AQS-W02-MF v1.0.0  
**Date:** 2026-12-06  
**Checker:** [`tools/check_w02_mf_package.py`](tools/check_w02_mf_package.py)  
**Environment:** Python 3.11.18, standard library only (no third-party packages)  
**Command:**

```text
python deliverables/week-02/tools/check_w02_mf_package.py
```

**Exit code:** `0`  
**Result:** `PASS=44 WARN=2 FAIL=0 TOTAL=46`

## Recorded output

The absolute local repository path is redacted as `<repo-root>`; the rest is the checker output as produced.

```text
AQS-W02-MF package verification
Repository root: <repo-root>

== Manifest ==

== Files and hashes ==

== CSV headers and row counts ==

== Groundwater records ==

== Rainfall records ==

== Monitoring-well inventory ==

== Coverage signal (warnings only) ==

== Summary ==
[PASS] manifest JSON parses - AQS-W02-MF-dataset-manifest.v1.0.0.json
[PASS] required top-level keys - manifest_id, manifest_version, task_id, selection_state, scope, files, raw_inputs, datasets, quality_findings, claim_boundary
[PASS] selection state is explicit - pilot_region_selected=false
[PASS] dataset count - 5 datasets
[PASS] acquisition status split - 3 packaged, 2 linked
[PASS] quality finding IDs are unique - 10 findings
[PASS] claim boundary is explicit - 11 statements
[PASS] raw inputs are documented - 1 raw input
[PASS] conditional draft is consistent with candidate districts - C1: Baghpat, Muzaffarnagar, Shamli
[PASS] declared file exists - deliverables/week-02/data/AQS-W02-MF-groundwater-level-summary.v1.0.0.csv
[PASS] sha256 matches - AQS-W02-MF-groundwater-level-summary.v1.0.0.csv
[PASS] declared file exists - deliverables/week-02/data/AQS-W02-MF-rainfall-2023.v1.0.0.csv
[PASS] sha256 matches - AQS-W02-MF-rainfall-2023.v1.0.0.csv
[PASS] declared file exists - deliverables/week-02/data/AQS-W02-MF-well-inventory.v1.0.0.csv
[PASS] sha256 matches - AQS-W02-MF-well-inventory.v1.0.0.csv
[PASS] declared file exists - deliverables/week-02/AQS-W02-MF-data-quality-note.md
[PASS] declared file exists - deliverables/week-02/AQS-W02-MF-reference-data-package.md
[PASS] declared file exists - deliverables/week-02/AQS-W02-MF-verification-results.md
[PASS] declared file exists - deliverables/week-02/tools/check_w02_mf_package.py
[PASS] declared file exists - deliverables/week-02/raw/AQS-W02-MF-cgwb-up-yearbook-2023-24.extracted-text.txt
[PASS] sha256 matches - AQS-W02-MF-cgwb-up-yearbook-2023-24.extracted-text.txt
[PASS] groundwater header - 20 columns
[PASS] rainfall header - 25 columns
[PASS] well inventory header - 12 columns
[PASS] groundwater row count - 60
[PASS] rainfall row count - 15
[PASS] well inventory row count - 16
[PASS] groundwater row widths - all rows have 20 fields
[PASS] rainfall row widths - all rows have 25 fields
[PASS] well inventory row widths - all rows have 12 fields
[PASS] depth minima <= maxima and wells > 0 - all rows
[PASS] depth-bin percentages sum to 100 +/- 0.5 - all rows
[PASS] candidate district-season coverage - 56 rows
[PASS] no duplicate candidate/district/season rows - 0 duplicates
[PASS] adjacent context is labelled - Kanpur Nagar (4 rows)
[PASS] candidate district count excludes adjacent context - 14
[PASS] groundwater spot checks - 3 rows match
[PASS] monthly rainfall sums to annual total - 14 rows
[PASS] monsoon component reconciles - 14 rows
[PASS] non-monsoon component reconciles - 14 rows
[PASS] missing rainfall row is explicit - Shamli marked Missing
[PASS] rainfall spot checks - 3 districts match
[PASS] total stations equal DW + PZ - all rows
[PASS] statewide grand total - 838 DW + 356 PZ = 1194
[WARN] analysed wells can exceed Table 1 inventory - Hardoi 2023-05: 23 analysed > 22 installed; Kanpur Dehat 2023-11: 11 analysed > 9 installed; Kanpur Dehat 2024-01: 11 analysed > 9 installed; Kanpur Nagar 2023-05: 16 analysed > 15 installed; Kanpur Nagar 2023-08: 17 analysed > 15 installed; Kanpur Nagar 2023-11: 17 analysed > 15 installed; Kanpur Nagar 2024-01: 17 analysed > 15 installed
[WARN] single-well district-seasons - Ghaziabad 2023-05, Ghaziabad 2023-11, Ghaziabad 2024-01, Shamli 2023-05, Shamli 2023-08

PASS=44 WARN=2 FAIL=0 TOTAL=46
```

## Interpretation of warnings

### W1 — Analysed wells exceed the Table 1 inventory

Seven district-seasons report more analysed wells than the district station total in Table 1. This is an internal inconsistency between two tables in the same yearbook. The package does not attempt to reconcile it silently. Possible causes include different station sets, different vintages, or a table/printing inconsistency; none is confirmed.

**Consequence:** Table 1 must not be used as a coverage denominator until the discrepancy is reconciled. Report the analysed count from Tables 4–7 directly.

### W2 — Single-well district-seasons

Five district-seasons rest on one analysed well. A percentage based on one well is a description of that well, not a district estimate.

**Consequence:** Do not compare district percentages without reporting the analysed count. Flag these cases in any downstream table or chart.

## Independent checks performed outside the script

These were checked during extraction and are recorded here for review:

1. **Source-row traceability.** Every data row records the printed table, printed page and extracted-text line number. For example, Baghpat May 2023 is Table-4, page 58, line 1937; the source line reads `Baghpat 6 10.59 29.42 ...`.
2. **Full record-level cross-check against the saved source extract.** A one-off review script re-parsed the recorded source line for every packaged record and compared the printed values with the CSV: 60 groundwater rows (district, wells analysed, minimum, maximum, all seven depth-bin percentages), 14 available rainfall rows (all 12 months, annual, monsoon, non-monsoon) and 16 well-inventory rows (dug wells, piezometers, total, with a two-number source line read as DW + total when the printed PZ cell is blank). All 90 records matched. This script is not committed because it depends on the local saved text extract; the committed checker re-verifies internal consistency and spot checks.
3. **Statewide well total.** The printed grand total is `838 356 1194`; the package reproduces it and the checker verifies 838 + 356 = 1,194.
4. **Rainfall reconciliation.** Fourteen available district rows were summed across months and compared with the printed annual, monsoon and non-monsoon totals. Differences are confined to printed rounding (maximum 0.04 mm), within the 0.05 mm tolerance.
5. **Cross-check with the Week 1 matrix.** Packaged district counts and 2023 rainfall values were compared with the Week 1 candidate matrix. All matched except **Saharanpur**, where the Week 1 matrix printed 863.35 mm — Sant Kabir Nagar's total in Table 2, extracted line 1597. The verified Saharanpur total is 1,313.1 mm (line 1596); the Week 1 cell was corrected on 2026-12-06 with a dated note. Examples that matched: Meerut 1/11/12 wells and 1,101.1 mm rainfall; Hardoi 14/8/22 wells and 732.14 mm rainfall.
6. **Alias and missing-row handling.** Shamli is recorded as `Missing` in rainfall, not filled from a neighbour; Hapur was originally assigned the Mahamaya Nagar row; the 2026-12-11 correction below removes that unsupported identity mapping.
7. **Claim boundary review.** The package and manifest were checked to ensure they do not assert a trend, subsidence, validation, risk or prediction.

## What the checker does not verify

- The committed checker does not compare every value against the original PDF; it verifies internal consistency, hashes and spot checks. A one-off review script did compare all 90 packaged records with the saved text extract and all matched, but that script is not committed because it depends on the local extract.
- It does not verify the CGWB source PDF's own accuracy.
- It does not verify station-level records, block polygons, CRS, aquifer geometry or Sentinel-1 data, none of which are in this package.
- It does not test whether the selected pilot region will have adequate data; that depends on AQ-01 and subsequent station-level extraction.
- It does not treat the two warnings as failures; they are documented limitations.

## Reproducibility

The checker is standard-library only and can be run from any working directory:

```text
python deliverables/week-02/tools/check_w02_mf_package.py
```

It exits `0` when all blocking checks pass and `1` when any fails. The data files' SHA-256 hashes are recorded in the manifest, so an accidental edit is detected on the next run.

## PR review verification - 2026-12-11 (supersedes original run)

Removed the unsupported Mahamaya Nagar-to-Hapur rainfall assignment. Hapur and Shamli are Missing; 13 rainfall rows remain available. The raw source extract is unchanged. The new district-identity test failed on the original Hapur row and passes after correction; an adversarial fixture also confirms the crosswalk is rejected.

- `python deliverables/week-02/tools/check_w02_mf_package.py`: **PASS=45 WARN=2 FAIL=0 TOTAL=47**.
- `python -m unittest discover -s deliverables/week-02/tools -p test_mf_provenance.py`: **2 tests passed**.
- Rainfall CSV SHA-256 matches the updated manifest; all declared hashes pass.

The two original coverage warnings remain. Neither district aggregates nor these software checks close C1-A/C1-D or demonstrate satellite feasibility.
