#!/usr/bin/env python3
"""Depth-only multi-target stress benchmark with sensor noise/dropout.

All proposals come from depth connected components; simulator instance masks
are used only after inference for scoring. This is a proposal benchmark, not a
robot reachability claim.
"""
from __future__ import annotations
import argparse,hashlib,json,math,random,statistics
from pathlib import Path
try:
 from .coconut_3d_scene import render_scene
 from .render_nuisance import apply_nuisance
 from .depth_component_localization import localize_depth_components
 from .pose_uncertainty import propagate_pixel_depth_covariance
 from .depth_component_proposal_filter import filter_depth_components
except ImportError:
 from coconut_3d_scene import render_scene
 from render_nuisance import apply_nuisance
 from depth_component_localization import localize_depth_components
 from pose_uncertainty import propagate_pixel_depth_covariance
 from depth_component_proposal_filter import filter_depth_components

def _p95(values):
 values=sorted(values)
 return values[max(0,math.ceil(.95*len(values))-1)] if values else 0.0

def _bbox_iou(a,b):
 if a is None or b is None: return 0.0
 ax0,ay0,ax1,ay1=a; bx0,by0,bx1,by1=b
 iw=max(0,min(ax1,bx1)-max(ax0,bx0)+1); ih=max(0,min(ay1,by1)-max(ay0,by0)+1)
 inter=iw*ih; union=(ax1-ax0+1)*(ay1-ay0+1)+(bx1-bx0+1)*(by1-by0+1)-inter
 return inter/union if union else 0.0

def _mahalanobis_sq(delta,covariance):
    a=[list(map(float,row))+[float(delta[i])] for i,row in enumerate(covariance)]
    for col in range(3):
        pivot=max(range(col,3),key=lambda row:abs(a[row][col]))
        if abs(a[pivot][col])<1e-14: raise ValueError("singular_covariance")
        a[col],a[pivot]=a[pivot],a[col]
        scale=a[col][col]; a[col]=[v/scale for v in a[col]]
        for row in range(3):
            if row==col: continue
            factor=a[row][col]; a[row]=[a[row][j]-factor*a[col][j] for j in range(4)]
    solution=[a[i][3] for i in range(3)]
    return sum(float(delta[i])*solution[i] for i in range(3))

def _paired_filter_bootstrap(rows,seed,replicates=2000,recall_margin=0.02):
 test=[r for r in rows if "split" not in r]
 groups={}
 for row in test: groups.setdefault(row["scene_family_id"],[]).append(row)
 families=sorted(groups)
 if len(families)<2:
  return {"status":"insufficient_families","families":len(families)}
 rng=random.Random(seed); pdelta=[]; rdelta=[]
 for _ in range(replicates):
  batch=[row for fid in (families[rng.randrange(len(families))] for _ in families) for row in groups[fid]]
  def rates(prefix):
   tp=sum(row[prefix+"tp"] for row in batch); fp=sum(row[prefix+"fp"] for row in batch); fn=sum(row[prefix+"fn"] for row in batch)
   return (tp/(tp+fp) if tp+fp else 0.0,tp/(tp+fn) if tp+fn else 0.0)
  raw=rates("raw_"); filtered=rates("")
  pdelta.append(filtered[0]-raw[0]); rdelta.append(filtered[1]-raw[1])
 def ci(values):
  values=sorted(values)
  return [values[max(0,math.ceil(.025*len(values))-1)],values[min(len(values)-1,max(0,math.ceil(.975*len(values))-1))]]
 p_ci=ci(pdelta); r_ci=ci(rdelta)
 significant=p_ci[0]>0
 noninferior=r_ci[0]>=-recall_margin
 return {"method":"paired_scene_family_cluster_bootstrap_percentile",
  "families":len(families),"replicates":replicates,
  "precision_delta_filtered_minus_raw":statistics.mean(pdelta),
  "precision_delta_95_ci":p_ci,"recall_delta_filtered_minus_raw":statistics.mean(rdelta),
  "recall_delta_95_ci":r_ci,"recall_noninferiority_margin":-recall_margin,
  "precision_improvement_supported":significant,"recall_noninferiority_supported":noninferior,
  "filter_claim_supported":significant and noninferior,
  "decision":"SUPPORTED" if significant and noninferior else "NOT_ESTABLISHED"}

