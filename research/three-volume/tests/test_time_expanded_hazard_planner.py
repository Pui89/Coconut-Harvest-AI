import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.time_expanded_hazard_planner import plan_time_expanded
from tools.run_v3_predicted_occupancy_campaign import _collision, _collision_static_path_from_t0

class TimeExpandedPlannerTests(unittest.TestCase):
    def test_static_path_scoring_aligns_t0_path_to_t1_schedule(self):
        path=[[0,0],[1,0],[2,0]]
        # Schedule begins at physical t=1; t=0 occupancy must not be
        # compared against the robot's t=1 path point.
        schedule=[[[0,0]],[],[]]
        self.assertFalse(_collision_static_path_from_t0(path,schedule))
        # Collision at physical t=1 is detected at path index 1.
        self.assertTrue(_collision_static_path_from_t0([[0,0],[2,0]],[[[2,0]],[]]))
        # Collision at a later step is also detected.
        self.assertTrue(_collision_static_path_from_t0([[0,0],[2,0]],[[[1,0]],[[2,0]]]))
        self.assertTrue(_collision([[0,0],[2,0]],[[[0,0]],[[2,0]]]))
        self.assertTrue(_collision_static_path_from_t0([[0,0],[1,0]],[[[0,0]],[[1,0]]]))
        # A static path remains at its goal through the full evaluation horizon.
        self.assertTrue(_collision_static_path_from_t0([[0,0],[1,0]],[[[1,0]],[[1,0]],[[1,0]]]))
        # A start-equals-goal path still occupies that cell at t=1 onward.
        self.assertTrue(_collision_static_path_from_t0([[1,0]],[[[1,0]],[]]))

    def test_waits_for_transient_blocker(self):
        grid=[[False]*4 for _ in range(2)]
        schedule=[[],[[1,0]],[],[],[],[],[]]
        r=plan_time_expanded(grid,[0,0],[3,0],schedule,horizon=6)
        self.assertEqual(r["status"],"PATH_FOUND")
        self.assertGreater(r["wait_steps"],0)
        self.assertEqual(r["path"][-1]["x"],3)
    def test_static_obstacle_respected(self):
        grid=[[False,True,False],[False,True,False],[False,False,False]]
        r=plan_time_expanded(grid,[0,0],[2,0],[[],[],[],[],[],[],[]],horizon=6)
        self.assertEqual(r["status"],"PATH_FOUND")
        self.assertTrue(all(not grid[p["y"]][p["x"]] for p in r["path"]))
    def test_no_path_when_horizon_too_short(self):
        grid=[[False]*5]
        r=plan_time_expanded(grid,[0,0],[4,0],[[],[],[]],horizon=2)
        self.assertEqual(r["status"],"NO_PATH")
    def test_no_wait_rejects_temporary_blocker(self):
        grid=[[False]*3]
        r=plan_time_expanded(grid,[0,0],[2,0],[[],[[1,0]],[],[]],horizon=3,allow_wait=False)
        self.assertEqual(r["status"],"NO_PATH")
    def test_blocked_start_and_bad_schedule(self):
        r0=plan_time_expanded([[False]],[0,0],[0,0],[[]],horizon=0)
        self.assertEqual(r0["status"],"PATH_FOUND")
        with self.assertRaises(ValueError):
            plan_time_expanded([[False]],[0,0],[0,0],[],horizon=0)
        r=plan_time_expanded([[False]],[0,0],[0,0],[[[0,0]]],horizon=0)
        self.assertEqual(r["status"],"NO_PATH")

if __name__=="__main__": unittest.main()
