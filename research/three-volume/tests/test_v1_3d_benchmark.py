import sys,unittest,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/"tools"))
from run_v1_3d_benchmark import run, _select_ood_threshold, _features, _score_non_oracle_detection
from coconut_3d_scene import render_scene
class V1IntegratedBenchmarkTests(unittest.TestCase):
 def test_small_family_disjoint_3d_run_and_ablation(self):
  r=run(40,seed=71,width=48,height=40)
  self.assertEqual(r["scenes"],200)
  self.assertEqual(set(r["ablations"]),{"histogram","moments","texture","morphology","without_morphology","without_texture","combined"})
  texture=r["texture_blemish_by_class"]
  self.assertEqual(set(texture),{"young_green","mature_green","yellow","brown_aging","unknown"})
  self.assertTrue(all(v["n"]>0 and v["prior"]==[0.02,0.24] for v in texture.values()))
  means=[v["mean"] for v in texture.values()]
  self.assertLess(max(means)-min(means),0.08)
  shape=r["shape_aspect_by_class"]
  self.assertEqual(set(shape),{"young_green","mature_green","yellow","brown_aging","unknown"})
  self.assertTrue(all(v["n"]>0 for v in shape.values()))
  self.assertIn("morphology",r["ablations"]); self.assertIn("without_morphology",r["ablations"]); self.assertIn("without_texture",r["ablations"])

  self.assertGreater(r["split_counts"]["train"],0); self.assertGreater(r["split_counts"]["test"],0)
  self.assertTrue(all(v["test_families"]>0 for v in r["ablations"].values()))
  for result in r["ablations"].values():
   self.assertIn("unknown_false_acceptance_rate",result)
   self.assertIn("nuisance_slices",result)
   self.assertIn("unknown_false_acceptance_rate",next(iter(result["nuisance_slices"].values())))
   self.assertTrue({"illumination_low","illumination_mid","illumination_high","occlusion_low","occlusion_high"}.issuperset(result["nuisance_slices"].keys()))
   for row in result["nuisance_slices"].values(): self.assertGreater(row["scenes"],0)
 def test_open_set_unknown_shape_is_outside_known_support(self):
  r=run(40,seed=75,width=48,height=40,shape_mode="class_correlated")
  shape=r["shape_aspect_by_class"]
  for label in ("young_green","mature_green","yellow","brown_aging"):
   self.assertLessEqual(shape[label]["maximum"],{"young_green":.95,"mature_green":1.10,"yellow":1.25,"brown_aging":1.40}[label])
   self.assertGreaterEqual(shape[label]["minimum"],{"young_green":.75,"mature_green":.90,"yellow":1.05,"brown_aging":1.20}[label])
  self.assertTrue(shape["unknown"]["maximum"]>=1.70 or shape["unknown"]["minimum"]<=0.60)
  self.assertEqual(shape["unknown"]["prior"],[0.50,1.90])
 def test_shape_prior_is_independent_when_intervention_selected(self):
  r=run(40,seed=74,width=48,height=40,shape_mode="label_independent")
  shape=r["shape_aspect_by_class"]
  self.assertTrue(all(v["prior"]==[0.65,1.60] for v in shape.values()))
  means=[v["mean"] for v in shape.values()]
  self.assertLess(max(means)-min(means),0.15)
  self.assertEqual(r["shape_mode"],"label_independent")
  self.assertIn("all classes including unknown use shared",r["appearance_shape_policy"])
 def test_non_oracle_detector_uses_strict_iou_and_family_bootstrap(self):
  rows=[
   {"scene_id":"v","scene_family_id":"validation-family","split":"validation",
    "truth_boxes":[[0,0,9,9]],"candidates":[{"bbox_xyxy":[0,0,9,9],"score":1.0}]},
   {"scene_id":"t","scene_family_id":"test-family","split":"test",
    "truth_boxes":[[0,0,9,9]],"candidates":[{"bbox_xyxy":[0,0,2,2],"score":1.0}]}
  ]
  result=_score_non_oracle_detection(rows,iou_threshold=0.5,seed=5,bootstrap_replicates=50)
  self.assertEqual(result["true_positive"],0)
  self.assertEqual(result["false_positive"],1)
  self.assertEqual(result["false_negative"],1)
  self.assertEqual(result["iou_threshold"],0.5)
  self.assertEqual(result["family_cluster_bootstrap_95"]["families"],1)
  with self.assertRaises(ValueError): _score_non_oracle_detection(rows,iou_threshold=0.1,bootstrap_replicates=0)
  with self.assertRaises(ValueError): _score_non_oracle_detection(rows,iou_threshold=1.1)

 def test_default_texture_rate_is_independent_of_appearance_class(self):
  rates=[]
  for label in ("young_green","mature_green","yellow","brown_aging","unknown"):
   cfg={"scene_id":"texture-independent","seed":7,"width":48,"height":40,
    "intrinsics":{"width":48,"height":40,"fx":72.0,"fy":72.0,"cx":23.5,"cy":19.5},
    "fruits":[{"object_id":"fruit","center_m":[0.0,0.0,3.8],"radii_m":[.25,.30,.22],
     "euler_xyz_rad":[0.0,0.0,0.0],"appearance_class":label,"appearance_hue_center":.3}]}
   rendered=render_scene(cfg)
   rate=rendered["ground_truth"]["objects"][0]["blemish_probability"]
   self.assertIsInstance(rate,float)
   self.assertGreaterEqual(rate,0.02)
   self.assertLessEqual(rate,0.24)
   rates.append(rate)
  self.assertEqual(len(set(rates)),1)

 def test_surface_blemish_cue_changes_texture_features_without_hue_change(self):
  base={"scene_id":"texture-a","seed":7,"width":48,"height":40,
   "intrinsics":{"width":48,"height":40,"fx":72.0,"fy":72.0,"cx":23.5,"cy":19.5},
   "fruits":[{"object_id":"fruit","center_m":[0.0,0.0,3.8],"radii_m":[.25,.30,.22],
    "euler_xyz_rad":[0.0,0.0,0.0],"appearance_class":"young_green","appearance_hue_center":.3}]}
  clean=render_scene(base)
  marked_cfg={**base,"fruits":[{**base["fruits"][0],"blemish_probability":1.0}]}
  marked=render_scene(marked_cfg)
  clean_features,_=_features(clean); marked_features,_=_features(marked)
  self.assertNotEqual(clean_features[30:33],marked_features[30:33])
 def test_3d_shape_features_respond_to_ellipsoid_aspect_ratio(self):
  base={"scene_id":"shape-a","seed":19,"width":48,"height":40,
   "intrinsics":{"width":48,"height":40,"fx":72.0,"fy":72.0,"cx":23.5,"cy":19.5},
   "fruits":[{"object_id":"fruit","center_m":[0.0,0.0,3.8],"radii_m":[.22,.22,.22],
    "euler_xyz_rad":[0.0,0.0,0.0],"appearance_class":"young_green","appearance_hue_center":.3}]}
  round_scene=render_scene(base)
  elongated=render_scene({**base,"fruits":[{**base["fruits"][0],"radii_m":[.22,.34,.22]}]})
  a,_=_features(round_scene); b,_=_features(elongated)
  self.assertNotEqual(a[33:36],b[33:36])
 def test_morphology_mode_includes_2d_silhouette_and_depth_descriptors(self):
  cfg={"scene_id":"morphology-a","seed":23,"width":48,"height":40,
   "intrinsics":{"width":48,"height":40,"fx":72.0,"fy":72.0,"cx":23.5,"cy":19.5},
   "fruits":[{"object_id":"fruit","center_m":[0.0,0.0,3.8],"radii_m":[.22,.22,.22],
    "euler_xyz_rad":[0.0,0.0,0.0],"appearance_class":"young_green","appearance_hue_center":.3}]}
  scene=render_scene(cfg)
  features,_=_features(scene)
  self.assertEqual(len(features),41)
  self.assertEqual(len(__import__("run_v1_3d_benchmark")._mode(features,"morphology")),8)
  self.assertEqual(len(__import__("run_v1_3d_benchmark")._mode(features,"moments")),6)
  self.assertTrue(all(math.isfinite(x) for x in features))
 def test_ood_threshold_uses_known_and_unknown_validation_examples(self):
  threshold, report = _select_ood_threshold(
   [0.10,0.20,0.30,0.50,0.60,0.70],
   ["young_green","mature_green","yellow","unknown","unknown","unknown"])
  self.assertAlmostEqual(threshold,0.30)
  self.assertEqual(report["validation_known"],3)
  self.assertEqual(report["validation_unknown"],3)
  self.assertEqual(report["known_acceptance_rate"],1.0)
  self.assertEqual(report["unknown_rejection_rate"],1.0)
  self.assertEqual(report["minimum_known_acceptance_target"],0.90)
  self.assertEqual(report["method"],"validation_max_unknown_rejection_at_minimum_known_coverage")
 def test_ood_threshold_constrains_known_coverage_before_rejecting_unknown(self):
  threshold, report = _select_ood_threshold(
   [0.1,0.2,0.3,0.4,0.5,0.6,0.7],
   ["young_green","mature_green","yellow","brown_aging","unknown","unknown","unknown"])
  self.assertAlmostEqual(threshold,0.4)
  self.assertEqual(report["known_acceptance_rate"],1.0)
  self.assertAlmostEqual(report["unknown_rejection_rate"],1.0)
 def test_ood_threshold_rejects_missing_validation_stratum(self):
  with self.assertRaises(ValueError):
   _select_ood_threshold([0.1,0.2],["young_green","yellow"])
 def test_label_independent_palette_intervention_is_replayable(self):
  a=run(30,seed=73,width=40,height=32,palette_mode="label_independent")
  b=run(30,seed=73,width=40,height=32,palette_mode="label_independent")
  self.assertEqual(a,b)
  self.assertEqual(a["palette_mode"],"label_independent")
  self.assertIn("all classes including unknown draw hue independently of label",a["appearance_hue_policy"])
 def test_invalid_palette_mode_is_rejected(self):
  with self.assertRaises(ValueError):
   run(30,seed=73,width=40,height=32,palette_mode="unknown_mode")
 def test_seeded_replay(self):
  a=run(30,seed=72,width=40,height=32); b=run(30,seed=72,width=40,height=32)
  self.assertEqual(a,b)
 def test_invalid_family_count(self):
  with self.assertRaises(ValueError): run(10)
if __name__=="__main__": unittest.main()
