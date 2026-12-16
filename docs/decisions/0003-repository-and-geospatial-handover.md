# Repository structure and geospatial ownership handover

- Date: 2026-12-16
- Status: Accepted, following SJ's instruction
- Scope: repository organization and outstanding ownership; scientific gates remain open

## Decision

AV is no longer on the team. SJ owns all outstanding Sentinel-1 acquisition,
InSAR processing, feasibility checks, deformation products, quality assessment,
reproducibility, and geospatial integration work previously assigned to AV.
This includes the geospatial evidence for C1-B and C1-E, plus collaboration
with MF on boundary, reference-data, and common-period decisions.

The seven `AQS-W01-AV` through `AQS-W07-AV` deliverables and their 28 subtasks
retain their identifiers. Renaming them to `-SJ` would collide with the existing
project-lead tasks and break external tracker references. Their owner fields,
dependency descriptions, and current responsibility map now point to SJ.
Dates and statuses are preserved; this transfer does not close any pilot gate.

## Repository organization

- `software/`: runnable W1 and W2 contract/ingest packages, with their tests,
  contracts, reports, and historical logs kept together.
- `planning/`: deliverables plan, task checklist, subtask breakdown, and CSV import.
- `docs/`: current project guidance, scientific approach, research, and decisions.
- `deliverables/`: dated evidence bundles, including reference data, manifests,
  preserved sources, and product wireframes.
- `scripts/`: repository-wide verification.

The old root paths `AquaInSAR_W1/`, `AquaInSAR_W2/`, and `tasks/` are replaced by
`software/AquaInSAR_W1/`, `software/AquaInSAR_W2/`, and `planning/` respectively.
Python module names and CLI behavior are unchanged. Documentation links,
run commands, and CI use the new paths. Historical logs retain recorded commands.

## Evidence and review

Dated deliverables and contract snapshots retain their historical ownership
references. The current ownership map supersedes those assignments. Source
extracts, dataset bytes, hashes, scientific conventions, and observed results
are not changed by this reorganization.

SJ should first record the overdue pilot gate disposition and address the missing
scene/coherence evidence. MF supplies station-level records and boundary evidence;
AC handles contract and analysis integration; AP handles product and discovery.
When SJ produces geospatial artifacts, record MF/AC review within their domains
separately from SJ's project decision. Do not describe that as independent validation.

## Verification

From the repository root, run `python scripts/check_project.py` to execute all
three test suites, both contract checks, reference-package verification, local
Markdown link checks, and ownership/tracker consistency checks.
