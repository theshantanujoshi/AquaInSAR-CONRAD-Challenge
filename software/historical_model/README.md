# Historical district groundwater model

The model estimates the share of sampled locations with groundwater at least 20 metres below ground level in the next survey campaign. Researchers can compare that estimate with the subsequent survey for the same district. Its strongest improvement over the first atlas regression is on the original January 2024 task, where mean absolute error falls from 8.88 to 6.74 percentage points. Carry-forward reaches 5.78 on that task.

## Data and source checks

CGWB describes a monitoring network with four regional campaigns each year. Its national historical tables contain dated measurements of unconfined groundwater depth at named, geolocated sites. We used five official PDFs covering January, pre-monsoon (two volumes), August and post-monsoon. The package uses the 14 candidate districts already in the atlas and a common study window starting in 2004. The last observations are pre-monsoon 2024. See the [monitoring archive](https://cgwb.gov.in/en/ground-water-level-monitoring), [exact URLs, hashes, extraction counts and page counts](sources.json), and [district aggregates](history.csv).

The source PDFs contain 13,090 accepted readings for this selection, yielding 1,082 district-campaign records. Ingestion matches the printed state and district names and parses the coordinates, two-digit survey date and depth from the end of each complete row. The campaign comes from the publication and the date must fall in its accepted months. Pre-monsoon is a campaign label covering April–June in the filter. Coordinates must fall within a broad Uttar Pradesh envelope and depths within 0–200 m. Source-specific counts include rejected candidate rows. Exact-name matching and complete-row parsing can omit historical spellings or wrapped rows.

Within each district and campaign, distinct printed coordinate pairs define sampling locations. Multiple depths at one location contribute their median. The target is 100 times the count with median depth at least 20 m divided by the location count. Coordinates can conflate co-located wells or change with reporting precision. Counts describe that campaign's sample. Changing network membership and incomplete historical coverage affect interpretation.

We cross-checked the reconstruction against all 56 overlapping district observations in the [published yearbook extract](../../deliverables/week-02/data/AQS-W02-MF-groundwater-level-summary.v1.0.0.csv). Counts agree in 53 cases and the deep share agrees to within one percentage point in 55. Meerut pre-monsoon 2023 has two extra sampled locations in the archive and a 12.5-point lower share. Both versions remain traceable in the evaluation. These publications share an originating agency and overlapping observations.

## Training and evaluation

Each prediction requires an observation in the immediately preceding campaign and the same campaign one year earlier. We drop 119 district-campaign rows without these lags. Four candidate predictors use only observations before the target:

1. Share at the preceding campaign.
2. Share at the same campaign one year earlier.
3. Preceding share adjusted by the median change for this seasonal transition over up to five previous years, clipped to 0–100%.
4. Median share at this campaign over up to five previous years.

We minimize mean absolute error (MAE) over convex combinations in steps of 0.1. We fit on 695 examples through 2018 and compare pooled versus season-specific weights on 128 examples from 2019–21. Pooled weights win among the fitted models (5.45 versus 6.20 pp). Carry-forward is stronger on validation (4.89 pp). After refitting the pooled model through 2021, the weights are 0.5, 0.3, 0.2 and 0.0 respectively. All subsequent predictions use those weights. For later holdout campaigns, the features can use measurements from earlier holdout campaigns, as in one-survey-ahead evaluation. Availability is assumed by survey date; historical publication delays were not measured.

| Evaluation, MAE in percentage points | Cases | Carry-forward | Same season a year ago | Seasonal model |
|---|---:|---:|---:|---:|
| Historical archive, Jan 2022–Jan 2024 | 126 | 8.46 | 10.15 | 8.32 |
| Additional pre-monsoon 2024 campaign | 14 | 13.02 | 12.19 | 10.16 |
| Original January 2024 yearbook task | 14 | 5.78 | 9.35 | 6.74 |

The last row is a paired comparison against the original atlas regression (8.88 pp). It uses the original yearbook inputs for the three preceding 2023 surveys and the historical archive for earlier lags. January overlaps the first row. These results must not be averaged across rows.

The new model beats carry-forward in five of the nine primary holdout campaigns. Across the 24 cases with only one or two sampled locations, errors are large (20.97 pp versus 22.22 for carry-forward). Across the other 102 cases, carry-forward is slightly better (5.22 versus 5.34). The archive provides evidence for seasonal modeling; the mixed results support keeping carry-forward alongside it. The experiment covers previously observed districts and one-step horizons. It does not establish future-year accuracy, groundwater depletion, radar displacement or individual well-failure risk.

## Reproduce the experiment

From the repository root, run:

```sh
python software/historical_model/train.py --check
python -m unittest discover -s software/historical_model -v
```

Python 3.12 and its standard library suffice for training. Run without `--check` to rebuild the machine-readable [evaluation](evaluation.json) and the offline atlas summary. The evaluation includes the dataset hash, exact coefficients, split sizes, per-campaign and per-district errors, sample-size slices, and individual held-out predictions.

For a full source rebuild, provide a disk cache with room for about 250 MB of PDFs and extracted text, internet access for the first download, and Xpdf `pdftotext` (tested with 4.00):

```sh
python software/historical_model/ingest.py /path/to/cgwb-cache --pdftotext /path/to/pdftotext
python software/historical_model/train.py --check
```

The extractor verifies each PDF hash and full page count. Raw extraction keeps each reading with its state, district and date in content order. The repo stores derived district counts and source provenance. The cache retains the original publications for spot checks.
