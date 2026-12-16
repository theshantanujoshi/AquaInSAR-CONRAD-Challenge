# Prototype scope and claim review

16 December 2026. The working demo scope covers source coverage, data-quality checks and the proposed user flow. Use the following decisions when reviewing the student team's materials. The evidence dates and geographic scale belong alongside each displayed value.

| Claim under review | Evidence and interpretation | Decision for the demo |
|---|---|---|
| Groundwater monitoring covers the candidate districts | Shamli's reported groundwater summaries use 1, 1, 2 and 2 wells in May, August and November 2023 and January 2024. The station identities can change between snapshots. [Quality note](../week-02/AQS-W02-MF-data-quality-note.md) | Show one district with its dates and counts. Draw no longitudinal or block-level inference. |
| Rainfall can explain local changes | The 2023 district table has missing entries for Shamli and Hapur. [Rainfall table](../week-02/data/AQS-W02-MF-rainfall-2023.v1.0.0.csv) | Show missing rainfall explicitly. Leave seasonal adjustment and attribution open. |
| The software detects malformed records | The batch report identifies a synthetic run, valid inputs and a deliberately invalid input. [Sample report](../../software/AquaInSAR_W2/reports/W2_Ingest_Sample_Report.json) | Demonstrate a rejected row with its rule and field. Label it as a software fixture. |
| The product communicates uncertainty | A static wireframe includes provenance and unavailable-layer states. [Design rationale](../week-02/ap/AQS-W02-AP-04-refined-user-flow-and-rationale.md) | Show the wireframe as a proposed interface. Live layers and alerts are outside the demonstration. |
| Farmers or agencies will adopt or pay | The discovery register contains no interviews or willingness-to-pay evidence. [Discovery register](../week-02/ap/AQS-W02-AP-03-findings-and-evidence-gap-report.md) | Describe users and revenue as hypotheses. Omit testimonials, adoption and price claims. |
| Deformation measures depletion or predicts well failure | No paired observations or independent validation. Seasonality, aquifer properties, atmospheric error and coherence affect interpretation. [Gate review](../week-03/AQS-W03-SJ-feasibility-gate.md) | Exclude measured subsidence, groundwater correlation, accuracy, warning lead time and risk maps. |

If new evidence arrives, record its version, units, spatial support, sampling dates and uncertainty against the relevant row before expanding scope. The [integration review](../week-05/AQS-W05-SJ-integration-review.md) assigns follow-up.
