"""Run: python -m unittest discover tests"""
import json
import unittest

import pandas as pd

from flask_utils.statistics_utils import calculate_column_statistics_chunked


class StdDevTest(unittest.TestCase):
    def test_std_dev_is_reported(self):
        for values, expected in (([2, 4, 4, 4, 5, 5, 7, 9], 2.138), ([3], 0.0)):
            result = calculate_column_statistics_chunked(pd.DataFrame({"x": values}), "x")
            self.assertAlmostEqual(json.loads(result["basic_stats"])["std_dev"], expected, places=3)


if __name__ == "__main__":
    unittest.main()
