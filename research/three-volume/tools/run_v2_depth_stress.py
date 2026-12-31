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
 from .class_agnostic_rgbd_detector import detect_fruit_candidates
 from .rgbd_camera_model import unproject_pixel
except ImportError:
 from coconut_3d_scene import render_scene
 from render_nuisance import apply_nuisance
 from depth_component_localization import localize_depth_components
 from pose_uncertainty import propagate_pixel_depth_covariance
 from class_agnostic_rgbd_detector import detect_fruit_candidates
 from rgbd_camera_model import unproject_pixel

def _p95(values):
 values=sorted(values)
 return values[max(0,math.ceil(.95*len(values))-1)] if values else 0.0

def _mahalanobis_squared(error,covariance):
 try:
  if len(error)!=3 or len(covariance)!=3 or any(len(row)!=3 for row in covariance): return None
  e=[float(x) for x in error]
  m=[[float(x) for x in row] for row in covariance]
  if any(not math.isfinite(x) for x in e) or any(not math.isfinite(x) for row in m for x in row): return None
 except (TypeError,ValueError,OverflowError):
  return None
 a,b,c=m[0]; d,e2,f=m[1]; g,h,i=m[2]
 scale=max(1e-18,*(abs(x) for row in m for x in row))
 tol=max(1e-18,1e-10*scale)
 if abs(b-d)>tol or abs(c-g)>tol or abs(f-h)>tol: return None
 minor2=a*e2-b*d
 det=a*(e2*i-f*h)-b*(d*i-f*g)+c*(d*h-e2*g)
 if a<=0.0 or minor2<=1e-12*scale*scale or det<=1e-12*scale*scale*scale: return None
 A=e2*i-f*h; B=c*h-b*i; C=b*f-c*e2
 D=f*g-d*i; E=a*i-c*g; F=c*d-a*f
 G=d*h-e2*g; H=b*g-a*h; I=a*e2-b*d
 inv=[[A/det,B/det,C/det],[D/det,E/det,F/det],[G/det,H/det,I/det]]
 value=sum(e[r]*inv[r][k]*e[k] for r in range(3) for k in range(3))
 if not math.isfinite(value) or value < -1e-9: return None
 return max(0.0,value)

def _bias_correct_position(position,bias):
 if not isinstance(position,(list,tuple)) or not isinstance(bias,(list,tuple)) or len(position)!=3 or len(bias)!=3:
  raise ValueError("position and bias must be 3D vectors")
 if not all(not isinstance(v,bool) and isinstance(v,(int,float)) and math.isfinite(float(v)) for v in list(position)+list(bias)):
  raise ValueError("position and bias must be finite numeric values")
 return [float(position[j])-float(bias[j]) for j in range(3)]

