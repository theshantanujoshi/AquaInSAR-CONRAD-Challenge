# Source Register

**Snapshot:** 2026-11-26. **W02 re-check:** 2026-12-03 for the official competition sources used in AQS-W02-SJ-04. Access dates are the date the source was retrieved or checked. A link that returned an error is recorded as unverified, not silently omitted.

## Official competition sources

| ID | Source | Publisher | URL | Access / status | Supports | Limitations |
|---|---|---|---|---|---|---|
| CON-01 | 2026–2027 Conrad Challenge Student Guide (PDF, 16 pages) | Conrad Challenge | <https://conrad.spacecenter.org/wp-content/uploads/2026/08/2026-2027-Conrad-Challenge-Student-Guide-Official.pdf> | Retrieved 2026-11-26; re-retrieved 2026-12-03; 1,518,785 bytes; SHA-256 `3d738f195ebb99ad41bdc3cb426e31cc6ca4a933198b61ba2cea5e8cb921e685`; saved in [`deliverables/week-02/sources/`](../../deliverables/week-02/sources/README.md) | Deadline, fee, required components, word limits, judging weights, category guidance | Extracted text may omit layout-only details; the registered portal governs. |
| CON-02 | Innovation Stage | Conrad Challenge | <https://conrad.spacecenter.org/the-challenge/innovation-stage/> | Retrieved 2026-11-26; re-retrieved 2026-12-03 and saved as HTML in [`deliverables/week-02/sources/`](../../deliverables/week-02/sources/README.md) | Timeline, financial-aid window, finalists date, Summit dates, submission components | Page can change; verify near submission. |
| CON-03 | Challenge overview | Conrad Challenge | <https://conrad.spacecenter.org/the-challenge/> | Retrieved 2026-11-26; re-checked 2026-12-03 | General timeline; shows January 8, conflicting with January 7 sources | January 7 is supported by the Student Guide, Innovation Stage page, and calendar; do not use January 8. Confirm the portal display. |
| CON-04 | Water Challenge | Conrad Challenge | <https://conrad.spacecenter.org/water-challenge/> | Retrieved 2026-11-26 | Water Challenge scope: safe/sustainable water, equity, efficiency, purity | Does not state whether AquaInSAR qualifies or whether a category change is allowed. |
| CON-05 | Aerospace and Aviation | Conrad Challenge | <https://conrad.spacecenter.org/aerospace-and-aviation/> | Retrieved 2026-11-26 | Category scope as published | Does not confirm the team's registered category. |
| CON-06 | Rules and Regulations | Conrad Challenge | <https://conrad.spacecenter.org/the-challenge/rules-and-regulations/> | Retrieved 2026-11-26 (HTTP 200); re-retrieved 2026-12-03 and saved as HTML in [`deliverables/week-02/sources/`](../../deliverables/week-02/sources/README.md) | Rules landing page for the competition | Category-change procedure and final-assignment authority were not confirmed from the extracted text; ask Conrad. |
| CON-07 | Terms and Conditions | Conrad Challenge | <https://conrad.spacecenter.org/about-the-challenge/terms-and-conditions/> | Retrieved 2026-12-03; not saved as a separate file | IP ownership, submission licence, publicity, and participation terms | Live page can change; the Award Force portal governs submission. |

## Groundwater and rainfall sources

