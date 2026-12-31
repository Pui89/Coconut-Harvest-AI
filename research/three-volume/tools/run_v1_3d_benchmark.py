#!/usr/bin/env python3
"""End-to-end 3D synthetic appearance benchmark with family-disjoint splits.

Classifier input is a depth-only proposal crop selected without ground truth.
Simulator instance masks are used only for supervised training labels and
held-out scoring. Results are synthetic evidence, not biological maturity,
real-orchard accuracy, or proof of field end-to-end detection.
"""
from __future__ import annotations
import argparse, hashlib, json, math, random, statistics
from pathlib import Path
try:
    from .coconut_3d_scene import CLASSES, CLASS_HUE, render_scene
    from .render_nuisance import apply_nuisance
    from .cluster_bootstrap_metrics import family_cluster_bootstrap
    from .depth_component_localization import localize_depth_components
    from .depth_component_proposal_filter import filter_depth_components
except ImportError:
    from coconut_3d_scene import CLASSES, CLASS_HUE, render_scene
    from render_nuisance import apply_nuisance
    from cluster_bootstrap_metrics import family_cluster_bootstrap
    from depth_component_localization import localize_depth_components
    from depth_component_proposal_filter import filter_depth_components

KNOWN=tuple(c for c in CLASSES if c!="unknown")
def _split(family):
    bucket=int(hashlib.sha256(family.encode()).hexdigest()[:8],16)%100
    return "train" if bucket<70 else ("validation" if bucket<85 else "test")
