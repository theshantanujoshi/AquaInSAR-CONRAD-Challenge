# Evidence-Based Pilot Decision: Conditional Selection of Western Uttar Pradesh

**Ownership amendment (2026-12-16):** AV has left the team. SJ now owns C1-B, C1-E, and all outstanding geospatial actions attributed to AV in this dated decision. MF retains the groundwater and boundary responsibilities. See [the handover](../../docs/decisions/0003-repository-and-geospatial-handover.md). This amendment does not close a condition or approve the pilot.

**Task:** AQS-W02-SJ (subtasks AQS-W02-SJ-01 to AQS-W02-SJ-03)<br>
**Owner:** SJ — Project Lead / Technical Advisor<br>
**Version:** v1.0 (delivery draft)<br>
**Date:** 2026-12-03<br>
**Decision gate:** 2026-12-06<br>
**Status:** In Review — conditional selection; conditions C1-A to C1-E open<br>
**Decision ID:** AQ-01-2026-12-03<br>
**Related:** [ADR-0002](../../docs/decisions/0002-conditional-pilot-selection.md) · [Official competition checklist](AQS-W02-SJ-official-checklist.md) · [W01 rubric](../week-01/AQS-W01-SJ-pilot-region-rubric.md) · [MF candidate matrix](../week-01/AQS-W01-MF-candidate-matrix-source-inventory.md)

## Decision summary

**Decision: Conditional select C1 — the rural, over-exploited assessment blocks of Baghpat, Shamli, and Muzaffarnagar districts in western Uttar Pradesh.**

This is **not** an unconditional pilot selection and **not** a validation result. At the 2026-12-03 evidence cut:

- MF's Week 1 candidate matrix supplies block-level groundwater-stress evidence and source coverage for four candidates.
- No AV Week 1 Sentinel-1 feasibility screen or Week 2 scene manifest is present in the repository, so Dimension 3 (Sentinel-1 / InSAR feasibility) is `U` for every candidate, not zero.
- No candidate has compiled station-level well metadata (counts, coordinates, datum, screen depth, aquifer, record length, missingness), so Dimension 2 is 1 for every candidate.
- No partner or external validation contact is confirmed.

C1 is the strongest candidate for the agricultural groundwater question because it has the clearest rural, block-level extraction pressure, an alluvial aquifer setting where compaction is plausible, and public CGWB/NAQUIM source coverage. It is conditionally selected because the missing conditions have named owners, specific evidence items, and a due date at the 2026-12-06 gate. If the conditions fail, the decision becomes **No-go / Defer**; the team does not automatically fall back to another candidate.

**No processing, comparison, dashboard layer, or competition claim may describe C1 as an approved pilot until the conditions below close and SJ records the gate result.**

---

## 1. Evidence basis and scoring method

### 1.1 Decision rule

The decision applies the [AQS-W01-SJ pilot-region rubric](../week-01/AQS-W01-SJ-pilot-region-rubric.md) v0.1 (2026-11-21). The rubric scores six dimensions on 0, 1, 2, 3, or `U` and sets these minimum gates for selection:

- Dimension 1 (documented groundwater stress) ≥ 2.
- Dimension 2 (reference-data coverage and quality) ≥ 2.
- Dimension 3 (Sentinel-1 / InSAR feasibility) ≥ 2.
- Dimension 4 (hydrogeology and deformation plausibility) ≥ 1.
- No `U` in Dimensions 1–5.
- At least one validation/partner contact or data-access route identified.
- No red flag applies.

A candidate may be **conditionally selected** only when the missing condition has a named owner, a specific evidence item, and a due date before the relevant gate. The rubric requires no weighted score for candidates that fail the gates; `U` is a gap, not zero. The weighted formula is therefore **not applied** here, because every candidate fails at least one gate.

### 1.2 Evidence used

| Evidence | Version / date | Use in this decision | Limitation |
|---|---|---|---|
| [W01 pilot-region rubric](../week-01/AQS-W01-SJ-pilot-region-rubric.md) | Draft v0.1, 2026-11-21 | Dimensions, anchors, gates, conditional-selection rule, decision template | Still marked In Review at the 2026-11-29 gate; used as the recorded decision rule for this draft |
| [MF candidate matrix and source inventory](../week-01/AQS-W01-MF-candidate-matrix-source-inventory.md) | v1.0, 2026-11-26 | Candidate descriptions, block-level extraction numbers, source inventory (S1–S22), gaps | Screening inventory; no station-level well extraction, no scene query, no partner contact |
| [Research dossier: UP groundwater and published subsidence](../../docs/research/README.md) | Snapshot 2026-11-26 | Context and claim boundaries for published Lucknow/Varanasi/Delhi-NCR studies | Literature/context only; not candidate-specific validation |
| [Official Conrad 2026–27 sources](AQS-W02-SJ-official-checklist.md) | Retrieved 2026-12-03 | Competition checklist, cutoff, required package, rules | Portal remains the submission authority |
| AV Week 1 feasibility screen | **Not present in the repository on 2026-12-03** | Dimension 3 remains `U` | Do not infer archive availability or coherence from a portal landing page |
| AP Week 1 discovery guide / Week 2 interviews | **Not present in the repository on 2026-12-03** | Dimension 6 is scored 1, not higher | Do not invent user demand or decision evidence |

