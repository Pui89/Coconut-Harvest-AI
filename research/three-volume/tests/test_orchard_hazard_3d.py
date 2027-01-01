import sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from orchard_hazard_3d import generate_hazard_schedule, verify_cartesian_retreat

class OrchardHazard3DTests(unittest.TestCase):
    def test_schedule_is_deterministic(self):
        self.assertEqual(generate_hazard_schedule("family-a",17),generate_hazard_schedule("family-a",17))
        self.assertNotEqual(generate_hazard_schedule("family-a",17),generate_hazard_schedule("family-a",18))
    def test_schedule_has_all_hazard_types_and_time_samples(self):
        s=generate_hazard_schedule("family-a",17,horizon=8)
        self.assertEqual(len(s["hazards"]),5); self.assertTrue(all(len(h["samples"])==9 for h in s["hazards"]))
        self.assertTrue(s["oracle_schedule"])
    def test_missing_retreat_fails_closed(self):
        self.assertEqual(verify_cartesian_retreat([], {})["decision"],"STOP_HOLD")
    def test_retreat_intersection_fails_closed(self):
        s={"horizon_steps":1,"hazards":[{"hazard_id":"H","samples":[
          {"active":False,"center_world_xyz_m":[0,0,0],"radius_m":0.5},
          {"active":True,"center_world_xyz_m":[0.5,0,0],"radius_m":0.5}]}]}
        r=verify_cartesian_retreat([[0,0,0],[1,0,0]],s,clearance_margin_m=0.1)
        self.assertFalse(r["verified"]); self.assertEqual(r["decision"],"STOP_HOLD")
    def test_clear_retreat_is_verified_only_in_declared_simulation_scope(self):
        s={"coordinate_frame":"world_xyz_m","horizon_steps":1,"hazards":[{"hazard_id":"H","samples":[
          {"active":True,"center_world_xyz_m":[0,2,0],"radius_m":0.5},
          {"active":True,"center_world_xyz_m":[0,2,0],"radius_m":0.5}]}]}
        r=verify_cartesian_retreat([[0,0,0],[1,0,0]],s)
        self.assertTrue(r["verified"]); self.assertIn("no robot links",r["scope"])
    def test_incomplete_schedule_fails_closed(self):
        s={"coordinate_frame":"world_xyz_m","horizon_steps":2,"hazards":[{"samples":[{"active":True}]}]}
        self.assertEqual(verify_cartesian_retreat([[0,0,0],[1,0,0]],s)["decision"],"STOP_HOLD")
    def test_empty_hazard_schedule_fails_closed(self):
        s={"coordinate_frame":"world_xyz_m","horizon_steps":2,"hazards":[]}
        self.assertEqual(verify_cartesian_retreat([[0,0,0],[1,0,0]],s)["decision"],"STOP_HOLD")

if __name__=="__main__": unittest.main()
