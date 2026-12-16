# Week 3 Feasibility Gate and Demonstration Scope

**Task:** AQS-W03-SJ · **Owner:** SJ — Project Lead / Technical Advisor<br>
**Prepared:** 2026-12-11 · **Version:** v1.0 (delivery draft)<br>
**Evidence cut:** repository at `c7a0c19`, inspected 2026-12-11<br>
**Scheduled gate / parent deadline:** 2026-12-13<br>
**Status:** In Review — repository evidence review prepared; SJ sign-off not recorded<br>
**Decision record:** `AQ-01-2026-12-11` (proposed follow-up to `AQ-01-2026-12-03`)<br>
**Companion:** [Blocker and recovery log](AQS-W03-SJ-blocker-actions.md)

## 1. Gate outcome

**Recommendation: No-go / Defer approval of the C1 measured pilot; proceed with a reduced, evidence-linked feasibility demonstration.** The December 6 closing evidence for C1-A to C1-E is not present. The conditional selection is not renewed by elapsed time. This is an evidence-readiness decision, not a finding that C1 has no deformation or that Sentinel-1 cannot work there.

Keep C1 (rural blocks of Baghpat, Shamli, and Muzaffarnagar) as the candidate for recovery work, not an approved pilot. Do not switch automatically to C2–C4. Until SJ records a reviewed reopening decision, prepare the reduced demonstration described below and exclude measured-pilot and predictive claims.

This document is an asynchronous repository review, not minutes of a meeting. No attendance, owner concurrence, external work, or December 6 meeting outcome was supplied or inferred. The December 13 gate remains scheduled; this package supplies the decision and actions for SJ's review. The historical [Week 2 decision](../week-02/AQS-W02-SJ-pilot-decision.md) and [ADR-0002](../../docs/decisions/0002-conditional-pilot-selection.md) remain the record of the earlier conditional choice.

## 2. Inputs reviewed and missing evidence

The review covers the tracked-file inventory and the available artifacts below. “Not present” means not evidenced in this repository at the evidence cut, not that an owner has done no work elsewhere. External submissions must be linked and reviewed before they change this gate.

| Required input / owner | Available evidence reviewed | Finding and gate consequence |
|---|---|---|
| MF W02 reference-data package | [W01 candidate matrix/source inventory](../week-01/AQS-W01-MF-candidate-matrix-source-inventory.md), v1.0, 2026-11-26; W02 decision §§1–3 | Screening evidence exists. No W02 station records, raw-data manifest, coverage/quality report, or versioned geometry is present. Source availability is not acquired reference data; C1-A/D/E cannot close. |
| AV W02 scene/setup manifest | W02 decision §§1–3; tracked-file inventory | No W01 archive screen, W02 scene IDs/download record, reproducible processing setup, real-pair run, or coherence result is present. C1-B/E cannot close. No access failure or physical infeasibility is established either. |
| AC W02 ingest checks | [W01 package](../../software/AquaInSAR_W1/README.md), [contract v0.9.0](../../software/AquaInSAR_W1/contracts/AquaInSAR_Data_Contract_v0.9.0.md), [comparison protocol](../../software/AquaInSAR_W1/protocols/AquaInSAR_Exploratory_Comparison_Protocol_v0.9.0.md), [historical QA](../../software/AquaInSAR_W1/reports/W1_QA_Report.md) | Draft contract, CSV validator, and prospective comparison methods exist. No W02 frozen contract or real-input ingest report is present. Project CRS, geometry, matching and canonical units remain unresolved. Software checks do not demonstrate a joined-data workflow. |
| AP W02 discovery findings | W02 decision §1.2; tracked-file inventory | No interview notes, consent-safe synthesis, outreach log, guide, wireframe, or runnable dashboard is present. Demand, usability, preferred channels and willingness to pay are untested. |
| SJ prior decision and requirements | [W01 rubric](../week-01/AQS-W01-SJ-pilot-region-rubric.md), [W02 decision](../week-02/AQS-W02-SJ-pilot-decision.md), [official checklist and preserved-source links](../week-02/AQS-W02-SJ-official-checklist.md) | Conditions and claim boundaries are explicit. No condition-closure or portal-confirmation record is present. Use the saved official cutoff; no new live verification is claimed. |

