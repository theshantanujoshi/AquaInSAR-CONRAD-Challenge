# AquaInSAR

**AquaInSAR investigates groundwater stress by measuring ground deformation from satellite radar and comparing it with groundwater and environmental records.** It is a Conrad Challenge concept from team **The Oopsies**, in the Aerospace & Aviation category.

The core scientific question is whether satellite-derived deformation is a useful regional indicator of groundwater stress in a selected agricultural area of Uttar Pradesh. Subsidence is indirect and can have several causes; AquaInSAR does not yet have validated measurements, an approved pilot, or an operational prediction service.

## Project status

The repository contains a **conditional** C1 pilot decision, an official competition checklist, MF's district-level reference-data package, AC's W01/W02 contract and CSV validation tools, and AP's discovery materials and static wireframes. The C1 candidate covers rural over-exploited blocks in Baghpat, Shamli, and Muzaffarnagar (western Uttar Pradesh); it remains unapproved because the December 6 conditions have no recorded closure. District aggregates do not supply station-level reference series or block geometry. No Sentinel-1 processing result, validated groundwater-stress model, or completed customer interviews are evidenced. Reviewed PRs preserve these limits; merging documentation or software does not close scientific gates.

## District survey explorer

The [historical model study](software/historical_model/README.md) extends the atlas with 2004–24 district monitoring data, a trained seasonal model and held-out comparisons against carry-forward.

Open the [offline atlas](website/index.html) from a local checkout to explore the 2023?24 CGWB survey distributions and compare two estimates for January 2024. The [model guide](software/district_baseline/README.md) explains the target, chronological evaluation and rebuild command. The atlas is a research prototype for team review.

## Documentation

- [Project charter](docs/project-charter.md) — concept, scope, users, milestones, and current evidence status.
- [Team and ownership](docs/team-and-ownership.md) — confirmed owners, role boundaries, and task-tracking rules.
- [Research and validation](docs/research-and-validation.md) — hypothesis, proposed method, caveats, and evidence requirements.
- [Data contract](docs/data-contract.md) — shared data requirements and decisions still to be made.
- [Evidence-first scope decision](docs/decisions/0001-evidence-first-claims.md) — why deformation and groundwater risk must be reported separately.
- [Conditional pilot selection](docs/decisions/0002-conditional-pilot-selection.md) — why C1 was conditionally selected and what must close before approval.
- [Open questions](docs/open-questions.md) — unresolved decisions and their planned review gates.
- [Conditional pilot decision](deliverables/week-02/AQS-W02-SJ-pilot-decision.md) — evidence comparison, conditional selection, scope, and claim boundary for C1.
- [Official competition checklist](deliverables/week-02/AQS-W02-SJ-official-checklist.md) — verified cutoff, required package, rules, and owner map.
- [MF reference-data package](deliverables/week-02/AQS-W02-MF-reference-data-package.md) — district aggregates, source manifest, coverage and quality gaps.
- [AC Week 2 contract and ingest checks](AquaInSAR_W2/README.md) — runnable CSV checks and synthetic sample report, with provisional scientific conventions.
- [AP discovery preparation and evidence gaps](deliverables/week-02/ap/AQS-W02-AP-completion-checklist.md) — recruitment materials, static wireframe, and outstanding interviews.
- [Weekly deliverables plan](tasks/plan.md) — 35 owner-specific deliverables through January 7, 2027.
- [Weekly task breakdown](tasks/weekly-breakdown.md) — 140 actionable subtasks grouped by week, owner, and parent deliverable.
- [Notion subtask import CSV](tasks/weekly-subtasks.csv) — one row per actionable subtask.
- [Weekly task checklist](tasks/todo.md) — status checklist for those deliverables.

## Start here

Review the project charter, ownership map, and the [conditional pilot decision](deliverables/week-02/AQS-W02-SJ-pilot-decision.md), then use the weekly task checklist. Run instructions for the software validators are in the [W01](AquaInSAR_W1/README.md) and [W02](AquaInSAR_W2/README.md) package READMEs. These tools check data structure and quality; they do not perform InSAR processing or establish scientific validity.

## Competition and evidence integrity

The tagline in the original project description is “Predict groundwater collapse from orbit before wells run dry.” Treat it as an aspiration, not a verified capability. Any competition or product claim must be backed by the actual data, method, validation, and uncertainty available at the time. Follow the competition's current rules for originality, intellectual property, and AI disclosure.

## License

See [LICENSE](LICENSE).
