import unittest

from train import PERIODS, districts, evaluate


class TemporalEvaluationTests(unittest.TestCase):
    def test_changing_holdout_labels_cannot_change_fitted_predictions(self):
        areas = districts()
        original = evaluate(areas, 3)
        for area in areas.values():
            area["surveys"][PERIODS[3]]["deep"] = 100
        changed = evaluate(areas, 3)
        for name, prediction in original["districts"].items():
            self.assertEqual(prediction["estimated"], changed["districts"][name]["estimated"])
        self.assertNotEqual(original["modelMAE"], changed["modelMAE"])

    def test_benchmark_uses_previous_survey_for_the_same_district(self):
        areas = districts()
        for index in (2, 3):
            fold = evaluate(areas, index)
            self.assertEqual(len(areas) * (index - 1), fold["trainingPairs"])
            for name, result in fold["districts"].items():
                self.assertEqual(areas[name]["surveys"][PERIODS[index - 1]]["deep"], result["previous"])
