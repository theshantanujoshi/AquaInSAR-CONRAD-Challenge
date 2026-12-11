# Candidate Region Matrix and Source/Data Inventory

**Task:** AQS-W01-MF  
**Owner:** MF — Groundwater Research Scientist  
**Version:** v1.0 (Week 1 review submission)\
**Date:** 2026-11-24\
**Submitted:** 2026-11-26\
**Review gate:** 2026-11-29  
**Pilot decision gate:** 2026-12-06  
**Status:** In Review — no pilot region selected  
**PR:** #8 — Week 1 review thread; no substantive change from v1.0.

> **Post-W01 update (2026-12-03):** SJ recorded decision `AQ-01-2026-12-03`, conditionally selecting C1 (rural over-exploited blocks of Baghpat, Shamli, and Muzaffarnagar) subject to the 2026-12-06 gate. This matrix remains the W01 screening evidence; its "no pilot region selected" status describes the 2026-11-26 submission, not the current decision. See [AQS-W02-SJ pilot decision](../../deliverables/week-02/AQS-W02-SJ-pilot-decision.md).

## PR review metadata

The following PR title and review focus are review-process metadata only; they do not change the screening claims in this deliverable.

**PR title:** MF: week 1 candidate region matrix and source/data inventory

### Review Focus

1. **Candidate distinctness.** Assess whether the four screening areas (western UP intensive-irrigation belt, Delhi–NCR rural fringe, central UP alluvial belt, Bundelkhand hard-rock contrast) are differentiated by boundary, hydrogeology, stress evidence, and confounders, and whether the C3/Kanpur Nagar correction fully removes Kanpur Nagar from C3 scope.
2. **Source authority.** Assess whether the evidence is authoritative and traceable: publication IDs, links, table numbers, units, access dates, and claim levels, including verification of district-level well counts against S3 Table 1 without presenting them as candidate-block totals.
3. **Claim boundaries.** Assess whether claims stay within what the sources support: source availability is not groundwater stress; extraction stages are not measured water-level trends; InSAR deformation is not validation of aquifer depletion without compatible ground records; `U` is a gap, not a zero score; no pilot region is selected; and no operational alert or individual well-failure claim is made.

## Purpose and claim boundary

This deliverable compares at least three plausible Uttar Pradesh candidate areas and records the groundwater, rainfall, aquifer/geological, monitoring-well, radar, and validation sources located for each. It is a screening inventory, not a scored selection and not a validation result.

**Target region TBD; placeholders used until selection by project lead.** The final district/block boundary is `[REGION] to be selected` by SJ under AQ-01. Source availability does not prove groundwater stress; an extraction-stage category is not a measured water-level trend; and deformation is not evidence of aquifer depletion until it is compared with suitable ground records and alternative explanations are checked.

Candidate areas are screening units only. Proposed boundaries will be converted to versioned geometries after SJ's decision.

## Status and evidence legend

| Code | Meaning |
|---|---|
| `Available` | A direct authoritative or peer-reviewed source was located and candidate-level coverage was identified. This says nothing about local stress or validation. |
| `Limited` | A source exists but is coarse, indirect, old, partially accessible, or not yet extracted for the candidate area. |
| `Unverified` | A source is plausible or publicly advertises the data, but access, coverage, or format was not confirmed during this check. |
| `U` | No accessible evidence was found. `U` is a gap, not a zero score. |
| `N/A` | Not applicable to the current candidate set; revisit if the candidate changes. |
| `SC` | Source-availability claim only. |
| `E` | Documented environmental/groundwater evidence from the cited source. |
| `V` | Potential validation input; access still must be confirmed. |

## Candidate region matrix

