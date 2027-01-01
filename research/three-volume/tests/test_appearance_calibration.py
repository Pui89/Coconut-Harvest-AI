import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from appearance_calibration import evaluate_calibration, evaluate_selective_risk

CLASSES = ["green", "yellow"]
ROWS = [
    {"ground_truth":"green","probabilities":{"green":0.8,"yellow":0.2}},
    {"ground_truth":"yellow","probabilities":{"green":0.4,"yellow":0.6}},
    {"ground_truth":"green","probabilities":{"green":0.5,"yellow":0.5}},
]

class AppearanceCalibrationTests(unittest.TestCase):
    def test_perfect_predictions_have_zero_brier_and_ece(self):
        rows=[{"ground_truth":"green","probabilities":{"green":1.0,"yellow":0.0}}]
        r=evaluate_calibration(rows,CLASSES)
        self.assertEqual(r["accuracy"],1.0)
        self.assertEqual(r["mean_brier_score"],0.0)
        self.assertEqual(r["expected_calibration_error"],0.0)

    def test_metrics_are_bounded(self):
        r=evaluate_calibration(ROWS,CLASSES,bins=5)
        self.assertGreaterEqual(r["expected_calibration_error"],0)
        self.assertLessEqual(r["expected_calibration_error"],1)
        self.assertEqual(sum(x["count"] for x in r["calibration_bins"]),3)

    def test_selective_curve_reduces_or_preserves_coverage(self):
        r=evaluate_selective_risk(ROWS,CLASSES,confidence_thresholds=(0.5,0.7,0.9))
        c=[x["coverage"] for x in r["curve"]]
        self.assertEqual(c,sorted(c,reverse=True))

    def test_empty_and_invalid_probability_rejected(self):
        with self.assertRaises(ValueError): evaluate_calibration([],CLASSES)
        bad=[{"ground_truth":"green","probabilities":{"green":0.2,"yellow":0.2}}]
        with self.assertRaises(ValueError): evaluate_calibration(bad,CLASSES)

    def test_unknown_class_rejected(self):
        bad=[{"ground_truth":"brown","probabilities":{"green":0.5,"yellow":0.5}}]
        with self.assertRaises(ValueError): evaluate_calibration(bad,CLASSES)

if __name__ == "__main__":
    unittest.main()