### 1.3 What this decision does not do

- It does not convert CGWB extraction categories into a measured water-level trend.
- It does not convert a published urban study (Lucknow, Varanasi, Delhi-NCR) into evidence for a rural C1 block.
- It does not treat source availability as proof of groundwater stress or of InSAR feasibility.
- It does not impute `U` as zero or compute a ranking that hides a missing gate.
- It does not authorize a risk model, forecast, well-failure warning, or operational alert.

---

## 2. Candidate comparison against the rubric

### 2.1 Scorecard

Scores are **0–3 or `U`**. Raw scores are shown; the weighted score is deliberately omitted for gate failures. Justifications follow in §2.2.

| Dimension (weight) | C1 — Western UP sugarcane / intensive-irrigation belt | C2 — Delhi–NCR UP rural fringe | C3 — Central UP alluvial agricultural belt | C4 — Bundelkhand hard-rock contrast |
|---|---|---|---|---|
| D1 — Documented groundwater stress (25%) | **2** | **2** | **1** | **2** |
| D2 — Reference-data coverage and quality (20%) | **1** | **1** | **1** | **1** |
| D3 — Sentinel-1 / InSAR feasibility (20%) | **`U`** | **`U`** | **`U`** | **`U`** |
| D4 — Hydrogeology and deformation plausibility (15%) | **2** | **2** | **2** | **1** |
| D5 — Validation and partner access (10%) | **1** | **1** | **1** | **`U`** |
| D6 — User and decision relevance (10%) | **1** | **1** | **1** | **1** |
| **Gate result** | **Conditional candidate** — D2 and D3 fail; D1/D4 pass; D5 route identified but unconfirmed | **Fail** — D2 and D3 fail; urban confounders weaken the agricultural question | **Fail** — D1, D2, and D3 fail | **Fail** — D2 and D3 fail; D5 is `U`; D4 is weak |
| **Weighted score** | Not computed — gate failure | Not computed — gate failure | Not computed — gate failure | Not computed — gate failure |

### 2.2 Score justifications

#### C1 — Western UP sugarcane / intensive-irrigation belt

*Screening area: rural blocks of Meerut, Muzaffarnagar, Shamli, Baghpat, and Saharanpur. Urban municipal units are excluded from the agricultural question.*

- **D1 = 2.** CGWB 2024 reports a block-level **stage of groundwater extraction** above 100% in several rural assessment units: Baghpat — Binauli 116.21%, Khekra 108.37%, Pilana 125.95%; Shamli — Shamli 124.84%, Unn 103.48%; Muzaffarnagar — Bhaghara 111.38%; Saharanpur — 4 of 11 blocks over-exploited; Meerut — Kharkhoda 91.19% and Machhra 90.47% critical. The CGWB 2023–24 yearbook supplies seasonal water-level tables for the same region. This is quantitative, spatially resolved screening evidence, but it is **not a water-level trend**, the block geometry is not yet assembled, and the two CGWB products are not fully independent. Score 2, not 3. Sources: [S1], [S3] in the MF matrix.
- **D2 = 1.** The CGWB yearbook provides statewide monitoring-well tables and four seasonal readings, but the candidate-level well count, coordinates, datum, screen depth, aquifer tapped, record length, and missingness have not been compiled. Access is public, so this is a documented gap (score 1), not `U`. Sources: [S3].
- **D3 = `U`.** No Sentinel-1 archive query, scene manifest, orbit/geometry record, or coherence test exists for C1 in the repository. Source [S10]/[S11] are portal landing pages, not evidence of candidate coverage. `U`, not zero.
- **D4 = 2.** CGWB NAQUIM reports for Muzaffarnagar (2017), Shamli (2023), Saharanpur (2022), and Baghpat (2024) describe Quaternary alluvium and unconfined-to-confined multilayer aquifers. Compaction is plausible, but no candidate-specific subsidence or compaction evidence was located. Score 2. Source: [S8].
- **D5 = 1.** Public CGWB/UP Ground Water Department records and the NAQUIM report authors are potential data-access/validation routes, but no contact, data-sharing term, or independent ground series is confirmed. Score 1. Sources: [S3], [S6], [S8].
- **D6 = 1.** Farmers, cooperatives, irrigation agencies, and groundwater agencies are hypothesized users, but no specific decision, channel, or demand evidence is recorded; AP's discovery work is not in the repository. Score 1.

