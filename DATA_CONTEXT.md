# AquaInSAR C1 data context

C1 in this audit means the union of Baghpat, Meerut, Muzaffarnagar, Saharanpur and Shamli district polygons. Use the block layer for block identification and a separate spatial denominator if scope changes.

- Raw root is `D:\AquaInSAR-source-cache\` and is read-only. DuckDB spills, logs, inventories and figures belong under `D:\AquaInSAR-work\`. Set TEMP and TMP to `D:\temp` and PIP_CACHE_DIR to `D:\cache\pip`. Scan large CSVs with bounded DuckDB memory, read the LGD Parquet in small batches and read GeoTIFF data by window.
- [File inventory](/D:/AquaInSAR-work/audit/inventory.json) records every cached file and all CSV headers, the LGD Parquet schema and available vector properties. [Raster inventory](/D:/AquaInSAR-work/audit/rasters.json) records each path, CRS, transform resolution, bounds, dimensions, datatype, nodata, mask flags and embedded units. The [Phase 1 report](reports/phase1_audit.md) links the date spans and quality profiles.
- Audit install on D used DuckDB, PyArrow, Rasterio, Shapely and Matplotlib. Polars, GeoPandas, scikit-learn, LightGBM and SHAP were absent from the starting Python and were unnecessary at this gate.
- Workflow sources are the nimrodfisher/data-analytics-skills repository at `edf0420`. Applied setup-data-context, data-context-setup and data-dictionary during inventory, and check-my-data, programmatic-eda, data-quality-audit and metric-reconciliation during audits. The DuckDB/PyArrow profiles substitute for in-memory helpers. An independent agent used the repository's analysis-reviewer instructions.

| Dataset relative to raw root | Observed grain, keys and spatial reference |
|---|---|
| `groundwater/nwic/gwl_tel_6_hourly_*_up_*.csv` | Nominal station × six hours, with irregular timestamps in the older UPGW export. Key candidate is agency + district + normalized `Station` + coordinates + `Data Acquisition Time`. `SlNo` is a row sequence. Latitude/Longitude in degrees, CRS and timestamp timezone unverified. |
| `groundwater/nwic/ground_water_level_telemetry_6_hourly_uttar_pradesh_{2025,2026}.csv` | Station Name × acquisition time, plus `Well Type`, `well_depth`, `Well Purpose`, `Aquifer Type`. Use the same scoped key with `Station Name`. Values in `Ground Water Level (M)` retain their source signs. |
| `groundwater/nwic/gwl_manual_quarterly_*_up_*.csv` | Station × manual measurement time, nominally quarterly. Preserve agency, district LGD code, station, coordinate, value and any reference elevation. |
| `groundwater/*.pdf`, root historical PDFs/text | Publication, resource assessment, or yearbook. Interpreted historical data are already represented separately in the repository's district model. PDF observations and table definitions require source-specific extraction. |
| `climate/imd/imd_rain_025_up_14_districts_monthly.csv` | One representative `grid_lon,grid_lat` point per district and month. `rainfall_mm` is a monthly total and `valid_days` measures completeness. Join by normalized district + year + month, retaining coordinates. |
| `climate/imd/rain/2004.grd` through `2025.grd` | Binary daily grids. File sizes checked against 135 × 129 float32 cells per day. Confirm byte order, origin, axis direction and missing sentinel against IMD documentation before extraction. |
| `climate/nasa_power_up_14_districts_2004_2025.csv` | Representative point by district + year + month. `PRECTOTCORR_mm_day` and `EVPTRNS_mm_day` are daily rates on monthly rows, `GWETROOT_frac` a fraction and `T2M_C` temperature. Multiply daily rainfall rate by calendar days to compare monthly totals. |
| `climate/nwic/rainfall_{tel_hr_upgw,manual_daily_cwc}_up_*.csv` | Gauge × recorded interval, keyed with agency, district, station, coordinates and timestamp. Rainfall columns are mm. Calendar aggregation needs interval coverage and an agreed timezone and interval convention. |
| `insar/licsar/{027A_05990_131313,136D_06053_131313}/` | Pixel × frame for velocity, E/N/U vectors and 12/24-day mean coherence. EPSG:4326 at ~0.001°. Use pixel offset within raster grid, frame ID, product name and footprint polygon. Epoch and interferogram indexes use dates and date pairs, respectively. Other cached frames are indexed but featured products were audited on these two frames. |
| `dem/Copernicus_DSM_COG_10_N{28,29,30}_00_E077_00_DEM.tif` | EPSG:4326 DSM, 1 arcsecond cells, no nodata tag in these files. Tile footprint coverage is not an internal valid-data check. |
| `landcover/ESA_WorldCover_10m_2021_v200_{N27E075,N30E075}_Map.tif` | 2021 class per EPSG:4326 cell, 0.0000833333° and nodata 0. |
| `hydrogeology/soilgrids/*.tif` and `hydrogeology/naquim_*.pdf` | Texture/bulk density per EPSG:4326 cell (~0.0020833°, nodata −32768) and depth interval in filename. Confirm SoilGrids scale per variable before use. NAQUIM PDFs provide report-level aquifer evidence, not a pixel or well-screen lookup. |
| `gnss/{DELH,DRDN,MAT4,IITK,...}.{IGS20,IN}.tenv3` | Site × daily solution × frame. Date is `YYMMMDD`, up in metres is `u0(m) + ____up(m)`. Longitude may wrap below −180°. Preserve solution frame and uncertainty columns. |
| `boundaries/UTTAR_PRADESH_DISTRICTS.geojson` | District geometry EPSG:4326, `Dist_LGD` for district join and `dtname` for matching source label. Equal-area calculations use EPSG:6933. |
| `boundaries/LGD_Blocks.parquet`, `C1_LGD_BLOCKS.geojson`, UP block/subdistrict layers | LGD Parquet has 7,146 rows, WKB geometry, and `state_lgd`, `dist_lgd`, `block_lgd`, `block_ver`. No explicit CRS in GeoParquet metadata, whose default is CRS84. Batched tabular filter found 43 C1 blocks. Cached district, block and subdistrict perimeters are distinct. |

Depth below ground level is positive down. Elevation or head in metres AMSL is positive up and requires a compatible surveyed reference elevation to convert. A negative telemetry value could be signed relative to a measuring point. The signed-depth interpretation and the meaning of `RL_MSL` still need source confirmation. Preserve raw signs, negative sentinels and reference metadata during audit, and quarantine suspect data ahead of harmonization.

E/N/U describe LOS viewing geometry. Verified N-vector ranges are roughly −0.12 to −0.10 over C1. A two-track vertical/east solution needs an explicit north-motion assumption and compatible epochs, LOS sign, units and reference. The velocity files have no declared nodata value, so a finite pixel cannot establish validity. The coherence products are bytes with nodata 0 and scale tag 1. Normalizing bytes by 255 is a **provisional screening assumption** requiring product confirmation. The frame epoch indexes do not establish the velocity fit window.

Meerut (14.28%) and Muzaffarnagar (5.20%) extend east of 78°E. Saharanpur does not. Tile edges and the DEM half-cell offset matter for static covariates. GNSS overlap in the frame indexes is not proof of a stable datum tie.

## Same-well model outputs

| Output | Grain and use |
|---|---|
| `data/processed/c1_upgw_monthly_v1.parquet` | One screened monthly median per `station_key` and `period` in the main UPGW network. |
| `data/processed/c1_upgw_forecast_v1.parquet` | One row per `station_key` and forecast-origin `period`. Includes `label_month` and `drawdown_m`, the following month's median depth minus the origin month's median depth. |
| `models/c1_drawdown_holdout_v1.parquet` | Predictions, observations, and baseline estimates for eligible 2025 well-months. |
| `models/c1_drawdown_v1.json` | Evaluation metrics, model selection results, and diagnostics. |

These paths are relative to `D:\AquaInSAR-work\`. From the repository root, run the feature builder followed by the training script using the audit environment on `D:`. The modeling report lists installation and execution commands. [Feature builder](src/features/build.py) · [Training script](src/models/train_drawdown.py) · [Reproduction instructions](reports/phase3_modeling_report.md#audit-checks-and-reproduction)

[Feature table](/D:/AquaInSAR-work/data/processed/c1_upgw_forecast_v1.parquet) · [Held-out predictions](/D:/AquaInSAR-work/models/c1_drawdown_holdout_v1.parquet) · [Evaluation results](/D:/AquaInSAR-work/models/c1_drawdown_v1.json)
