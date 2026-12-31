import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/"tools"))
from run_v1_3d_benchmark import run, _select_ood_threshold
class V1IntegratedBenchmarkTests(unittest.TestCase):
 def test_small_family_disjoint_3d_run_and_ablation(self):
  r=run(40,seed=71,width=48,height=40)
  self.assertEqual(r["scenes"],200)
  self.assertEqual(set(r["ablations"]),{"histogram","moments","combined"})
  self.assertIn("non_oracle_proposal_metrics",r)
  self.assertIn("scope",r["non_oracle_proposal_metrics"])
  for result in r["ablations"].values():
   self.assertEqual(result["classifier_input_source"],"largest_non_oracle_depth_proposal_crop")
   self.assertEqual(result["training_proposal_iou_label_threshold"],0.10)
   self.assertIn("test_proposal_coverage",result)
  self.assertGreater(r["split_counts"]["train"],0); self.assertGreater(r["split_counts"]["test"],0)
  self.assertTrue(all(v["test_families"]>0 for v in r["ablations"].values()))
  for result in r["ablations"].values():
   self.assertIn("unknown_false_acceptance_rate",result)
   self.assertIn("nuisance_slices",result)
   self.assertIn("unknown_false_acceptance_rate",next(iter(result["nuisance_slices"].values())))
   self.assertTrue({"illumination_low","illumination_mid","illumination_high","occlusion_low","occlusion_high"}.issuperset(result["nuisance_slices"].keys()))
   for row in result["nuisance_slices"].values(): self.assertGreater(row["scenes"],0)
  def test_ood_threshold_uses_known_and_unknown_validation_examples(self):
   threshold, report = _select_ood_threshold(
    [0.10,0.20,0.30,0.50,0.60,0.70],
    ["young_green","mature_green","yellow","unknown","unknown","unknown"])
   self.assertAlmostEqual(threshold,0.30)
   self.assertEqual(report["validation_known"],3)
   self.assertEqual(report["validation_unknown"],3)
   self.assertEqual(report["known_acceptance_rate"],1.0)
   self.assertEqual(report["unknown_rejection_rate"],1.0)
   self.assertEqual(report["balanced_accuracy"],1.0)
  def test_ood_threshold_rejects_missing_validation_stratum(self):
   with self.assertRaises(ValueError):
    _select_ood_threshold([0.1,0.2],["young_green","yellow"])
 def test_seeded_replay(self):
  a=run(30,seed=72,width=40,height=32); b=run(30,seed=72,width=40,height=32)
  self.assertEqual(a,b)
 def test_invalid_family_count(self):
  with self.assertRaises(ValueError): run(10)
if __name__=="__main__": unittest.main()