#### C2 — Delhi–NCR UP rural fringe

*Screening area: rural blocks of Ghaziabad, Gautam Buddha Nagar, and Hapur/Mahamaya Nagar. Urban NCR units are contrast areas, not the agricultural test.*

- **D1 = 2.** CGWB 2024 reports strong block-level pressure: Gautam Buddha Nagar — Bisrakh 142.42% over-exploited, Jewar 96.95% critical; Ghaziabad — 4 of 5 assessment units over-exploited (city 246.58%); Hapur — Garh 98.70%, Hapur 96.98%, Simbholi 97.15% critical. Score 2. Source: [S1].
- **D2 = 1.** Same candidate-level well-metadata gap as C1; urban and rural wells are not separated. Source: [S3].
- **D3 = `U`.** No archive query or coherence test. `U`.
- **D4 = 2.** CGWB NCR/UP aquifer reports describe Quaternary alluvium, a shallow unconfined aquifer, and deeper semi-confined/confined groups. Compaction is plausible, but reports may be urban-biased. Score 2. Source: [S8].
- **D5 = 1.** Potential route via CGWB NCR report authors and the state agency; no contact confirmed. Score 1. Sources: [S6], [S8].
- **D6 = 1.** Urban/peri-urban users and decisions are plausible, but the agricultural decision is less clear and no user evidence is recorded. Score 1.

#### C3 — Central UP alluvial agricultural belt

*Screening area: Hardoi, Unnao, Kanpur Dehat, and rural Lucknow.*

- **D1 = 1.** CGWB 2024 reports Hardoi 19/19 blocks safe, Unnao 16/16 safe, and Lucknow 7/9 safe; stress is concentrated in urban Lucknow City (over-exploited 107.29%) and isolated units such as Malihabad (semi-critical 70.30%) and parts of Kanpur Dehat. The rural agricultural stress premise is weak, and “safe” does not mean no water-level decline. Score 1, not 2. Source: [S1].
- **D2 = 1.** Same candidate-level well-metadata gap. Source: [S3].
- **D3 = `U`.** No archive query or coherence test. `U`.
- **D4 = 2.** CGWB NAQUIM reports for Hardoi, Lucknow, Kanpur Nagar, and Unnao describe Gangetic alluvium; compaction is plausible. Score 2. Source: [S8].
- **D5 = 1.** Potential route via CGWB Lucknow/Hardoi report authors and the state agency; no contact confirmed. Score 1.
- **D6 = 1.** User relevance hypothesized; no decision or demand evidence. Score 1.

#### C4 — Bundelkhand hard-rock contrast

*Screening area: Jhansi and Lalitpur.*

- **D1 = 2.** CGWB 2024 reports Jhansi 4/8 blocks semi-critical (Babina 86.99%) and Lalitpur 6/6 semi-critical (81.18–86.10%); Bundelkhand water-crisis literature supplies scarcity context. This is quantitative and multi-source, but there are no over-exploited blocks and scarcity/drought is not the same claim as depletion. Score 2. Sources: [S1], [S22].
- **D2 = 1.** CGWB yearbook tables exist, but hard-rock well density is locally variable and metadata/missingness are not compiled. Score 1. Source: [S3].
- **D3 = `U`.** No candidate-specific InSAR/subsidence study or archive query was located. `U`.
- **D4 = 1.** Bundelkhand granite-gneiss with weathered/fractured zones (~10–40 m) and minor alluvium; low compressibility makes compaction less plausible, and no local subsidence evidence was located. Score 1. Source: [S8].
- **D5 = `U`.** No named validation partner or data-access route was found. `U`.
- **D6 = 1.** User relevance hypothesized; no decision or demand evidence. Score 1.

### 2.3 Gate evaluation