def _empirical_joint_covariance_calibration(validation_residuals,test_residuals,threshold=7.814727903251179,shrinkage=0.15):
 if not isinstance(validation_residuals,(list,tuple)) or len(validation_residuals)<4:
  raise ValueError("at least four validation residuals are required for empirical covariance")
 if not isinstance(test_residuals,(list,tuple)) or not test_residuals:
  raise ValueError("at least one test residual is required for empirical covariance")
 for row in list(validation_residuals)+list(test_residuals):
  if not isinstance(row,(list,tuple)) or len(row)!=3 or not all(
      not isinstance(x,bool) and isinstance(x,(int,float)) and math.isfinite(float(x)) for x in row):
   raise ValueError("all empirical covariance residuals must be finite 3D numeric vectors")
 if isinstance(shrinkage,bool) or not isinstance(shrinkage,(int,float)) or not 0<=shrinkage<=1:
  raise ValueError("shrinkage must be in [0,1]")
 if isinstance(threshold,bool) or not isinstance(threshold,(int,float)) or not math.isfinite(float(threshold)) or threshold<=0:
  raise ValueError("threshold must be finite and positive")
 bias=[statistics.median([float(row[j]) for row in validation_residuals]) for j in range(3)]
 centered=[[float(r[j])-bias[j] for j in range(3)] for r in validation_residuals]
 means=[statistics.mean(row[j] for row in centered) for j in range(3)]
 covariance=[[sum((row[i]-means[i])*(row[j]-means[j]) for row in centered)/(len(centered)-1)
              for j in range(3)] for i in range(3)]
 diagonal=[max(covariance[i][i],1e-9) for i in range(3)]
 covariance=[[(1.0-float(shrinkage))*covariance[i][j] if i!=j else covariance[i][i]
              for j in range(3)] for i in range(3)]
 for i in range(3): covariance[i][i]=max(1e-9,(1.0-float(shrinkage))*covariance[i][i]+float(shrinkage)*diagonal[i])
 val_d2=[_mahalanobis_squared(row,covariance) for row in centered]
 val_d2=[v for v in val_d2 if v is not None and math.isfinite(v)]
 if len(val_d2)<4: raise ValueError("empirical validation covariance is not positive definite")
 scale=max(1.0,_p95(val_d2)/float(threshold))
 test_d2=[_mahalanobis_squared([float(r[j])-bias[j] for j in range(3)],covariance) for r in test_residuals]
 valid=[v for v in test_d2 if v is not None and math.isfinite(v)]
 coverage=sum(v/scale<=threshold for v in valid)/len(valid) if valid else None
 return {"bias_m":bias,"covariance_m2":covariance,"shrinkage":float(shrinkage),
         "covariance_inflation_factor":scale,"validation_n":len(val_d2),"test_n":len(valid),
         "validation_empirical_joint_coverage":sum(v/scale<=threshold for v in val_d2)/len(val_d2),
         "test_empirical_joint_coverage":coverage,"test_joint_d2":[v/scale if v is not None else None for v in test_d2]}

def _calibrate_joint_coverage(validation_residuals,validation_covariances,test_residuals,test_covariances,threshold=7.814727903251179):
 if not validation_residuals or len(validation_residuals)!=len(validation_covariances):
  raise ValueError("validation residuals and covariances must be non-empty and paired")
 if len(test_residuals)!=len(test_covariances):
  raise ValueError("test residuals and covariances must be paired")
 if isinstance(threshold,bool) or not isinstance(threshold,(int,float)) or not math.isfinite(float(threshold)) or threshold<=0:
  raise ValueError("joint coverage threshold must be finite and positive")
 bias=[statistics.median([float(row[j]) for row in validation_residuals]) for j in range(3)]
 validation_d2=[_mahalanobis_squared([float(r[j])-bias[j] for j in range(3)],cov)
                for r,cov in zip(validation_residuals,validation_covariances)]
 validation_d2=[v for v in validation_d2 if v is not None and math.isfinite(v)]
 if not validation_d2: raise ValueError("validation covariance matrices must be positive definite")
 scale=max(1.0,_p95(validation_d2)/threshold)
 raw_d2=[_mahalanobis_squared(r,cov) for r,cov in zip(test_residuals,test_covariances)]
 calibrated_d2=[_mahalanobis_squared([float(r[j])-bias[j] for j in range(3)],cov)
                for r,cov in zip(test_residuals,test_covariances)]
 valid=[(raw,cal) for raw,cal in zip(raw_d2,calibrated_d2) if raw is not None and cal is not None]
 raw_coverage=sum(raw<=threshold for raw,cal in valid)/len(valid) if valid else None
 calibrated_coverage=sum(cal/scale<=threshold for raw,cal in valid)/len(valid) if valid else None
 return {"bias_m":bias,"covariance_inflation_factor":scale,"validation_joint_d2_n":len(validation_d2),
         "test_joint_n":len(valid),"raw_joint_coverage":raw_coverage,
         "bias_corrected_calibrated_joint_coverage":calibrated_coverage,"raw_joint_d2":raw_d2,
         "bias_corrected_calibrated_joint_d2":[v/scale if v is not None else None for v in calibrated_d2],
         "empirical_residual_covariance":(
           _empirical_joint_covariance_calibration(validation_residuals,test_residuals,threshold)
           if len(validation_residuals)>=4 and len(test_residuals)>0
           else {"status":"not_evaluated","reason":"requires at least four validation residuals and one test residual"})}


