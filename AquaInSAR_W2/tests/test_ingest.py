"""Offline deterministic tests for W2 contract and ingest checks.

All fixtures are SYNTHETIC_TEST software records created in temporary
directories. They exercise validation logic only and are never AquaInSAR
observations or scientific results.
"""

from __future__ import annotations

import copy
import contextlib
import csv
import hashlib
import io
import json
import sys
import tempfile
import unittest
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE_ROOT / "src"))

from aquainsar_w2.ingest import (  # noqa: E402
    ContractError,
    load_contract,
    main,
    run_checks,
    validate_contract_structure,
    validate_csv,
)

CONTRACT_PATH = PACKAGE_ROOT / "contracts" / "AquaInSAR_Data_Contract_v1.0.0.json"
SAMPLE_REPORT = PACKAGE_ROOT / "reports" / "W2_Ingest_Sample_Report.json"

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


def make_csv(directory: Path, name: str, header: list[str], rows: list[list[str]]) -> Path:
    path = directory / name
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle)
        writer.writerow(header)
        writer.writerows(rows)
    return path


def sha256_of(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class ContractStructureTests(unittest.TestCase):
    def test_contract_is_structurally_valid(self):
        contract = load_contract(CONTRACT_PATH)
        self.assertEqual([], validate_contract_structure(contract))

    def test_duplicate_dataset_ids_detected(self):
        contract = copy.deepcopy(load_contract(CONTRACT_PATH))
        contract["datasets"].append(copy.deepcopy(contract["datasets"][0]))
        issues = validate_contract_structure(contract)
        self.assertTrue(any(i.rule_id == "VR-011" for i in issues))

    def test_invalid_pattern_detected(self):
        contract = copy.deepcopy(load_contract(CONTRACT_PATH))
        contract["datasets"][0]["schema"]["fields"][0]["pattern"] = "["
        issues = validate_contract_structure(contract)
        self.assertTrue(any(i.rule_id == "VR-011" for i in issues))

    def test_missing_description_detected(self):
        contract = copy.deepcopy(load_contract(CONTRACT_PATH))
        del contract["datasets"][0]["description"]
        issues = validate_contract_structure(contract)
        self.assertTrue(any(i.rule_id == "VR-010" and i.field == "description" for i in issues))

    def test_missing_provenance_detected(self):
        contract = copy.deepcopy(load_contract(CONTRACT_PATH))
        del contract["datasets"][0]["source_reference"]
        issues = validate_contract_structure(contract)
        self.assertTrue(any(i.rule_id == "VR-010" and i.field == "source_reference" for i in issues))

    def test_missing_ingest_section_rejected(self):
        contract = copy.deepcopy(load_contract(CONTRACT_PATH))
        del contract["ingest"]
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "no_ingest.json"
            path.write_text(json.dumps(contract), encoding="utf-8")
            with self.assertRaises(ContractError):
                load_contract(path)


class CsvValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = load_contract(CONTRACT_PATH)

    def report(self, header, row, dataset="AQS-GW-CGWB-WELL", rows=None):
        with tempfile.TemporaryDirectory() as tmp:
            selected_rows = [row] if rows is None else rows
            path = make_csv(Path(tmp), "case.csv", header, selected_rows)
            return validate_csv(path, dataset, self.contract)

    def rules(self, report):
        return [issue.rule_id for issue in report.issues]

    def test_valid_groundwater_row_passes(self):
        self.assertEqual("PASS", self.report(GW_HEADER, GW_ROW).status)

    def test_surplus_csv_values_are_rejected(self):
        report = self.report(GW_HEADER, GW_ROW + ["unlabelled measurement"])
        self.assertEqual("FAIL", report.status)
        self.assertIn("VR-001", self.rules(report))

    def test_duplicate_csv_header_is_rejected(self):
        report = self.report(GW_HEADER + ["measurement_value"], GW_ROW + ["99"])
        self.assertEqual("FAIL", report.status)
        self.assertIn("VR-001", self.rules(report))

    def test_no_value_measurement_and_optional_field_accept_reason_map(self):
        row = list(GW_ROW)
        row[7], row[10] = "", "NOT_MEASURED"
        report = self.report(
            GW_HEADER + ["datum", "missing_reason_map"],
            row + ["", json.dumps({"measurement_value": "NOT_MEASURED", "datum": "UNAVAILABLE"})],
        )
        self.assertEqual("PASS", report.status)

    def test_valid_insar_row_passes(self):
        self.assertEqual(
            "PASS",
            self.report(INSAR_HEADER, INSAR_ROW, "AQS-INSAR-S1-DISPLACEMENT").status,
        )

    def test_valid_rainfall_row_passes(self):
        self.assertEqual(
            "PASS",
            self.report(RAIN_HEADER, RAIN_ROW, "AQS-RAIN-IMD-DISTRICT").status,
        )

    def test_missing_required_column(self):
        index = GW_HEADER.index("measurement_unit")
        header = GW_HEADER[:index] + GW_HEADER[index + 1:]
        row = GW_ROW[:index] + GW_ROW[index + 1:]
        self.assertIn("VR-001", self.rules(self.report(header, row)))

    def test_invalid_date(self):
        row = list(GW_ROW)
        row[3] = "01/05/2024"
        self.assertIn("VR-004", self.rules(self.report(GW_HEADER, row)))

    def test_nonfinite_number(self):
        row = list(GW_ROW)
        row[7] = "NaN"
        self.assertIn("VR-004", self.rules(self.report(GW_HEADER, row)))

    def test_duplicate_primary_key(self):
        report = self.report(GW_HEADER, GW_ROW, rows=[GW_ROW, list(GW_ROW)])
        self.assertIn("VR-008", self.rules(report))

    def test_invalid_coordinate(self):
        row = list(GW_ROW)
        row[4] = "200.0"
        self.assertIn("VR-005", self.rules(self.report(GW_HEADER, row)))

    def test_empty_non_nullable(self):
        row = list(GW_ROW)
        row[2] = ""
        self.assertIn("VR-003", self.rules(self.report(GW_HEADER, row)))

    def test_invalid_category(self):
        row = list(GW_ROW)
        row[9] = "NOT_A_TYPE"
        self.assertIn("VR-006", self.rules(self.report(GW_HEADER, row)))

    def test_wrong_dataset_id(self):
        row = list(GW_ROW)
        row[1] = "AQS-INSAR-S1-DISPLACEMENT"
        self.assertIn("VR-014", self.rules(self.report(GW_HEADER, row)))

    def test_noncanonical_unit(self):
        row = list(GW_ROW)
        row[8] = "feet"
        self.assertIn("VR-020", self.rules(self.report(GW_HEADER, row)))

    def test_noncanonical_crs(self):
        row = list(GW_ROW)
        row[6] = "EPSG:32643"
        self.assertIn("VR-019", self.rules(self.report(GW_HEADER, row)))

    def test_outside_study_period_is_warning(self):
        row = list(GW_ROW)
        row[3] = "2010-01-01"
        report = self.report(GW_HEADER, row)
        self.assertEqual("PASS_WITH_WARNINGS", report.status)
        self.assertIn("VR-018", self.rules(report))

    def test_unexpected_column_is_warning(self):
        header = GW_HEADER + ["extra_field"]
        row = GW_ROW + ["extra"]
        report = self.report(header, row)
        self.assertEqual("PASS_WITH_WARNINGS", report.status)

    def test_empty_file_is_warning(self):
        report = self.report(GW_HEADER, GW_ROW, rows=[])
        self.assertEqual(0, report.rows_read)
        self.assertIn("VR-002", self.rules(report))

    def test_one_empty_optional_without_reason_fails(self):
        header = GW_HEADER + ["datum"]
        row = GW_ROW + [""]
        self.assertIn("VR-016", self.rules(self.report(header, row)))

    def test_shared_single_reason_passes(self):
        header = GW_HEADER + ["datum", "aquifer", "missing_reason"]
        row = GW_ROW + ["", "", "UNAVAILABLE"]
        self.assertEqual("PASS", self.report(header, row).status)

    def test_partial_reason_map_fails(self):
        header = GW_HEADER + ["datum", "aquifer", "missing_reason_map"]
        row = GW_ROW + ["", "", json.dumps({"datum": "UNAVAILABLE"})]
        self.assertIn("VR-016", self.rules(self.report(header, row)))

    def test_full_reason_map_passes(self):
        header = GW_HEADER + ["datum", "aquifer", "missing_reason_map"]
        row = GW_ROW + ["", "", json.dumps({"datum": "UNAVAILABLE", "aquifer": "UNKNOWN"})]
        self.assertEqual("PASS", self.report(header, row).status)

    def test_no_value_flag_with_value_fails(self):
        row = list(GW_ROW)
        row[10] = "NOT_MEASURED"
        self.assertIn("VR-012", self.rules(self.report(GW_HEADER, row)))

    def test_no_value_flag_with_empty_value_and_reason_passes(self):
        header = GW_HEADER + ["missing_reason"]
        row = GW_ROW + ["NOT_MEASURED"]
        row[7] = ""
        row[10] = "NOT_MEASURED"
        self.assertEqual("PASS", self.report(header, row).status)

    def test_rainfall_period_order(self):
        row = list(RAIN_ROW)
        row[5] = "2024-05-31"
        report = self.report(RAIN_HEADER, row, "AQS-RAIN-IMD-DISTRICT")
        self.assertIn("VR-015", self.rules(report))

    def test_naive_datetime_rejected(self):
        contract = copy.deepcopy(self.contract)
        fields = contract["datasets"][1]["schema"]["fields"]
        fields.append({
            "name": "observation_datetime", "type": "datetime", "required": True,
            "nullable": False, "unit": None, "description": "test field",
            "provenance": "synthetic test",
        })
        header = GW_HEADER + ["observation_datetime"]
        row = GW_ROW + ["2024-05-01 12:00:00"]
        with tempfile.TemporaryDirectory() as tmp:
            path = make_csv(Path(tmp), "naive.csv", header, [row])
            report = validate_csv(path, "AQS-GW-CGWB-WELL", contract)
        self.assertIn("VR-017", [i.rule_id for i in report.issues])

    def test_aware_datetime_accepted(self):
        contract = copy.deepcopy(self.contract)
        fields = contract["datasets"][1]["schema"]["fields"]
        fields.append({
            "name": "observation_datetime", "type": "datetime", "required": True,
            "nullable": False, "unit": None, "description": "test field",
            "provenance": "synthetic test",
        })
        header = GW_HEADER + ["observation_datetime"]
        row = GW_ROW + ["2024-05-01T12:00:00Z"]
        with tempfile.TemporaryDirectory() as tmp:
            path = make_csv(Path(tmp), "aware.csv", header, [row])
            report = validate_csv(path, "AQS-GW-CGWB-WELL", contract)
        self.assertEqual("PASS", report.status)

    def test_input_file_is_not_modified(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = make_csv(Path(tmp), "immutable.csv", GW_HEADER, [GW_ROW])
            before = sha256_of(path)
            validate_csv(path, "AQS-GW-CGWB-WELL", self.contract)
            self.assertEqual(before, sha256_of(path))


class BatchAndSampleReportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = load_contract(CONTRACT_PATH)

    def test_batch_report_is_structured_and_redacted(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp_path = Path(tmp)
            valid = make_csv(tmp_path, "valid.csv", GW_HEADER, [GW_ROW])
            invalid_row = list(GW_ROW)
            invalid_row[3] = "bad-date"
            invalid = make_csv(tmp_path, "invalid.csv", GW_HEADER, [GW_ROW, invalid_row])
            config = {
                "synthetic": True,
                "operator": "SYNTHETIC_TEST software fixture",
                "inputs": [
                    {"dataset_id": "AQS-GW-CGWB-WELL", "path": str(valid)},
                    {"dataset_id": "AQS-GW-CGWB-WELL", "path": str(invalid)},
                ],
            }
            batch = run_checks(config, self.contract, redact_prefix=tmp_path)
            payload = json.loads(json.dumps(batch.to_dict()))
            self.assertEqual("FAIL", payload["status"])
            self.assertTrue(payload["synthetic"])
            self.assertEqual("1.0", payload["report_schema_version"])
            self.assertTrue(all(i["path"].startswith("<synthetic-fixture>") for i in payload["inputs"]))

    def test_sample_report_exists_and_is_synthetic(self):
        payload = json.loads(SAMPLE_REPORT.read_text(encoding="utf-8"))
        self.assertTrue(payload["synthetic"])
        self.assertEqual("FAIL", payload["status"])
        self.assertEqual(4, len(payload["inputs"]))
        self.assertEqual("AQS-W2-SAMPLE-SYNTHETIC", payload["run_id"])

    def test_cli_output_cannot_overwrite_inputs_config_or_contract(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp)
            source = make_csv(folder, "input.csv", GW_HEADER, [GW_ROW])
            contract_path = folder / "contract.json"
            contract_path.write_bytes(CONTRACT_PATH.read_bytes())
            config = folder / "config.json"
            config.write_text(json.dumps({"inputs": [
                {"dataset_id": "AQS-GW-CGWB-WELL", "path": str(source)}
            ]}), encoding="utf-8")
            originals = {p: p.read_bytes() for p in (source, config, contract_path)}
            for output in originals:
                with self.subTest(output=output.name):
                    # Restore only these temporary test fixtures between cases.
                    for p, data in originals.items():
                        p.write_bytes(data)
                    with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                        result = main([
                            "run-checks", "--contract", str(contract_path),
                            "--config", str(config), "--output", str(output),
                        ])
                    self.assertEqual(2, result)
                    self.assertEqual(originals[output], output.read_bytes())

    def test_bad_config_types_raise_contract_error(self):
        for config in ([], {"synthetic": "false", "inputs": [{"dataset_id": "AQS-GW-CGWB-WELL", "path": "synthetic-missing.csv"}]},
                       {"inputs": [{"dataset_id": None, "path": None}]}):
            with self.subTest(config=config), self.assertRaises(ContractError):
                run_checks(config, self.contract)


if __name__ == "__main__":
    unittest.main()
