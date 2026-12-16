# C1 same-well monthly drawdown model

**Independent review verdict: SHIP WITH CAVEATS for the retrospective study. FIX FIRST before operational forecasting.** The selected LightGBM model reduced 2025 mean absolute error from 0.517 m to 0.481 m, a 7.0% improvement over the no-change baseline. Five changes above 10 m accounted for 97.6% of its squared error. The largest change was +92.30 m, followed a month later by −84.10 m at the same Meerut well. Keep these observations in the headline score pending source-record verification. [Evaluation JSON](/D:/AquaInSAR-work/models/c1_drawdown_v1.json) · [Assumptions](phase3_assumptions.md)

## Target and feature snapshot

The approved Task B predicts next calendar month's median depth minus this month's median depth at the same well. The unit is metres, positive down under the provisional telemetry sign convention. The NWIC catalog describes depth below ground but does not state the sign encoding or measurement datum. The model treats nonpositive values within the accepted range as signed below-ground depths and rejects ambiguous readings. This convention needs confirmation before interpreting the estimates as physical drawdown.

Bounded DuckDB scans selected the main 2021–25 UPGW export. Station coordinates had to fall inside the stated district. Each daily median needed at least two screened six-hour slots and each monthly median needed reliable days covering at least 75% of the calendar month. Rejected inputs include timestamp conflicts, invalid readings, isolated spikes, and flat runs. QA windows stay inside calendar months. Consecutive reliable months yielded **6,285 monthly records and 5,799 forecast origins**. The source dates provide a 2025 holdout. The unmatched 2026 network has no reliable identity bridge to this feature table. [ETL counts and input hashes](/D:/AquaInSAR-work/audit/task_b_etl.json)

Groundwater features include changes over 1, 3, 6 and 12 months, a rolling trend, and prior completed May/August/November recovery proxies. Missing months stay explicit in a calendar spine. Climate joins use the previous calendar month or earlier and require complete windows. Rainfall minus POWER transpiration is a proxy for water balance, with total evapotranspiration still to be sourced. DEM, landcover and SoilGrids use 250 m buffers with bounded reads. DEM, landcover and clay were present for 5,684, 5,733 and 4,310 origins respectively. Join row count was unchanged and station-month keys stayed unique.

The approved target uses the main UPGW network. Enriched well attributes and radar velocities were excluded because Gate 1 found no well crosswalk and unresolved radar coherence and reference metadata. This run does not produce a vertical/east-west deformation feature store.

## Validation and results

We selected models by mean MAE over expanding splits with validation label years 2023 and 2024. Reserved coordinate groups were absent in all fitting and model selection. The selected model was refit on 3,509 eligible development examples through 2024, then evaluated on 2025. An unseen group can supply its own older observations as forecast inputs, with no matching location group in training. This tests transfer to monitored wells with history. One held-out station key lies within 100 m of a training key, so this is a rounded-location holdout and does not establish geographically separated transfer.

| 2025 comparisons | Cases | LightGBM MAE (m) | No-change MAE (m) | Seasonal or no-change MAE (m) |
|---|---:|---:|---:|---:|
| All | 1,346 | 0.481 | 0.517 | 0.529 |
| Seen well keys | 1,067 | 0.535 | 0.576 | 0.584 |
| Reserved location groups | 274 | 0.274 | 0.291 | 0.321 |
| Other new well keys | 5 | 0.176 | 0.296 | 0.296 |

The seasonal rule uses the same change one year earlier where available (379 of 1,346 cases), with no change as its fallback. Whole-holdout RMSE is **3.706 m**, R² is **0.0082**, and mean error is **+0.088 m**. MAE improves in four districts. In Meerut it rises from 0.666 to 0.674 m.

| Best validation choice for each feature set or model family | 2025 MAE (m) |
|---|---:|
| Groundwater history and calendar | 0.496 |
| Static terrain, surface soils, land cover and calendar | 0.521 |
| Climate and calendar | 0.540 |
| Multimodal LightGBM | 0.481 |
| Tuned Ridge | 0.609 |
| Tuned XGBoost | 0.503 |

Calibration of observed on predicted changes has a slope of **1.43**. A diagnostic radius of **±1.02 m** from 2024 errors covers **94.4%** of 2025 outcomes. The model selection process also used 2024, so this is a historical band without a prospective coverage guarantee. Moran’s I for site-mean signed residuals is **−0.0069** across 347 sites (six nearest neighbors, 999 permutations, p = 0.462). This test does not rule out structure at other scales. SHAP attributions rank seasonal phase, recent drawdown and the six-month precipitation-minus-transpiration proxy highest. They describe fitted associations. Clay attribution cannot establish a subsidence mechanism for this groundwater-only target.

[Holdout error chart](/D:/AquaInSAR-work/figures/task_b_holdout.png) · [Residual map](/D:/AquaInSAR-work/figures/task_b_residuals.png) · [SHAP chart](/D:/AquaInSAR-work/figures/task_b_shap.png)

## Audit checks and reproduction

Applied the analytics library's SQL review and time-series analysis for ETL, and visualization builder, analysis documentation, explain methodology and analysis QA for evaluation. The reviewer identified an initial look-ahead in sensor QA that was fixed by calendar-month partitions. An executable regression check verifies that a subsequent month's reading has no influence on the current month's aggregation. The reviewer independently checked all 5,799 labels, climate offsets, station key isolation, squared-error concentration, and metrics. SQL lint warnings for the intentional station-by-month spine and grouped joins were reviewed with grain checks. The bundled QA runner returned four passes.

```powershell
$env:TEMP = 'D:\temp'
$env:TMP = $env:TEMP
$env:PIP_CACHE_DIR = 'D:\cache\pip'
$py = 'D:\AquaInSAR-work\venv\Scripts\python.exe'
& $py -m pip install -r src/models/requirements.txt
& $py -B -m unittest discover -s src/features -v
& $py -B src/features/build.py
& $py -B src/models/train_drawdown.py
```

[Feature table](/D:/AquaInSAR-work/data/processed/c1_upgw_forecast_v1.parquet) · [Held-out predictions](/D:/AquaInSAR-work/models/c1_drawdown_holdout_v1.parquet) · [Model artifact](/D:/AquaInSAR-work/models/c1_drawdown_v1.joblib) · [QA output](/D:/AquaInSAR-work/audit/task_b_qa_runner.json)