def _family_split_conformal_joint_coverage(fit_groups,calibration_groups,test_groups,*,alpha=.05,
        fit_target_counts=None,calibration_target_counts=None,test_target_counts=None):
 """Family-level split conformal; unmatched/empty families count as uncovered."""
 if isinstance(alpha,bool) or not isinstance(alpha,(int,float)) or not 0<float(alpha)<1:
  raise ValueError("alpha must be finite and in (0,1)")
 def validate_groups(groups,name,target_counts):
  if not isinstance(groups,dict) or not groups:
   raise ValueError(name+" must contain at least one family group")
  clean={}
  for family,records in groups.items():
   if not isinstance(family,str) or not family or not isinstance(records,(list,tuple)):
    raise ValueError(name+" must map family IDs to record lists")
   clean[family]=[]
   for record in records:
    if not isinstance(record,(list,tuple)) or len(record)!=2:
     raise ValueError("each record must be (3D residual, 3x3 covariance)")
    residual,cov=record
    if not isinstance(residual,(list,tuple)) or len(residual)!=3 or not all(
      not isinstance(x,bool) and isinstance(x,(int,float)) and math.isfinite(float(x)) for x in residual):
     raise ValueError("residuals must be finite 3D vectors")
    if _mahalanobis_squared(residual,cov) is None:
     raise ValueError("covariance must be finite positive-definite 3x3")
    clean[family].append(([float(x) for x in residual],cov))
  if target_counts is None:
   counts={family:len(records) for family,records in clean.items()}
  else:
   if not isinstance(target_counts,dict) or set(target_counts)!=set(clean):
    raise ValueError(name+" target-count keys must exactly match family IDs")
   counts={}
   for family,count in target_counts.items():
    if isinstance(count,bool) or not isinstance(count,int) or count<0 or count<len(clean[family]):
     raise ValueError("family target counts must be integers >= matched-target counts")
    counts[family]=count
  return clean,counts
 fit,fit_counts=validate_groups(fit_groups,"fit_groups",fit_target_counts)
 cal,cal_counts=validate_groups(calibration_groups,"calibration_groups",calibration_target_counts)
 test,test_counts=validate_groups(test_groups,"test_groups",test_target_counts)
 if (set(fit)&set(cal)) or (set(fit)&set(test)) or (set(cal)&set(test)):
  raise ValueError("fit, calibration and test scene-family IDs must be disjoint")
 fit_rows=[record for family in sorted(fit) for record in fit[family]]
 if not fit_rows: raise ValueError("training families must contain at least one matched target to estimate bias")
 bias=[statistics.median([record[0][j] for record in fit_rows]) for j in range(3)]
 def family_score(records,expected_targets):
  # Fail closed when even one ground-truth target in the family lacks a match.
  if not records or len(records)<expected_targets: return math.inf
  scores=[_mahalanobis_squared([record[0][j]-bias[j] for j in range(3)],record[1])
          for record in records]
  return max(scores) if scores and all(score is not None for score in scores) else math.inf
 calibration_scores=sorted(family_score(cal[f],cal_counts[f]) for f in sorted(cal))
 rank=math.ceil((len(calibration_scores)+1)*(1-float(alpha)))
 raw_threshold=calibration_scores[rank-1] if rank<=len(calibration_scores) else math.inf
 finite=rank<=len(calibration_scores) and math.isfinite(raw_threshold)
 threshold=raw_threshold if finite else None
 test_scores={f:family_score(records,test_counts[f]) for f,records in test.items()}
 family_coverage=(sum(score<=raw_threshold for score in test_scores.values())/len(test_scores)
                  if finite and test_scores else None)
 target_total=sum(test_counts.values())
 target_covered=(sum(_mahalanobis_squared([record[0][j]-bias[j] for j in range(3)],record[1])<=raw_threshold
                      for records in test.values() for record in records)
                 if finite and target_total else None)
 target_coverage=(target_covered/target_total if target_covered is not None else None)
 return {"method":"family-level split conformal; fit=train families, calibration=validation families, test=held-out families; unmatched families count uncovered",
  "alpha":float(alpha),"nominal_coverage":1-float(alpha),
  "fit_families":len(fit),"calibration_families":len(cal),
  "test_families":len(test),"fit_target_count":sum(fit_counts.values()),
  "calibration_target_count":sum(cal_counts.values()),"test_target_count":target_total,
  "fit_matched_targets":len(fit_rows),
  "calibration_matched_targets":sum(len(v) for v in cal.values()),
  "test_matched_targets":sum(len(v) for v in test.values()),
  "calibration_families_without_matches":sum(not v for v in cal.values()),
  "calibration_families_with_missed_targets":sum(len(cal[f])<cal_counts[f] for f in cal),
  "test_families_without_matches":sum(not v for v in test.values()),
  "test_families_with_missed_targets":sum(len(test[f])<test_counts[f] for f in test),
  "calibration_family_max_scores":[score if math.isfinite(score) else None for score in calibration_scores],
  "finite_sample_rank":rank,"finite_threshold_available":finite,
  "squared_mahalanobis_threshold":threshold,"training_bias_m":bias,
  "test_family_coverage":family_coverage,"test_target_coverage":target_coverage,
  "test_family_scores":{f:(score if math.isfinite(score) else None) for f,score in test_scores.items()},
  "interpretation":("finite split-conformal family threshold available" if finite else
    "INSUFFICIENT_FINITE_CALIBRATION: calibration rank is unavailable or an unmatched calibration family makes the threshold infinite")}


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
def _filter_depth_proposals(candidates,*,min_pixels=12,min_fill_ratio=0.20,min_aspect=0.45,max_aspect=2.2):
 if not isinstance(candidates,list): raise ValueError("candidates must be a list")
 if isinstance(min_pixels,bool) or not isinstance(min_pixels,int) or min_pixels<1: raise ValueError("min_pixels must be positive integer")
 if not all(not isinstance(v,bool) and isinstance(v,(int,float)) and math.isfinite(float(v)) for v in (min_fill_ratio,min_aspect,max_aspect)):
  raise ValueError("proposal shape thresholds must be finite")
 if not 0<=min_fill_ratio<=1 or min_aspect<=0 or max_aspect<min_aspect: raise ValueError("invalid proposal shape thresholds")
 selected=[]
 for candidate in candidates:
  box=candidate.get("bbox_xyxy")
  if not isinstance(box,(list,tuple)) or len(box)!=4 or any(isinstance(v,bool) or not isinstance(v,int) for v in box):
   raise ValueError("candidate bbox must be integer xyxy")
  x0,y0,x1,y1=box
  if x1<x0 or y1<y0: raise ValueError("candidate bbox coordinates are reversed")
  pixels=candidate.get("pixel_count")
  if isinstance(pixels,bool) or not isinstance(pixels,int) or pixels<0: raise ValueError("candidate pixel_count must be non-negative integer")
  width=x1-x0+1; height=y1-y0+1
  aspect=width/height
  fill=pixels/(width*height)
  if pixels>=min_pixels and min_aspect<=aspect<=max_aspect and fill>=min_fill_ratio:
   selected.append({**candidate,"bbox_aspect_ratio":aspect,"bbox_fill_ratio":fill})
 return selected

