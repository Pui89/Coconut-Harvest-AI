import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/"tools"))
from run_v2_depth_stress import run, _match
class V2DepthStressTests(unittest.TestCase):
 def test_multiple_target_stress_is_family_disjoint_and_replayable(self):
  a=run(36,seed=81,depth_sigma_m=.003,dropout=.02)
  b=run(36,seed=81,depth_sigma_m=.003,dropout=.02)
  self.assertEqual(a,b); self.assertGreater(a["heldout_test_families"],0)
  self.assertIn("precision",a["test_metrics"])
  self.assertIn("raw_unfiltered_test_metrics",a)
  self.assertIn("proposal_filter",a)
  self.assertTrue(any("filtered_candidate_count" in row for row in a["scenario_log"]))
  self.assertIn("marginal_95pct_axis_coverage_xyz",a["test_metrics"])
  self.assertIn("validation_calibrated_marginal_95pct_axis_coverage_xyz",a["test_metrics"])
  self.assertIn("uncertainty_calibration",a["test_metrics"])
  self.assertIn("joint_3d_coverage_95",a["test_metrics"])
  self.assertIn("validation_calibrated_coverage",a["test_metrics"]["joint_3d_coverage_95"])
  self.assertIn("family_cluster_bootstrap_95",a)
  geometry=a["robot_geometry_reference"]
  self.assertEqual(geometry["stowed_length_midpoint"],2600)
  self.assertEqual(geometry["deployed_stabilizer_width_datum_midpoint"],3200)
  self.assertEqual(geometry["reachability_status"],"UNKNOWN")
  self.assertFalse(geometry["reachability_computation_permitted"])
  self.assertGreaterEqual(a["test_metrics"]["uncertainty_matched_targets"],0)
 def test_matching_finds_global_maximum_not_greedy_local_match(self):
  candidates=[
   {"pixel_count":100,"estimate_camera_xyz_m":[0.10,0.0,0.0]},
   {"pixel_count":50,"estimate_camera_xyz_m":[-0.15,0.0,0.0]}]
  truth=[[0.0,0.0,0.0],[0.25,0.0,0.0]]
  tp,fp,fn,errors,pairs=_match(candidates,truth,0.20)
  self.assertEqual((tp,fp,fn),(2,0,0))
  self.assertEqual(len(pairs),2)
  self.assertEqual(len(errors),2)
 def test_stronger_noise_is_recorded(self):
  r=run(30,seed=82,depth_sigma_m=.02,dropout=.25)
  self.assertEqual(r["sensor_model"]["dropout_probability"],.25)
 def test_invalid_inputs(self):
  with self.assertRaises(ValueError): run(10)
  with self.assertRaises(ValueError): run(30,dropout=1)
if __name__=="__main__": unittest.main()
