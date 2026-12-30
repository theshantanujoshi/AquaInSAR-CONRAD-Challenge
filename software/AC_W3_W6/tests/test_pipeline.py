"""Offline deterministic tests for AC W3-W6 analytics.

Synthetic deformation fixtures are labelled SYNTHETIC_TEST and used only to
exercise software matching logic. They are not AquaInSAR observations.
"""

from __future__ import annotations

import csv
import json
import sys
import tempfile
import unittest
from datetime import date, timedelta
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE_ROOT / "src"))
sys.path.insert(0, str(PACKAGE_ROOT.parent / "AquaInSAR_W2" / "src"))

from ac_w3_w6.common import HISTORY, MF_REFERENCE, PACKAGE_ROOT as PKG, ROOT, sha256_file  # noqa: E402
from ac_w3_w6.w3_join import build_join  # noqa: E402
from ac_w3_w6.w4_baseline import evaluate_baseline  # noqa: E402
from ac_w3_w6.w5_evaluate import evaluate_indicator  # noqa: E402
from ac_w3_w6.w6_freeze import build_output_layer  # noqa: E402

INSAR_HEADER = [
    "observation_id", "dataset_id", "pixel_id", "longitude", "latitude", "crs",
    "acquisition_date", "platform", "relative_orbit", "pass_direction",
    "measurement_convention", "deformation_value", "deformation_unit",
    "quality_flag", "source_reference", "processing_lineage", "district",
]


def synthetic_insar_row(observation_id: str, acquisition_date: str, district: str) -> list[str]:
    return [
        observation_id, "AQS-INSAR-S1-DISPLACEMENT", "PIXEL-1", "79.5", "26.8",
        "EPSG:4326", acquisition_date, "SENTINEL-1A", "65", "ASCENDING", "LOS",
        "-3.2", "mm", "VALID", "SYNTHETIC_TEST source", "SYNTHETIC_TEST lineage", district,
    ]


def write_insar_csv(path: Path, rows: list[list[str]]) -> Path:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(INSAR_HEADER)
        writer.writerows(rows)
    return path


class W3JoinTests(unittest.TestCase):
    def test_real_data_join_coverage_and_agreement(self):
        rows, coverage = build_join()
        self.assertEqual(362, len(rows))
        self.assertEqual("NOT_AVAILABLE", coverage["sources"]["deformation"]["status"])
        self.assertEqual(362, coverage["mf_vs_history_share_agreement"]["paired_campaigns"])
        self.assertLess(coverage["mf_vs_history_share_agreement"]["max_abs_diff_pp"], 0.01)
        self.assertEqual(16, coverage["sources"]["mf_rainfall_2023"]["campaign_matches"])
        self.assertTrue(all(row["mf_record_id_share"] and row["mf_record_id_count"] for row in rows))

    def test_synthetic_deformation_matches_within_window(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = write_insar_csv(
                Path(tmp) / "synthetic_insar.csv",
                [synthetic_insar_row("SYNTHETIC_TEST-OBS-1", "2023-05-03", "Baghpat")],
            )
            rows, coverage = build_join(path, window_days=15)
        matched = [r for r in rows if r["deformation_status"] == "MATCHED"]
        self.assertEqual(1, len(matched))
        self.assertEqual("SYNTHETIC_TEST-OBS-1", matched[0]["deformation_observation_id"])
        self.assertEqual("2023", str(matched[0]["year"]))
        self.assertEqual(1, coverage["sources"]["deformation"]["matched"])

    def test_invalid_deformation_csv_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            row = synthetic_insar_row("SYNTHETIC_TEST-OBS-2", "2023-05-03", "Baghpat")
            row[6] = "bad-date"
            path = write_insar_csv(Path(tmp) / "bad_insar.csv", [row])
            with self.assertRaises(ValueError):
                build_join(path)

    def test_inputs_are_not_modified(self):
        before = (sha256_file(MF_REFERENCE), sha256_file(HISTORY))
        build_join()
        self.assertEqual(before, (sha256_file(MF_REFERENCE), sha256_file(HISTORY)))


class W4W5W6Tests(unittest.TestCase):
    def test_w4_reproduces_published_holdout_metrics(self):
        results = evaluate_baseline()
        check = results["cross_check_against_existing_evaluation"]["published_holdout_mae_pp"]
        reproduced = results["cross_check_against_existing_evaluation"]["reproduced_holdout_mae_pp"]
        self.assertAlmostEqual(check["estimate"], reproduced["seasonal_estimate"], places=4)
        self.assertAlmostEqual(check["previous"], reproduced["carry_forward"], places=4)
        self.assertEqual("NO-MODEL", results["model_no_model_decision"]["satellite_risk_classification"])

    def test_w5_verdict_and_threshold_diagnostic(self):
        results = evaluate_indicator()
        self.assertFalse(results["verdict"]["risk_classification_justified"])
        self.assertFalse(results["verdict"]["forecasting_justified"])
        self.assertFalse(results["verdict"]["operational_alert_justified"])
        diag = results["exploratory_threshold_diagnostic"]["seasonal_baseline"]
        self.assertEqual(126, diag["n"])
        self.assertEqual(diag["n"], diag["tp"] + diag["fp"] + diag["fn"] + diag["tn"])
        self.assertEqual("EXPLORATORY_ONLY_NOT_A_VALIDATED_CLASSIFIER",
                         results["exploratory_threshold_diagnostic"]["status"])

    def test_w6_output_layer_and_manifest(self):
        rows = build_output_layer()
        self.assertEqual(140, len(rows))
        self.assertTrue(all(r["deformation_status"] == "NOT_AVAILABLE" for r in rows))
        self.assertTrue(all(r["warning_status"] == "NOT_SUPPORTED" for r in rows))
        manifest = json.loads((PKG / "reports/manifest.json").read_text(encoding="utf-8"))
        for name, entry in manifest["inputs"].items():
            path = ROOT / entry["path"]
            self.assertEqual(entry["sha256"], sha256_file(path), f"hash mismatch for {name}")
        self.assertEqual(140, manifest["outputs"]["output_layer"]["rows"])


if __name__ == "__main__":
    unittest.main()
