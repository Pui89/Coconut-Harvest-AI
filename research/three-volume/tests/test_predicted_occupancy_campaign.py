import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from run_v3_predicted_occupancy_campaign import _predict_from_two_observations,run
class PredictedOccupancyTests(unittest.TestCase):
 def test_predictor_accepts_only_two_observed_frames(self):
  observations=[[[4,2],[5,2]],[[4,3],[5,3]]]
  pred,meta=_predict_from_two_observations(observations,horizon=2,width=11,height=7,inflation_cells=1)
  self.assertEqual(meta["estimated_velocity_cells_per_step"],1); self.assertEqual(len(pred),3)
  self.assertIn([4,2],pred[0])
 def test_campaign_separates_oracle_and_predicted(self):
  r=run(20,seed=20261231); self.assertEqual(r["scenarios"],20)
  self.assertIn("predicted_time_expanded_astar",r); self.assertIn("oracle_time_expanded_astar",r)
if __name__=="__main__": unittest.main()