def _evaluate_rgbd_proposals(rows,threshold,tolerance=.35):
 totals={"tp":0,"fp":0,"fn":0}; errors=[]
 for row in rows:
  selected=[c for c in row["candidates"] if c["score"]>=threshold]
  tp,fp,fn,errs,_=_match(selected,row["truth"],tolerance)
  totals["tp"]+=tp; totals["fp"]+=fp; totals["fn"]+=fn; errors.extend(errs)
 p=totals["tp"]/(totals["tp"]+totals["fp"]) if totals["tp"]+totals["fp"] else 0.0
 r=totals["tp"]/(totals["tp"]+totals["fn"]) if totals["tp"]+totals["fn"] else 0.0
 return {"true_positive":totals["tp"],"false_positive":totals["fp"],"false_negative":totals["fn"],
  "precision":p,"recall":r,"f1":2*p*r/(p+r) if p+r else 0.0,
  "mean_matched_centre_error_m":statistics.mean(errors) if errors else None,
  "p95_matched_centre_error_m":_p95(errors) if errors else None,
  "scenes":len(rows),"candidate_count":sum(sum(c["score"]>=threshold for c in row["candidates"]) for row in rows)}

def _calibrate_rgbd_proposals(rows):
 validation=[r for r in rows if r["split"]=="validation"]
 test=[r for r in rows if r["split"]=="test"]
 if not validation or not test: return {"status":"insufficient_validation_or_test_families"}
 thresholds=sorted({0.0,*[c["score"] for row in validation for c in row["candidates"]]})
 scored=[(_evaluate_rgbd_proposals(validation,t),t) for t in thresholds]
 val,best=max(scored,key=lambda item:(item[0]["f1"],item[0]["precision"],item[1]))
 test_metrics=_evaluate_rgbd_proposals(test,best)
 return {"inference":"RGB and noisy depth only; no instance mask or class labels",
  "threshold_selection":"validation-family F1; locked test families used once",
  "selected_score_threshold":best,"validation_metrics":val,"test_metrics":test_metrics,
  "test_families":len({r["scene_family_id"] for r in test})}