Source IDs refer to the [Source/Data Inventory](#sourcedata-inventory). Cells are abbreviated as **status | coverage / source | gap**.

| Candidate screening area | Why it is plausible / boundary note | Groundwater-stress evidence | Well water levels + well metadata | Spring flow | Rainfall | Aquifer / hydrogeology maps | Geological maps | Sentinel-1 / subsidence records | Validation / partner access |
|---|---|---|---|---|---|---|---|---|---|
| **C1 — Western UP sugarcane / intensive-irrigation belt**: rural blocks of Meerut, Muzaffarnagar, Shamli, Baghpat, Saharanpur | `E` Strong block-level extraction pressure and alluvial setting; agriculture-relevant. Exclude Meerut City and other urban assessment units from the agricultural question. | `Available` | CGWB 2024, base year 2023-24: Baghpat 3/6 blocks over-exploited (Binauli 116.21%, Khekra 108.37%, Pilana 125.95%); Shamli 2/5 over-exploited (Shamli 124.84%, Unn 103.48%) plus 2 critical; Muzaffarnagar Bhaghara 111.38% over-exploited plus 3 critical; Saharanpur 4/11 over-exploited; Meerut Kharkhoda 91.19% and Machhra 90.47% critical. [S1] | Stage/category is not a water-level trend; block polygons and well-to-block matching are not yet assembled. | `Available` | 2023-24 CGWB well tables; western UP 10–20 m bgl patches; four seasonal readings (May 2023, Aug 2023, Nov 2023, Jan 2024); statewide network 1,194 wells. [S3] Table 1 district totals as on 31.03.2023 (DW/PZ/total): Meerut 1/11/12, Muzaffarnagar 2/5/7, Shamli 3/–/3, Baghpat 13/–/13, Saharanpur 7/6/13. [S3, Table 1] | These are whole-district station counts, not candidate-block totals; Table 1 does not assign wells to rural blocks or exclude urban units. Four samples/year, datum, screen depth, aquifer tapped, CRS, and missing reasons remain uncompiled. | `N/A` | No spring-flow monitoring identified for these alluvial agricultural candidates. | `Available` | 2023 district rainfall: Meerut 1101.14 mm, Muzaffarnagar 1029.73 mm, Baghpat 797.08 mm, Saharanpur 1,313.1 mm; Shamli has no separate row in the CGWB 2023 district table. [S3], [S7] | One year in the yearbook table; station-vs-gridded provenance and longer series to be verified with IMD. | `Available` | CGWB NAQUIM district reports: Muzaffarnagar 2017, Shamli 2023, Saharanpur 2022, Baghpat 2024; Quaternary alluvium, unconfined to confined multilayer aquifers. [S8] | Report vintages differ; map scale, CRS, and vector availability to be checked. | `Limited` | GSI Bhukosh is the named public portal, but the portal fetch failed during this check. [S9] | Exact geological layers, license, and download format unverified. | `Limited` | Nearby Delhi-NCR InSAR precedent only; no candidate-specific deformation result located. [S12] | ASF/Copernicus archive query and coherence test are AV's AQS-W01-AV task and have not been run. Agricultural tilling/vegetation decorrelation is a known risk. | `Limited` | Route: CGWB/UP Ground Water Department and authors of regional studies; no named contact confirmed. [S6], [S12] | No contact, data-sharing terms, or independent ground record secured. |
| **C2 — Delhi–NCR UP rural fringe**: Ghaziabad, Gautam Buddha Nagar, Hapur rural blocks | `E` Strong extraction pressure and published urban subsidence precedent; useful only if framed as rural/agricultural fringe, not an urban-only test. | `Available` | CGWB 2024: G.B. Nagar Bisrakh 142.42% over-exploited, Jewar 96.95% critical; Ghaziabad 4/5 assessment units over-exploited (city 246.58%); Hapur Garh 98.70%, Hapur 96.98%, Simbholi 97.15% critical. [S1] | Urban pumping, construction, and imported water confound deformation interpretation; exclude city units or label them explicitly as contrast areas. | `Available` | 2023-24 CGWB well tables; >20 m bgl patches reported in Gautam Buddha Nagar and Ghaziabad; four seasonal readings. Table 1 district totals as on 31.03.2023 (DW/PZ/total): Gautam Buddha Nagar 5/–/5, Ghaziabad 3/–/3, Hapur 3/–/3; the rainfall table uses “Mahamaya Nagar” for Hapur and Table 1 has no separate Mahamaya Nagar row. [S3, Table 1] | Same metadata gaps as C1; whole-district counts are not rural-fringe block totals and may include urban stations; no long local series compiled. | `N/A` | No spring-flow monitoring identified. | `Available` | 2023 district rainfall: G.B. Nagar 446.88 mm, Ghaziabad 533.97 mm, Hapur rainfall unavailable (unsupported alias removed). [S3], [S7] | One year; verify district alias and IMD series. | `Available` | CGWB “Parts of NCR, Uttar Pradesh” aquifer reports, including G.B. Nagar 2020; Quaternary alluvium, shallow unconfined aquifer and deeper semi-confined/confined groups. [S8] | Reports are district/vintage specific and may be urban-biased. | `Limited` | GSI Bhukosh named, fetch failed during this check. [S9] | Layer/license unverified. | `Limited` | Peer-reviewed Delhi-NCR Sentinel-1 studies show large urban subsidence and groundwater association. [S12], [S13], [S15] | Precedent is urban and mostly outside UP; does not validate deformation in UP rural blocks. Archive query pending. | `Limited` | Potential route via CGWB NCR aquifer-report authors and state agency; no contact confirmed. [S6], [S8], [S12] | Partner access and rural well records unconfirmed. |
| **C3 — Central UP alluvial agricultural belt**: Hardoi, Unnao, Kanpur Dehat, rural Lucknow | `E` Excellent alluvial aquifer mapping coverage and published Lucknow deformation study; stress evidence is weaker outside urban blocks, so this is a data-rich contrast candidate rather than the strongest depletion case. | `Limited` | CGWB 2024: Hardoi 19/19 blocks safe; Unnao 16/16 safe; Lucknow 7/9 safe, Malihabad semi-critical 70.30%, Lucknow City over-exploited 107.29%; Kanpur Dehat 6/10 semi-critical. Kanpur Nagar (adjacent context, not part of C3): 2 critical and 6 semi-critical. [S1] | “Safe” does not mean no groundwater-level decline or no water-security problem; district aggregates are not block-wise trends. | `Available` | 2023-24 CGWB well tables; 10–20 m bgl patches in Lucknow/Hardoi; four seasonal readings. Table 1 district totals as on 31.03.2023 (DW/PZ/total): Hardoi 14/8/22, Unnao 19/5/24, Kanpur Dehat 8/1/9, Lucknow 6/16/22. [S3, Table 1] Kanpur Nagar 14/1/15 is **adjacent context, not part of C3**. [S3, Table 1] | Whole-district counts are not candidate-block totals; Table 1 cannot separate rural blocks from urban Lucknow stations. Datum, screened interval, aquifer tapped, CRS, missingness, and long-term trend remain uncompiled. | `N/A` | No spring-flow monitoring identified. | `Available` | 2023 district rainfall: Hardoi 732.14 mm, Lucknow 1121.2 mm, Unnao 556.34 mm, Kanpur Nagar (adjacent context) 584.03 mm, Kanpur Dehat 485.92 mm. [S3], [S7] | One year; longer series needed for seasonal matching. | `Available` | CGWB NAQUIM reports: Hardoi 2021, Lucknow 2021, Unnao 2022; Kanpur Nagar 2020 is adjacent context only; Gangetic alluvium. [S8] | Need compare mapped aquifer geometry with candidate block boundary. | `Limited` | GSI Bhukosh named, fetch failed during this check. [S9] | Layer/license unverified. | `Limited` | Lucknow space-geodetic study reports groundwater over-extraction and subsidence. [S14] | Urban study; not an agricultural validation result. Archive query and coherence test pending. | `Limited` | Potential route via CGWB Lucknow/Hardoi report authors and state agency; no contact confirmed. [S6], [S8], [S14] | No independent rural well record secured. |
| **C4 — Bundelkhand hard-rock contrast**: Jhansi, Lalitpur | `E` Documented semi-critical extraction and water-crisis context, but hard-rock/low-compressibility aquifers make compaction less plausible. Useful as a negative or contrast candidate. | `Available` | CGWB 2024: Jhansi 4/8 blocks semi-critical (Babina 86.99%); Lalitpur 6/6 semi-critical (81.18–86.10%); Bundelkhand water-crisis literature provides scarcity context. [S1], [S22] | No over-exploited blocks in these districts; scarcity/drought is not the same claim as depletion; literature coverage to be read in full. | `Available` | 2023-24 CGWB well tables; commonly 5–10 m bgl, with shallow <2 m patches in Lalitpur; four seasonal readings. Table 1 district totals as on 31.03.2023 (DW/PZ/total): Jhansi 20/1/21, Lalitpur 19/3/22. [S3, Table 1] | These are whole-district counts, not candidate-block totals. Hard-rock water levels can be locally variable; sparse well density may make areal interpolation unreliable; datum, screen/aquifer, CRS, and long series remain uncompiled. | `N/A` | No spring-flow monitoring identified. | `Available` | 2023 district rainfall: Jhansi 721.45 mm (non-monsoon only 42.28 mm), Lalitpur 940.87 mm. [S3], [S7] | Drought stress needs a long rainfall series, not one year. | `Available` | CGWB aquifer maps: Jhansi and Lalitpur 2017; Bundelkhand granite-gneiss, weathered/fractured zones ~10–40 m, minor alluvium. [S8] | Low-compressibility setting weakens the deformation mechanism; map vintage is old. | `Limited` | GSI Bhukosh named, fetch failed during this check. [S9] | Layer/license unverified. | `U` | No candidate-specific InSAR/subsidence study located during this check. [S10], [S11] | Archive query pending; mechanism plausibility is weaker than for alluvial candidates. | `Unverified` | No named validation partner found. [S6] | For any selected block without a confirmed station-level series, use: **No publicly available groundwater level data in [region] – may require contacting local agencies.** This is an access placeholder, not a claim about all CGWB district tables. |

**No score or ranking is assigned here.** SJ applies the AQS-W01-SJ rubric after AV's archive screen and MF's Week 2 reference-data package. A candidate with many `Available` cells is not automatically selected.

### Monitoring-well count transcription note

All well counts in the matrix come from CGWB, *Ground Water Year Book of Uttar Pradesh 2023-24* [S3], Table 1, “Status of ground water monitoring wells, Uttar Pradesh as on 31.03.23.” Columns are reported as **DW / PZ / total**, where DW is a water-level monitoring dug/open well and PZ is a piezometer; a `–` means the PZ cell is blank in the printed table and the printed total equals the DW count. The statewide grand total is 838 DW + 356 PZ = 1,194 stations. Every count above is a **whole-district** station total, not a candidate-block count and not a candidate-region total, because Table 1 does not assign stations to blocks, does not distinguish rural from urban assessment units, and does not identify which wells were used for the four seasonal readings. Block-level matching and station-level series remain Week 2 work under AQ-03.

| Candidate / context | District | District-level count (DW / PZ / total) | Source citation | Verification |
|---|---|---:|---|---|
| C1 | Meerut | 1 / 11 / 12 | [S3], Table 1, printed p. 38; extracted line 1406 | Source row `55 Meerut 1 11 12` matched to matrix. |
| C1 | Muzaffarnagar | 2 / 5 / 7 | [S3], Table 1, printed p. 38; extracted line 1409 | Source row `58 Muzaffarnagar 2 5 7` matched to matrix. |
| C1 | Shamli | 3 / – / 3 | [S3], Table 1, printed p. 38; extracted line 1418 | Source row `67 Shamli 3 3` has a blank PZ cell; printed total equals DW. |
| C1 | Baghpat | 13 / – / 13 | [S3], Table 1, printed p. 36; extracted line 1344 | Source row `9 Baghpat 13 13` has a blank PZ cell; printed total equals DW. |
| C1 | Saharanpur | 7 / 6 / 13 | [S3], Table 1, printed p. 38; extracted line 1415 | Source row `64 Saharanpur 7 6 13` matched to matrix. |
| C2 | Gautam Buddha Nagar | 5 / – / 5 | [S3], Table 1, printed p. 37; extracted line 1372 | Source row `29 Gautam Buddha Nagar 5 5` has a blank PZ cell; printed total equals DW. |
| C2 | Ghaziabad | 3 / – / 3 | [S3], Table 1, printed p. 37; extracted line 1373 | Source row `30 Ghaziabad 3 3` has a blank PZ cell; printed total equals DW. |
| C2 | Hapur | 3 / – / 3 | [S3], Table 1, printed p. 37; extracted line 1378 | Source row `35 Hapur 3 3` has a blank PZ cell; printed total equals DW. This inventory does not establish a rainfall-table alias. |
| C3 | Hardoi | 14 / 8 / 22 | [S3], Table 1, printed p. 37; extracted line 1379 | Source row `36 Hardoi 14 8 22` matched to matrix. |
| C3 | Unnao | 19 / 5 / 24 | [S3], Table 1, printed p. 38; extracted line 1425 | Source row `74 Unnao 19 5 24` matched to matrix. |
| C3 | Kanpur Dehat | 8 / 1 / 9 | [S3], Table 1, printed p. 37; extracted line 1385 | Source row `42 Kanpur dehat 8 1 9` matched to matrix. |
| C3 | Lucknow | 6 / 16 / 22 | [S3], Table 1, printed p. 37; extracted line 1392 | Source row `49 Lucknow 6 16 22` matched to matrix. |
| C3 adjacent context only; not a candidate district | Kanpur Nagar | 14 / 1 / 15 | [S3], Table 1, printed p. 37; extracted line 1386 | Source row `43 Kanpur nagar 14 1 15` matched; explicitly excluded from C3 totals. |
| C4 | Jhansi | 20 / 1 / 21 | [S3], Table 1, printed p. 37; extracted line 1383 | Source row `40 Jhansi 20 1 21` matched to matrix. |
| C4 | Lalitpur | 19 / 3 / 22 | [S3], Table 1, printed p. 37; extracted line 1391 | Source row `48 Lalitpur 19 3 22` matched to matrix. |
| Statewide cross-check | Uttar Pradesh | 838 / 356 / 1,194 | [S3], Table 1, printed p. 38; extracted line 1427 | Source `Grand Total 838 356 1194` matched to the statewide statement. |

**C3 contextual note — Kanpur Nagar.** Kanpur Nagar is *not* a C3 district. It appears only as adjacent urban context beside Kanpur Dehat/Unnao: two critical and six semi-critical blocks [S1], 584.03 mm 2023 district rainfall [S3, Table 2], a 2020 NAQUIM aquifer report [S8], and the Lucknow urban subsidence precedent [S14]. Its 14/1/15 well count [S3, Table 1] is excluded from C3 totals and must not be counted as C3 evidence.

## Source/Data Inventory

| ID | Applies to | Data type | Source reference / link | Format | Spatial coverage | Temporal coverage / update | Units / variables | Access notes | Gaps / claim boundary |
|---|---|---|---|---|---|---|---|---|---|
| [S1] | All candidates | Dynamic groundwater resource assessment, extraction stage, block category | CGWB, *Dynamic Ground Water Resources of Uttar Pradesh, 2024*, publication 1534: [record](https://cgwb.gov.in/cgwbpnm/public/publication-detail/1534) · [PDF](https://cgwb.gov.in/cgwbpnm/public/download/1534) | PDF | Uttar Pradesh; block/urban assessment units; candidate district rows extracted | Report titled 2024; base year commonly 2023-24; issued 2025 | Groundwater extraction by irrigation/industry/domestic use in **ham**; stage of extraction in **%**; Safe/Semi-Critical/Critical/Over-Exploited/Saline categories | Direct public download; no login | Not a water-level time series; block geometry not supplied as a ready polygon layer; urban units must be separated from agricultural units. |
| [S2] | All candidates | Dynamic resources + groundwater quality cross-check | CGWB, *Dynamic Ground Water Resources & Ground Water Quality of Uttar Pradesh, 2024*, publication 1411: [record](https://cgwb.gov.in/cgwbpnm/public/publication-detail/1411) · [PDF](https://cgwb.gov.in/cgwbpnm/public/download/1411) | PDF | State publication; metadata record indexes Agra/Achhnera but the report is a UP state resource document | 2024 assessment; issued 2025 | Extraction, stage %, categorization; quality parameters | Direct public download | Metadata labeling is inconsistent; use [S1] as the primary extraction table. |
| [S3] | All candidates | Groundwater levels, monitoring-well metadata, seasonal change, district rainfall | CGWB, *Ground Water Year Book of Uttar Pradesh 2023-24*, publication 1730: [record](https://cgwb.gov.in/cgwbpnm/public/publication-detail/1730) · [PDF](https://cgwb.gov.in/cgwbpnm/public/download/1730) | PDF with tables and maps | Statewide; 1,194 monitoring wells as on 31.03.2023 (838 open dug wells, 356 piezometers); Table 1 gives district-wise DW/PZ/total station counts as on 31.03.2023; district well tables with well name, longitude, latitude, seasonal depth | May 2023, Aug 2023, Nov 2023, Jan 2024; participatory wells for some other months | Depth to water level / piezometric head in **m below ground level (mbgl)**; coordinates in decimal degrees; rainfall in **mm** | Direct public download | CRS not stated; screen depth, aquifer tapped, datum, missing reasons, and block-level station assignment remain uncompiled. District-level DW/PZ/total counts were transcribed from Table 1 into the matrix; they are whole-district totals, not candidate-block totals. Four samples/year cannot by itself establish a long-term trend. |
| [S4] | All candidates | Latest-state refresh sources | CGWB publication records 1849, 2025, 2125: [2025 combined report](https://cgwb.gov.in/cgwbpnm/public/publication-detail/1849) · [2024-25 year book](https://cgwb.gov.in/cgwbpnm/public/publication-detail/2025) · [2025 dynamic resources](https://cgwb.gov.in/cgwbpnm/public/publication-detail/2125) | PDF | Uttar Pradesh; block/district and well tables expected | 2025 assessment / 2024-25 monitoring; issued 2026 | Expected to follow [S1]/[S3] units; verify before use | Direct download links available from publication records | Listed during this check but not yet transcribed; use only after coverage and schema are verified. |
| [S5] | All candidates | Groundwater-level observations portal | India WRIS, reported as the CGWB four-times-per-year groundwater-level access route in Garg et al. 2022: [portal](https://indiawris.gov.in/wris/) · [method citation](https://www.nature.com/articles/s41598-021-04193-9) | Web portal / possible API; exact export format unverified | India; candidate district coverage unverified | Four observations/year reported by the cited study (January, April/May, August, November) | Expected water depth/head in **m**; exact variables unverified | Portal fetch returned no output during this check | Access, API terms, station metadata, and current availability unverified. Do not assume it duplicates [S3] without checking station IDs. |
| [S6] | All candidates | State groundwater department / local agency route | Uttar Pradesh Ground Water Department: [portal](http://upgwdonline.in/) | Web portal | Uttar Pradesh; district/block coverage not documented on landing page | Update cycle unverified | Unverified | Public landing page reachable; “Department Login” present | No confirmed public well-level export. Local contact required; exact request process, data license, and response time unknown. |
| [S7] | All candidates | Rainfall | IMD rainfall information and district statistics: [rainfall page](https://mausam.imd.gov.in/responsive/rainfallinformation_swd.php) · [district statistics](https://mausam.imd.gov.in/imd_latest/contents/rainfall_statistics_3.php) · 2023 district table reproduced in [S3] | HTML / downloadable statistics; exact candidate files to be selected | India / Uttar Pradesh districts; 2023 values in [S3] | Multi-year IMD archives; exact period depends on selected product | Rainfall in **mm** (monthly, seasonal, annual) | Public web pages reachable; file-level download links need confirmation | Station vs gridded product and district-boundary version must be recorded before matching to InSAR dates. |
| [S8] | Candidate-specific | Aquifer maps, aquifer geometry, hydrogeology, management plan | CGWB NAQUIM reports: [Muzaffarnagar 2017](https://cgwb.gov.in/cgwbpnm/public/publication-detail/959) · [Shamli 2023](https://cgwb.gov.in/cgwbpnm/public/publication-detail/926) · [Saharanpur 2022](https://cgwb.gov.in/cgwbpnm/public/publication-detail/1357) · [Baghpat 2024](https://cgwb.gov.in/cgwbpnm/public/publication-detail/1579) · [NCR/UP records 1334–1339, same PDF](https://cgwb.gov.in/cgwbpnm/public/publication-detail/1337) · [Hardoi 2021](https://cgwb.gov.in/cgwbpnm/public/publication-detail/931) · [Lucknow 2021](https://cgwb.gov.in/cgwbpnm/public/publication-detail/998) · [Kanpur Nagar 2020](https://cgwb.gov.in/cgwbpnm/public/publication-detail/994) · [Unnao 2022](https://cgwb.gov.in/cgwbpnm/public/publication-detail/1358) · [Jhansi 2017](https://cgwb.gov.in/cgwbpnm/public/publication-detail/958) · [Lalitpur 2017](https://cgwb.gov.in/cgwbpnm/public/publication-detail/997) | PDF reports with maps, cross-sections, block tables | District or multi-district; candidate blocks listed in publication metadata | Vintage 2017–2024 by district | Depths in **mbgl**, thickness in **m**, resources in **MCM/ham**, yields in **lpm**, areas in **ha/km²** | Direct download from each publication record; some detail pages intermittently returned HTTP 500 while PDF downloads succeeded | Map scale, CRS, vector extracts, and currentness to be checked; reports alone do not establish compaction. |
| [S9] | All candidates | Geological maps | Geological Survey of India, Bhukosh: [public portal](https://bhukosh.gsi.gov.in/Bhukosh/Public) | Web map / service layers; exact export unverified | India | Product-specific; not verified | Lithology polygons / map units; scale-specific | Landing-page fetch returned a transport error during this check | Exact layers, CRS, license, and candidate coverage unverified. |
| [S10] | All candidates | Sentinel-1 SLC archive | Alaska Satellite Facility: [ASF Search](https://search.asf.alaska.edu/) | Sentinel-1 C-band SLC, IW mode; typically SAFE/ZIP products | Global; candidate bounding boxes to be queried by AV | Sentinel-1 mission from 2014; revisit depends on constellation/orbit | SAR backscatter/phase; derived displacement in **mm** or **mm/year** after processing | Free/open with account; exact scene count not queried in this task | Archive availability is not coherence or a deformation result. Agricultural decorrelation and orbit geometry require a test stack. |
| [S11] | All candidates | Sentinel-1 access alternative / catalog | Copernicus Data Space Ecosystem: [portal](https://dataspace.copernicus.eu/) | STAC catalog, browser, APIs, download products | Global; candidate bounding boxes to be queried by AV | Sentinel mission continuity; product-specific | Same as [S10] | Free/open data policy; login expands services | Query method and scene manifest pending; do not infer coverage from this landing page alone. |
| [S12] | C1/C2 precedent only | Published Delhi-NCR InSAR study | Garg et al. 2022, *Scientific Reports*: [article](https://www.nature.com/articles/s41598-021-04193-9) | Open-access journal article; figures/tables | Delhi, Faridabad, Gurgaon; not a UP agricultural pilot | Sentinel-1 2014–2020 | Line-of-sight/vertical deformation in **mm/year**; groundwater depth in **m** | Full article open access | Urban deformation association is precedent only; underlying scene/well tables not packaged here. |
| [S13] | C2 precedent only | Published Delhi groundwater-recovery InSAR study | Kumar et al. 2025, *Water Resources Research*: [DOI](https://doi.org/10.1029/2024WR037704) | Journal article | Parts of Delhi | Oct 2014–Oct 2023 (Crossref abstract) | Vertical displacement/rebound in **cm** and **cm/year**; groundwater-level recovery in **m** | Open-access article reported via Crossref; publisher PDF may vary | Urban setting; not UP agricultural validation. Crossref abstract reports Oct 2014–Oct 2023 displacement, aquifer rebound of 5–10 cm, and >1.5 m groundwater-level recovery; those numbers describe Delhi, not UP candidates. |
| [S14] | C3 precedent only | Published Lucknow subsidence study | More et al. 2025, *Near Surface Geophysics*: [DOI](https://doi.org/10.1002/nsg.70020) | Journal article | Lucknow, Ganga Basin | 2014–2024 Sentinel-1, GNSS and in-situ data (Crossref abstract) | Vertical displacement/subsidence in **mm/year**; groundwater level in **m**; skeletal storativity dimensionless | Publisher access may vary by institution | Urban case; Crossref abstract reports subsidence >~36 mm/year in parts of Lucknow, but no evidence here for rural Hardoi/Unnao/Kanpur blocks. |
| [S15] | C2 precedent only | Multi-sensor PS-InSAR New Delhi study | Malik et al., *Advances in Space Research* 69(4), 1863–1882 (print 2022; online 2021): [DOI](https://doi.org/10.1016/j.asr.2021.08.032) | Journal article | New Delhi | Sensor periods to be read from article | Subsidence velocity in **mm/year** | Publisher access may vary | Method precedent; not a validation dataset. |
| [S16] | Method only | Review of GRACE/InSAR groundwater-depletion methods | Castellazzi et al. 2016, *Groundwater*: [DOI](https://doi.org/10.1111/gwat.12453) | Peer-reviewed review | Global | Literature through publication date | Methodological, not a dataset | DOI resolution via Crossref/publisher | Use to justify combining satellite deformation with in-situ and geologic evidence; no UP observations supplied. |
| [S17] | All candidates, coverage unverified | Global groundwater monitoring network | IGRAC/UNESCO GGMN time series: [dataset page](https://un-igrac.org/data/dataset/global-groundwater-monitoring-network-ggmn-time-series/) · [download](https://ggis.un-igrac.org/groundwater/record/download) | Downloadable time-series records | Global; India/candidate coverage not verified | Network/record dependent | Groundwater level/head; units vary by contributor | Public download; select data type “GGMN” | Do not assume UP wells are present; verify station coordinates and licensing. |
| [S18] | Context only | Water and agriculture statistics | FAO AQUASTAT databases: [portal](https://www.fao.org/aquastat/en/databases/) | Web database / downloadable tables | Country and subnational aggregates | Dataset dependent | Irrigation, water use, and agricultural indicators; units vary | Public portal | Too coarse to validate a district/block InSAR comparison; use only for context. |
| [S19] | Method only | USGS InSAR/subsidence method guidance | USGS: [InSAR methods](https://ca.water.usgs.gov/mojave/inSAR-methods.html) · [Fact Sheet 069-03](https://pubs.usgs.gov/fs/fs06903/) · [Antelope Valley study](https://www.usgs.gov/publications/detection-aquifer-system-compaction-and-land-subsidence-using-interferometric) · [Pajaro Valley OFR](https://pubs.usgs.gov/of/2021/1101/ofr20211101.pdf) | Web pages / PDFs | US case studies | Various | LOS displacement, vertical displacement, extensometer and well records | Public | Methodological examples only; no UP data. USGS notes baseline, atmosphere, vegetation, land use, temporal separation, and DEM effects as feasibility checks. |
| [S20] | Method only | Groundwater monitoring network design | IGRAC, *Groundwater Monitoring for General Reference Purposes: Guidelines*, 2008: [PDF](https://un-igrac.org/wp-content/uploads/2025/09/IGRAC-2008-GW-Monitoring-for-general-reference-purposes-Guideline.pdf) | PDF | General guidance | 2008 | Network density, frequency, representative monitoring points | Public | Supports the rule that monitoring design must match spatial variability and hydrogeology; it does not certify a UP network. |
| [S21] | All candidates | Terrain reference | SRTM 90 m DEM via USGS EarthExplorer: [EarthExplorer](https://earthexplorer.usgs.gov/) · [method example using SRTM](https://www.nature.com/articles/s41598-021-04193-9) | Raster | Global | 2000 mission; product versions vary | Elevation in **m**; nominal 90 m sampling | Free registration/download | Coarse for local deformation gradients; DEM quality and void filling must be documented. |
| [S22] | C4 context only | Bundelkhand water-crisis context | Chourasia & Jhariya 2020, *Water Crisis in the Bundelkhand Region: An Observation*: [DOI](https://doi.org/10.1088/1755-1315/597/1/012024) | Conference paper | Bundelkhand region | Publication 2020 | Observational/secondary indicators; units to be read from paper | Publisher access may vary | Scarcity/crisis context is not a block-wise depletion trend; full paper not yet transcribed into the matrix. |

### Source-integrity notes

- CGWB publication records 1334–1339 list Ghaziabad, Meerut, Hapur, Gautam Buddha Nagar, Bulandshahr and Baghpat separately, but on 2026-11-24 all six `download/<id>` endpoints returned byte-identical PDFs (SHA-256 `F6A91F15A553EE2E0F978BA0DC36A304724789594DA8B9AFB986A823D6A52ABB`). Treat them as **one multi-district NCR report**, not six independent district reports.
- CGWB publication metadata is occasionally inconsistent with report content (see [S2]); the PDF text, not a catalog description alone, was used for the block-level numbers in the candidate matrix.
- Table values were transcribed from downloaded PDFs during this check. They have not been independently re-digitized from maps or checked against a second groundwater-level database.

## Reproducible search method

**Search date:** 2026-11-24.

### Databases and portals

1. **CGWB Publications Warehouse** — browsed the public publication list and parsed publication records/pages; candidate reports were selected by title and metadata. Key publication IDs: 926, 931, 958, 959, 994, 997, 998, 1242, 1334–1339, 1357, 1358, 1411, 1534, 1579, 1719, 1730, 1849, 2025, 2125.
2. **IMD** — rainfall information and district statistics pages; 2023 district rainfall values were cross-checked in the CGWB year book table that cites IMD/India WRIS gridded data.
3. **India WRIS and UP Ground Water Department** — landing pages checked for groundwater-level access; both require follow-up because station-level export was not confirmed.
4. **GSI Bhukosh, ASF Search, Copernicus Data Space Ecosystem** — checked as the intended geological-map and Sentinel-1 access portals. No scene query or geological-layer download was performed in this task.
5. **Crossref and OpenAlex APIs** — used to identify peer-reviewed InSAR and groundwater studies, then DOI/publisher pages were checked where accessible.
6. **USGS, IGRAC, and FAO guidance pages** — used for selection-method criteria and dataset context only.

### Search terms

Representative exact queries and filters used:

- `site:cgwb.gov.in Uttar Pradesh dynamic ground water resources 2024 over exploited blocks Meerut Muzaffarnagar Shamli Baghpat PDF`
- `site:cgwb.gov.in ground water year book Uttar Pradesh 2023-24 PDF network wells`
- `site:cgwb.gov.in aquifer mapping Uttar Pradesh Meerut Muzaffarnagar Unnao Jhansi report`
- `Uttar Pradesh groundwater InSAR subsidence Meerut Muzaffarnagar Lucknow Jhansi peer reviewed`
- OpenAlex: `western Uttar Pradesh groundwater depletion sugarcane Meerut Muzaffarnagar`
- OpenAlex: `Uttar Pradesh groundwater level trend agriculture district`
- OpenAlex: `Bundelkhand groundwater depletion Jhansi Lalitpur`
- OpenAlex: `Lucknow land subsidence groundwater InSAR`
- OpenAlex: `Delhi NCR groundwater InSAR subsidence`
- OpenAlex: `Uttar Pradesh aquifer mapping hydrogeology`
- CGWB title filters: `AQUIFER MAPPING AND MANAGEMENT`, `NAMED DISTRICT`, `Dynamic Ground Water Resources`, `Ground Water Year Book`.

Several web-search queries returned no results and some portals failed (India WRIS fetch no output; GSI Bhukosh transport error; some CGWB detail pages HTTP 500 while direct PDF downloads succeeded). Those failures are recorded above rather than treated as evidence of absence.

### Selection-method criteria

The criteria were derived from the cited methods, not from data convenience:

- **Documented stress:** prefer spatially resolved, authoritative extraction-stage/category and water-level evidence. CGWB block categories are used as screening evidence only; a category is not a trend. [S1], [S20]
- **Reference-data coverage:** check well density, record length, sampling frequency, coordinates/CRS, datum, screen/aquifer, missingness, and rainfall overlap. IGRAC guidance requires network design to match spatial variability and hydrogeology. [S3], [S20]
- **InSAR feasibility:** require a consistent Sentinel-1 track, sufficient acquisitions, manageable baselines/geometry, and a coherence test. USGS guidance flags atmosphere, vegetation, standing water, tilling, temporal separation, DEM/topographic effects, and over-smoothing as sources of error or decorrelation. [S10], [S11], [S19]
- **Hydrogeologic plausibility:** prefer alluvial, compressible, confined/semi-confined systems with a testable groundwater mechanism; treat hard-rock zones as contrast candidates unless local deformation evidence exists. [S8], [S19]
- **Validation path:** require a realistic route to independent ground records, expert review, or partner access before any validation claim. [S3], [S6], [S12], [S14], [S20]
- **Confounder control:** keep urban NCR and Lucknow deformation studies as precedent, not as proof for a rural agricultural pilot; check construction, transport infrastructure, tectonic signals, seasonal effects, and processing artefacts. [S12], [S13], [S14], [S19]

## Assumptions and placeholders

1. **No pilot district or block has been selected.** Use `Target region TBD; placeholders used until selection by project lead` in all cross-vertical drafts until SJ records AQ-01.
2. `[REGION] to be selected` denotes the final pilot boundary. It must be replaced by a versioned geometry and named districts/blocks after the decision.
3. For any block where a direct public well series cannot be confirmed, record: `No publicly available groundwater level data in [region] – may require contacting local agencies.` This is an access placeholder, not a claim about all Uttar Pradesh.
4. Where `U` appears, the item is unknown or inaccessible; it must not be scored as zero.
5. Stage of groundwater extraction above 100% in a CGWB block indicates extraction exceeding the estimated annual extractable resource under that assessment method. It is not, by itself, a measured groundwater-level trend, aquifer compaction measurement, or InSAR validation label.
6. Rainfall values summarized above are 2023 district values from [S3]/[S7]; they are screening context, not a matched seasonal covariate.
7. NAQUIM reports supply maps and conceptual aquifer information at report vintages from 2017–2024; current conditions and vector/CRS details remain unverified.
8. Sentinel-1 entries describe repository-independent archive access. No scene manifest, acquisition count, coherence map, or deformation output has been generated in this repository.
9. No partner has been contacted, no data-sharing agreement exists, and no independent ground reference has been secured.
10. “Spring flow” is `N/A` only for the current alluvial/hard-rock agricultural candidate set; if a spring-fed or karst candidate is added, this column must be replaced with a source inventory.

**Correction (2026-12-06, Week 2 check).** The C1 rainfall cell previously printed Saharanpur as **863.35 mm**. That value is Sant Kabir Nagar's 2023 total in CGWB Table 2 (printed p. 44, extracted line 1597). Saharanpur's verified total is **1,313.1 mm** (Table 2, printed p. 44, extracted line 1596): monthly sum 1,313.07 mm, monsoon 1,110.71 mm, non-monsoon 202.36 mm. The cell is corrected here; all other district rainfall values in this matrix were re-checked against Table 2 during the Week 2 package build.

## Open items before the pilot decision

| ID | Open item | Owner | Needed by | Evidence required |
|---|---|---|---|---|
| AQ-01 | Select pilot district/blocks or record no-go/conditional decision | SJ; MF and AV provide evidence | 2026-12-06 | Scored matrix, rejected alternatives, versioned boundary |
| AQ-03 | Confirm accessible well-level, rainfall, geology, and aquifer records for the selected area | MF | 2026-12-06 | Dataset manifest with URLs/files, coverage, units, coordinates/CRS, access terms, quality gaps |
| AQ-04 | Query Sentinel-1 archives and test coherence for candidate boxes | AV | 2026-12-13 | Scene manifest and feasibility run |
| AQ-05 | Confirm CRS, timestamps, canonical units, missing-value rules, and exchange formats | AC coordinates; MF/AV/AP contribute | 2026-12-06 | Contract v1 based on actual source schemas |
| AQ-06 | Determine whether available ground data support a meaningful comparison | MF | 2026-12-20 | Validation protocol and coverage assessment |
| AQ-10 | Identify realistic field/expert/partner access | MF and SJ; AP for user outreach | 2027-01-03 | Outreach log with named contacts, scope, and limits |

## References

- CGWB publications repository: <https://cgwb.gov.in/cgwbpnm/public/publications>
- CGWB groundwater-level monitoring: <https://cgwb.gov.in/en/ground-water-level-monitoring>
- India Meteorological Department: <https://mausam.imd.gov.in/responsive/rainfallinformation_swd.php>
- India WRIS: <https://indiawris.gov.in/wris/>
- Uttar Pradesh Ground Water Department: <http://upgwdonline.in/>
- GSI Bhukosh: <https://bhukosh.gsi.gov.in/Bhukosh/Public>
- ASF Sentinel-1 search: <https://search.asf.alaska.edu/>
- Copernicus Data Space Ecosystem: <https://dataspace.copernicus.eu/>
- USGS InSAR methods: <https://ca.water.usgs.gov/mojave/inSAR-methods.html>
- USGS Fact Sheet 069-03: <https://pubs.usgs.gov/fs/fs06903/>
- IGRAC GGMN: <https://un-igrac.org/data/dataset/global-groundwater-monitoring-network-ggmn-time-series/>
- IGRAC monitoring guidelines: <https://un-igrac.org/wp-content/uploads/2025/09/IGRAC-2008-GW-Monitoring-for-general-reference-purposes-Guideline.pdf>
- FAO AQUASTAT: <https://www.fao.org/aquastat/en/databases/>
- Garg et al. 2022: <https://doi.org/10.1038/s41598-021-04193-9>
- Kumar et al. 2025: <https://doi.org/10.1029/2024WR037704>
- More et al. 2025: <https://doi.org/10.1002/nsg.70020>
- Malik et al., print 2022 / online 2021: <https://doi.org/10.1016/j.asr.2021.08.032>
- Castellazzi et al. 2016: <https://doi.org/10.1111/gwat.12453>
- Chourasia & Jhariya 2020: <https://doi.org/10.1088/1755-1315/597/1/012024>

**End state:** This inventory is reviewable for the 2026-11-29 gate. It does not select a region, does not validate deformation, and does not support an operational well-failure claim.

**2026-12-11 review correction:** Removed the unsupported Mahamaya Nagar-to-Hapur rainfall crosswalk and 873.29 mm Hapur claim. The preserved Table 2 labels that row Mahamaya Nagar; no authoritative identity mapping is supplied. Hapur rainfall remains unavailable rather than substituted from another district.