def _cluster_bootstrap(rows,seed=20261229,replicates=500):
 test=[r for r in rows if "split" not in r]
 groups={}
 for row in test: groups.setdefault(row["scene_family_id"],[]).append(row)
 families=sorted(groups)
 if len(families)<2: return {"status":"insufficient_test_families","families":len(families)}
 rng=random.Random(seed); samples={k:[] for k in ("precision","recall","f1","mean_error_m")}
 for _ in range(replicates):
  draw=[families[rng.randrange(len(families))] for _ in families]
  batch=[r for fid in draw for r in groups[fid]]
  tp=sum(r["tp"] for r in batch); fp=sum(r["fp"] for r in batch); fn=sum(r["fn"] for r in batch)
  p=tp/(tp+fp) if tp+fp else 0.0; rec=tp/(tp+fn) if tp+fn else 0.0
  errs=[e for r in batch for e in r["matched_errors_m"]]
  samples["precision"].append(p); samples["recall"].append(rec)
  samples["f1"].append(2*p*rec/(p+rec) if p+rec else 0.0)
  if errs: samples["mean_error_m"].append(statistics.mean(errs))
 def q(xs,p):
  xs=sorted(xs)
  return xs[min(len(xs)-1,max(0,math.ceil(p*len(xs))-1))] if xs else None
 return {"method":"scene_family_cluster_bootstrap_percentile","families":len(families),"replicates":replicates,
  "intervals_95":{k:{"lower":q(v,.025),"upper":q(v,.975)} for k,v in samples.items()}}

def _split(fid):
 b=int(hashlib.sha256(fid.encode()).hexdigest()[:8],16)%100
 return "train" if b<70 else ("validation" if b<85 else "test")
def _match(candidates,truth,tolerance):
  """Maximum-cardinality one-to-one match, then minimum total 3D distance.

  Candidate-ordered greedy matching can consume the only feasible target for
  a later candidate. Current benchmark scenes contain at most three targets;
  exact bitmask assignment supports up to 16 targets.
  """
  if isinstance(tolerance,bool) or not isinstance(tolerance,(int,float)) or not math.isfinite(float(tolerance)) or tolerance<0:
   raise ValueError("tolerance must be finite and non-negative")
  if len(truth)>16:
   raise ValueError("exact matcher supports at most 16 ground-truth targets")
  def point(value,name):
   if not isinstance(value,(list,tuple)) or len(value)!=3 or not all(
    not isinstance(v,bool) and isinstance(v,(int,float)) and math.isfinite(float(v)) for v in value
   ):
    raise ValueError(name+" must be a finite 3D point")
   return [float(v) for v in value]
  targets=[point(x,"truth") for x in truth]
  estimates=[point(c.get("estimate_camera_xyz_m"),"candidate estimate") for c in candidates]
  states={0:(0.0,())}
  for ci,estimate in enumerate(estimates):
   next_states=dict(states)
   for mask,(cost,assignment) in states.items():
    for j,target in enumerate(targets):
     bit=1<<j
     if mask&bit: continue
     distance=math.dist(estimate,target)
     if distance>tolerance: continue
     new_mask=mask|bit
     new_value=(cost+distance,assignment+((ci,j,distance),))
     previous=next_states.get(new_mask)
     if previous is None or (new_value[0],new_value[1])<(previous[0],previous[1]):
      next_states[new_mask]=new_value
   states=next_states
  best_mask=min(states,key=lambda mask:(-mask.bit_count(),states[mask][0],states[mask][1]))
  assignment=states[best_mask][1]
  errors=[item[2] for item in assignment]
  pairs=[(candidates[ci],truth[ti]) for ci,ti,_ in assignment]
  tp=len(assignment)
  return tp,len(candidates)-tp,len(truth)-tp,errors,pairs
