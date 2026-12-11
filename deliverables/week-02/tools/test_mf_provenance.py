"""Regression checks for district identity in the preserved rainfall extract."""

import csv
import unittest

import check_w02_mf_package as checker


class RainfallProvenanceTests(unittest.TestCase):
    def test_packaged_rainfall_has_no_unsupported_district_alias(self):
        with checker.RAINFALL.open(encoding="utf-8", newline="") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual([], checker.rainfall_provenance_errors(rows))

    def test_mahamaya_nagar_must_not_be_assigned_to_hapur(self):
        row = {
            "district": "Hapur", "data_status": "Available", "source_line": "1574",
        }
        self.assertTrue(checker.rainfall_provenance_errors([row]))


if __name__ == "__main__":
    unittest.main()