def _features(scene,bbox_xyxy=None):
    """Extract appearance only from a sensor-derived proposal crop; never read instance masks."""
    if bbox_xyxy is None: return [0.0]*30,0
    x0,y0,x1,y1=bbox_xyxy
    height=len(scene["rgb"]); width=len(scene["rgb"][0]) if height else 0
    x0=max(0,min(width-1,int(x0))); x1=max(0,min(width-1,int(x1)))
    y0=max(0,min(height-1,int(y0))); y1=max(0,min(height-1,int(y1)))
    pixels=[]
    for y in range(y0,y1+1):
        for x in range(x0,x1+1):
            if scene["depth_m"][y][x]>0:
                pixels.append(scene["rgb"][y][x])
    if not pixels: return [0.0]*30,0
    feats=[]
    for channel in range(3):
        bins=[0]*8
        for px in pixels: bins[min(7,int(px[channel])*8//256)]+=1
        feats.extend(v/len(pixels) for v in bins)
    for channel in range(3):
        vals=[p[channel]/255.0 for p in pixels]
        mean=sum(vals)/len(vals)
        feats.append(mean)
    for channel in range(3):
        vals=[p[channel]/255.0 for p in pixels]
        mean=sum(vals)/len(vals)
        feats.append(math.sqrt(sum((v-mean)**2 for v in vals)/len(vals)))
    return feats,len(pixels)
def _bbox_iou(a,b):
    if a is None or b is None: return 0.0
    ax0,ay0,ax1,ay1=a; bx0,by0,bx1,by1=b
    iw=max(0,min(ax1,bx1)-max(ax0,bx0)+1); ih=max(0,min(ay1,by1)-max(ay0,by0)+1)
    inter=iw*ih; area_a=(ax1-ax0+1)*(ay1-ay0+1); area_b=(bx1-bx0+1)*(by1-by0+1)
    union=area_a+area_b-inter
    return inter/union if union else 0.0

def _mode(f,mode):
    if mode=="histogram": return f[:24]
    if mode=="moments": return f[24:]
    if mode=="combined": return f
    raise ValueError("unknown feature mode")
def _standardize(train,rows):
    n=len(train[0]); mu=[sum(x[j] for x in train)/len(train) for j in range(n)]
    sd=[max(1e-6,math.sqrt(sum((x[j]-mu[j])**2 for x in train)/len(train))) for j in range(n)]
    return [[(x[j]-mu[j])/sd[j] for j in range(n)] for x in rows]
def _dist(a,b): return math.sqrt(sum((x-y)**2 for x,y in zip(a,b)))
def _percentile(xs,p):
    xs=sorted(xs)
    return xs[min(len(xs)-1,max(0,math.ceil(p*len(xs))-1))] if xs else float("inf")

def _select_ood_threshold(distances, labels):
    """Select a known-vs-unknown distance threshold on validation data only."""
    if len(distances) != len(labels) or not distances:
        raise ValueError("distances and labels must be non-empty and have equal length")
    known=[]; unknown=[]
    for distance,label in zip(distances,labels):
        if isinstance(distance,bool) or not isinstance(distance,(int,float)) or not math.isfinite(float(distance)) or distance < 0:
            raise ValueError("validation distances must be finite and non-negative")
        if label in KNOWN: known.append(float(distance))
        elif label == "unknown": unknown.append(float(distance))
        else: raise ValueError("validation labels must be known classes or unknown")
    if not known or not unknown:
        raise ValueError("validation threshold calibration requires both known and unknown examples")
    unique=sorted(set(known+unknown))
    candidates={math.nextafter(unique[0],-math.inf),math.nextafter(unique[-1],math.inf),*unique}
    candidates.update((x+y)/2.0 for x,y in zip(unique,unique[1:]))
    scored=[]
    for threshold in candidates:
        known_accept=sum(x <= threshold for x in known)/len(known)
        unknown_reject=sum(x > threshold for x in unknown)/len(unknown)
        balanced=(known_accept+unknown_reject)/2.0
        scored.append((balanced,known_accept,-threshold,threshold,unknown_reject))
    best=max(scored)
    return best[3], {"method":"validation_balanced_accuracy_known_accept_unknown_reject",
        "validation_known":len(known),"validation_unknown":len(unknown),
        "known_acceptance_rate":best[1],"unknown_rejection_rate":best[4],
        "balanced_accuracy":best[0],"threshold":best[3],
        "tie_break":"higher_known_acceptance_then_smaller_threshold"}
def _predict(train_x,train_y,x,k=7):
    ranked=sorted((_dist(x,z),label) for z,label in zip(train_x,train_y))
    votes={}
    for _,label in ranked[:min(k,len(ranked))]: votes[label]=votes.get(label,0)+1
    return max(KNOWN,key=lambda c:(votes.get(c,0),-KNOWN.index(c))),ranked[0][0]
def _score(rows):
    matrix={c:{p:0 for p in KNOWN} for c in KNOWN}; abstain={c:0 for c in KNOWN}; unknown_rej=0; unknown_n=0
    for r in rows:
        gt=r["ground_truth"]; pred=r["prediction"]
        if gt=="unknown":
            unknown_n+=1; unknown_rej+=int(pred is None)
        elif pred is None: abstain[gt]+=1
        else: matrix[gt][pred]+=1
    f1=[]
    for c in KNOWN:
        tp=matrix[c][c]; fp=sum(matrix[x][c] for x in KNOWN if x!=c)
        fn=sum(matrix[c][x] for x in KNOWN if x!=c)+abstain[c]
        p=tp/(tp+fp) if tp+fp else 0; r=tp/(tp+fn) if tp+fn else 0
        f1.append(2*p*r/(p+r) if p+r else 0)
    known_n=sum(sum(v.values())+abstain[c] for c,v in matrix.items())
    accepted=sum(sum(v.values()) for v in matrix.values())
    correct=sum(matrix[c][c] for c in KNOWN)
    return {"known_records":known_n,"known_coverage":accepted/known_n if known_n else None,
      "accepted_known_accuracy":correct/accepted if accepted else None,
      "macro_f1_abstention_penalized":sum(f1)/len(f1),
      "unknown_records":unknown_n,"unknown_rejection_rate":unknown_rej/unknown_n if unknown_n else None,
      "unknown_false_acceptance_rate":(unknown_n-unknown_rej)/unknown_n if unknown_n else None,
      "confusion_matrix":matrix,"known_abstentions_by_class":abstain}
def run(families=200,seed=20261229,*,width=80,height=60):
    if isinstance(families,bool) or not isinstance(families,int) or families<30: raise ValueError("families must be >=30")
    if isinstance(seed,bool) or not isinstance(seed,int) or seed<0: raise ValueError("seed must be non-negative")
    rng=random.Random(seed); records=[]; feature_by_scene={}; proposal_rows=[]
    kcam={"width":width,"height":height,"fx":72.0,"fy":72.0,"cx":(width-1)/2,"cy":(height-1)/2}
    for fi in range(families):
        family=f"v1-family-{seed}-{fi:06d}"; split=_split(family)
        for ci,label in enumerate((*KNOWN,"unknown")):
            sid=f"v1-{seed}-{fi:06d}-{ci}"
            scene_seed=seed+fi*17+ci
            radii=[rng.uniform(.18,.29),rng.uniform(.22,.34),rng.uniform(.17,.27)]
            hue_center=rng.random() if label=="unknown" else (CLASS_HUE[label]+rng.uniform(-.055,.055))%1.0
            config={"scene_id":sid,"scene_family_id":family,"seed":scene_seed,"width":width,"height":height,
              "intrinsics":kcam,"trunk_z_m":5.0,"fruits":[{"object_id":"fruit","center_m":[rng.uniform(-.22,.22),rng.uniform(-.16,.16),rng.uniform(3.2,4.2)],
              "radii_m":radii,"euler_xyz_rad":[rng.uniform(-.5,.5),rng.uniform(-.5,.5),rng.uniform(-math.pi,math.pi)],
              "appearance_class":label,"appearance_hue_center":hue_center}]}
            base=render_scene(config)
            nuisance={"illumination_level":rng.uniform(.20,1.0),"occlusion_fraction":rng.uniform(0,.24),
              "texture_strength":rng.uniform(.02,.20)}
            scene=apply_nuisance(base,**nuisance,seed=scene_seed)
            # Non-oracle proposal stage: depth and intrinsics only; instance IDs are scoring-only.
            proposal_result=localize_depth_components(scene["depth_m"],kcam,depth_jump_abs_m=.04,
                depth_jump_rel=.02,min_component_pixels=8,max_component_pixels=2000,
                expected_depth_range_m=[2.5,5.5])
            proposal_filter=filter_depth_components(proposal_result["candidates"],min_pixels=8,max_pixels=900,
                min_fill_ratio=.08,max_aspect_ratio=4.0)
            gt_bbox=scene["ground_truth"]["objects"][0]["bbox_xyxy_pixels"]
            # Proposal choice is inference-safe: largest depth component, deterministic tie-break.
            selected=max(proposal_filter["accepted"],
                key=lambda p:(p["pixel_count"],tuple(-v for v in p["bbox_xyxy"])),default=None)
            selected_bbox=selected["bbox_xyxy"] if selected else None
            selected_iou=_bbox_iou(selected_bbox,gt_bbox)
            proposal_ious=[_bbox_iou(p["bbox_xyxy"],gt_bbox) for p in proposal_filter["accepted"]]
            best_iou=max(proposal_ious,default=0.0)
            proposal_rows.append({"scene_id":sid,"scene_family_id":family,"split":split,
                "ground_truth_class":label,"proposal_count":len(proposal_filter["accepted"]),
                "selected_proposal_iou":selected_iou,"best_iou":best_iou,"target_visible":gt_bbox is not None})
            feat,npix=_features(scene,selected_bbox)
            feature_by_scene[sid]=feat
            records.append({"scene_id":sid,"scene_family_id":family,"split":split,"ground_truth":label,
              "nuisance":nuisance,"roi_pixels":npix,"proposal_count":len(proposal_filter["accepted"]),
              "proposal_iou":selected_iou,"seed":scene_seed})
    split_counts={s:sum(r["split"]==s for r in records) for s in ("train","validation","test")}
    if not all(split_counts.values()): raise ValueError("family split produced an empty partition")
    results={}; prediction_bundle={}
    for mode in ("histogram","moments","combined"):
        # Ground-truth IoU assigns supervised labels to training proposal crops only;
        # proposal selection and all validation/test inference remain non-oracle.
        train=[r for r in records if r["split"]=="train" and r["ground_truth"] in KNOWN
               and r["proposal_iou"]>=0.10 and r["roi_pixels"]>0]
        val=[r for r in records if r["split"]=="validation"]
        test=[r for r in records if r["split"]=="test"]
        train_raw=[_mode(feature_by_scene[r["scene_id"]],mode) for r in train]
        val_raw=[_mode(feature_by_scene[r["scene_id"]],mode) for r in val]
        test_raw=[_mode(feature_by_scene[r["scene_id"]],mode) for r in test]
        train_x, val_x, test_x=_standardize(train_raw,train_raw+val_raw+test_raw),None,None
        n=len(train_raw); val_x=train_x[n:n+len(val_raw)]; test_x=train_x[n+len(val_raw):]
        train_x=train_x[:n]
        train_y=[r["ground_truth"] for r in train]
        val_dist=[_predict(train_x,train_y,x)[1] for x in val_x]
        threshold, validation_calibration=_select_ood_threshold(val_dist,[r["ground_truth"] for r in val])
        preds=[]
        for x,r in zip(test_x,test):
            label,distance=_predict(train_x,train_y,x)
            pred=None if distance>threshold or r["roi_pixels"]==0 else label
            preds.append({"scene_id":r["scene_id"],"scene_family_id":r["scene_family_id"],
              "ground_truth":r["ground_truth"],"prediction":pred,"nearest_distance":distance,
              "nuisance":r["nuisance"],"ood_threshold_from_validation":threshold})
        metrics=_score(preds)
        metrics.update({"feature_mode":mode,"validation_ood_threshold":threshold,"validation_ood_calibration":validation_calibration,
          "classifier_input_source":"largest_non_oracle_depth_proposal_crop",
          "training_proposal_iou_label_threshold":0.10,
          "train_known":len(train),"validation_known":len(val),"test_scenes":len(test),
          "test_proposal_coverage":sum(r["roi_pixels"]>0 for r in test)/len(test) if test else None,
          "test_families":len({r["scene_family_id"] for r in test}),
          "class_prior_baseline_accuracy":max(train_y.count(c) for c in KNOWN)/len(train_y),
          "classifier":"7-nearest-neighbours with train-only standardization"})
        try:
            bootstrap=family_cluster_bootstrap(preds,records,classes=KNOWN,replicates=500,seed=seed+len(mode))
        except ValueError as exc: bootstrap={"status":"not_available","reason":str(exc)}
        metrics["family_cluster_bootstrap_95"]=bootstrap
        # Descriptive held-out nuisance slices expose shortcut sensitivity.
        slices={}
        for name, keep in (
            ("illumination_low", lambda n: n["illumination_level"] < 0.45),
            ("illumination_mid", lambda n: 0.45 <= n["illumination_level"] < 0.75),
            ("illumination_high", lambda n: n["illumination_level"] >= 0.75),
            ("occlusion_low", lambda n: n["occlusion_fraction"] < 0.08),
            ("occlusion_high", lambda n: n["occlusion_fraction"] >= 0.08),
        ):
            selected=[row for row in preds if keep(row["nuisance"])]
            if selected:
                sm=_score(selected)
                slices[name]={"scenes":len(selected),"families":len({x["scene_family_id"] for x in selected}),
                    "known_coverage":sm["known_coverage"],
                    "accepted_known_accuracy":sm["accepted_known_accuracy"],
                    "macro_f1_abstention_penalized":sm["macro_f1_abstention_penalized"],
                    "unknown_rejection_rate":sm["unknown_rejection_rate"],
                    "unknown_false_acceptance_rate":sm["unknown_false_acceptance_rate"]}
        metrics["nuisance_slices"]=slices
        results[mode]=metrics; prediction_bundle[mode]=preds
    proposal_test=[r for r in proposal_rows if r["split"]=="test"]
    proposal_tp=sum(1 for r in proposal_test if r["best_iou"]>=.10)
    proposal_fp=sum(max(0,r["proposal_count"]-(1 if r["best_iou"]>=.10 else 0)) for r in proposal_test)
    proposal_fn=sum(1 for r in proposal_test if r["target_visible"] and r["best_iou"]<.10)
    proposal_metrics={"method":"depth_only_components_plus_fixed_geometry_filter","iou_match_threshold":.10,
      "test_scenes":len(proposal_test),"true_positive":proposal_tp,"false_positive":proposal_fp,"false_negative":proposal_fn,
      "precision":proposal_tp/(proposal_tp+proposal_fp) if proposal_tp+proposal_fp else 0.0,
      "recall":proposal_tp/(proposal_tp+proposal_fn) if proposal_tp+proposal_fn else 0.0,
      "mean_best_iou":statistics.mean(r["best_iou"] for r in proposal_test) if proposal_test else None,
      "per_scene":proposal_test,
      "scope":"non-oracle depth proposal stage; instance IDs used only for supervised training-label assignment and held-out scoring; classifier consumes proposal crops"}
    return {"experiment":"V1_3D_nuisance_integrated_appearance_benchmark","seed":seed,
      "families":families,"scenes":len(records),"split_counts":split_counts,"non_oracle_proposal_metrics":proposal_metrics,"known_classes":list(KNOWN),"appearance_hue_policy":"known classes sample overlapping per-object hue centres around class priors; unknown samples draw hue uniformly across [0,1]",
      "unknown_policy":"unknown is never forced into a known class; threshold is selected on validation known and unknown nearest-neighbour distances by balanced accuracy",
      "roi_policy":"largest non-oracle depth proposal crop is used for classifier training/inference; ground-truth IoU assigns positive training labels and is used for held-out scoring",
      "renderer":"coconut_3d_scene + render_nuisance","ablations":results,"predictions_by_ablation":prediction_bundle,
      "limitations":["synthetic only; no biological maturity or field validity",
        "class appearance codes remain simulator-defined, not botanical labels",
        "proposal crop selection can choose clutter; proposal recall and crop classification errors are both reflected in end-to-end scene metrics",
        "simple foreground-bar occlusion and multiplicative lighting are not calibrated natural image formation",
        "no real camera, cultivar, season, orchard or sensor transfer evidence"]}
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--families",type=int,default=200); p.add_argument("--seed",type=int,default=20261229); p.add_argument("--output",type=Path,required=True)
    a=p.parse_args(); result=run(a.families,a.seed); a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8"); print(json.dumps({k:v for k,v in result.items() if k!="ablations"},indent=2,sort_keys=True))
if __name__=="__main__": main()
