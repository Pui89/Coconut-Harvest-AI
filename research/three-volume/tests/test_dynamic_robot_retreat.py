import sys, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
from dynamic_robot_retreat import verify_dynamic_joint_retreat
from robot_kinematics import forward_kinematics
from run_dynamic_retreat_campaign import _independent_planar_origins

class DynamicRobotRetreatTests(unittest.TestCase):
    def setUp(self):
        self.joints = [
            {"a": .60, "d": 0., "alpha": 0., "theta_offset": 0., "q_min": -2.5, "q_max": 2.5, "type": "revolute", "link_radius_m": .025},
            {"a": .40, "d": 0., "alpha": 0., "theta_offset": 0., "q_min": -2.5, "q_max": 2.5, "type": "revolute", "link_radius_m": .020},
        ]
        self.path = [[0., 0.], [0., 0.]]
    def schedule(self, c0=(0., 1., 0.), c1=(0., 1., 0.)):
        samples = []
        for i in range(2):
            a = i
            samples.append({"active": True, "center_world_xyz_m": [c0[j] + (c1[j]-c0[j])*a for j in range(3)], "radius_m": .10})
        return {"coordinate_frame": "world_xyz_m", "horizon_steps": 1, "hazards": [{"hazard_id": "H1", "samples": samples}]}
    def test_independent_planar_reference_matches_DH_forward_kinematics(self):
        for q in ([0.0,0.0],[0.7,-1.1],[-2.0,1.8],[2.3,0.4]):
            ref=_independent_planar_origins(self.joints,q)
            dh=forward_kinematics(self.joints,q)["joint_origins"]
            for a,b in zip(ref,dh):
                for x,y in zip(a,b): self.assertAlmostEqual(x,y,places=10)
    def test_independent_reference_rejects_nonplanar_model(self):
        bad=[dict(j) for j in self.joints]; bad[0]["alpha"]=0.2
        with self.assertRaises(ValueError): _independent_planar_origins(bad,[0.0,0.0])
    def test_static_clear_path_is_sampled_verified(self):
        result = verify_dynamic_joint_retreat(self.joints, self.path, self.schedule())
        self.assertEqual(result["decision"], "RETREAT_VERIFIED_SAMPLED")
        self.assertTrue(result["verified"])
    def test_crossing_hazard_between_endpoints_stops(self):
        result = verify_dynamic_joint_retreat(self.joints, self.path, self.schedule((.5,1.,0.),(.5,-1.,0.)))
        self.assertEqual(result["decision"], "STOP_HOLD")
        self.assertEqual(result["reason"], "dynamic_robot_link_hazard_intersection")
    def test_empty_hazard_schedule_fails_closed(self):
        result = verify_dynamic_joint_retreat(self.joints, self.path, {"coordinate_frame":"world_xyz_m","horizon_steps":1,"hazards":[]})
        self.assertEqual(result["decision"], "STOP_HOLD")
    def test_invalid_activity_flag_fails_closed(self):
        s=self.schedule(); s["hazards"][0]["samples"][0]["active"]="yes"
        self.assertEqual(verify_dynamic_joint_retreat(self.joints,self.path,s)["decision"],"STOP_HOLD")
    def test_incomplete_hazard_schedule_fails_closed(self):
        s=self.schedule(); s["hazards"][0]["samples"].pop()
        self.assertEqual(verify_dynamic_joint_retreat(self.joints,self.path,s)["decision"],"STOP_HOLD")
    def test_wrong_frame_fails_closed(self):
        s=self.schedule(); s["coordinate_frame"]="camera"
        self.assertEqual(verify_dynamic_joint_retreat(self.joints,self.path,s)["decision"],"STOP_HOLD")
    def test_joint_limit_violation_fails_closed(self):
        self.assertEqual(verify_dynamic_joint_retreat(self.joints,[[0.,0.],[3.,0.]],self.schedule())["decision"],"STOP_HOLD")
    def test_sample_budget_exhaustion_fails_closed(self):
        result=verify_dynamic_joint_retreat(self.joints,[[0.,0.],[2.,0.]],self.schedule(),max_joint_step=.001,max_samples=2)
        self.assertEqual(result["decision"],"STOP_HOLD")
        self.assertEqual(result["reason"],"sample_budget_exceeded")

if __name__ == "__main__":
    unittest.main()
