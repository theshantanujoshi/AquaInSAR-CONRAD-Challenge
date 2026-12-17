import json
from pathlib import Path
import unittest

import numpy as np
import pandas as pd

from predict import ARTIFACTS, predict


class ModelPackageTests(unittest.TestCase):
    def test_native_model_matches_saved_regressor_on_synthetic_features(self):
        fixture = json.loads((ARTIFACTS / "synthetic_smoke.json").read_text())
        self.assertEqual(fixture["kind"], "synthetic_software_fixture")
        frame = pd.DataFrame(fixture["records"])
        np.testing.assert_allclose(predict(frame), fixture["expected"], atol=1e-8, rtol=1e-8)
        np.testing.assert_allclose(predict(frame[frame.columns[::-1]]), fixture["expected"], atol=1e-8)

    def test_missing_or_infinite_features_are_rejected(self):
        fixture = json.loads((ARTIFACTS / "synthetic_smoke.json").read_text())
        frame = pd.DataFrame(fixture["records"])
        with self.assertRaises(ValueError):
            predict(frame.drop(columns=[frame.columns[0]]))
        frame.iloc[0, 0] = np.inf
        with self.assertRaises(ValueError):
            predict(frame)
