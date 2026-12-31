import sys,unittest,math
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/"tools"))
from run_v2_depth_stress import run, _match, _mahalanobis_squared, _filter_depth_proposals, _calibrate_joint_coverage, _bias_correct_position, _empirical_joint_covariance_calibration, _family_split_conformal_joint_coverage
class V2DepthStressTests(unittest.TestCase):
 def test_proposal_filter_rejects_thin_and_sparse_components(self):
  candidates=[
   {"bbox_xyxy":[0,0,9,9],"pixel_count":50},
   {"bbox_xyxy":[0,0,19,1],"pixel_count":30},
   {"bbox_xyxy":[0,0,9,9],"pixel_count":10},
  ]
  selected=_filter_depth_proposals(candidates)
  self.assertEqual(len(selected),1)
  self.assertEqual(selected[0]["bbox_fill_ratio"],0.5)
 def test_joint_mahalanobis_uses_full_covariance(self):
  d2=_mahalanobis_squared([1.0,2.0,1.0],[[2.0,1.0,0.0],[1.0,2.0,0.0],[0.0,0.0,1.0]])
  self.assertAlmostEqual(d2,3.0)
  self.assertIsNone(_mahalanobis_squared([1.0,0.0,0.0],[[1.0,0.0,0.0],[0.0,0.0,0.0],[0.0,0.0,1.0]]))
  self.assertIsNone(_mahalanobis_squared([1.0,0.0,0.0],[[1.0,0.2,0.0],[0.0,1.0,0.0],[0.0,0.0,1.0]]))
  self.assertIsNone(_mahalanobis_squared([1.0,0.0,0.0],[[-1.0,0.0,0.0],[0.0,-1.0,0.0],[0.0,0.0,1.0]]))
  self.assertIsNone(_mahalanobis_squared([float("nan"),0.0,0.0],[[1.0,0.0,0.0],[0.0,1.0,0.0],[0.0,0.0,1.0]]))
  self.assertIsNotNone(_mahalanobis_squared([1e-5,0.0,0.0],[[1e-9,0.0,0.0],[0.0,1e-9,0.0],[0.0,0.0,1e-9]]))
 def test_joint_calibration_corrects_validation_bias_before_coverage(self):
  cov=[[0.01,0,0],[0,0.01,0],[0,0,0.01]]
  validation=[[0.2,0.0,-0.1],[0.2,0.0,-0.1],[0.2,0.0,-0.1],[0.2,0.0,-0.1]]
  test=[[0.2,0.0,-0.1],[0.3,0.0,-0.1]]
  result=_calibrate_joint_coverage(validation,[cov]*4,test,[cov]*2)
  self.assertEqual(result["bias_m"],[0.2,0.0,-0.1])
  self.assertEqual(result["raw_joint_coverage"],0.5)
  self.assertEqual(result["bias_corrected_calibrated_joint_coverage"],1.0)
  self.assertGreaterEqual(result["covariance_inflation_factor"],1.0)
 def test_empirical_joint_covariance_calibration_is_validation_only_and_finite(self):
  validation=[[.2,.0,-.1],[.21,.01,-.11],[.19,-.01,-.09],[.22,.02,-.12],[.18,-.02,-.08],[.2,.01,-.1]]
  test=[[.2,.0,-.1],[.22,.02,-.12]]
  result=_empirical_joint_covariance_calibration(validation,test)
  self.assertEqual(result["validation_n"],6)
  self.assertEqual(result["test_n"],2)
  self.assertTrue(all(math.isfinite(x) for row in result["covariance_m2"] for x in row))
  self.assertIsNotNone(result["test_empirical_joint_coverage"])
  with self.assertRaises(ValueError): _empirical_joint_covariance_calibration(validation[:3],test)
 def test_family_split_conformal_uses_train_fit_and_validation_calibration(self):
  cov=[[1,0,0],[0,1,0],[0,0,1]]
  fit={f"fit-{i:02d}":[([0.01*(i%3),0.0,0.0],cov)] for i in range(40)}
  calibration={f"cal-{i:02d}":[([0.0,0.0,0.0],cov)] for i in range(25)}
  test={f"test-{i:02d}":[([0.0,0.0,0.0],cov)] for i in range(20)}
  result=_family_split_conformal_joint_coverage(fit,calibration,test,alpha=.05)
  self.assertEqual(result["fit_families"],40)
  self.assertEqual(result["calibration_families"],25)
  self.assertTrue(result["finite_threshold_available"])
  self.assertEqual(result["finite_sample_rank"],25)
  self.assertEqual(result["test_family_coverage"],1.0)
  self.assertEqual(result["test_target_coverage"],1.0)
 def test_family_split_conformal_fails_closed_on_partially_unmatched_families(self):
  cov=[[1,0,0],[0,1,0],[0,0,1]]
  fit={f"fit-{i:02d}":[([0.0,0.0,0.0],cov)] for i in range(40)}
  fit_counts={f:1 for f in fit}
  calibration={f"cal-{i:02d}":[([0.0,0.0,0.0],cov)] for i in range(25)}
  calibration_counts={f:2 for f in calibration}
  test={f"test-{i:02d}":[([0.0,0.0,0.0],cov)] for i in range(20)}
  test_counts={f:2 for f in test}
  result=_family_split_conformal_joint_coverage(fit,calibration,test,alpha=.05,
   fit_target_counts=fit_counts,calibration_target_counts=calibration_counts,test_target_counts=test_counts)
  self.assertFalse(result["finite_threshold_available"])
  self.assertIsNone(result["squared_mahalanobis_threshold"])
  complete_cal={f"cal-{i:02d}":[([0.0,0.0,0.0],cov)] for i in range(25)}
  complete_counts={f:1 for f in complete_cal}
  partial_test={"test-partial":[([0.0,0.0,0.0],cov)]}
  result2=_family_split_conformal_joint_coverage(fit,complete_cal,partial_test,alpha=.05,
   fit_target_counts=fit_counts,calibration_target_counts=complete_counts,test_target_counts={"test-partial":2})
  self.assertTrue(result2["finite_threshold_available"])
  self.assertEqual(result2["test_family_coverage"],0.0)
  self.assertEqual(result2["test_target_coverage"],0.5)
 def test_family_split_conformal_refuses_unattainable_95pct_threshold(self):
  cov=[[1,0,0],[0,1,0],[0,0,1]]
  fit={f"fit-{i:02d}":[([0.0,0.0,0.0],cov)] for i in range(20)}
  calibration={f"cal-{i:02d}":[([0.0,0.0,0.0],cov)] for i in range(10)}
  test={"test-0":[([0.0,0.0,0.0],cov)],"test-1":[([0.0,0.0,0.0],cov)]}
  result=_family_split_conformal_joint_coverage(fit,calibration,test,alpha=.05)
  self.assertFalse(result["finite_threshold_available"])
  self.assertIsNone(result["squared_mahalanobis_threshold"])
  self.assertIsNone(result["test_family_coverage"])
  result90=_family_split_conformal_joint_coverage(fit,calibration,test,alpha=.10)
  self.assertTrue(result90["finite_threshold_available"])
 def test_family_split_conformal_counts_unmatched_families_as_uncovered(self):
  cov=[[1,0,0],[0,1,0],[0,0,1]]
  fit={f"fit-{i:02d}":[([0,0,0],cov)] for i in range(30)}
  cal={f"cal-{i:02d}":[([0,0,0],cov)] for i in range(20)}
  cal["cal-partial"]=[([0,0,0],cov)]
  test={f"test-{i:02d}":[([0,0,0],cov)] for i in range(9)}
  test["test-partial"]=[([0,0,0],cov)]
  fit_counts={k:1 for k in fit}
  cal_counts={k:1 for k in cal}; cal_counts["cal-partial"]=2
  test_counts={k:1 for k in test}; test_counts["test-partial"]=2
  result=_family_split_conformal_joint_coverage(fit,cal,test,alpha=.05,
   fit_target_counts=fit_counts,calibration_target_counts=cal_counts,test_target_counts=test_counts)
  self.assertEqual(result["calibration_families_without_matches"],0)
  self.assertEqual(result["calibration_families_with_missed_targets"],1)
  self.assertFalse(result["finite_threshold_available"])
  self.assertEqual(result["test_families_without_matches"],0)
  self.assertEqual(result["test_families_with_missed_targets"],1)
  self.assertIsNone(result["test_family_coverage"])
  result90=_family_split_conformal_joint_coverage(fit,cal,test,alpha=.10,
   fit_target_counts=fit_counts,calibration_target_counts=cal_counts,test_target_counts=test_counts)
  self.assertTrue(result90["finite_threshold_available"])
  self.assertAlmostEqual(result90["test_family_coverage"],.9)
  self.assertAlmostEqual(result90["test_target_coverage"],9/11)
 def test_family_split_conformal_counts_partial_target_misses_as_uncovered(self):
  cov=[[1,0,0],[0,1,0],[0,0,1]]
  fit={f"fit-{i:02d}":[([0,0,0],cov)] for i in range(30)}
  cal={f"cal-{i:02d}":[([0,0,0],cov)] for i in range(20)}
  cal["cal-partial"]=[([0,0,0],cov)]
  test={f"test-{i:02d}":[([0,0,0],cov)] for i in range(9)}
  test["test-partial"]=[([0,0,0],cov)]
  fit_counts={k:1 for k in fit}
  cal_counts={k:1 for k in cal}; cal_counts["cal-partial"]=2
  test_counts={k:1 for k in test}; test_counts["test-partial"]=2
  result=_family_split_conformal_joint_coverage(fit,cal,test,alpha=.05,
   fit_target_counts=fit_counts,calibration_target_counts=cal_counts,test_target_counts=test_counts)
  self.assertEqual(result["calibration_families_with_missed_targets"],1)
  self.assertFalse(result["finite_threshold_available"])
  self.assertEqual(result["test_families_with_missed_targets"],1)
  self.assertIsNone(result["test_family_coverage"])
  result90=_family_split_conformal_joint_coverage(fit,cal,test,alpha=.10,
   fit_target_counts=fit_counts,calibration_target_counts=cal_counts,test_target_counts=test_counts)
  self.assertTrue(result90["finite_threshold_available"])
  self.assertAlmostEqual(result90["test_family_coverage"],.9)
  self.assertAlmostEqual(result90["test_target_coverage"],10/11)
 def test_family_split_conformal_rejects_family_overlap(self):
  cov=[[1,0,0],[0,1,0],[0,0,1]]
  fit={"shared":[([0,0,0],cov)]}
  cal={"shared":[([0,0,0],cov)]}
  test={"test":[([0,0,0],cov)]}
  with self.assertRaises(ValueError):
   _family_split_conformal_joint_coverage(fit,cal,test)
 def test_bias_corrected_position_removes_validation_estimated_offset(self):
  self.assertEqual(_bias_correct_position([1.2,1.9,3.7],[0.2,-0.1,-0.3]),[1.0,2.0,4.0])
  with self.assertRaises(ValueError): _bias_correct_position([1,2],[0,0])
  with self.assertRaises(ValueError): _bias_correct_position([1,float("nan"),3],[0,0,0])
 def test_joint_calibration_rejects_unpaired_or_empty_validation(self):
  cov=[[1,0,0],[0,1,0],[0,0,1]]
  with self.assertRaises(ValueError): _calibrate_joint_coverage([],[],[],[],7.8)
  with self.assertRaises(ValueError): _calibrate_joint_coverage([[0,0,0]],[cov],[[0,0,0]],[],7.8)
 def test_multiple_target_stress_is_family_disjoint_and_replayable(self):
  a=run(36,seed=81,depth_sigma_m=.003,dropout=.02)
  b=run(36,seed=81,depth_sigma_m=.003,dropout=.02)
  self.assertEqual(a,b); self.assertGreater(a["heldout_test_families"],0)
  self.assertIn("precision",a["test_metrics"])
  self.assertIn("marginal_95pct_axis_coverage_xyz",a["test_metrics"])
  self.assertIn("validation_calibrated_marginal_95pct_axis_coverage_xyz",a["test_metrics"])
  self.assertIn("uncertainty_calibration",a["test_metrics"])
  self.assertIn("raw_joint_3d_95_coverage",a["test_metrics"])
  self.assertIn("validation_calibrated_joint_3d_95_coverage",a["test_metrics"])
  self.assertIn("family_cluster_bootstrap_95",a)
  self.assertIn("rgbd_non_oracle_proposal_benchmark",a)
  self.assertEqual(a["rgbd_non_oracle_proposal_benchmark"]["threshold_selection"],"validation-family F1; locked test families used once")
  self.assertIn("precision",a["rgbd_non_oracle_proposal_benchmark"]["test_metrics"])
  self.assertIn("3D localization and uncertainty estimation only",a["software_scope"])
  self.assertNotIn("robot_geometry_reference",a)
  self.assertGreaterEqual(a["test_metrics"]["uncertainty_matched_targets"],0)
 def test_matching_finds_global_maximum_not_greedy_local_match(self):
  candidates=[
   {"pixel_count":100,"estimate_camera_xyz_m":[0.10,0.0,0.0]},
   {"pixel_count":50,"estimate_camera_xyz_m":[-0.15,0.0,0.0]}]
  truth=[[0.0,0.0,0.0],[0.25,0.0,0.0]]
  tp,fp,fn,errors,pairs=_match(candidates,truth,0.20)
  self.assertEqual((tp,fp,fn),(2,0,0))
  self.assertEqual(len(pairs),2)
  self.assertEqual(len(errors),2)
 def test_stronger_noise_is_recorded(self):
  r=run(30,seed=82,depth_sigma_m=.02,dropout=.25)
  self.assertEqual(r["sensor_model"]["dropout_probability"],.25)
 def test_invalid_inputs(self):
  for kwargs in (
   {"families":10},
   {"families":30,"dropout":1},
   {"families":30,"depth_sigma_m":True},
   {"families":30,"depth_sigma_m":float("nan")},
   {"families":30,"dropout":True},
   {"families":30,"dropout":float("nan")},
  ):
   with self.subTest(kwargs=kwargs):
    with self.assertRaises(ValueError): run(**kwargs)
if __name__=="__main__": unittest.main()