| Gate | C1 | C2 | C3 | C4 |
|---|---|---|---|---|
| D1 ≥ 2 | Pass (2) | Pass (2) | **Fail (1)** | Pass (2) |
| D2 ≥ 2 | **Fail (1)** | **Fail (1)** | **Fail (1)** | **Fail (1)** |
| D3 ≥ 2 | **Fail (`U`)** | **Fail (`U`)** | **Fail (`U`)** | **Fail (`U`)** |
| D4 ≥ 1 | Pass (2) | Pass (2) | Pass (2) | Pass (1) |
| No `U` in D1–D5 | **Fail (D3 `U`)** | **Fail (D3 `U`)** | **Fail (D3 `U`)** | **Fail (D3, D5 `U`)** |
| Validation/partner contact or data-access route identified | Public CGWB/UPGWD records and potential report authors named; **not confirmed** | Potential NCR authors/agency named; **not confirmed** | Potential Lucknow/Hardoi authors/agency named; **not confirmed** | **None identified** |
| Red flags | None established; crop coherence, urban edge, and scale mismatch remain open risks | Urban pumping/construction/imported-water confounders; urban studies do not validate rural UP | Urban Lucknow precedent does not transfer; rural stress premise weak | Hard-rock mechanism weak; no validation path |
| **Outcome** | **Conditional candidate** | **Not selected** | **Not selected** | **Not selected** |

### 2.4 Missing evidence separated from low scores

This table is the core of AQS-W02-SJ-01. `U` means the evidence was not available in this review; a low score means evidence exists but is weak or incomplete. They are not interchangeable.

| Candidate | Missing evidence (`U`) | Low scores (1) | Evidence that exists but is not yet extracted | What is **not** evidence of local stress or validation |
|---|---|---|---|---|
| C1 | D3 — no Sentinel-1 archive query, scene manifest, orbit/geometry record, or coherence test | D2 — station-level well metadata not compiled; D5 — no confirmed partner/data terms; D6 — no user decision/demand evidence | Well counts, coordinates, datum, screen depth, aquifer, record length, missingness, rainfall series, block geometry, access terms | CGWB extraction category alone; a downloadable dataset; a source portal; a Delhi/Lucknow study; a single map |
| C2 | D3 — same archive/coherence gap | D2, D5, D6 — same gaps as C1 | Rural-vs-urban well separation; NCR aquifer geometry; block boundary version | Delhi-NCR urban subsidence studies; city extraction rates; construction/imported-water signals |
| C3 | D3 — same archive/coherence gap | D1 — rural stress evidence weak; D2, D5, D6 — same gaps | Block-level trends, well metadata, rainfall series, rural/urban separation | “Safe” extraction category; urban Lucknow subsidence study; GRACE regional storage |
| C4 | D3 — same archive/coherence gap; D5 — no validation route | D2, D4, D6 — metadata, mechanism, and user gaps | Well density, fracture-zone geometry, local subsidence evidence, partner options | Bundelkhand water-crisis literature; semi-critical category alone; hard-rock water scarcity |

### 2.5 Why C1 over the alternatives

- **C1 vs C2.** Both have strong block-level extraction pressure and alluvial aquifers. C2 has the stronger published subsidence precedent, but that precedent is urban Delhi-NCR and mostly outside the rural UP agricultural question. C2 also has urban pumping, construction, and imported-water confounders at the rural fringe. C1 offers a cleaner rural agricultural test with multiple over-exploited blocks and fewer non-groundwater deformation confounders. The choice is not a claim that C1 has a published local subsidence signal; it does not.
- **C1 vs C3.** C3 has excellent alluvial mapping and a published Lucknow study, but most rural blocks are classified safe and the stress evidence is concentrated in urban Lucknow. It fails D1 and would test a weak stress premise.
- **C1 vs C4.** C4 is a useful hard-rock contrast but has low compressibility, no candidate-specific subsidence evidence, and no identified validation route. It fails D5 and is a poor first pilot for a compaction mechanism.

---

## 3. Decision record

### 3.1 Recorded decision

```text
Decision ID: AQ-01-2026-12-03
Candidates considered: C1, C2, C3, C4
Evidence versions:
  - W01 rubric v0.1 (2026-11-21)
  - MF candidate matrix v1.0 (2026-11-26)
  - Research dossier snapshot (2026-11-26)
  - Official Conrad sources (retrieved 2026-12-03)
Scores:
  C1: D1=2, D2=1, D3=U, D4=2, D5=1, D6=1, weighted=not computed (gate failure)
  C2: D1=2, D2=1, D3=U, D4=2, D5=1, D6=1, weighted=not computed (gate failure)
  C3: D1=1, D2=1, D3=U, D4=2, D5=1, D6=1, weighted=not computed (gate failure)
  C4: D1=2, D2=1, D3=U, D4=1, D5=U, D6=1, weighted=not computed (gate failure)
Gate failures / unknowns:
  - All candidates: D2=1; D3=U.
  - C3: D1=1.
  - C4: D5=U; D4=1.
Decision: Conditional select C1
Selected candidate: C1 — rural over-exploited blocks of Baghpat, Shamli, and Muzaffarnagar
Conditions: C1-A to C1-E (see §3.3); C1-F records rubric adoption
Rejected alternatives: C2 (urban confounders), C3 (weak rural stress), C4 (mechanism/validation)
What would change the decision: failure of any condition; a conflicting groundwater trend; no coherent Sentinel-1 track; no accessible well records; a dominant non-groundwater deformation signal
Decision owner: SJ
Recorded: 2026-12-03
Team review: 2026-12-06 gate
```

