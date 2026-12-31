import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from run_v3_motion_stress_campaign import run

class V3MotionStressTests(unittest.TestCase):
    def test_acceleration_turning_and_fail_closed_tracking_cases(self):
        r=run(20,seed=91)
        by=r["by_motion_type"]
        self.assertEqual(set(by),{"constant_velocity","acceleration","turning","missed_detection","track_switch"})
        for kind in ("constant_velocity","acceleration","turning"):
            self.assertEqual(by[kind]["forecast_ready"],4)
            self.assertLess(by[kind]["mean_horizon_error_m"],1e-8)
        for kind in ("missed_detection","track_switch"):
            self.assertEqual(by[kind]["stop_hold"],4)
            self.assertTrue(by[kind]["fail_closed_observed"])

    def test_seeded_replay(self):
        self.assertEqual(run(20,seed=92),run(20,seed=92))

    def test_invalid_scenario_count(self):
        with self.assertRaises(ValueError):
            run(10)

if __name__=="__main__":
    unittest.main()