| ID | Source | Publisher | URL | Access / status | Supports | Limitations |
|---|---|---|---|---|---|---|
| GW-01 | Dynamic Ground Water Resources & Ground Water Quality of Uttar Pradesh, 2024 (summary) | CGWB | <https://cgwb.gov.in/cgwbpnm/download/1411>; publication page <https://cgwb.gov.in/cgwbpnm/publication-detail/1534> | Retrieved 2026-11-26; PDF text extracted | 836 blocks; category counts; recharge 72.84 bcm; extraction 46.76 bcm; stage 70.45%; rainfall 887.24 mm; five hydrogeological units | Two-page summary; no block list or station data; extractable resource 66.38 bcm in table vs 66.37 bcm in narrative. |
| GW-02 | Ground Water Year Book, Uttar Pradesh (2022–23) | CGWB | <https://cgwb.gov.in/cgwbpnm/public/uploads/documents/17032384351875462524file.pdf> | Retrieved 2026-11-26; 224-page PDF; text extracted | 1,007 monitoring wells; four measurements/year (May, August, November, January); annual chemical sampling in May; annexures with well-level data and trends | Network count is date-specific; annexure extraction and station quality review not completed. |
| GW-03 | Ground Water Year Book, Uttar Pradesh (2023–24) | CGWB | <https://cgwb.gov.in/cgwbpnm/download/1730>; publication page <https://cgwb.gov.in/cgwbpnm/publication-detail/1730> | Publication page checked 2026-11-26 (HTTP 200); PDF not assembled for this dossier | A more recent yearbook exists | Not used for numbers in this dossier; do not mix years. |
| GW-04 | Ground Water Level Monitoring | CGWB | <https://cgwb.gov.in/en/ground-water-level-monitoring/> | Retrieved 2026-11-26 via redirect (HTTP 200) | Network description and publication links | Landing page only; station-level access and terms not confirmed. |
| GW-05 | India-WRIS | Government of India | <https://indiawris.gov.in/> | **Unverified:** connection failed on 2026-11-26 (curl timeout after about 21 s) | Potential station-data discovery portal | Do not claim access, coverage, or terms until the portal is reachable and checked. |
| GW-06 | District rainfall statistics | IMD | <https://mausam.imd.gov.in/imd_latest/contents/rainfall_statistics_3.php> | Cited from prior research; not re-fetched in this pass | District rainfall context | District aggregates may not match block/well locations; terms and export format unverified. |

## Satellite and processing sources

| ID | Source | Publisher | URL | Access / status | Supports | Limitations |
|---|---|---|---|---|---|---|
| SAT-01 | Sentinel-1C/1D final orbital configuration achieved | ESA / Copernicus | <https://sentinels.copernicus.eu/-/sentinel-1c/1d-final-orbital-configuration-achieved> | Retrieved 2026-11-26 | 1C/1D final orbital configuration on 2026-06-24; six-day repeat restored; 1A operations ended 2026-06-29 | Mission status can change; confirm acquisition availability in ASF/Copernicus. |
| SAT-02 | NISAR Mission Overview | NASA | <https://science.nasa.gov/mission/nisar/mission-overview/> | Retrieved 2026-11-26 | L-band 24 cm, S-band 9.4 cm, 12-day repeat, 240 km swath, 3–10 m resolution, launch 2025-07-30, open data | Mission overview, not a product-availability guarantee. |
| SAT-03 | NISAR data availability | ASF | <https://nisar-docs.asf.alaska.edu/availability-overview/> | Retrieved 2026-11-26 | BETA, PROVISIONAL, VALIDATED release periods; validated L-band from 2026-10-21; reprocessing planned for 2027 | Product maturity and dates can change; record product version/CRID. |
| SAT-04 | NISAR data products | ASF | <https://nisar-docs.asf.alaska.edu/products-overview/> | Retrieved 2026-11-26 | Product levels, GUNW 80 m spacing, coherence/connected components/ionosphere layers | Processing guidance and quality flags still need review before use. |
| SAT-05 | OPERA DISP-S1 v1 | NASA Earthdata | <https://www.earthdata.nasa.gov/data/catalog/asf-opera-l3-disp-s1-v1-1> | Retrieved 2026-11-26 | 30 m Sentinel-1 displacement product; North America coverage; 2016-07-01 to present | Does not cover India; not usable for Uttar Pradesh. |
| SAT-06 | HyP3 credits | ASF | <https://hyp3-docs.asf.alaska.edu/using/credits/> | Retrieved 2026-11-26 | 8,000 free credits/month; 10 credits at 80 m; 15 credits at 40 m; 800/533 products; $0.50/$0.75 per product | Quotas and prices can change; confirm in the account. |
| SAT-07 | Downloading HyP3 products | ASF | <https://hyp3-docs.asf.alaska.edu/using/downloading/> | Retrieved 2026-11-26 | Time-limited download URLs; batch download options | Retention policy not fully verified; download promptly. |
| SAT-08 | MintPy documentation | MintPy | <https://mintpy.readthedocs.io/en/latest/> | Checked 2026-11-26 (HTTP 200) | Supported input formats and time-series workflow | Version and configuration must be recorded per run. |
| SAT-09 | ISCE2 repository | ISCE | <https://github.com/isce-framework/isce2> | Checked 2026-11-26 (HTTP 200) | Open-source InSAR processing option | Installation and compute requirements not tested. |
| SAT-10 | SNAP toolbox | ESA | <https://step.esa.int/main/toolboxes/snap/> | Checked 2026-11-26 (HTTP 200) | Sentinel preprocessing/inspection option | Not a complete time-series workflow by itself. |
| SAT-11 | StaMPS repository | StaMPS | <https://github.com/dbekaert/StaMPS> | Checked 2026-11-26 (HTTP 200) | PS/DS time-series option | Parameter sensitivity and QC not tested. |
| SAT-12 | LiCSBAS, LiCSBAS2, COMET LiCSBAS | Open source | <https://github.com/yumorishita/LiCSBAS>, <https://github.com/yumorishita/LiCSBAS2>, <https://github.com/comet-licsar/LiCSBAS> | Checked 2026-11-26 (HTTP 200) | LiCSAR-based time-series options; original unmaintained | Coverage of the candidate and current product availability not checked. |
| SAT-13 | GRACE data access | NASA/JPL | <https://grace.jpl.nasa.gov/data/get-data/> | Checked 2026-11-26 (HTTP 200) | Coarse terrestrial/groundwater storage context | Spatial footprint far larger than a block; not local validation. |