### 3.2 Selected candidate and boundary

**Core pilot envelope (named assessment units):**

| District | Core blocks (CGWB 2024 over-exploited) | Evidence note |
|---|---|---|
| Baghpat | Binauli (116.21%), Khekra (108.37%), Pilana (125.95%) | Three of six blocks over-exploited |
| Shamli | Shamli (124.84%), Unn (103.48%) | Two of five blocks over-exploited; two additional critical blocks to be named |
| Muzaffarnagar | Bhaghara (111.38%) | One over-exploited block; three additional critical blocks to be named |

**Buffer / contrast envelope (not core until evidence closes):**

- Adjacent rural blocks in the same three districts, including critical blocks once names and boundaries are verified.
- Saharanpur rural blocks (4 of 11 over-exploited; block names to be extracted) and Meerut rural blocks (Kharkhoda 91.19%, Machhra 90.47% critical) may be added only after MF confirms block names and geometry.
- Urban municipal units — including Meerut City and other urban assessment units — are excluded from the agricultural analysis. They may be used only as a labeled contrast area if a separate decision records why.

**Boundary status:** The envelope is defined by **named assessment units, not a surveyed polygon**. MF must produce a versioned geometry and verify block/district names against the CGWB 2024 source. Until then, any map must label the boundary as a screening envelope, not a precise pilot boundary.

**Provisional CRS:** EPSG:4326 for exchange and EPSG:32643 (UTM zone 43N) for analysis, pending AC's contract v1. Western UP spans the 78°E zone edge, so the final analysis CRS must be checked against the actual boundary; do not assume.

**Provisional study period:** The longest common window supported by Sentinel-1 SLCs, station-level groundwater records, and rainfall data, provisionally **2017-01-01 to 2026-12-31** and never shorter than 24 months. AV and MF must confirm the window; no analysis outside it.

### 3.3 Conditions for conditional selection

All conditions are due at the **2026-12-06** pilot-decision gate. They are designed to be falsifiable: each names the evidence that would fail the condition. The D2 and D3 thresholds below are the W01 rubric's score-2 anchors, not new thresholds invented for this decision.

| ID | Gate / dimension | Condition | Owner | Evidence required | Due | If it fails |
|---|---|---|---|---|---|---|
| C1-A | D2 ≥ 2 | Compile station-level reference records for the core envelope: well count, coordinates, CRS, datum, well type, screen depth, aquifer tapped, record length, sampling frequency, missingness, and rainfall series. Minimum for score 2: at least 3 wells with at least 10 years of record and moderate missingness, with datum mostly documented. | MF | Versioned reference-data manifest and data-quality note; source IDs; coverage table | 2026-12-06 | D2 remains 1; C1 does not pass the gate; decision becomes No-go/Defer |
| C1-B | D3 ≥ 2 | Query the Sentinel-1 SLC archive for the C1 envelope and run a real-pair coherence test. Record track/relative orbit, direction, acquisition dates, polarization, look geometry, and processing path. Minimum for score 2: at least 24 acquisitions on one track over at least 24 months with moderate expected coherence and manageable geometry; the rubric still requires a real-scene coherence test. | AV | Scene manifest, query method/date, orbit/geometry table, coherence test figure or statistics | 2026-12-06 | D3 remains `U`; C1 does not pass the gate; decision becomes No-go/Defer |
| C1-C | D5 / validation path | Identify at least one validation or data-access route: a named external contact with a realistic scope, or documented public station-level access and terms. If no independent validation is available, record that the project will make **no validation claim** and limit the output to an exploratory association. | SJ with MF | Contact log or data-access note with terms, scope, and limits | 2026-12-06 | No validation claim may be made; if no data-access route exists, decision becomes No-go |
| C1-D | Boundary | Produce a versioned geometry for the core blocks and buffer; verify block/district names and urban exclusions against the CGWB 2024 source. | MF | GeoPackage/GeoJSON with CRS, version, source, and a name-matching table | 2026-12-06 | Boundary remains a screening envelope; no block-level comparison or map may be presented as final |
| C1-E | Study period | Confirm the longest common SLC/well/rainfall window and record its start/end, gaps, and minimum length. | AV with MF | Coverage table and decision note | 2026-12-06 | No time-series comparison; only a documented feasibility result |
| C1-F | Governance | Record the W01 rubric v0.1 as the decision rule used here, with any review changes and their rationale. | SJ | W01 gate note in the rubric or decision log | 2026-12-06 | Decision remains provisional; no scope expansion |

