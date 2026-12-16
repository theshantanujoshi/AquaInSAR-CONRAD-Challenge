"""Generate the W2 sample ingest report from clearly labelled synthetic fixtures.

This script is a software demonstration only. It creates temporary CSV files,
runs the real ingest checker, and writes a report whose input paths are redacted
to <synthetic-fixture>. No output is an AquaInSAR observation or scientific result.

Usage (from <repo-root>)::

    python software/AquaInSAR_W2/scripts/generate_sample_report.py
"""

from __future__ import annotations

import csv
import json
import sys
import tempfile
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(PACKAGE_ROOT / "src"))

from aquainsar_w2.ingest import load_contract, run_checks  # noqa: E402

CONTRACT = PACKAGE_ROOT / "contracts" / "AquaInSAR_Data_Contract_v1.0.0.json"
OUTPUT = PACKAGE_ROOT / "reports" / "W2_Ingest_Sample_Report.json"

GW_HEADER = [
    "observation_id", "dataset_id", "station_id", "observation_date",
    "longitude", "latitude", "crs", "measurement_value", "measurement_unit",
    "measurement_type", "quality_flag", "source_reference", "retrieval_date",
    "processing_lineage",
]
GW_ROW = [
    "SYNTHETIC_TEST-GW-001", "AQS-GW-CGWB-WELL", "SYNTHETIC_TEST-ST-01",
    "2024-05-01", "79.5", "26.8", "EPSG:4326", "12.4", "m_bgl",
    "WATER_LEVEL_DEPTH_BGL", "VALID", "SYNTHETIC_TEST source", "2026-12-05",
    "SYNTHETIC_TEST lineage",
]
INSAR_HEADER = [
    "observation_id", "dataset_id", "pixel_id", "longitude", "latitude", "crs",
    "acquisition_date", "platform", "relative_orbit", "pass_direction",
    "measurement_convention", "deformation_value", "deformation_unit",
    "quality_flag", "source_reference", "processing_lineage",
]
INSAR_ROW = [
    "SYNTHETIC_TEST-INSAR-001", "AQS-INSAR-S1-DISPLACEMENT", "PIXEL-1",
    "79.5", "26.8", "EPSG:4326", "2024-05-01", "SENTINEL-1A", "65",
    "ASCENDING", "LOS", "-3.2", "mm", "VALID", "SYNTHETIC_TEST source",
    "SYNTHETIC_TEST lineage",
]
RAIN_HEADER = [
    "observation_id", "dataset_id", "location_id", "observation_date",
    "period_start", "period_end", "longitude", "latitude", "crs",
    "rainfall_value", "rainfall_unit", "accumulation_period",
    "source_spatial_support", "quality_flag", "source_reference",
    "retrieval_date", "processing_lineage",
]
RAIN_ROW = [
    "SYNTHETIC_TEST-RAIN-001", "AQS-RAIN-IMD-DISTRICT", "DIST-1",
    "2024-06-01", "2024-06-01", "2024-06-30", "79.5", "26.8", "EPSG:4326",
    "125.4", "mm", "MONTH", "DISTRICT_AGGREGATE", "VALID",
    "SYNTHETIC_TEST source", "2026-12-05", "SYNTHETIC_TEST lineage",
]


def write_csv(path: Path, header: list[str], rows: list[list[str]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(header)
        writer.writerows(rows)


def main() -> int:
    contract = load_contract(CONTRACT)
    with tempfile.TemporaryDirectory(prefix="aquainsar_w2_sample_") as tmp_name:
        tmp = Path(tmp_name)
        write_csv(tmp / "gw_valid.csv", GW_HEADER, [GW_ROW])
        write_csv(tmp / "insar_valid.csv", INSAR_HEADER, [INSAR_ROW])
        write_csv(tmp / "rain_valid.csv", RAIN_HEADER, [RAIN_ROW])
        invalid = list(GW_ROW)
        invalid[0] = "SYNTHETIC_TEST-GW-001"   # duplicate observation_id
        invalid[3] = "01/05/2024"              # invalid date
        invalid[4] = "200.0"                   # out-of-range longitude
        invalid[8] = "feet"                    # non-canonical unit
        invalid[1] = "AQS-INSAR-S1-DISPLACEMENT"  # wrong dataset id
        write_csv(tmp / "gw_invalid.csv", GW_HEADER, [GW_ROW, invalid])

        config = {
            "synthetic": True,
            "operator": "SYNTHETIC_TEST software fixture",
            "inputs": [
                {"dataset_id": "AQS-GW-CGWB-WELL", "path": str(tmp / "gw_valid.csv")},
                {"dataset_id": "AQS-INSAR-S1-DISPLACEMENT", "path": str(tmp / "insar_valid.csv")},
                {"dataset_id": "AQS-RAIN-IMD-DISTRICT", "path": str(tmp / "rain_valid.csv")},
                {"dataset_id": "AQS-GW-CGWB-WELL", "path": str(tmp / "gw_invalid.csv")},
            ],
        }
        batch = run_checks(
            config,
            contract,
            run_id="AQS-W2-SAMPLE-SYNTHETIC",
            operator="SYNTHETIC_TEST software fixture",
            redact_prefix=tmp,
        )

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(
        json.dumps(batch.to_dict(), indent=2, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    print(f"Wrote {OUTPUT} (status={batch.status}, synthetic=True)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
