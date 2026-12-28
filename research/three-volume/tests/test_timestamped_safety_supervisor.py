import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.safety_supervisor import assess_timestamped

class TimestampedSupervisorTests(unittest.TestCase):
    def state(self):
        return {"timestamp_valid":True,"localization_valid":True,"calibration_valid":True,
          "communications_valid":True,"base_stable":True,"path_clear":True,
          "exclusion_zone_clear":True,"target_uncertainty_acceptable":True,
          "collection_system_ready":True,"state_timestamp_s":98.0,"max_state_age_s":3.0}
    def test_fresh_state_requires_review(self):
        self.assertEqual(assess_timestamped(self.state(),100.0)["decision"],"REVIEW_REQUIRED")
    def test_stale_state_stops(self):
        result=assess_timestamped(self.state(),102.0)
        self.assertEqual(result["decision"],"STOP_HOLD")
        self.assertEqual(result["reason"],"stale_state")
    def test_nan_time_stops(self):
        self.assertEqual(assess_timestamped(self.state(),float("nan"))["decision"],"STOP_HOLD")
    def test_missing_timestamp_stops(self):
        state=self.state(); del state["state_timestamp_s"]
        self.assertEqual(assess_timestamped(state,100.0)["decision"],"STOP_HOLD")

if __name__=="__main__": unittest.main()