### Current software verification

On 2026-12-11, from the repository root:

```powershell
$env:PYTHONPATH = 'AquaInSAR_W1/src'
python -m aquainsar_w1.contract_tools check-contract --contract AquaInSAR_W1/contracts/AquaInSAR_Data_Contract_v0.9.0.json
python -m unittest discover -s AquaInSAR_W1/tests
```

Actual result: contract `PASS`, no issues; **58 tests passed**, exit 0. These are structural/software and documentation checks using test fixtures, not observations, scientific validation, or approval of contract v1. The historical QA report's 54-test count is not the current execution count.

## 3. Conditional-pilot gate assessment

| Condition | Evidence required by the W02 decision | Assessment at 2026-12-11 | Recovery |
|---|---|---|---|
| C1-A | At least 3 wells with 10 years of record and moderate missingness; station metadata/coverage sufficient for D2 ≥ 2 | Not evidenced; screening inventory cannot close it | B03-01 |
| C1-B | At least 24 SLC acquisitions on one track over 24 months, real-pair coherence and manageable geometry sufficient for D3 ≥ 2 | Not evidenced; D3 stays `U` | B03-02 |
| C1-C | Named validation contact or documented public data-access terms; otherwise explicit no-validation claim | No confirmed route/terms package in the repository; no validation claim permitted | B03-03 |
| C1-D | Versioned geometry, verified block/district names and urban exclusions | Named screening envelope only; not a frozen boundary | B03-01 |
| C1-E | Longest common SLC/well/rainfall window, minimum 24 months | No coverage intersection demonstrated | B03-04 |
| C1-F | SJ adoption of the W01 rubric | Used as the rule for this review; formal adoption not inferred | B03-07 |

Retain the W02 C1 screening scores **D1=2, D2=1, D3=U, D4=2, D5=1, D6=1** as historical scores, not newly measured results. No new evidence supports rescoring or a weighted ranking. D2 and D3 still do not satisfy selection gates. The December 6 evidence deadline has passed without a repository closure record; do not backdate closure or turn unknowns into zeroes. C2–C4 remain rejected alternatives for the reasons in W02; no new comparison supports selecting them.

## 4. What can credibly be demonstrated by January 7

The schedule below is a scope choice, not a promise that missing outputs already exist. The submission working cutoff remains **2027-01-07 23:59 CST (UTC−6)**, or **2027-01-08 11:29 IST**, from the saved official checklist; the portal still requires confirmation.

| Candidate feature | Current readiness | January 7 scope / release condition | Scientific or technical limit |
|---|---|---|---|
| Evidence-based candidate comparison and feasibility decision | Existing W01/W02 research and this gate are reviewable | Include with source dates, missing conditions and SJ-reviewed decision | Extraction categories are not water-level trends; literature from other areas does not validate C1. |
| Contract / data-quality demonstration | Runnable W01 validator, 58 passing tests | Include an explicitly labelled `SYNTHETIC_TEST` software demonstration | Fixture success establishes structure only. No real reference-data ingestion or scientific accuracy claim. |
| Provenance / uncertainty dashboard shell | Not delivered | Reduced-scope target for AP: runnable shell or dated capture with source/date/unit/quality/status fields and honest unavailable states | Label illustrative content throughout. No invented measurement layer or confirmed user demand. |
| Reference-data coverage / hydrogeology view | Source inventory only | Include actual coverage only after MF supplies versioned inputs and quality note; otherwise show evidence gaps | Preserve raw files and depth-to-water versus hydraulic-head distinctions; no block-wide trend from sparse wells. |
| C1 line-of-sight deformation layer | No manifest, run or quality output | Defer; reopen only after C1 conditions close and AV supplies a reproducible, georeferenced product with dates, geometry, units, reference and quality masks | Atmosphere, decorrelation, unwrapping, reference choice and alternative causes remain; LOS is not automatically vertical subsidence. |
| Satellite / groundwater / rainfall comparison | No real joined sample | Defer; require approved boundary/contract, compatible real inputs, fixed matching rules and coverage report before plots or associations | Report n, unmatched records, missingness, uncertainty and confounders. Association does not establish pumping causation. |
| Risk score, classification, forecast, accuracy or warning lead time | No labels, outcome definition, sample or evaluation | No-go for this delivery scope; any later proposal needs a new evidence and scope review | No individual well-failure prediction, operational alerts or validated performance. |
| SMS / WhatsApp flow | No prototype or discovery evidence | Optional illustrative prototype only after core shell; no external sending is authorized by this gate | Show sample status and uncertainty. User testimony cannot validate groundwater measurements. |