**Closure rule:** C1-A through C1-E must all close for C1 to become an approved pilot. C1-F is a governance condition and does not substitute for missing evidence. Partial closure does not authorize processing beyond a feasibility test. If any of C1-A to C1-E fails, SJ records **No-go / Defer** and the team either (a) presents the documented feasibility gap, or (b) re-runs the rubric only after new evidence is obtained. There is no automatic fallback to C2, C3, or C4.

### 3.4 Rejected alternatives

| Alternative | Why it was not selected | What could reopen it |
|---|---|---|
| C2 — Delhi–NCR UP rural fringe | Strong block-level pressure and published subsidence precedent, but the precedent is urban and mostly outside UP; urban pumping, construction, and imported water confound deformation; rural well records are not separated from urban records | A rural-only boundary with separated well records, a credible confounder-control design, and archive/coherence evidence |
| C3 — Central UP alluvial belt | Data-rich alluvium, but most rural blocks are classified safe; stress evidence is concentrated in urban Lucknow; “safe” is not a trend but it weakens the D1 premise | Block-level water-level trend evidence showing rural stress, not just urban Lucknow |
| C4 — Bundelkhand hard-rock contrast | Low-compressibility hard rock makes compaction less plausible; no candidate-specific subsidence evidence; no validation route; D5 is `U` | Local subsidence/compaction evidence, a confirmed validation partner, and a testable mechanism |
| Unconditional selection of C1 | Not justified: D2 and D3 fail, and no partner is confirmed | Closure of C1-A to C1-E with the required evidence |
| No-go for the whole project | Premature: C1 has a credible evidence path and the rubric explicitly allows conditional selection with owned, dated conditions | Failure of C1-A to C1-E, which would convert this to No-go/Defer |

### 3.5 Uncertainty and what would change the decision

**Known uncertainty:**

- Block names and boundaries are transcribed from a PDF assessment; they are not yet a versioned geometry, and assessment units may not match administrative blocks.
- The CGWB extraction stage is an assessment ratio, not a measured water-level trend; it can be high while water levels are stable or recovering.
- No Sentinel-1 archive count, orbit geometry, or coherence result exists for C1. C-band coherence over cropland is a material risk.
- Station-level well density, record length, datum, screen depth, aquifer, and missingness are unknown.
- No partner, data-sharing term, or independent ground series is confirmed.
- Rainfall is available at district scale, not block scale; spatial mismatch is likely.
- CGWB seasonal readings (four per year) and satellite acquisition dates will not align exactly; temporal matching rules are not set.
- Urban/industrial edges, construction, tectonics, soil moisture, irrigation, and atmospheric/processing artefacts may confound deformation.
- Published UP subsidence studies are urban/riverfront; they support method plausibility, not C1 validation.

**What would change the decision:**

- C1-A fails: fewer than 3 wells with 10 years of record, high missingness, or undocumented datum/aquifer.
- C1-B fails: no consistent track, fewer than 24 acquisitions over 24 months, severe seasonal decorrelation, or unmanageable geometry.
- C1-C fails: no data-access route or no honest way to state the validation limit.
- A credible source shows the C1 blocks are not stressed or are recovering.
- A dominant non-groundwater deformation signal is documented in the core envelope.
- A different candidate closes all gates with stronger evidence before 2026-12-06; SJ would record a superseding decision rather than silently switching.

### 3.6 Sign-off and review

| Role | Name | Responsibility | Status |
|---|---|---|---|
| Decision owner | SJ — Shantanu Joshi | Records the decision, conditions, and gate outcome | Recorded 2026-12-03 |
| Groundwater evidence | MF — Maryam Fatima | C1-A, C1-D, C1-C support | Pending 2026-12-06 |
| Sentinel-1 evidence | AV — Aditya Vikram Singh | C1-B, C1-E | Pending 2026-12-06 |
| Analysis contract | AC — Aishwarya | CRS, fields, matching rules after pilot approval | Informed; W02 contract pending |
| Product/user evidence | AP — Angel | D6 evidence and user-flow implications | Informed; W02 interviews pending |
| Gate review | SJ with MF and AV | Confirm closure or record No-go/Defer | 2026-12-06 |

This is a recorded conditional decision, not a claim that the pilot is validated. The signature of record is the decision ID and the gate note dated 2026-12-06.

---

## 4. Research question and scope for C1

### 4.1 Research question

**Primary question:**

