import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/"tools"))
from run_v1_3d_benchmark import run
class V1IntegratedBenchmarkTests(unittest.TestCase):
 def test_small_family_disjoint_3d_run_and_ablation(self):
  r=run(40,seed=71,width=48,height=40)
  self.assertEqual(r["scenes"],200)
  self.assertEqual(set(r["ablations"]),{"histogram","moments","combined"})
  self.assertGreater(r["split_counts"]["train"],0); self.assertGreater(r["split_counts"]["test"],0)
  self.assertTrue(all(v["test_families"]>0 for v in r["ablations"].values()))
  for result in r["ablations"].values():
   self.assertIn("unknown_false_acceptance_rate",result)
   self.assertIn("nuisance_slices",result)
   self.assertIn("unknown_false_acceptance_rate",next(iter(result["nuisance_slices"].values())))
   self.assertTrue({"illumination_low","illumination_mid","illumination_high","occlusion_low","occlusion_high"}.issuperset(result["nuisance_slices"].keys()))
   for row in result["nuisance_slices"].values(): self.assertGreater(row["scenes"],0)
 def test_seeded_replay(self):
  a=run(30,seed=72,width=40,height=32); b=run(30,seed=72,width=40,height=32)
  self.assertEqual(a,b)
 def test_invalid_family_count(self):
  with self.assertRaises(ValueError): run(10)
if __name__=="__main__": unittest.main()
