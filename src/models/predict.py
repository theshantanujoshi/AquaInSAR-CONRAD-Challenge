"""Predict next-month signed drawdown from prepared features in CSV or Parquet."""
import argparse
import hashlib
import json
from pathlib import Path

import lightgbm as lgb
import numpy as np
import pandas as pd

ARTIFACTS = Path(__file__).with_name("artifacts")


def predict(frame, artifacts=ARTIFACTS):
    manifest = json.loads((artifacts / "manifest.json").read_text(encoding="utf-8"))
    path = artifacts / "model.txt"
    if hashlib.sha256(path.read_bytes()).hexdigest() != manifest["model_sha256"]:
        raise ValueError("Model checksum mismatch")
    features = manifest["features"]
    if not frame.columns.is_unique:
        raise ValueError("Duplicate input columns")
    missing = sorted(set(features) - set(frame.columns))
    if missing:
        raise ValueError(f"Missing features: {missing}")
    values = frame[features].apply(pd.to_numeric, errors="raise").astype(float)
    if np.isinf(values.to_numpy()).any():
        raise ValueError("Infinite feature values")
    if values.isna().all(axis=1).any():
        raise ValueError("Input row has no observed features")
    model = lgb.Booster(model_file=str(path))
    if model.feature_name() != features:
        raise ValueError("Model feature order disagrees with manifest")
    return model.predict(values, num_threads=2)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    if args.input.resolve() == args.output.resolve():
        raise ValueError("Output must differ from input")
    frame = pd.read_parquet(args.input) if args.input.suffix == ".parquet" else pd.read_csv(args.input)
    frame["predicted_drawdown_m"] = predict(frame)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(args.output, index=False)


if __name__ == "__main__":
    main()
