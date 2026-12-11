# AQS-W02-AP-04 — Refined user flow and design rationale

**Owner:** AP (Angel) · **Date:** 2026-12-10 · **Basis:** Week 1 design plus evidence-first project requirements; not interview-derived.

## Refined flow

1. **Landing/status:** User sees the study-area label and whether an approved layer exists before any map interpretation.
2. **Regional view:** User can inspect the map only if an approved boundary and quality-checked layer exist; otherwise the map holds a readable no-data state.
3. **Observation details:** User checks source ID, acquisition/observation dates, unit, spatial/temporal coverage, quality flags, processing version, and missingness.
4. **Context and limits:** User sees groundwater/rainfall/geology context only as separately sourced records, with compatibility status. A clear boundary prevents a deformation observation from being represented as a groundwater conclusion.
5. **Share/review:** User can export or share a source-and-limit summary for expert review; no alert is produced.

## Design changes from Week 1

| Change | Why it improves the flow |
|---|---|
| Status gate precedes map use | Prevents a map-shaped surface from implying data availability. |
| “Observation → context → interpretation boundary” sequence | Separates measured evidence from exploratory explanation. |
| Dedicated coverage/missingness and quality fields | Makes no-data and uncertainty actionable rather than hidden in a disclaimer. |
| Review/share step, not an alert CTA | Fits the current unvalidated evidence state. |
| Status labels paired with text | Supports comprehension without reliance on colour. |

## Acceptance and limitations

This flow supports inspection and review of documented regional research evidence. It does not authorize irrigation decisions, individual well recommendations, risk scoring, prediction, or operational warnings. Pilot selection, verified layers, user feedback, and accessibility testing remain dependencies.

See [refined wireframe SVG](AQS-W02-AP-04-refined-dashboard-wireframe.svg).
