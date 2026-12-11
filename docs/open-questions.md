# Open Questions and Decision Register

This register separates unresolved choices from established project context. No answer should be inferred from the weekly plan. The named owner is accountable for bringing evidence or a decision to the stated gate; it does not mean the work is complete.

| ID | Question / open decision | Accountable owner(s) | Planned gate | Evidence needed |
|---|---|---|---|---|
| AQ-01 | Which Uttar Pradesh district/area provides the best combination of groundwater-stress evidence, reference records, Sentinel-1 feasibility, geology, and validation access? | SJ decides; MF and AV provide evidence | Dec 6 | Candidate matrix, source inventories, and documented trade-offs. |
| AQ-02 | What are the official competition submission components and the exact January 7, 2027 cutoff time/timezone? | SJ | Nov 29 | Official competition instructions/checklist. |
| AQ-03 | Which groundwater-level, rainfall, geology, and aquifer datasets are actually accessible for the chosen region and study period? | MF | Dec 6 | Dataset manifests, source links/files, coverage, units, access terms, and quality gaps. |
| AQ-04 | Are there Sentinel-1 scenes with adequate coverage and processing quality for a useful deformation analysis in the chosen region? | AV | Dec 13 | Scene manifest, processing feasibility run, and quality assessment. |
| AQ-05 | What CRS, study boundary, temporal conventions, spatial/temporal resolution, canonical units, exchange formats, missing-data codes, and version rules should contract v1 use? | AC coordinates; MF, AV, AP contribute; SJ reviews | Dec 6 | Actual source schemas, pipeline constraints, and dashboard integration needs. |
| AQ-06 | Do available ground measurements support a meaningful satellite-to-ground validation, including spatial/temporal matching and uncertainty? | MF | Dec 20 | Validation protocol and data-coverage assessment; later comparison results. |
| AQ-07 | Is there enough labeled, representative data to support classification or forecasting, and what evaluation design is defensible? | AC, with MF references | Dec 20 | Sample size, outcome definitions, evaluation split, metrics, and uncertainty analysis. |
| AQ-08 | Which user types need which decisions, how should uncertainty be communicated, and is there evidence of demand or willingness to pay? | AP | Jan 3 | Interview notes/findings, outreach gaps, and assumptions explicitly separated from findings. |
| AQ-09 | Which dashboard layers and alert behaviors can be supported by the evidence available by the deadline? | AP integrates; SJ reviews claims | Jan 3 | Integrated outputs, provenance and uncertainty fields, usability/demo review. |
| AQ-10 | What field interviews or external expert/partner access is feasible, and what can those interviews substantiate? | MF for hydrogeology/validation; AP for customer discovery; SJ for connections | Jan 3 | Interview/outreach log, methods, and clear separation of expert/user testimony from measurement validation. |
| AQ-11 | What does `Project_Details.pdf` specify, and does it add constraints or approved facts missing from the user-provided master context? | SJ | Week 1 | Reviewed PDF text and any applicable source references. |

## Decision updates

**2026-12-03 — AQ-01:** Recorded as **Conditional select C1** (rural over-exploited blocks of Baghpat, Shamli, and Muzaffarnagar) under decision ID `AQ-01-2026-12-03`. This is not an approved pilot: conditions C1-A to C1-E (station-level well metadata, Sentinel-1 archive/coherence test, validation/data-access route, versioned boundary, common study period) must close at the 2026-12-06 gate. Full record: [AQS-W02-SJ pilot decision](../deliverables/week-02/AQS-W02-SJ-pilot-decision.md) and [ADR-0002](decisions/0002-conditional-pilot-selection.md).

**2026-12-03 — AQ-02:** Resolved for the working deadline: **January 7, 2027, 11:59 PM Central Time (CST, UTC−6)**, converting to **January 8, 2027, 11:29 AM IST**. The general overview's January 8 date conflicts with the Student Guide, Innovation Stage page, and calendar; the team will use January 7 and confirm the portal display. Official sources are preserved in [deliverables/week-02/sources](../deliverables/week-02/sources/README.md); the owner map is in [the official checklist](../deliverables/week-02/AQS-W02-SJ-official-checklist.md).

**2026-12-03 — AQ-05:** Still open. AC must use MF's reference-data manifest and AV's scene manifest to freeze CRS, fields, units, missing-value rules, and exchange formats; the pilot decision provisionally proposes EPSG:4326 for exchange and EPSG:32643 for analysis pending that contract.

## Current baseline

**2026-12-11 — AQ-01 / AQ-03 / AQ-04 / AQ-05 / AQ-08 / AQ-09:** The [W03 repository feasibility review](../deliverables/week-03/AQS-W03-SJ-feasibility-gate.md) finds no W02 reference/scene packages, real-input ingest report, discovery findings or C1 condition-closure record. Proposed follow-up `AQ-01-2026-12-11`: **No-go/Defer approval of the measured C1 pilot; reduce scope to an evidence-linked feasibility demonstration.** SJ sign-off is pending at the December 13 gate; the historical conditional choice is not an approved pilot. Recovery owners, targets and closure evidence are in the [blocker log](../deliverables/week-03/AQS-W03-SJ-blocker-actions.md). This is not evidence of failed satellite physics, failed data access, or a held December 6 meeting.

The historical candidate is C1 (rural over-exploited blocks of Baghpat, Shamli, and Muzaffarnagar) under `AQ-01-2026-12-03`; it remains unapproved and its December 6 conditions have no recorded closure. The W01 draft contract/validator exists and passes software checks, but real datasets, pilot-specific CRS, processing stack, model type, customer demand, pricing, operational alert behavior, and validation results are not established. The [weekly plan](../tasks/plan.md) assigns the evidence-gathering tasks. Update this register when a decision is supported by reviewed evidence; preserve the evidence link and decision date.
