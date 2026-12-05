"""Consistency checks for W2 human-readable and machine-readable deliverables."""

from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

PACKAGE_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PACKAGE_ROOT / "src"))

from aquainsar_w2.ingest import load_contract  # noqa: E402

CONTRACT_JSON = PACKAGE_ROOT / "contracts" / "AquaInSAR_Data_Contract_v1.0.0.json"
CONTRACT_MD = PACKAGE_ROOT / "contracts" / "AquaInSAR_Data_Contract_v1.0.0.md"
README = PACKAGE_ROOT / "README.md"
SAMPLE_REPORT = PACKAGE_ROOT / "reports" / "W2_Ingest_Sample_Report.json"
QA_REPORT = PACKAGE_ROOT / "reports" / "W2_QA_Report.md"
LOG = PACKAGE_ROOT / "logs" / "AishwaryLogW2.txt"


class DocumentationConsistencyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.contract = json.loads(CONTRACT_JSON.read_text(encoding="utf-8"))
        cls.contract_md = CONTRACT_MD.read_text(encoding="utf-8")
        cls.readme = README.read_text(encoding="utf-8")

    def test_contract_id_version_and_status_agree(self):
        header = self.contract["contract"]
        for value in (header["id"], header["version"], header["status"]):
            self.assertIn(value, self.contract_md)

    def test_every_dataset_and_field_is_documented(self):
        for dataset in self.contract["datasets"]:
            with self.subTest(dataset=dataset["dataset_id"]):
                self.assertIn(dataset["dataset_id"], self.contract_md)
            for definition in dataset.get("schema", {}).get("fields", []):
                with self.subTest(field=definition["name"]):
                    self.assertIn(f"`{definition['name']}`", self.contract_md)

    def test_every_validation_rule_is_documented(self):
        for rule in self.contract["validation_rules"]:
            with self.subTest(rule=rule["id"]):
                self.assertIn(rule["id"], self.contract_md)
                self.assertIn(rule["severity"], self.contract_md)

    def test_provisional_decisions_are_documented(self):
        for item in self.contract["contract"]["decision_status"]["adopted_provisional"]:
            with self.subTest(item=item["id"]):
                self.assertIn(item["id"], self.contract_md)
        self.assertIn("ADOPTED PROVISIONAL", self.contract_md)

    def test_readme_references_package_artifacts(self):
        for token in (
            "AquaInSAR_W2",
            "AquaInSAR_Data_Contract_v1.0.0.json",
            "ingest.py",
            "W2_Ingest_Sample_Report.json",
            "SYNTHETIC_TEST",
        ):
            with self.subTest(token=token):
                self.assertIn(token, self.readme)

    def test_machine_contract_loads(self):
        contract = load_contract(CONTRACT_JSON)
        self.assertEqual("AQS-DC", contract["contract"]["id"])
        self.assertEqual("1.0.0", contract["contract"]["version"])
        self.assertEqual(20, len(contract["validation_rules"]))

    def test_qa_report_and_log_exist(self):
        self.assertTrue(QA_REPORT.exists())
        self.assertTrue(LOG.exists())
        self.assertIn("AQUAINSAR — WEEK 2 ENGINEERING LOG", LOG.read_text(encoding="utf-8"))

    def test_sample_report_schema(self):
        payload = json.loads(SAMPLE_REPORT.read_text(encoding="utf-8"))
        self.assertEqual("1.0", payload["report_schema_version"])
        self.assertTrue(payload["synthetic"])
        self.assertIn(payload["status"], {"PASS", "PASS_WITH_WARNINGS", "FAIL"})


if __name__ == "__main__":
    unittest.main()