Minimum reduced demonstration: source-linked feasibility narrative, explicit missing-evidence/condition status, runnable contract-check demonstration, and AP's clearly labelled interface shell if delivered. If the shell is absent at the integration review, present documentation and the software check as such; do not call them a functional dashboard. A feasibility result is not a substitute for the [official submission components](../week-02/AQS-W02-SJ-official-checklist.md).

## 5. Dependency decisions and recovery gates

1. **Unblock parallel preparation:** MF prepares boundary and source coverage; AV may query the named C1 screening envelope if labelled provisional. Neither establishes an approved pilot. AP can build provenance/no-data states without waiting for research rasters. AC can demonstrate draft-schema validation with labelled fixtures while waiting for real inputs.
2. **Require a common handoff:** MF/AV supply exact input versions, CRS, units, dates/intervals, source/access terms and quality notes. AC records accepted/rejected inputs and freezes the real-data interface with AP before integration. The suggested EPSG codes and 2017–2026 interval from W02 remain proposals; do not include future observations after the actual retrieval date.
3. **December 13 gate:** SJ reviews this package and owner responses. Record accepted scope, evidence links, condition outcomes and unresolved actions. Missing evidence keeps the measured pilot deferred; a documented access failure is a valid feasibility deliverable, not closure of a scientific gate.
4. **December 20 scope freeze:** retain the reduced demonstration unless all C1 gates and relevant feature release conditions above have reviewed evidence. Do not lower the W01 thresholds to fit the calendar. Any reopening must have a dated SJ decision, source versions and downstream owner actions.
5. **December 27 integration review / January 3 end-to-end review:** verify the actual demo against the chosen scope and official checklist; remove unsupported layers and claims. **January 4:** SJ rechecks official requirements/portal. Preserve January 7 for final checks and submission.

Recovery owners, proposed handoff dates, acceptance evidence and fallback actions are in the [blocker log](AQS-W03-SJ-blocker-actions.md). Dates there are new recovery targets in Asia/Kolkata; they do not replace original task deadlines or imply owner agreement.

## 6. Subtask traceability and review record

| Subtask | Delivered evidence | Status |
|---|---|---|
| AQS-W03-SJ-01 | §2 repository input review; §3 missing-condition assessment | In Review; missing owner packages explicitly recorded |
| AQS-W03-SJ-02 | §4 feature decisions and scientific/technical limits | In Review |
| AQS-W03-SJ-03 | §5 dependency decisions; companion blocker log | In Review |
| AQS-W03-SJ-04 | §§1, 3–5 gate recommendation, reduced scope and recovery gates | In Review |

SJ review is not recorded. To close this task, SJ must date the review, record the chosen scope and condition outcomes, and accept or revise the owner/action dates. Missing inputs can support a reviewed No-go/Defer decision; they cannot be represented as reviewed measurements. Only then update the task and subtask statuses to Completed. No other owner's deliverable is completed by this review.
