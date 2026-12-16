# W2 Data Availability and Decision Gap Register

**Package:** `AquaInSAR_W2` · **Date:** 2026-12-05 · **Status:** Draft for AC/SJ review

This register explains why AQS-DC v1.0.0 contains adopted-provisional values rather than confirmed ones. It is a gap record, not a negative finding about the project.

| ID | Missing input / decision | Owner / gate | W2 contract handling | Consequence for W3 |
|---|---|---|---|---|
| GAP-01 | Versioned C1 boundary geometry (SJ condition C1-D) | MF, 2026-12-06 | `AQS-REF-HYDROGEOLOGY` schema deferred; spatial coverage marked PENDING | No block-level map or spatial join until geometry exists |
| GAP-02 | Station-level groundwater manifest: coordinates, datum, screen, aquifer, record length, missingness (C1-A) | MF, 2026-12-06 | `AQS-GW-CGWB-WELL` schema defined; values not asserted; CRS `EPSG:4326` adopted provisional | Cannot confirm Dimension 2 or run a ground comparison |
| GAP-03 | Sentinel-1 SLC scene manifest, relative orbit, polarization, incidence angle, coherence (C1-B) | AV, 2026-12-06/13 | `AQS-INSAR-S1-DISPLACEMENT` schema defined; no scene values asserted | Dimension 3 remains unverified; no deformation product can be ingested |
| GAP-04 | Final study-period confirmation (C1-E) | AV with MF, 2026-12-06 | `2017-01-01..2026-12-31` adopted provisional; out-of-range dates raise `VR-018` warnings | Do not treat the window as final until confirmed |
| GAP-05 | Final CRS confirmation; western UP spans the UTM 43N zone edge | AV, 2026-12-06 | `EPSG:4326` exchange / `EPSG:32643` analysis adopted provisional; CSV crs restricted to `EPSG:4326` | Reprojection must be recorded before analysis |
| GAP-06 | Final unit confirmation and conversion rules | AC with MF/AV, 2026-12-06 | Canonical units adopted provisional; non-canonical units raise `VR-020` | No unit conversion is implemented; schemas may need amendment |
| GAP-07 | Validation or data-access route (C1-C) | SJ with MF, 2026-12-06 | No validation schema or claim | Outputs remain exploratory/associated at most |
| GAP-08 | `Project_Details.pdf` content (AQ-11) | SJ, Week 1 | No constraints inferred | PDF may add requirements; none assumed |
| GAP-09 | Official portal category/payment confirmation (AQ-02) | SJ | Not encoded in technical contract | Does not affect schema, but affects submission |

## Evidence status

- **OBSERVED (integration review 2026-12-11):** MF's Week 2 district-aggregate package is integrated. It does not supply the station-level records or geometry required by GAP-01/02. AV's scene manifest remains absent. The synthetic ingest sample is not a real-input run.
- **OBSERVED (integration review 2026-12-11):** SJ's ADR-0002, conditional C1 decision and official checklist are integrated. Their provisional values are not a completed scientific gate or confirmed conventions.
- **CONFIRMED:** the project requires evidence-first claims; deformation is an observation, groundwater stress is an interpretation, and prediction requires validation that does not exist.

## Handling rule

No gap is converted into a zero, a fake dataset, or a scientific result. When real manifests arrive in W3, re-run `aquainsar_w2.ingest run-checks`, record the new report, and update this register before attempting any joined-data analysis.