> In the rural, over-exploited alluvial assessment blocks of Baghpat, Shamli, and Muzaffarnagar districts in western Uttar Pradesh, during the longest common Sentinel-1 and groundwater-record window (provisionally 2017–2026), is there a spatially and temporally consistent association between Sentinel-1 line-of-sight surface deformation and measured groundwater-level change after accounting for rainfall seasonality, aquifer geology, and observation quality — and is that association strong and coherent enough to support a regional, non-predictive groundwater-stress indicator?

**Sub-questions:**

1. **Feasibility:** Are there enough coherent agricultural pixels on a consistent Sentinel-1 track to estimate deformation at block or well-cluster scale?
2. **Reference data:** Are there station-level groundwater records with sufficient length, density, metadata, and spatial overlap to compare with the deformation grid?
3. **Association:** Does deformation covary with groundwater level after seasonal and rainfall adjustment, and at what lag? Report coverage, missingness, and uncertainty before interpreting.
4. **Alternatives:** Are compaction from other causes, construction, tectonics, soil moisture, irrigation, atmosphere, or processing artefacts plausible explanations for the observed signal?
5. **Decision value:** What can be shown honestly by 2027-01-07, and what remains a feasibility gap rather than a validated capability?

### 4.2 Scope

| Element | In scope | Out of scope |
|---|---|---|
| Geography | Core blocks in Baghpat, Shamli, and Muzaffarnagar; adjacent rural buffer where evidence supports it | Statewide UP; urban municipal units as the agricultural test; other states |
| Period | Longest common SLC/well/rainfall window, provisionally 2017-01-01 to 2026-12-31; minimum 24 months | Multi-decade trend claims; forecast horizons; periods without compatible records |
| Unit of analysis | Assessment block, well cluster, and a sensitivity grid (e.g., 1 km) where data permit | Individual well-failure prediction; parcel-level advice; city-level subsidence mapping |
| Deformation | Sentinel-1 line-of-sight displacement/time series with coherence and quality masks; vertical conversion only if the method supports it and is documented | Treating LOS rate as vertical subsidence without decomposition; inferring water levels from InSAR |
| Ground reference | CGWB/UPGWD depth-to-water records, rainfall, aquifer/geology context, and documented metadata | Assuming a well record represents a block; using a district aggregate as a well measurement; GRACE as local validation |
| Analysis | Descriptive comparison, seasonal/rainfall adjustment, coverage and missingness reporting, uncertainty, confounder review | Complex ML, risk classification, forecasting, false-positive/negative rates, or warning lead time without labels and sample size |
| Product | A provenance/uncertainty-aware dashboard layer showing dates, units, quality, and no-data states | Operational alerts, individual well warnings, or a validated risk score |
| Claims | Planned, Observed, Associated, and a documented feasibility/no-go result | Validated or Predicted claims without independent evaluation |

### 4.3 What the project will not claim

The project will **not** claim, in the dashboard, brief, video, website, or Q&A:

1. That it predicts or warns of individual well failure, “groundwater collapse,” or a specific community's water shortage.
2. That observed deformation is caused by groundwater extraction, even where the two co-vary. Correlation is not causation.
3. That InSAR measures groundwater level, groundwater storage, or aquifer depletion directly.
4. That a CGWB extraction category, stage of extraction, or “over-exploited” label is a measured water-level trend.
5. That a published Lucknow, Varanasi, or Delhi-NCR result validates C1 or transfers to C1's rural blocks.
6. That the project has validated accuracy, false-positive/false-negative rates, or warning lead time. Those require labels, sample size, and an evaluation design that do not yet exist.
7. That the output is an operational alert service or a state/district-wide subsidence map.
8. That a null, negative, or inconclusive result is a failure; it is a legitimate scientific outcome and may be the most honest deliverable.
9. That NISAR or another sensor provides a multi-year validated trend for this pilot today.

### 4.4 Success and failure criteria

**Minimum acceptable deliverable by 2027-01-07:**

- A documented pilot decision with conditions and gate outcome.
- A reference-data package and data-quality note for C1, or a documented access failure.
- A Sentinel-1 scene manifest and coherence/feasibility result, or a documented no-go.
- A reproducible processing setup or a clear statement that processing could not be completed.
- A dashboard/prototype that labels sources, dates, units, quality, uncertainty, and unavailable states honestly.

**Preferred deliverable:**

- A reproducible deformation estimate for at least one consistent track and period.
- An exploratory comparison with groundwater/rainfall records that reports coverage, missingness, matching rules, and uncertainty.
- A clear statement of whether the association is supportive, weak, or absent.

**Stretch (only if evidence supports it):**

- A simple, transparent regional indicator with sensitivity analysis.
- No ML/forecast unless labels, sample size, and evaluation design are adequate; if not, record “no model justified.”

