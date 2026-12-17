# Research and Validation Approach

## Purpose and claim boundary

AquaInSAR treats surface deformation as an indirect observation that may be associated with groundwater stress under some geological and hydrological conditions. The completed same-well experiment establishes a groundwater benchmark. Testing the satellite hypothesis requires paired deformation and well observations.

Deformation may also reflect geology, soil compaction, tectonic activity, seasonal movement, atmospheric artefacts, decorrelation, processing noise, or other factors. The team must investigate these alternatives and report uncertainty.

## Testable hypothesis

For a selected agricultural area and period in Uttar Pradesh, satellite-derived deformation may covary with measured groundwater conditions after accounting for temporal coverage, seasonal patterns, geological setting, and observation quality.

The satellite hypothesis remains open. The conditional pilot identifies rural blocks in Baghpat, Shamli, and Muzaffarnagar. The same-well retrospective study uses observations from those three districts plus Meerut and Saharanpur. Thresholds, coverage, and spatial and temporal matching rules for paired observations remain part of the satellite study design.

## Proposed workflow

1. **Screen candidate regions.** Compare groundwater-stress evidence, well-monitoring and rainfall records, aquifer/geological information, Sentinel-1 coverage, and feasibility of ground validation. SJ records the decision and alternatives.
2. **Inventory source data.** MF records source, units, geography, date range, monitoring density, missingness, and limitations for groundwater, rainfall, and hydrogeological information.
3. **Acquire and process radar data.** SJ records Sentinel-1 scenes, acquisition geometry, preprocessing, interferometric choices, quality/coherence information, and processing configuration.
4. **Check data compatibility.** AC coordinates shared fields and quality checks with all verticals. Spatial and temporal alignment must be documented rather than assumed.
5. **Compare observations.** Define a baseline that compares deformation with groundwater/environmental records, including plausible lag and seasonal effects when data allow. MF leads the ground-reference method; AC implements reproducible analysis; SJ explains deformation uncertainty.
6. **Evaluate before classifying.** Use descriptive analysis first. Add risk classification or forecasting only if sufficient, representative reference labels exist and evaluation can address generalization and false alarms.
7. **Communicate evidence.** AP presents supported outputs and uncertainty in the dashboard. Each layer shows dates, units, provenance, quality, and limitations.

## Evidence levels

Keep these statements distinct in research notes, dashboards, and competition materials:

| Level | Meaning | Example of an acceptable statement |
|---|---|---|
| Planned | Work is proposed but not performed. | “The team plans to compare deformation with groundwater records.” |
| Observed | A specific dataset and method produced a measurement. | “This processing run estimated displacement for these dates and pixels.” |
| Associated | A documented analysis found a relationship in the available sample. | “In this study period, the measured variables covaried; confounding remains possible.” |
| Validated | An independent or suitable reference evaluation supports stated performance within a defined scope. | State the reference, sample, metric, uncertainty, and geographic/temporal scope. |
| Predicted | A model forecasts a defined outcome and has been evaluated on suitable held-out data. | State target, horizon, calibration, error modes, and limits. |

Never promote a planned, observed, or associated result to a validated prediction without the evidence required at the higher level.

## Validation requirements

- Compare satellite-derived displacement with independent or otherwise suitable ground references where available; document reference limitations.
- Match records across space and time with explicit rules, units, and coverage reporting.
- Check seasonal effects, geology, groundwater abstraction context, atmospheric artefacts, coherence/decorrelation, and other plausible explanations.
- Report sample size, missingness, uncertainty, and any excluded areas or dates.
- Evaluate false positives, false negatives, and warning lead time only when defensible labels and event definitions exist.
- Preserve negative and inconclusive findings. If compatible ground data do not exist, report a feasibility gap rather than claiming validation.

## Proposed research geography

The team has **conditionally selected** the rural over-exploited assessment blocks of Baghpat, Shamli, and Muzaffarnagar districts in western Uttar Pradesh, under decision `AQ-01-2026-12-03`. The selection is conditional: station-level well metadata, a Sentinel-1 archive/coherence test, a validation/data-access route, a versioned boundary, and a common study period must close at the 2026-12-06 gate. If they fail, the decision becomes No-go/Defer.

Urban municipal units are excluded from the agricultural analysis. The boundary is a screening envelope until MF produces a versioned geometry. Selection is based on groundwater-stress evidence, accessible monitoring data, Sentinel-1 suitability, geological relevance, and practical validation opportunities—not convenience. See [AQS-W02-SJ](../deliverables/week-02/AQS-W02-SJ-pilot-decision.md), [ADR-0002](decisions/0002-conditional-pilot-selection.md), the [weekly plan](../planning/plan.md), and [open questions](open-questions.md).

## Current evidence status

The trained model estimates next month's median groundwater depth minus the current month's median depth for the same monitored well. Positive values indicate deeper groundwater under the provisional telemetry convention. The study selected a LightGBM model using 2023 and 2024 validation periods and checked its performance on 1,346 well-months from 2025. Mean absolute error was **0.481 m**, versus **0.517 m** for predicting no change. Well history, climate, and surface covariates supplied the inputs. [Modeling report](../reports/phase3_modeling_report.md)

The result supports a retrospective benchmark for monitored wells. The telemetry sign and measurement datum need independent confirmation. Five observed changes above 10 m accounted for **97.6% of squared error**. Keep these cases in the headline evaluation while investigating possible sensor resets or reference changes. [Assumptions and limitations](../reports/phase3_assumptions.md)

To test the satellite contribution, align quality-checked InSAR observations with the relevant wells and forecast dates. Compare a groundwater benchmark with and without radar features on the **same eligible wells and months**, using the same split and information available at forecast time. Report coverage and performance on that shared subset. The current dual-frame quality and reference checks limit where this comparison can be made. [C1 feasibility audit](../reports/phase1_audit.md)