def run(families=180,seed=20261229,*,depth_sigma_m=.005,dropout=.05):
 if isinstance(families,bool) or not isinstance(families,int) or families<30: raise ValueError("families must be >=30")
 if isinstance(depth_sigma_m,bool) or not isinstance(depth_sigma_m,(int,float)) or not math.isfinite(float(depth_sigma_m)) or depth_sigma_m<0:
  raise ValueError("depth_sigma_m must be a finite non-negative number")
 if isinstance(dropout,bool) or not isinstance(dropout,(int,float)) or not math.isfinite(float(dropout)) or not 0<=dropout<1:
  raise ValueError("dropout must be a finite number in [0,1)")
 rng=random.Random(seed); rows=[]; totals={"tp":0,"fp":0,"fn":0}; errors=[]; axis_cover=[0,0,0]; calibrated_axis_cover=[0,0,0]; axis_n=0; uncertainty_rows=[]; calibration_residuals=[[],[],[]]; calibration_sigmas=[[],[],[]]; validation_joint_d2=[]; validation_joint_residuals=[]; validation_joint_covariances=[]; test_joint_residuals=[]; test_joint_covariances=[]; fit_joint_by_family={}; validation_joint_by_family={}; test_joint_by_family={}; fit_target_counts={}; validation_target_counts={}; test_target_counts={}; rgbd_rows=[]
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
  candidates=_filter_depth_proposals(result["candidates"],min_pixels=12,min_fill_ratio=.20,min_aspect=.45,max_aspect=2.2)
  candidates=[c for c in candidates if c["pixel_count"]<=900]
  truth=[o["center_camera_xyz_m"] for o in scene["ground_truth"]["objects"]]
  family_groups={"train":(fit_joint_by_family,fit_target_counts),
    "validation":(validation_joint_by_family,validation_target_counts),
    "test":(test_joint_by_family,test_target_counts)}
  if split in family_groups:
   group_dict,count_dict=family_groups[split]
   group_dict[family]=[]; count_dict[family]=len(truth)
  rgbd_result=detect_fruit_candidates(scene["rgb"],depth,min_depth_m=2.5,max_depth_m=4.7)
  rgbd_candidates=[]
  for proposal in rgbd_result["candidates"]:
   x0,y0,x1,y1=proposal["bbox_xyxy"]
   u=(x0+x1)/2.0; v=(y0+y1)/2.0; z=proposal["median_depth_m"]
   rgbd_candidates.append({**proposal,"estimate_camera_xyz_m":unproject_pixel(u,v,z,intr)})
  rgbd_rows.append({"scene_family_id":family,"split":split,"truth":truth,"candidates":rgbd_candidates})
  tp,fp,fn,errs,pairs=_match(candidates,truth,.35)
  if split=="train":
   for cand,gt in pairs:
    x0,y0,x1,y1=cand["bbox_xyxy"]; u=(x0+x1)/2; v=(y0+y1)/2; z=cand["median_depth_m"]
    cov=propagate_pixel_depth_covariance(u,v,z,intr,{"u":.25,"v":.25,"z":max(1e-8,depth_sigma_m**2),"fx":.04,"fy":.04,"cx":.04,"cy":.04})
    residual=[cov["position_m"][j]-gt[j] for j in range(3)]
    fit_joint_by_family.setdefault(family,[]).append((residual,cov["covariance_m2"]))
  if split=="validation":
   for cand,gt in pairs:
    x0,y0,x1,y1=cand["bbox_xyxy"]; u=(x0+x1)/2; v=(y0+y1)/2; z=cand["median_depth_m"]
    cov=propagate_pixel_depth_covariance(u,v,z,intr,{"u":.25,"v":.25,"z":max(1e-8,depth_sigma_m**2),"fx":.04,"fy":.04,"cx":.04,"cy":.04})
    sigma=cov["standard_deviation_m"]
    joint_residual=[cov["position_m"][j]-gt[j] for j in range(3)]
    validation_joint_residuals.append(joint_residual); validation_joint_covariances.append(cov["covariance_m2"]); validation_joint_by_family.setdefault(family,[]).append((joint_residual,cov["covariance_m2"]))
    for j in range(3):
     residual=cov["position_m"][j]-gt[j]
     calibration_residuals[j].append(residual)
     calibration_sigmas[j].append(sigma[j])
  if split=="test":
   totals["tp"]+=tp; totals["fp"]+=fp; totals["fn"]+=fn; errors.extend(errs)
   for cand,gt in pairs:
    x0,y0,x1,y1=cand["bbox_xyxy"]; u=(x0+x1)/2; v=(y0+y1)/2; z=cand["median_depth_m"]
    cov=propagate_pixel_depth_covariance(u,v,z,intr,{"u":.25,"v":.25,"z":max(1e-8,depth_sigma_m**2),"fx":.04,"fy":.04,"cx":.04,"cy":.04})
    sigma=cov["standard_deviation_m"]
    joint_residual=[cov["position_m"][j]-gt[j] for j in range(3)]
    test_joint_residuals.append(joint_residual); test_joint_covariances.append(cov["covariance_m2"]); test_joint_by_family.setdefault(family,[]).append((joint_residual,cov["covariance_m2"]))
    raw_delta=[abs(joint_residual[j]) for j in range(3)]
    raw_covered=[raw_delta[j]<=1.96*sigma[j] for j in range(3)]
    for j in range(3): axis_cover[j]+=int(raw_covered[j])
    axis_n+=1
    uncertainty_rows.append({"scene_family_id":family,"prediction_xyz_m":cov["position_m"],"truth_xyz_m":gt,
      "raw_axis_abs_error_m":raw_delta,"axis_sigma_m":sigma,"raw_axis_covered_95":raw_covered,
      "raw_joint_mahalanobis_squared":None})
   rows.append({"scene_family_id":family,"targets":len(truth),"candidate_count":len(candidates),
     "tp":tp,"fp":fp,"fn":fn,"matched_errors_m":errs,"localizer_status":result["status"]})
  else:
   rows.append({"scene_family_id":family,"split":split,"targets":len(truth),"candidate_count":len(candidates),
     "tp":tp,"fp":fp,"fn":fn})
 for j in range(3):
  bias=statistics.median(calibration_residuals[j]) if calibration_residuals[j] else 0.0
  scale=max(1.0,_p95([abs(residual-bias)/max(1e-9,sigma) for residual,sigma in zip(calibration_residuals[j],calibration_sigmas[j])])/1.96) if calibration_residuals[j] else 1.0
  for row in uncertainty_rows:
   row.setdefault("calibrated_axis_abs_error_m",[]).append(abs(row["prediction_xyz_m"][j]-bias-row["truth_xyz_m"][j]))
   row.setdefault("calibrated_axis_sigma_m",[]).append(row["axis_sigma_m"][j]*scale)
   row.setdefault("calibrated_axis_covered_95",[]).append(abs(row["prediction_xyz_m"][j]-bias-row["truth_xyz_m"][j])<=1.96*row["axis_sigma_m"][j]*scale)
  calibrated_axis_cover[j]=sum(int(row["calibrated_axis_covered_95"][j]) for row in uncertainty_rows)
 joint_threshold_95=7.814727903251179
 joint_calibration=_calibrate_joint_coverage(validation_joint_residuals,validation_joint_covariances,
   test_joint_residuals,test_joint_covariances,joint_threshold_95)
 family_conformal_95=_family_split_conformal_joint_coverage(fit_joint_by_family,validation_joint_by_family,test_joint_by_family,alpha=.05,
   fit_target_counts=fit_target_counts,calibration_target_counts=validation_target_counts,test_target_counts=test_target_counts)
 family_conformal_90=_family_split_conformal_joint_coverage(fit_joint_by_family,validation_joint_by_family,test_joint_by_family,alpha=.10,
   fit_target_counts=fit_target_counts,calibration_target_counts=validation_target_counts,test_target_counts=test_target_counts)
 raw_joint_d2=joint_calibration["raw_joint_d2"]
 calibrated_joint_d2=joint_calibration["bias_corrected_calibrated_joint_d2"]
 raw_joint_coverage=joint_calibration["raw_joint_coverage"]
 calibrated_joint_coverage=joint_calibration["bias_corrected_calibrated_joint_coverage"]
 empirical_joint=joint_calibration["empirical_residual_covariance"]
 for row,raw_d2,cal_d2 in zip(uncertainty_rows,raw_joint_d2,calibrated_joint_d2):
  row["raw_joint_mahalanobis_squared"]=raw_d2
  row["validation_calibrated_joint_mahalanobis_squared"]=cal_d2
  row["validation_calibrated_joint_covered_95"]=(cal_d2 is not None and cal_d2<=joint_threshold_95)
 joint_scale=joint_calibration["covariance_inflation_factor"]
 bias_corrected_errors=[]
 for row in uncertainty_rows:
  corrected=_bias_correct_position(row["prediction_xyz_m"],joint_calibration["bias_m"])
  row["bias_corrected_prediction_xyz_m"]=corrected
  bias_corrected_errors.append(math.dist(corrected,row["truth_xyz_m"]))
 joint_rows=[row for row in uncertainty_rows if row["raw_joint_mahalanobis_squared"] is not None]
 precision=totals["tp"]/(totals["tp"]+totals["fp"]) if totals["tp"]+totals["fp"] else 0
 recall=totals["tp"]/(totals["tp"]+totals["fn"]) if totals["tp"]+totals["fn"] else 0
 return {"experiment":"V2_depth_only_multi_target_noise_dropout","seed":seed,"families":families,
  "heldout_test_families":sum(1 for r in rows if "split" not in r),
  "sensor_model":{"depth_sigma_m":depth_sigma_m,"dropout_probability":dropout},
  "test_metrics":{"true_positive":totals["tp"],"false_positive":totals["fp"],"false_negative":totals["fn"],
    "precision":precision,"recall":recall,"f1":2*precision*recall/(precision+recall) if precision+recall else 0,
    "mean_matched_centre_error_m":statistics.mean(errors) if errors else None,
    "p95_matched_centre_error_m":sorted(errors)[math.ceil(.95*len(errors))-1] if errors else None,
    "bias_corrected_mean_matched_centre_error_m":statistics.mean(bias_corrected_errors) if bias_corrected_errors else None,
    "bias_corrected_p95_matched_centre_error_m":sorted(bias_corrected_errors)[math.ceil(.95*len(bias_corrected_errors))-1] if bias_corrected_errors else None,"marginal_95pct_axis_coverage_xyz":[axis_cover[j]/axis_n if axis_n else None for j in range(3)],"validation_calibrated_marginal_95pct_axis_coverage_xyz":[calibrated_axis_cover[j]/axis_n if axis_n else None for j in range(3)],"raw_joint_3d_95_coverage":raw_joint_coverage,"validation_calibrated_joint_3d_95_coverage":calibrated_joint_coverage,
    "empirical_residual_covariance_joint_3d_95_coverage":empirical_joint["test_empirical_joint_coverage"],
    "empirical_residual_covariance_inflation_factor":empirical_joint["covariance_inflation_factor"],
    "empirical_residual_covariance_matrix_m2":empirical_joint["covariance_m2"],
    "family_split_conformal_joint_3d_95":family_conformal_95,
    "family_split_conformal_joint_3d_90":family_conformal_90,
    "joint_3d_uncertainty_n":joint_calibration["test_joint_n"],"joint_3d_calibration":{"method":"validation-only componentwise median bias correction then scalar covariance inflation using chi-square df=3 95% threshold","validation_matched_targets":joint_calibration["validation_joint_d2_n"],"bias_m":joint_calibration["bias_m"],"covariance_inflation_factor":joint_scale,"chi_square_df3_95_threshold":joint_threshold_95},"uncertainty_matched_targets":axis_n,"uncertainty_calibration":{"validation_matched_targets_per_axis":[len(v) for v in calibration_residuals],"bias_m":[statistics.median(v) if v else 0.0 for v in calibration_residuals],"scale_factor":[max(1.0,_p95([abs(residual-(statistics.median(calibration_residuals[j]) if calibration_residuals[j] else 0.0))/max(1e-9,sigma) for residual,sigma in zip(calibration_residuals[j],calibration_sigmas[j])])/1.96) if calibration_residuals[j] else 1.0 for j in range(3)],"method":"median axis bias and 95th percentile standardized absolute residual, fit on validation families only"}},
  "software_scope":"3D localization and uncertainty estimation only; robot-specific reachability, mechanical geometry and physical integration are outside this software study",
  "proposal_filter":{"method":"depth-component geometric compactness","min_pixels":12,"min_bbox_fill_ratio":0.20,"bbox_aspect_ratio":[0.45,2.2],"max_pixels":900,"thresholds":"fixed a priori; not selected on test data"},
  "rgbd_non_oracle_proposal_benchmark":_calibrate_rgbd_proposals(rgbd_rows),
  "matching":"exact maximum-cardinality one-to-one assignment, then minimum total 3D distance within 0.35 m; simulator truth used only for scoring",
  "scenario_log":rows,"uncertainty_log":uncertainty_rows,
  "family_cluster_bootstrap_95":_cluster_bootstrap(rows,seed+7),
  "uncertainty_note":"Raw analytic joint coverage, bias-corrected analytic covariance coverage and empirical validation-residual covariance coverage are reported using a chi-square df=3 reference. Both calibrations use validation families only; empirical covariance is a software-model calibration, not a physical sensor calibration.",
  "limitations":["synthetic pinhole point-splat depth only","component proposals may include trunk/frond clutter",
   "no semantic target association or real sensor calibration","no robot-specific reachability claim; this study evaluates software localization only"]}
def main():
 p=argparse.ArgumentParser(description=__doc__); p.add_argument("--families",type=int,default=180); p.add_argument("--seed",type=int,default=20261229); p.add_argument("--depth-sigma-m",type=float,default=.005); p.add_argument("--dropout",type=float,default=.05); p.add_argument("--output",type=Path,required=True)
 a=p.parse_args(); r=run(a.families,a.seed,depth_sigma_m=a.depth_sigma_m,dropout=a.dropout); a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(r,indent=2,sort_keys=True)+"\n",encoding="utf-8"); print(json.dumps(r,indent=2,sort_keys=True))
if __name__=="__main__": main()
