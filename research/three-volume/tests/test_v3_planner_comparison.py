import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/"tools"))
from run_v3_planner_comparison import run
class V3PlannerComparisonTests(unittest.TestCase):
 def test_paired_planner_campaign_replays(self):
  a=run(30,seed=91); b=run(30,seed=91)
  self.assertEqual(a,b); self.assertEqual(a["scenarios"],30)
  self.assertIn("static_astar",a); self.assertIn("time_expanded_astar_wait",a)
  self.assertIn("collision_rate_wilson_95",a["static_astar"])
  self.assertEqual(a["family_cluster_bootstrap_95"]["static_astar"]["method"],"scene_family_cluster_percentile_bootstrap")
  self.assertEqual(a["family_cluster_bootstrap_95"]["static_astar"]["replicates"],2000)
  variants=[row["family_variant"] for row in a["scenario_log"][:4]]
  self.assertEqual(variants,[0,1,2,3])
  self.assertEqual(len({row["scene_family_id"] for row in a["scenario_log"][:4]}),1)
 def test_invalid_scenario_count(self):
  with self.assertRaises(ValueError): run(5)
if __name__=="__main__": unittest.main()
