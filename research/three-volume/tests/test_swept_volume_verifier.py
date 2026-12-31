import sys
import unittest
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from swept_volume_verifier import verify_joint_trajectory

ARM=[{"a":1.0,"d":0.0,"alpha":0.0,"theta_offset":0.0,"q_min":-3.14,"q_max":3.14,"type":"revolute","link_radius_m":0.05}]

class SweptVolumeVerifierTests(unittest.TestCase):
    def test_detects_collision_between_clear_endpoints(self):
        obstacles=[{"center_m":[1.0,0.0,0.0],"radius_m":0.1}]
        r=verify_joint_trajectory(ARM,[[-1.57],[1.57]],obstacles,max_joint_step=0.05)
        self.assertEqual(r["status"],"COLLISION")
        self.assertGreater(r["checked_configurations"],1)

    def test_clear_path_is_only_reported_as_sampled_clear(self):
        r=verify_joint_trajectory(ARM,[[-1.57],[1.57]],[{"center_m":[5,5,5],"radius_m":0.1}])
        self.assertEqual(r["status"],"SAMPLED_CLEAR")
        self.assertIn("not proven",r["scope"])

    def test_joint_limit_and_budget_guards(self):
        with self.assertRaises(ValueError):
            verify_joint_trajectory(ARM,[[-4.0]],[])
        with self.assertRaises(ValueError):
            verify_joint_trajectory(ARM,[[-3.0],[3.0]],[],max_samples=2)

    def test_rejects_bad_margins_and_waypoints(self):
        with self.assertRaises(ValueError):
            verify_joint_trajectory(ARM,[[0]],[],uncertainty_margin_m=-1)
        with self.assertRaises(ValueError):
            verify_joint_trajectory(ARM,[[0,1]],[])

    def test_uncertainty_margin_inflates_obstacles(self):
        obstacle=[{"center_m":[1.15,0.0,0.0],"radius_m":0.0}]
        r=verify_joint_trajectory(ARM,[[0.0]],obstacle,uncertainty_margin_m=0.11)
        self.assertEqual(r["status"],"COLLISION")

if __name__ == "__main__":
    unittest.main()
