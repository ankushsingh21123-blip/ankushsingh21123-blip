"""Checks using closed-form reference calculations, independent of the loop in the study."""
import csv
from pathlib import Path
import subprocess
import sys
import unittest

from refund_exposure import ERRORS, measure, rows


class StudyChecks(unittest.TestCase):
    def test_all_scenarios(self):
        results = list(rows())
        self.assertEqual(len(results), 27)
        self.assertEqual(len({row[:3] for row in results}), 27)
        for case, threshold, recall, reviews, gross, remaining in results:
            with self.subTest(placement=case, threshold=threshold, recall=recall):
                small, mid, large = ERRORS[case]
                self.assertEqual(small + mid + large, 100)
                total = 20 * small + 200 * mid + 2000 * large
                eligible = {100: 200 * mid + 2000 * large, 250: 2000 * large, 2000: 0}
                self.assertEqual(reviews, {100: 1000, 250: 100, 2000: 0}[threshold])
                self.assertEqual(gross, total)
                self.assertAlmostEqual(remaining, total - recall * eligible[threshold])

    def test_review_is_strictly_above_the_threshold(self):
        self.assertEqual(measure(ERRORS["proportional"], 200, 1), (100, 5600, 3600))
        self.assertEqual(measure(ERRORS["proportional"], 199, 1), (1000, 5600, 1800))

    def test_break_even(self):
        baseline = measure(ERRORS["proportional"], 250, 0.9)
        expanded = measure(ERRORS["proportional"], 100, 0.9)
        self.assertEqual((baseline[2] - expanded[2]) / (expanded[0] - baseline[0]), 1.8)

    def test_published_csv_is_current(self):
        folder = Path(__file__).resolve().parent
        data = subprocess.check_output([sys.executable, str(folder / "refund_exposure.py")], text=True)
        with (folder / "refund_results.csv").open(newline="", encoding="utf8") as file:
            self.assertEqual(list(csv.reader(data.splitlines())), list(csv.reader(file)))


if __name__ == "__main__":
    unittest.main()
