# Demo walkthrough and coach review

Desk walkthrough conducted 16 December using the repository evidence. Use this outline for the feasibility demo. The student team owns the language, visuals and production of its competition submission.

| Elapsed time | Student lead | Show and explain | Review result |
|---|---|---|---|
| 0:00–0:40 | AP | Introduce the regional research question and explain why the candidate pilot was deferred. | The W3 disposition supports feasibility as the scope. |
| 0:40–1:35 | MF | Open the groundwater table, filter to Shamli, and read the four dated well counts. Explain the missing rainfall entry. | Verified 1, 1, 2 and 2 from the [groundwater CSV](../week-02/data/AQS-W02-MF-groundwater-level-summary.v1.0.0.csv). |
| 1:35–2:45 | AC | From the repository root run `python scripts/check_project.py`. Point to package QA, then open the synthetic batch report and identify a rejected record. | Both contract checks and 107 tests passed. Reference package returned 45 passes and two warnings. The saved [report](../../software/AquaInSAR_W2/reports/W2_Ingest_Sample_Report.json) has `synthetic=true` and aggregate `FAIL` as expected for the invalid fixture. |
| 2:45–3:40 | AP | Open the [dashboard wireframe](../week-02/ap/AQS-W02-AP-04-refined-dashboard-wireframe.svg). Explain what its proposed user would see when data are unavailable. | SVG parsed successfully. Keep the display labelled as a design and describe user demand as an open question. |
| 3:40–4:00 | MF / AP | Identify the missing measurements and the user decision that still needs testing. | The [claim matrix](../week-04/AQS-W04-SJ-claim-review.md) sets the limits for the close. |

SJ's desk review releases this outline for rehearsal. Durations are targets. The actual recording, student wording and public links require a final review. The [requirement-by-requirement check](../week-07/AQS-W07-SJ-readiness.md) identifies which evidence belongs in each competition component.
