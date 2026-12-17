# Pilot Hydrogeology Note — C1 Candidate Envelope

**Task:** AQS-W03-MF-04<br>
**Owner:** MF — Groundwater Research Scientist<br>
**Version:** v1.0.0 · **Date:** 2026-12-17 · **Status:** In Review<br>
**Scope:** C1 core districts (Baghpat, Shamli, Muzaffarnagar) with Meerut and Saharanpur as envelope context.<br>
**Decision state:** No approved pilot and no frozen boundary. [SJ W03 gate](../AQS-W03-SJ-feasibility-gate-2026-12-11.md) records No-go/Defer.<br>
**Related:** [Clean reference records](AQS-W03-MF-clean-reference-records.md) · [Quality log](AQS-W03-MF-quality-log.md)

## 1. Purpose and source basis

This note describes the hydrogeology that can be supported from already-reviewed repository sources. It is a desk study of **district-scale report descriptions**, not a field investigation, a well log compilation, or a compaction measurement.

The qualitative aquifer descriptions come from source **S8** in the [Week 1 candidate matrix](../../week-01/AQS-W01-MF-candidate-matrix-source-inventory.md), which records CGWB NAQUIM district reports. The Week 2 manifest [I09](manifest/AQS-W03-MF-cleaning-manifest.v1.0.0.json) records their publication IDs and access terms. Quantitative context comes from the cleaned working copies in [data/](data/) and the pinned historical archive [I06](../../../software/historical_model/history.csv) with [I07](../../../software/historical_model/sources.json).

| District | Tier | Linked NAQUIM report vintage | CGWB publication ID | Source status |
|---|---|---|---|---|
| Baghpat | core | 2024 | 1579 | Linked in Week 2; report PDF not packaged |
| Shamli | core | 2023 | 926 | Linked in Week 2; report PDF not packaged |
| Muzaffarnagar | core | 2017 | 959 | Linked in Week 2; report PDF not packaged |
| Saharanpur | envelope_context | 2022 | 1357 | Linked in Week 2; report PDF not packaged |
| Meerut | envelope_context | not separately listed in I09 | — | No district aquifer report link recorded in this package |

## 2. Aquifer and geological description

For the C1 screening area, the Week 1 matrix records **Quaternary / Gangetic alluvium with unconfined to confined multilayer aquifers** from [S8]. This is a regional description, not a district-specific fence diagram:

- The aquifers are alluvial, with shallow unconfined conditions and deeper semi-confined to confined groups described at the C1 scale.
- Report vintages differ (2017–2024), and map scale, CRS and vector availability are unverified. No aquifer polygon is packaged.
- The descriptions do not provide well-screen depths, aquifer thickness at a point, hydraulic properties, compressibility, or a station-to-aquifer assignment. Those fields are **not supplied** and must not be inferred from the district label.

The alluvial, multilayer setting makes compaction a physically discussable mechanism in principle. It does **not** demonstrate compaction, subsidence or groundwater depletion at any location in C1.

## 3. Observed depth context from the cleaned records

The 2023-24 CGWB yearbook provides four seasonal district snapshots (May 2023, August 2023, November 2023, January 2024). After cleaning, the depth envelopes are:

| District | Min–max depth (m bgl) | Analysed wells per season | Interpretation limit |
|---|---|---|---|
| Baghpat | 8.86–29.53 | 6–7 | District aggregate; no block or station assignment |
| Shamli | 5.36–24.90 | 1–3 | Two snapshots rest on one well |
| Muzaffarnagar | 0.93–20.60 | source seasons in [data/](data/AQS-W03-MF-groundwater-clean.v1.0.0.csv) | District aggregate |
| Meerut | 5.88–22.33 | source seasons in [data/](data/AQS-W03-MF-groundwater-clean.v1.0.0.csv) | Envelope context only |
| Saharanpur | 1.04–16.42 | source seasons in [data/](data/AQS-W03-MF-groundwater-clean.v1.0.0.csv) | Envelope context only |

Depth is measured **below ground level, positive down**. It is not hydraulic head in metres above a datum; converting it would need a surveyed reference elevation that was not received. Four readings in one monitoring year are a seasonal context, not a trend.

## 4. Monitoring-well coverage

The 2023-03-31 inventory gives whole-district station counts:

| District | Dug wells | Piezometers | Total | Metadata still missing |
|---|---:|---:|---:|---|
| Baghpat | 13 | 0 | 13 | Station IDs, coordinates, datum, screen interval, aquifer tapped, record length |
| Shamli | 3 | 0 | 3 | Same; two seasonal snapshots use a single analysed well |
| Muzaffarnagar | 2 | 5 | 7 | Same |
| Meerut (context) | 1 | 11 | 12 | Same |
| Saharanpur (context) | 7 | 6 | 13 | Same |

The printed piezometer cells for Baghpat and Shamli are blank; the cleaned file records the inferred zero with an explicit derivation flag and a total-count check. Blank is not treated as a general missing-value code.

These are counts, not station records. No coordinates, datum, screen depth, aquifer or long series were received, so **C1-A remains open** and no spatial interpolation, station matching or validation is possible from this package.

## 5. Historical campaign context

The pinned CGWB archive [I06] supplies 2004–2024 district-campaign counts: Baghpat 68 campaigns, Shamli 56, Muzaffarnagar 79, plus Meerut 80 and Saharanpur 79. The cleaned [reference series](data/AQS-W03-MF-reference-series.v1.0.0.csv) retains two variables per campaign:

- `gwl_sampling_locations_count` — number of distinct sampled coordinate pairs;
- `gwl_deep_ge20_share_pct` — percentage of those locations with median depth ≥ 20 m bgl.

These describe **sampling effort and the share of deep observations**, not the water level at a well and not a decline rate. Network membership changes over time, exact survey dates are not retained in I06, and both publications share an originating agency. The series must not be interpreted as an independent validation of deformation.

## 6. Rainfall and seasonal context

The cleaned 2023 monthly rainfall series covers Baghpat, Muzaffarnagar, Meerut and Saharanpur. Shamli has no separate row in CGWB Table 2 and therefore no series in this package. Annual totals are 797.08 mm (Baghpat), 1029.7 mm (Muzaffarnagar), 1101.1 mm (Meerut) and 1313.1 mm (Saharanpur); one year is seasonal context only. Groundwater and rainfall are both district aggregates, and the rainfall series has no station geometry.

## 7. What this note supports and what it does not

**Supports:** a regional alluvial aquifer description at C1 screening scale; district-level depth snapshots with units and seasonal labels; district-level station counts with an as-of date; a 2004–2024 district-campaign sampling/deep-share series; an explicit list of missing hydrogeological metadata.

**Does not support:** a frozen pilot boundary, block-level aquifer assignment, station coordinates or well screens, hydraulic-head or drawdown time series, aquifer property or compressibility values, compaction or subsidence attribution, InSAR-to-well validation, a groundwater-stress trend, a risk classification, or a well-failure forecast.

No deformation measurement, validation result, risk score or prediction is claimed. Any later use of this note in a submission must retain these limits and the [SJ gate decision](../AQS-W03-SJ-feasibility-gate-2026-12-11.md).
