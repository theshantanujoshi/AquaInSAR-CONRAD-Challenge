# AQS-W01-AP-04 — Design rationale, claim audit and completion checklist

**Owner:** AP (Angel) · **Reviewed artifact date:** 2026-12-10 · **Wireframe:** [SVG](AQS-W01-AP-03-dashboard-wireframe.svg)

## Design rationale

The wireframe prioritises a single regional overview and places status beside the map so absence is unmistakable. Source, observation date, units, quality, and uncertainty are first-screen fields because they must precede interpretation. Navigation separates overview, methods, sources, and limits. The reference layout can stack on a small screen: map/status, provenance, then guidance. Colour is never the only status signal.

## Claim audit

| Potentially misleading copy | Decision | Safe replacement used |
|---|---|---|
| “Detect groundwater depletion” | Removed | “Satellite-derived deformation observation” |
| “Well failure risk” | Removed | No well-level feature or prediction |
| “Early warning” | Removed | “Research dashboard” and evidence-status language |
| “Risk zone” | Removed | “Study area / map layer” |
| Unqualified map values | Not shown | Explicit unavailable state and no interpolation |

## Known limitations

- Pilot boundary, scenes, processing output, and reference data are not yet approved or available.
- This is a low-fidelity interface specification, not a runnable data dashboard or technical validation.
- Accessibility must be tested in implementation: keyboard use, reflow, semantic controls, contrast, and screen-reader labels.
- User preferences are assumptions pending interviews.

## Completion checklist

- [x] AQS-W01-AP-01: Scope, candidate-region context, user groups and decision limits documented.
- [x] AQS-W01-AP-02: Neutral guide, introduction, consent and privacy protocol prepared.
- [x] AQS-W01-AP-03: Dated wireframe includes map, navigation, provenance, dates, units, quality, uncertainty and missing-data state.
- [x] AQS-W01-AP-04: Unsupported prediction/warning claims removed; rationale and limits recorded.
- [ ] Human action: SJ review and pilot decision; update provisional labels only with approved evidence.

**PR review corrections, 2026-12-11:** Header text now uses explicit light CSS classes so the global dark text rule cannot hide navigation. Provenance guidance wraps within its panel. The scope distinguishes conditional C1 from an approved pilot. This remains a static wireframe, not a live dashboard.
