"""Build a local release archive with verified artifact and dataset checksums."""
import argparse
import hashlib
import json
from pathlib import Path
import zipfile

HERE = Path(__file__).resolve().parent


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--work", type=Path, default=Path("D:/AquaInSAR-work"))
    parser.add_argument("--output", type=Path, default=Path("D:/AquaInSAR-work/releases/c1-model-v1.zip"))
    parser.add_argument("--include-data", action="store_true",
                        help="include derived datasets after verifying their redistribution terms")
    args = parser.parse_args()
    manifest = json.loads((HERE / "artifacts/datasets.json").read_text())
    files = {p: "runtime/artifacts/" + p.name for p in (HERE / "artifacts").iterdir() if p.is_file()}
    files.update({HERE / p: "runtime/" + p for p in ("predict.py", "inference-lock.txt")})
    for relative in ["models/c1_drawdown_v1.joblib", "models/c1_drawdown_v1.json"]:
        files[args.work / relative] = relative
    if args.include_data:
        for item in manifest["derived"]:
            path = args.work / item["path"]
            if hashlib.sha256(path.read_bytes()).hexdigest() != item["sha256"]:
                raise ValueError(f"Dataset checksum mismatch: {path}")
            files[path] = item["path"]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    temp = args.output.with_suffix(".part")
    with zipfile.ZipFile(temp, "w", zipfile.ZIP_DEFLATED) as archive:
        for path, name in files.items():
            archive.write(path, name)
        checksums = {name: hashlib.sha256(path.read_bytes()).hexdigest() for path, name in files.items()}
        archive.writestr("checksums.json", json.dumps(checksums, indent=2))
    temp.replace(args.output)
    print(args.output)


if __name__ == "__main__":
    main()
