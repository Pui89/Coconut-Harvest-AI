import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.evaluate_localization_reachability import evaluate

class LocalizationReachabilityTests(unittest.TestCase):
    def test_known_error_and_false_safe_components(self):
        rows=[
          {"scene_family_id":"f1","coordinate_frame":"world","ground_truth_xyz_m":[0,0,0],"estimate_xyz_m":[3,4,0],"localization_status":"estimated","ground_truth_reachability":"unreachable","predicted_reachability":"reachable"},
          {"scene_family_id":"f2","coordinate_frame":"world","ground_truth_xyz_m":[1,1,1],"estimate_xyz_m":None,"localization_status":"abstain","ground_truth_reachability":"unknown","predicted_reachability":"reachable"}]
        result=evaluate(rows)
        self.assertEqual(result["localization"]["euclidean_error_m"]["mean"],5.0)
        self.assertEqual(result["localization"]["abstained"],1)
        self.assertEqual(result["reachability"]["false_safe_unreachable"],1)
        self.assertEqual(result["reachability"]["false_safe_unknown"],1)
    def test_rejects_mixed_coordinate_frames(self):
        rows=[
          {"scene_family_id":"f1","coordinate_frame":"camera","ground_truth_xyz_m":[0,0,1],"estimate_xyz_m":[0,0,1],"localization_status":"estimated","ground_truth_reachability":"unknown","predicted_reachability":"unknown"},
          {"scene_family_id":"f2","coordinate_frame":"world","ground_truth_xyz_m":[0,0,1],"estimate_xyz_m":[0,0,1],"localization_status":"estimated","ground_truth_reachability":"unknown","predicted_reachability":"unknown"}]
        with self.assertRaises(ValueError): evaluate(rows)
    def test_rejects_nonfinite_coordinate(self):
        row={"scene_family_id":"f","coordinate_frame":"world","ground_truth_xyz_m":[0,float("nan"),0],"estimate_xyz_m":[0,0,0],"localization_status":"estimated","ground_truth_reachability":"reachable","predicted_reachability":"reachable"}
        with self.assertRaises(ValueError): evaluate([row])
    def test_rejects_invalid_reachability_label(self):
        row={"scene_family_id":"f","coordinate_frame":"world","ground_truth_xyz_m":[0,0,0],"estimate_xyz_m":None,"localization_status":"abstain","ground_truth_reachability":"maybe","predicted_reachability":"reachable"}
        with self.assertRaises(ValueError): evaluate([row])

if __name__=="__main__": unittest.main()