**Failure / no-go triggers:**

- No consistent Sentinel-1 track or usable coherence in the core envelope.
- Fewer than 3 wells with 10 years of record, or inaccessible/undocumented well data.
- No honest validation path or data-access route.
- A dominant non-groundwater deformation signal that cannot be separated.
- Any condition C1-A to C1-E fails at the 2026-12-06 gate.

### 4.5 How this scope feeds Week 3

- **MF (AQS-W03-MF):** clean and align C1 reference records; write the hydrogeology note; preserve raw sources.
- **AV (AQS-W03-AV):** process a representative scene pair/subset; produce a georeferenced preliminary product or a documented feasibility failure.
- **AC (AQS-W03-AC):** implement the join with explicit spatial/temporal rules; report coverage and missingness; no risk prediction.
- **AP (AQS-W03-AP):** build the dashboard shell with provenance, uncertainty, and unavailable states.
- **SJ (AQS-W03-SJ):** hold the feasibility gate, record blockers, and reduce scope if the evidence does not support the preferred deliverable.

No Week 3 work may silently widen the boundary, period, or claim beyond this scope. A scope change requires a recorded SJ decision.

---

## 5. Traceability

| Subtask | Evidence in this deliverable | Status |
|---|---|---|
| AQS-W02-SJ-01 — compare candidate evidence against the W01 rubric; separate missing evidence from low scores | §2 scorecard, justifications, gate evaluation, missing-vs-low table | Drafted 2026-12-03 |
| AQS-W02-SJ-02 — select the pilot or record a no-go/conditional decision; document rejected alternatives and uncertainty | §3 decision record, boundary, conditions, rejected alternatives, uncertainty | Conditional selection recorded 2026-12-03; gate 2026-12-06 |
| AQS-W02-SJ-03 — research question and scope, including what the project will not claim | §4 research question, scope table, claim boundary, success/failure criteria | Drafted 2026-12-03 |
| AQS-W02-SJ-04 — official checklist, cutoff, owner map, saved source | [AQS-W02-SJ-official-checklist.md](AQS-W02-SJ-official-checklist.md) and [sources/](sources/README.md) | Drafted 2026-12-03 |

### Open actions

| Action | Owner | Due | Evidence |
|---|---|---|---|
| Close C1-A (well metadata and coverage) | MF | 2026-12-06 | Reference-data manifest and quality note |
| Close C1-B (archive query and coherence test) | AV | 2026-12-06 | Scene manifest and coherence result |
| Close C1-C (validation/data-access route) | SJ with MF | 2026-12-06 | Contact/data-access note |
| Close C1-D (versioned boundary) | MF | 2026-12-06 | GeoPackage/GeoJSON and name-match table |
| Close C1-E (common study period) | AV with MF | 2026-12-06 | Coverage table |
| Record C1-F (rubric adoption) | SJ | 2026-12-06 | Gate note |
| Confirm portal category, payment, and cutoff | SJ | 2026-12-06 for category; before submission for payment | Portal screenshot/receipt; checklist |
| Re-check official pages | SJ | 2027-01-04 | Updated checklist |

## Sources

- [AQS-W01-SJ pilot-region rubric](../week-01/AQS-W01-SJ-pilot-region-rubric.md), v0.1, 2026-11-21.
- [AQS-W01-MF candidate matrix and source inventory](../week-01/AQS-W01-MF-candidate-matrix-source-inventory.md), v1.0, 2026-11-26; source IDs [S1]–[S22] as cited above.
- [Research dossier](../../docs/research/README.md) and [source register](../../docs/research/source-register.md), snapshot 2026-11-26.
- [Conrad Challenge 2026–27 Student Guide](https://conrad.spacecenter.org/wp-content/uploads/2026/08/2026-2027-Conrad-Challenge-Student-Guide-Official.pdf), retrieved and preserved 2026-12-03.
- [Conrad Innovation Stage](https://conrad.spacecenter.org/the-challenge/innovation-stage/), retrieved 2026-12-03.
- [Conrad Rules and Regulations](https://conrad.spacecenter.org/the-challenge/rules-and-regulations/), retrieved 2026-12-03.
- [Conrad Terms and Conditions](https://conrad.spacecenter.org/about-the-challenge/terms-and-conditions/), retrieved 2026-12-03.
- [Conrad Challenge Award Force portal](https://conradchallenge.awardsplatform.com/), not accessed in this session; submission authority.

**End state:** This document records a conditional, evidence-gated pilot decision. It does not establish groundwater stress, InSAR feasibility, a deformation result, validation, or an operational capability. C1 becomes an approved pilot only if C1-A to C1-E close at the 2026-12-06 gate.
