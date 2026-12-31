import sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from run_v3_observed_forecast_campaign import run

class V3ObservedForecastCampaignTests(unittest.TestCase):
    def test_past_only_forecast_campaign_replays(self):
        a=run(24,seed=20270101)
        b=run(24,seed=20270101)
        self.assertEqual(a,b)
        self.assertEqual(a["scenarios"],24)
        self.assertIn("observation_only_forecast_astar",a)
        self.assertIn("oracle_future_upper_bound_astar",a)
        self.assertEqual(len(a["scenario_log"]),24)
    def test_invalid_scenario_count_rejected(self):
        with self.assertRaises(ValueError):
            run(10)

if __name__=="__main__":
    unittest.main()
