# C1 drawdown model package

The native LightGBM model and ordered feature contract are committed in [the artifact manifest](artifacts/manifest.json). The model estimates next month's signed groundwater drawdown from prepared well-month features. The [research report](../../reports/phase3_modeling_report.md) documents the provisional datum and evaluation.

## Run inference

Use Python 3.12. From the repository root:

```powershell
$env:TEMP = 'D:\temp'
$env:TMP = $env:TEMP
$env:PIP_CACHE_DIR = 'D:\cache\pip'
python -m venv D:\AquaInSAR-work\inference-venv
$py = 'D:\AquaInSAR-work\inference-venv\Scripts\python.exe'
& $py -m pip install -r src/models/inference-lock.txt
& $py src/models/predict.py D:\AquaInSAR-work\data\processed\c1_upgw_forecast_v1.parquet D:\AquaInSAR-work\predictions.csv
```

Provide all numeric feature columns listed in the manifest. Nulls follow the trained tree's missing-value paths. The script checks the checksum, required columns and infinite values, reorders features, and appends predicted_drawdown_m. The [inference lock](inference-lock.txt) pins runtime dependencies. The [full environment snapshot](environment-lock.txt) captures the Windows Python 3.12 audit/training environment. CI tests native inference on Linux. Retraining results can vary across platforms or library versions.

## Datasets and release assets

The [dataset manifest](artifacts/datasets.json) records the derived table shapes and hashes, raw input checksums and NWIC resource URLs. Rebuilding requires the cached inputs described in [DATA_CONTEXT.md](../../DATA_CONTEXT.md) and the [feature builder](../features/build.py).

The NWIC catalog labels telemetry “Other (Open)” without a license URL. Verify source-specific redistribution terms before uploading processed datasets containing observations and coordinates. The committed inference smoke inputs are synthetic software fixtures.

Run the bundle command in the existing training environment:

```powershell
& D:\AquaInSAR-work\venv\Scripts\python.exe src/models/bundle.py
```

The output is D:\AquaInSAR-work\releases\c1-model-v1.zip. It contains the native model, feature contract, runtime, evaluation, trusted joblib artifact and per-file checksums. Extract it, install runtime/inference-lock.txt and invoke runtime/predict.py. Load joblib files only from a trusted source. The bundle supports --work and --output for alternate locations. After confirming redistribution terms, --include-data verifies and includes the derived Parquet files. Review contents before publishing a versioned release asset.

[Compatibility tests](test_package.py) check synthetic prediction parity, feature-order handling and malformed input rejection.
