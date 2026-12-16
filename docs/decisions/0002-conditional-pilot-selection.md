# ADR-0002: Conditional Selection of the Western Uttar Pradesh Pilot

**Ownership amendment (2026-12-16):** SJ now owns the geospatial evidence and conditions previously assigned to AV, who has left the team. The dated decision below retains its original context. See [ADR-0003](0003-repository-and-geospatial-handover.md); the pilot conditions remain open.

- Status: Accepted as a conditional decision, subject to conditions C1-A to C1-E
- Date: 2026-12-03
- Decision ID: AQ-01-2026-12-03
- Deciders: SJ as Project Lead; MF and AV supply the closing evidence; AC and AP are informed
- Full record: [AQS-W02-SJ pilot decision](../../deliverables/week-02/AQS-W02-SJ-pilot-decision.md)

## Context

The Week 1 pilot-region rubric requires evidence across groundwater stress, reference-data coverage, Sentinel-1 feasibility, hydrogeology, validation access, and user relevance. MF's Week 1 candidate matrix supplies block-level groundwater evidence for four candidates. As of 2026-12-03, the repository does not contain AV's Sentinel-1 feasibility screen, station-level well metadata, a versioned pilot boundary, or a confirmed validation contact.

Under the rubric, a candidate cannot be unconditionally selected while Dimension 2 is below 2 and Dimension 3 is unknown. The rubric does allow a conditional selection when the missing condition has a named owner, a specific evidence item, and a due date before the gate.

## Decision

We will conditionally select **C1 — the rural, over-exploited assessment blocks of Baghpat, Shamli, and Muzaffarnagar districts in western Uttar Pradesh** as the pilot candidate.

The core envelope is defined by named assessment units (Binauli, Khekra, Pilana, Shamli, Unn, and Bhaghara), with an adjacent rural buffer to be confirmed. Urban municipal units are excluded from the agricultural analysis. The boundary is a screening envelope until MF produces a versioned geometry.

Conditional selection means:

1. C1 is the only candidate the team will prepare for the 2026-12-06 gate.
2. No processing, comparison, dashboard layer, or competition claim may describe C1 as an approved pilot until C1-A to C1-E close.
3. If any condition fails, SJ records No-go/Defer; the team does not automatically fall back to C2, C3, or C4.

## Conditions

| ID | Condition | Owner | Due |
|---|---|---|---|
| C1-A | Compile station-level well metadata and coverage sufficient for Dimension 2 ≥ 2 (at least 3 wells with 10 years of record and moderate missingness, or documented failure) | MF | 2026-12-06 |
| C1-B | Query the Sentinel-1 SLC archive and run a real-pair coherence test sufficient for Dimension 3 ≥ 2 (at least 24 acquisitions on one track over 24 months; moderate coherence; manageable geometry) | AV | 2026-12-06 |
| C1-C | Identify a validation or data-access route with a named contact or documented public access terms; if none, record that no validation claim will be made | SJ with MF | 2026-12-06 |
| C1-D | Produce a versioned boundary geometry and verify block/district names and urban exclusions | MF | 2026-12-06 |
| C1-E | Confirm the longest common SLC/well/rainfall study period, minimum 24 months | AV with MF | 2026-12-06 |

C1-F records adoption of the W01 rubric as the decision rule. It is a governance step, not a substitute for missing evidence.

## Alternatives considered

### C2 — Delhi–NCR UP rural fringe

Rejected for the first pilot because the strongest subsidence precedent is urban Delhi-NCR, mostly outside the rural UP agricultural question, and urban pumping, construction, and imported water confound deformation. It remains a possible contrast area, not a fallback.

### C3 — Central UP alluvial belt

Rejected because most rural blocks are classified safe and the stress evidence is concentrated in urban Lucknow. The alluvial setting is suitable, but the rural stress premise is weak (Dimension 1 = 1).

### C4 — Bundelkhand hard-rock contrast

Rejected because low-compressibility hard rock makes compaction less plausible, no candidate-specific subsidence evidence was located, and no validation route was identified (Dimension 5 = unknown).

### Unconditional selection of C1

Rejected because Dimension 2 (reference data) and Dimension 3 (Sentinel-1 feasibility) fail the minimum gates. Selecting unconditionally would convert a data gap into an implied capability.

### No-go for the whole project

Deferred. C1 has a credible, owned evidence path and the rubric explicitly permits a conditional selection. A no-go would be premature before the 2026-12-06 gate, but it is the required outcome if the conditions fail.

## Consequences

- The team can prepare a focused C1 data package and archive query without pretending the pilot is approved.
- The 2026-12-06 gate becomes a real go/no-go decision rather than a status update.
- Week 3 work is limited to feasibility until the conditions close.
- The competition narrative must describe the pilot as conditional and must not claim validation.
- If the conditions fail, the team can still present a documented feasibility result or no-go, which is consistent with the competition's Practicality criterion and the project's evidence-first principle.
- A future decision may supersede this ADR only with new evidence and a recorded decision ID.

## References

- [AQS-W02-SJ pilot decision](../../deliverables/week-02/AQS-W02-SJ-pilot-decision.md)
- [AQS-W01-SJ pilot-region rubric](../../deliverables/week-01/AQS-W01-SJ-pilot-region-rubric.md)
- [AQS-W01-MF candidate matrix](../../deliverables/week-01/AQS-W01-MF-candidate-matrix-source-inventory.md)
- [ADR-0001: Evidence-first claims](0001-evidence-first-claims.md)
- [Official competition checklist](../../deliverables/week-02/AQS-W02-SJ-official-checklist.md)
