from collections import defaultdict
import re
import unittest

from ingest import aggregate
from train import examples


class HistoryTests(unittest.TestCase):
    def test_campaign_filter_and_coordinate_grouping(self):
        row = "Uttar Pradesh Baghpat Baraut Baoli 29.13430 77.27250 "
        data = "\n".join(row+s for s in ("30-01-24 19.2", "31-01-24 20.0", "31-05-23 17"))
        sites = defaultdict(lambda: defaultdict(list))
        counts = aggregate(data, re.compile(r"^Uttar Pradesh (Baghpat)\s"), 0, (1,), sites)
        self.assertEqual(counts["off_campaign_month"], 1)
        self.assertEqual(sites["Baghpat", 2024, 0][29.1343, 77.2725], [19.2, 20.0])

    def test_features_do_not_use_current_or_future_label(self):
        series = {t: (t*2, 5) for t in range(13)}
        before = {r.time: r.features for r in examples({"A": series})}
        series[9] = (99, 1)
        after = {r.time: r.features for r in examples({"A": series})}
        self.assertEqual(before[9], after[9])
        del series[8]
        self.assertNotIn(9, [r.time for r in examples({"A": series})])
