import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from run_v3_predicted_occupancy_campaign import _predict_from_two_observations,run,run_ood_motion_sensitivity
class PredictedOccupancyTests(unittest.TestCase):
 def test_predictor_accepts_only_two_observed_frames(self):
  observations=[[[4,2],[5,2]],[[4,3],[5,3]]]
  pred,meta=_predict_from_two_observations(observations,horizon=2,width=11,height=7,inflation_cells=1)
  self.assertEqual(meta["estimated_velocity_cells_per_step"],1); self.assertEqual(len(pred),3)
  self.assertIn([4,2],pred[0])
 def test_predictor_rejects_malformed_or_out_of_domain_observations(self):
  bad=[
   [[4,2]], 
   [[4,2],[5,7]],
   [[4,2],[4,3]],
   [[4,True],[5,2]],
  ]
  for frame in bad:
   with self.subTest(frame=frame):
    with self.assertRaises(ValueError):
     _predict_from_two_observations([frame,[[4,3],[5,3]]],horizon=2,width=11,height=7)
 def test_predictor_rejects_invalid_dimensions_and_inflation(self):
  observations=[[[4,2],[5,2]],[[4,3],[5,3]]]
  for kwargs in ({"width":5,"height":7},{"width":11,"height":0},{"width":11,"height":7,"inflation_cells":True}):
   args={"horizon":2,"width":11,"height":7,"inflation_cells":1}
   args.update(kwargs)
   with self.subTest(kwargs=kwargs):
    with self.assertRaises(ValueError): _predict_from_two_observations(observations,**args)
 def test_reflection_predictor_handles_boundary_bounce(self):
  observations=[[[4,5],[5,5]],[[4,6],[5,6]]]
  pred,meta=_predict_from_two_observations(observations,horizon=3,width=11,height=7,inflation_cells=0)
  self.assertEqual([frame[0][1] for frame in pred],[6,5,4,3])
  self.assertIn("boundary reflection",meta["prediction_assumption"])
 def test_out_of_family_motion_sensitivity_is_reported(self):
  r=run_ood_motion_sensitivity(scenarios_per_mode=3,seed=77)
  self.assertEqual(set(r["modes"]),{"direction_reversal","stop_go","accelerating"})
  for result in r["modes"].values():
   self.assertEqual(result["scenarios"],3)
   self.assertGreaterEqual(result["mean_forecast_error_cells"],0)
   self.assertLessEqual(result["paths_found"],3)
 def test_out_of_family_campaign_is_deterministic(self):
  a=run_ood_motion_sensitivity(scenarios_per_mode=2,seed=91)
  b=run_ood_motion_sensitivity(scenarios_per_mode=2,seed=91)
  self.assertEqual(a,b)
 def test_campaign_separates_oracle_and_predicted(self):
  r=run(20,seed=20261231); self.assertEqual(r["scenarios"],20)
  self.assertIn("predicted_time_expanded_astar",r); self.assertIn("oracle_time_expanded_astar",r)
if __name__=="__main__": unittest.main()
