import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.time_expanded_hazard_planner import plan_time_expanded

class TimeExpandedPlannerTests(unittest.TestCase):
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