## Peer-reviewed literature

| ID | Citation | DOI | Access / status | Supports | Limitations |
|---|---|---|---|---|---|
| LIT-01 | More, S., Tiwari, V. M., Tiwari, A., and Ravikumar, M. (2025). Groundwater over-extraction and associated land subsidence in Lucknow, Ganga Basin, India: Insights from space geodetic observations. *Near Surface Geophysics* 23(4):420–433. | [10.1002/nsg.70020](https://doi.org/10.1002/nsg.70020) | Metadata and abstract checked via OpenAlex/Crossref 2026-11-26; full text not accessed | Maximum subsidence about 36 mm/year near Charbagh/Indira Nagar; mean skeletal storativity 4.73×10⁻³; irreversible subsidence reported near Charbagh | Urban/peri-urban; causal statement is the authors' interpretation; method and uncertainty not audited. |
| LIT-02 | Awasthi, S., Jain, K., Bhattacharjee, S., Gupta, V., Varade, D. M., Singh, H., Narayan, A. B., and Budillon, A. (2022). Analyzing urbanization induced groundwater stress and land deformation using time-series Sentinel-1 datasets applying PSInSAR approach. *Science of the Total Environment* 844:157103. | [10.1016/j.scitotenv.2022.157103](https://doi.org/10.1016/j.scitotenv.2022.157103) | PubMed PMID 35810885; abstract checked 2026-11-26; full text not accessed | 58 ascending + 60 descending Sentinel-1 images, 2014-09-10 to 2020-02-07; correlation r = 0.886 with CGWB groundwater levels in deformation zones | Urban; correlation is not causation; no single rate in abstract. |
| LIT-03 | Raju, A., Nanda, R., Singh, A., and Malik, K. (2022). Multi-temporal analysis of groundwater depletion-induced land subsidence in Central Ganga Alluvial plain, Northern India. *Geocarto International* 37(26):11732–11755. | [10.1080/10106049.2022.2060322](https://doi.org/10.1080/10106049.2022.2060322) | Abstract checked via OpenAlex 2026-11-26; full text not accessed | About 9.3% (≈27.6 km²) at about 10–40 mm/year; ARIMA forecast about 25–40 mm/year | Urban; forecast is not an observation; "weak degree" wording and method need review. |
| LIT-04 | Raju, A., Singh, R. P., Kannojiya, P. K., Patel, A., Singh, S., and Sinha, M. (2024). Declining groundwater and its impacts along Ganga riverfronts using combined Sentinel-1, GRACE, water levels, and rainfall data. *Science of the Total Environment* 920:170932. | [10.1016/j.scitotenv.2024.170932](https://doi.org/10.1016/j.scitotenv.2024.170932) | PubMed PMID 38360320; abstract checked 2026-11-26; full text not accessed | Groundwater storage depletion 14.6 ± 5.6 mm/year (GRACE, 2003–2023); subsidence about 2–8 mm/year along Varanasi Ganga riverfront (Sentinel-1, 2017–2023) | Riverfront/urban; GRACE is coarse; modest rates need uncertainty context. |

## Repository sources

| ID | Source | Location | Supports | Limitations |
|---|---|---|---|---|
| REPO-01 | Research and validation approach | [`docs/research-and-validation.md`](../research-and-validation.md) | Project evidence levels and validation requirements | Describes a proposed approach; not evidence of execution. |
| REPO-02 | Open questions and decision register | [`docs/open-questions.md`](../open-questions.md) | AQ-01 to AQ-11, owners, gates | Decisions remain open; do not infer answers. |
| REPO-03 | Weekly plan | [`planning/plan.md`](../../planning/plan.md) | Task status and deadlines | Status labels are the register of record; verify before citing progress. |
| REPO-04 | Conditional pilot decision | [`deliverables/week-02/AQS-W02-SJ-pilot-decision.md`](../../deliverables/week-02/AQS-W02-SJ-pilot-decision.md) | C1–C4 scoring, conditional C1 selection, conditions C1-A to C1-E, research question, scope, and claim boundary | Conditional; not an approved pilot until the 2026-12-06 gate. |
| REPO-05 | Official competition checklist | [`deliverables/week-02/AQS-W02-SJ-official-checklist.md`](../../deliverables/week-02/AQS-W02-SJ-official-checklist.md) | Verified cutoff and fee, required package, owner map, compliance checks | Portal and payment status remain open manual actions. |
| REPO-06 | ADR-0002 conditional pilot selection | [`docs/decisions/0002-conditional-pilot-selection.md`](../decisions/0002-conditional-pilot-selection.md) | Decision rationale, alternatives, conditions, consequences | Superseded only by a later recorded decision with new evidence. |
| REPO-04 | Independent research note | [`docs/independent-research.md`](../independent-research.md) | Prior research summary and competition notes | Supplementary; this dossier supersedes its source register where they differ. |

## Access notes and unresolved issues

- **Full texts.** The four literature entries were checked at abstract/metadata level. Paywalls and rate limits prevented full-text review. Do not present method details beyond the abstract as verified.
- **India-WRIS.** The portal did not respond on 2026-11-26. Station-level access, export format, provenance, and terms remain unverified.
- **CGWB national 2024 report.** A previous attempt to extract page 64 of the national PDF failed with a `pypdf` `LimitReachedError`. The state summary and UP yearbook were used instead. Retry with a different extractor before citing national page-level details.
- **IMD.** District rainfall statistics are cited for context; the page was not re-fetched in this pass and its terms were not reviewed.
- **NISAR.** Availability and maturity are operational facts that can change. Record the product version/CRID and release status for any actual download.
- **Competition deadline.** Official sources disagree: January 7, 2027 (Student Guide, Innovation Stage page, calendar) versus January 8, 2027 (Challenge overview). Use January 7 as the working deadline and confirm with Conrad.
- **Category.** The repository records Aerospace & Aviation. The Water Challenge is a plausible alternative. Neither this register nor the dossier changes the registered category.