def run(families=180,seed=20261229,*,depth_sigma_m=.005,dropout=.05):
 if isinstance(families,bool) or not isinstance(families,int) or families<30: raise ValueError("families must be >=30")
 if not math.isfinite(depth_sigma_m) or depth_sigma_m<0 or not 0<=dropout<1: raise ValueError("invalid sensor stress parameters")
 rng=random.Random(seed); rows=[]; totals={"tp":0,"fp":0,"fn":0}; raw_totals={"tp":0,"fp":0,"fn":0}; errors=[]; axis_cover=[0,0,0]; calibrated_axis_cover=[0,0,0]; axis_n=0; uncertainty_rows=[]; calibration_residuals=[[],[],[]]; calibration_sigmas=[[],[],[]]; calibration_joint_scores=[]
 width,height=96,72; intr={"width":width,"height":height,"fx":85.0,"fy":85.0,"cx":47.5,"cy":35.5}
 for i in range(families):
  family=f"v2-family-{seed}-{i:06d}"; split=_split(family); count=1+(i%3)
  fruits=[]
  for j in range(count):
   fruits.append({"object_id":f"fruit-{j}","center_m":[-.45+j*.45+rng.uniform(-.05,.05),rng.uniform(-.12,.12),rng.uniform(3.3,4.5)],
    "radii_m":[rng.uniform(.15,.23),rng.uniform(.19,.28),rng.uniform(.14,.22)],
    "appearance_class":("young_green","mature_green","yellow","brown_aging")[(i+j)%4]})
  scene=render_scene({"scene_id":f"v2-{seed}-{i:06d}","scene_family_id":family,"seed":seed+i,
    "width":width,"height":height,"intrinsics":intr,"trunk_z_m":5.2,"fruits":fruits})
  scene=apply_nuisance(scene,illumination_level=.75,occlusion_fraction=rng.uniform(0,.12),texture_strength=.05,seed=seed+i)
  depth=[]
  for row in scene["depth_m"]:
   out=[]
   for z in row:
    if z>0 and rng.random()<dropout: out.append(0.0)
    elif z>0: out.append(max(.05,z+rng.gauss(0,depth_sigma_m)))
    else: out.append(0.0)
   depth.append(out)
  result=localize_depth_components(depth,intr,depth_jump_abs_m=max(.025,depth_sigma_m*4),
    depth_jump_rel=.02,min_component_pixels=6,max_component_pixels=1200,expected_depth_range_m=[2.5,5.5])
  raw_candidates=result["candidates"]  # retain every localizer candidate for an honest unfiltered baseline
  proposal_filter=filter_depth_components(raw_candidates,min_pixels=8,max_pixels=900,min_fill_ratio=.08,max_aspect_ratio=4.0)
  candidates=proposal_filter["accepted"]
  truth=[o["center_camera_xyz_m"] for o in scene["ground_truth"]["objects"]]
  truth_bboxes=[o.get("bbox_xyxy_pixels") for o in scene["ground_truth"]["objects"]]
  raw_tp,raw_fp,raw_fn,raw_errs,raw_pairs=_match(raw_candidates,truth,.35)
  tp,fp,fn,errs,pairs=_match(candidates,truth,.35)
  invalid_depth_fraction=sum(z<=0 for row in depth for z in row)/(width*height)
  merged_components=sum(1 for cand in raw_candidates if sum(_bbox_iou(cand["bbox_xyxy"],box)>=.10 for box in truth_bboxes)>1)
  fragmented_targets=sum(1 for box in truth_bboxes if sum(_bbox_iou(cand["bbox_xyxy"],box)>=.10 for cand in raw_candidates)>1)
  rejected_reason_counts={}
  for item in proposal_filter["rejected"]:
   for reason in item["reasons"]: rejected_reason_counts[reason]=rejected_reason_counts.get(reason,0)+1
  taxonomy={"invalid_depth_scene":int(invalid_depth_fraction>.05),
    "invalid_depth_fraction":invalid_depth_fraction,"merged_components":merged_components,
    "fragmented_targets":fragmented_targets,"geometry_rejection_reasons":rejected_reason_counts}
  if split=="validation":
   for cand,gt in pairs:
    x0,y0,x1,y1=cand["bbox_xyxy"]; u=(x0+x1)/2; v=(y0+y1)/2; z=cand["median_depth_m"]
    cov=propagate_pixel_depth_covariance(u,v,z,intr,{"u":.25,"v":.25,"z":max(1e-8,depth_sigma_m**2),"fx":.04,"fy":.04,"cx":.04,"cy":.04})
    sigma=cov["standard_deviation_m"]
    delta=[cov["position_m"][j]-gt[j] for j in range(3)]
    calibration_joint_scores.append(_mahalanobis_sq(delta,cov["covariance_m2"]))
    for j in range(3):
     residual=delta[j]
     calibration_residuals[j].append(residual)
     calibration_sigmas[j].append(sigma[j])
  if split=="test":
   raw_totals["tp"]+=raw_tp; raw_totals["fp"]+=raw_fp; raw_totals["fn"]+=raw_fn
   totals["tp"]+=tp; totals["fp"]+=fp; totals["fn"]+=fn; errors.extend(errs)
   for cand,gt in pairs:
    x0,y0,x1,y1=cand["bbox_xyxy"]; u=(x0+x1)/2; v=(y0+y1)/2; z=cand["median_depth_m"]
    cov=propagate_pixel_depth_covariance(u,v,z,intr,{"u":.25,"v":.25,"z":max(1e-8,depth_sigma_m**2),"fx":.04,"fy":.04,"cx":.04,"cy":.04})
    sigma=cov["standard_deviation_m"]
    signed_delta=[cov["position_m"][j]-gt[j] for j in range(3)]
    raw_delta=[abs(v) for v in signed_delta]
    raw_covered=[raw_delta[j]<=1.96*sigma[j] for j in range(3)]
    joint_score=_mahalanobis_sq(signed_delta,cov["covariance_m2"])
    for j in range(3): axis_cover[j]+=int(raw_covered[j])
    axis_n+=1
    uncertainty_rows.append({"scene_family_id":family,"prediction_xyz_m":cov["position_m"],"truth_xyz_m":gt,
      "raw_axis_abs_error_m":raw_delta,"axis_sigma_m":sigma,"raw_axis_covered_95":raw_covered,
      "raw_joint_mahalanobis_sq":joint_score})
   rows.append({"scene_family_id":family,"targets":len(truth),"candidate_count":len(raw_candidates),
     "filtered_candidate_count":len(candidates),"proposal_rejected_count":len(proposal_filter["rejected"]),
     "raw_tp":raw_tp,"raw_fp":raw_fp,"raw_fn":raw_fn,"tp":tp,"fp":fp,"fn":fn,
     "failure_taxonomy":taxonomy,"matched_errors_m":errs,"localizer_status":result["status"]})
  else:
   rows.append({"scene_family_id":family,"split":split,"targets":len(truth),"candidate_count":len(raw_candidates),
     "filtered_candidate_count":len(candidates),"proposal_rejected_count":len(proposal_filter["rejected"]),
     "raw_tp":raw_tp,"raw_fp":raw_fp,"raw_fn":raw_fn,"tp":tp,"fp":fp,"fn":fn,
     "failure_taxonomy":taxonomy})
 for j in range(3):
  bias=statistics.median(calibration_residuals[j]) if calibration_residuals[j] else 0.0
  scale=max(1.0,_p95([abs(residual-bias)/max(1e-9,sigma) for residual,sigma in zip(calibration_residuals[j],calibration_sigmas[j])])/1.96) if calibration_residuals[j] else 1.0
  for row in uncertainty_rows:
   row.setdefault("calibrated_axis_abs_error_m",[]).append(abs(row["prediction_xyz_m"][j]-bias-row["truth_xyz_m"][j]))
   row.setdefault("calibrated_axis_sigma_m",[]).append(row["axis_sigma_m"][j]*scale)
   row.setdefault("calibrated_axis_covered_95",[]).append(abs(row["prediction_xyz_m"][j]-bias-row["truth_xyz_m"][j])<=1.96*row["axis_sigma_m"][j]*scale)
  calibrated_axis_cover[j]=sum(int(row["calibrated_axis_covered_95"][j]) for row in uncertainty_rows)
 joint_threshold=7.814727903251179
 joint_scale=max(1.0,math.sqrt(_p95(calibration_joint_scores)/joint_threshold)) if calibration_joint_scores else 1.0
 raw_joint_covered=sum(row["raw_joint_mahalanobis_sq"]<=joint_threshold for row in uncertainty_rows)
 calibrated_joint_covered=sum(row["raw_joint_mahalanobis_sq"]/(joint_scale*joint_scale)<=joint_threshold for row in uncertainty_rows)
 raw_precision=raw_totals["tp"]/(raw_totals["tp"]+raw_totals["fp"]) if raw_totals["tp"]+raw_totals["fp"] else 0
 raw_recall=raw_totals["tp"]/(raw_totals["tp"]+raw_totals["fn"]) if raw_totals["tp"]+raw_totals["fn"] else 0
 precision=totals["tp"]/(totals["tp"]+totals["fp"]) if totals["tp"]+totals["fp"] else 0
 recall=totals["tp"]/(totals["tp"]+totals["fn"]) if totals["tp"]+totals["fn"] else 0
 return {"experiment":"V2_depth_only_multi_target_noise_dropout","seed":seed,"families":families,
  "heldout_test_families":sum(1 for r in rows if "split" not in r),
  "sensor_model":{"depth_sigma_m":depth_sigma_m,"dropout_probability":dropout},
  "raw_unfiltered_test_metrics":{"true_positive":raw_totals["tp"],"false_positive":raw_totals["fp"],"false_negative":raw_totals["fn"],"precision":raw_precision,"recall":raw_recall,"f1":2*raw_precision*raw_recall/(raw_precision+raw_recall) if raw_precision+raw_recall else 0},
  "proposal_filter":{"method":"fixed_geometry_only_predeclared_thresholds","min_pixels":8,"max_pixels":900,"min_bbox_fill_ratio":0.08,"max_aspect_ratio":4.0},
  "test_metrics":{"true_positive":totals["tp"],"false_positive":totals["fp"],"false_negative":totals["fn"],
    "precision":precision,"recall":recall,"f1":2*precision*recall/(precision+recall) if precision+recall else 0,
    "mean_matched_centre_error_m":statistics.mean(errors) if errors else None,
    "p95_matched_centre_error_m":sorted(errors)[math.ceil(.95*len(errors))-1] if errors else None,"marginal_95pct_axis_coverage_xyz":[axis_cover[j]/axis_n if axis_n else None for j in range(3)],"validation_calibrated_marginal_95pct_axis_coverage_xyz":[calibrated_axis_cover[j]/axis_n if axis_n else None for j in range(3)],"uncertainty_matched_targets":axis_n,
    "joint_3d_coverage_95":{"chi_square_3d_threshold":joint_threshold,
      "raw_coverage":raw_joint_covered/axis_n if axis_n else None,
      "validation_calibrated_coverage":calibrated_joint_covered/axis_n if axis_n else None,
      "validation_calibration_samples":len(calibration_joint_scores),"scalar_covariance_inflation":joint_scale,
      "method":"Mahalanobis squared distance against full 3x3 covariance; scalar inflation fitted on validation families only"},
    "uncertainty_calibration":{"validation_matched_targets_per_axis":[len(v) for v in calibration_residuals],"bias_m":[statistics.median(v) if v else 0.0 for v in calibration_residuals],"scale_factor":[max(1.0,_p95([abs(residual-(statistics.median(calibration_residuals[j]) if calibration_residuals[j] else 0.0))/max(1e-9,sigma) for residual,sigma in zip(calibration_residuals[j],calibration_sigmas[j])])/1.96) if calibration_residuals[j] else 1.0 for j in range(3)],"method":"median axis bias and 95th percentile standardized absolute residual, fit on validation families only"}},
  "robot_geometry_reference":{
    "source":"Pui89/PUI89 engineering/founder-workstreams/2026-12-29/envelope-studies/PUI89_COCONUT_CRAWLER_BASE_ENVELOPE_STUDY_V0_1.scad",
    "source_url":"https://github.com/Pui89/PUI89/blob/main/engineering/founder-workstreams/2026-12-29/envelope-studies/PUI89_COCONUT_CRAWLER_BASE_ENVELOPE_STUDY_V0_1.scad",
    "status":"PRELIMINARY_NOT_FROZEN_NOT_FOR_MANUFACTURE","units":"mm",
    "stowed_length_range":[2400,2800],"stowed_length_midpoint":2600,
    "stowed_width_range":[1350,1600],"stowed_width_midpoint":1475,
    "stowed_height_range":[1650,1950],"stowed_height_midpoint":1800,
    "track_contact_width_each_range":[250,350],"track_contact_width_each_midpoint":300,
    "ground_clearance_range":[350,500],"ground_clearance_midpoint":425,
    "deployed_stabilizer_width_datum_range":[2800,3600],"deployed_stabilizer_width_datum_midpoint":3200,
    "boom_sections_joints_tool_and_actuators":"MISSING",
    "load_bearing_stabilizer_geometry":"MISSING",
    "mass_cog_payload_and_soil_bearing_model":"MISSING",
    "reachability_status":"UNKNOWN","reachability_computation_permitted":False
  },
  "matching":"exact maximum-cardinality one-to-one assignment within 0.35 m, then minimum total centre distance; simulator truth used only for scoring",
  "scenario_log":rows,"uncertainty_log":uncertainty_rows,
  "family_cluster_bootstrap_95":_cluster_bootstrap(rows,seed+7),
  "paired_filter_effect_bootstrap_95":_paired_filter_bootstrap(rows,seed+29),
  "failure_taxonomy_test":{key:sum(r.get("failure_taxonomy",{}).get(key,0) for r in rows if "split" not in r)
    for key in ("invalid_depth_scene","merged_components","fragmented_targets")},
  "geometry_rejection_reason_counts_test":{reason:sum(r.get("failure_taxonomy",{}).get("geometry_rejection_reasons",{}).get(reason,0) for r in rows if "split" not in r)
    for reason in sorted({reason for r in rows if "split" not in r for reason in r.get("failure_taxonomy",{}).get("geometry_rejection_reasons",{})})},
  "uncertainty_note":"Raw and validation-calibrated marginal axis-wise 95% coverage are reported. Calibration uses validation families only; the first-order covariance assumes independent pixel/depth/intrinsic variances. Joint 3D coverage is not yet calibrated.",
  "limitations":["synthetic pinhole point-splat depth only","component proposals may include trunk/frond clutter",
   "no semantic target association or real sensor calibration","no product robot geometry; reachability must remain UNKNOWN"]}
def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("--families",type=int,default=180); p.add_argument("--seed",type=int,default=20261229); p.add_argument("--depth-sigma-m",type=float,default=.005); p.add_argument("--dropout",type=float,default=.05); p.add_argument("--output",type=Path,required=True)
 a=p.parse_args(); r=run(a.families,a.seed,depth_sigma_m=a.depth_sigma_m,dropout=a.dropout); a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(r,indent=2,sort_keys=True)+"\n",encoding="utf-8"); print(json.dumps(r,indent=2,sort_keys=True))
if __name__=="__main__": main()
