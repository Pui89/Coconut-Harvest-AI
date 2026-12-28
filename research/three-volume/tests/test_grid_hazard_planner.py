import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.grid_hazard_planner import plan

class GridPlannerTests(unittest.TestCase):
    def test_finds_deterministic_path(self):
        grid=[[False]*5 for _ in range(5)]
        for y in range(4): grid[y][2]=True
        a=plan(grid,[0,0],[4,4]); b=plan(grid,[0,0],[4,4])
        self.assertEqual(a,b); self.assertEqual(a["status"],"PATH_FOUND")
        self.assertEqual(a["path"][0],[0,0]); self.assertEqual(a["path"][-1],[4,4])
    def test_no_path_when_barrier_blocks(self):
        grid=[[False]*4 for _ in range(4)]
        for y in range(4): grid[y][2]=True
        self.assertEqual(plan(grid,[0,0],[3,3])["status"],"NO_PATH")
    def test_footprint_inflation_can_block_narrow_corridor(self):
        grid=[[False]*5 for _ in range(3)]
        grid[1][2]=True
        self.assertEqual(plan(grid,[0,1],[4,1],footprint_radius_cells=1)["status"],"NO_PATH")

if __name__=="__main__": unittest.main()
