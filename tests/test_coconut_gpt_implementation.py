import csv,json,sys
from pathlib import Path
import pytest
from tools.coconut_auto_gt import run_c01,run_c02,classify_rgb
from tools.coconut_mechanical_feasibility import evaluate,sweep
from tools.coconut_rights_audit import audit

def test_c01_seed_reproducible_and_metrics_include_unknown(tmp_path):
 a=run_c01(tmp_path/"a",seed=12,n_per_class=20)
 b=run_c01(tmp_path/"b",seed=12,n_per_class=20)
 assert a==b
 assert a["metrics"]["sample_count"]==16
 assert "UNKNOWN" in a["metrics"]["confusion_matrix"]["young_green"]
 assert a["real_image_training_approved"]==0

def test_c01_manifest_has_hash_and_render_metadata(tmp_path):
 run_c01(tmp_path,seed=33,n_per_class=10)
 with (tmp_path/"c01_auto_gt_manifest.csv").open() as f: rows=list(csv.DictReader(f))
 assert len(rows)==40
 assert all(len(r["sha256"])==64 for r in rows)
 assert all("object_mask_roi_xyxy_px" in r["render_metadata_json"] for r in rows)

def test_ambiguous_appearance_abstains():
 assert classify_rgb((80,80,80),min_margin=1000)[0]=="UNKNOWN"

def test_c02_never_fabricates_reachability(tmp_path):
 r=run_c02(tmp_path,seed=2,scenes=15)
 data=json.loads((tmp_path/"c02_geometry_auto_gt.json").read_text())
 assert r["scene_count"]==15
 assert all(x["robot_reachability"].startswith("NOT_EVALUATED") for x in data["records"])

def test_c02_sensor_faults_withhold_estimates(tmp_path):
 run_c02(tmp_path,seed=4,scenes=60)
 data=json.loads((tmp_path/"c02_geometry_auto_gt.json").read_text())
 faults=[x for x in data["records"] if x["sensor_fault_state_sim"]!="none"]
 assert faults
 assert all(x["bunch_xyz_world_m_est_sim"] is None for x in faults)

def test_rights_audit_holds_missing_bytes_and_approval(tmp_path):
 manifest=tmp_path/"m.csv"
 fields=["record_id","local_filename","source_page_url","creator","license_as_displayed","license_url","sha256","download_status","rights_decision","training_approved","split_group"]
 with manifest.open("w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader()
  w.writerow({"record_id":"WMC-01","local_filename":"absent.jpg","source_page_url":"https://example.org","creator":"Creator",
   "license_as_displayed":"CC BY-SA 4.0","license_url":"https://creativecommons.org/licenses/by-sa/4.0/",
   "rights_decision":"PENDING","training_approved":"false"})
 result=audit(manifest,tmp_path)
 assert result["approved_for_training_count"]==0
 assert result["items"][0]["status"]=="HOLD"
 assert "original_bytes_missing" in result["items"][0]["blockers"]

def test_20m_cantilever_screen_fails_under_declared_assumptions():
 r=evaluate()
 assert r["gate"]=="FAIL_SCREENING_ONLY"
 assert r["derived"]["boom_mass_kg"]>1000
 assert r["derived"]["elastic_tip_deflection_m_linear_superposition"]>.1

def test_mechanical_rejects_invalid_geometry_and_sweeps_nine(tmp_path):
 with pytest.raises(ValueError): evaluate(outer_m=.01,wall_m=.01)
 assert len(sweep(tmp_path/"sweep.csv"))==9

def test_planner_and_ik_fail_closed():
 sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src"))
 import torch
 from coconut_harvest_robot.kinematic_solver import TrajectoryPlanner,KinematicSolver
 result=TrajectoryPlanner(max_iterations=8)(torch.zeros(6),torch.ones(6),torch.zeros((8,8)))
 assert result["success"] is False and result["waypoints"]==[]
 assert result["actuation_authorized"] is False
 ik=KinematicSolver()(torch.ones(3))
 assert ik["success"] is False and ik["solutions"]==[]
 with pytest.raises(RuntimeError): KinematicSolver().forward_kinematics(torch.zeros(6))

def test_gazebo_sdf_scene_and_ground_truth_manifest_are_well_formed():
 import xml.etree.ElementTree as ET
 root=Path(__file__).resolve().parents[1]
 sdf=root/"simulation/gazebo/coconut_auto_gt_orchard.sdf"
 manifest=root/"simulation/gazebo/coconut_auto_gt_scene_manifest.json"
 ET.parse(sdf)
 data=json.loads(manifest.read_text())
 assert data["status"]=="SCENE_SOURCE_PREPARED_NOT_RUN_IN_GAZEBO"
 assert data["reachability"]=="NOT_EVALUATED_NO_VERIFIED_ROBOT_WORKSPACE"
 assert len(data["models"])==6
