#!/usr/bin/env python3
"""End-to-end 3D synthetic appearance benchmark with family-disjoint splits.

Uses simulator instance masks only to define an ROI upper bound. The nuisance
renderer modifies RGB/depth/masks. Results are synthetic appearance evidence,
not biological maturity, real-orchard accuracy, or end-to-end detection.
"""
from __future__ import annotations
import argparse, hashlib, json, math, random, statistics
from pathlib import Path
try:
    from .coconut_3d_scene import CLASSES, CLASS_HUE, render_scene
    from .render_nuisance import apply_nuisance
    from .cluster_bootstrap_metrics import family_cluster_bootstrap
    from .class_agnostic_rgbd_detector import detect_fruit_candidates
    from .rgbd_camera_model import unproject_pixel
except ImportError:
    from coconut_3d_scene import CLASSES, CLASS_HUE, render_scene
    from render_nuisance import apply_nuisance
    from cluster_bootstrap_metrics import family_cluster_bootstrap
    from class_agnostic_rgbd_detector import detect_fruit_candidates
    from rgbd_camera_model import unproject_pixel

KNOWN=tuple(c for c in CLASSES if c!="unknown")
TEXTURE_BLEMISH_PRIOR=(0.02,0.24)
def _sample_texture_blemish_rate(rng):
    """Sample one class-independent synthetic texture nuisance parameter."""
    return rng.uniform(*TEXTURE_BLEMISH_PRIOR)
def _split(family):
    bucket=int(hashlib.sha256(family.encode()).hexdigest()[:8],16)%100
    return "train" if bucket<70 else ("validation" if bucket<85 else "test")
def _symmetric_eigenvalues3(matrix):
    a=[list(map(float,row)) for row in matrix]
    for _ in range(32):
        p,q=max(((0,1),(0,2),(1,2)),key=lambda ij:abs(a[ij[0]][ij[1]]))
        apq=a[p][q]
        if abs(apq)<1e-12: break
        tau=(a[q][q]-a[p][p])/(2.0*apq)
        t=(1.0 if tau>=0 else -1.0)/(abs(tau)+math.sqrt(1.0+tau*tau))
        cosine=1.0/math.sqrt(1.0+t*t); sine=t*cosine
        app,aqq=a[p][p],a[q][q]
        a[p][p]=app-t*apq; a[q][q]=aqq+t*apq
        a[p][q]=a[q][p]=0.0
        for r in range(3):
            if r not in (p,q):
                arp,arq=a[r][p],a[r][q]
                a[r][p]=a[p][r]=cosine*arp-sine*arq
                a[r][q]=a[q][r]=sine*arp+cosine*arq
    return sorted(max(0.0,a[i][i]) for i in range(3))

def _features(scene):
    rgb=scene["rgb"]; mask=scene["instance_id"]
    h,w=len(mask),len(mask[0])
    coords=[(x,y) for y,row in enumerate(mask) for x,iid in enumerate(row) if iid==1]
    pixels=[rgb[y][x] for x,y in coords]
    if not pixels: return [0.0]*41,0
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
    roi=set(coords)
    gray={(x,y):(0.299*rgb[y][x][0]+0.587*rgb[y][x][1]+0.114*rgb[y][x][2])/255.0 for x,y in coords}
    local_diffs=[]
    for x,y in coords:
        for q in ((x+1,y),(x,y+1)):
            if q in roi: local_diffs.append(abs(gray[(x,y)]-gray[q]))
    dark_fraction=sum(v<0.24 for v in gray.values())/len(gray)
    mean_local_contrast=statistics.mean(local_diffs) if local_diffs else 0.0
    high_contrast_fraction=sum(v>0.10 for v in local_diffs)/len(local_diffs) if local_diffs else 0.0
    feats.extend([dark_fraction,mean_local_contrast,high_contrast_fraction])
    intr=scene["ground_truth"]["intrinsics"]; depth=scene["depth_m"]
    points=[unproject_pixel(x,y,depth[y][x],intr) for x,y in coords if depth[y][x]>0]
    if len(points)>=3:
        means=[statistics.mean(p[i] for p in points) for i in range(3)]
        covariance=[[sum((p[i]-means[i])*(p[j]-means[j]) for p in points)/len(points)
                     for j in range(3)] for i in range(3)]
        eigen=_symmetric_eigenvalues3(covariance)
        shape_major_minor=math.sqrt(eigen[2]/max(eigen[1],1e-12))
        shape_minor_depth=math.sqrt(eigen[1]/max(eigen[0],1e-12))
        shape_flatness=eigen[0]/max(eigen[2],1e-12)
    else:
        shape_major_minor=shape_minor_depth=shape_flatness=0.0
    # 2D silhouette descriptors are computed from the oracle ROI and are
    # explicitly an appearance-classifier upper bound, not detector output.
    xs=[p[0] for p in coords]; ys=[p[1] for p in coords]
    x0,x1=min(xs),max(xs); y0,y1=min(ys),max(ys)
    bbox_aspect=(x1-x0+1)/max(1,y1-y0+1)
    fill_ratio=len(coords)/max(1,(x1-x0+1)*(y1-y0+1))
    mx=statistics.mean(xs); my=statistics.mean(ys)
    xx=statistics.mean((x-mx)**2 for x in xs); yy=statistics.mean((y-my)**2 for y in ys)
    xy=statistics.mean((x-mx)*(y-my) for x,y in coords)
    trace=xx+yy; disc=math.sqrt(max(0.0,(xx-yy)**2+4*xy*xy))
    eig_major=max(0.0,(trace+disc)/2.0); eig_minor=max(0.0,(trace-disc)/2.0)
    pca_ratio=math.sqrt(eig_major/max(eig_minor,1e-12))
    perimeter=sum(1 for x,y in coords for q in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)) if q not in roi)
    compactness=(perimeter*perimeter)/(4.0*math.pi*len(coords))
    valid_depths=sorted(float(depth[y][x]) for x,y in coords if depth[y][x]>0)
    if len(valid_depths)>=3:
        lo=valid_depths[int(.10*(len(valid_depths)-1))]
        hi=valid_depths[int(.90*(len(valid_depths)-1))]
        depth_spread=max(0.0,hi-lo)
    else:
        depth_spread=0.0
    feats.extend([shape_major_minor,shape_minor_depth,shape_flatness,
                  bbox_aspect,pca_ratio,fill_ratio,compactness,depth_spread])
    return feats,len(pixels)

def _mode(f,mode):
    if mode=="histogram": return f[:24]
    if mode=="moments": return f[24:30]
    if mode=="texture": return f[30:33]
    if mode=="morphology": return f[33:41]
    if mode=="without_morphology": return f[:33]
    if mode=="without_texture": return f[:30]+f[33:41]
    if mode=="combined": return f
    raise ValueError("unknown feature mode")
def _bbox_iou(a,b):
    if not a or not b: return 0.0
    ix0,iy0=max(a[0],b[0]),max(a[1],b[1])
    ix1,iy1=min(a[2],b[2]),min(a[3],b[3])
    inter=max(0,ix1-ix0+1)*max(0,iy1-iy0+1)
    area_a=max(0,a[2]-a[0]+1)*max(0,a[3]-a[1]+1)
    area_b=max(0,b[2]-b[0]+1)*max(0,b[3]-b[1]+1)
    union=area_a+area_b-inter
    return inter/union if union else 0.0

def _maximum_iou_matching(candidates,truth,iou_threshold):
    """Maximize matched-object count, then total IoU; deterministic exact DP.

    C01 scenes currently contain few fruit instances. The bitmask assignment
    is exact for up to 16 ground-truth boxes and avoids greedy cardinality loss.
    """
    if len(truth)>16:
        raise ValueError("exact IoU matcher supports at most 16 ground-truth boxes")
    states={0:(0.0,())}
    for ci,candidate in enumerate(candidates):
        next_states=dict(states)  # candidate may remain unmatched
        for mask,(total_iou,assignment) in states.items():
            for ti,target in enumerate(truth):
                bit=1<<ti
                if mask&bit: continue
                overlap=_bbox_iou(candidate,target)
                if overlap < iou_threshold: continue
                new_mask=mask|bit
                new_value=(total_iou+overlap,assignment+((ci,ti,overlap),))
                previous=next_states.get(new_mask)
                if previous is None or (new_value[0],tuple((-x[0],-x[1]) for x in new_value[1])) > (previous[0],tuple((-x[0],-x[1]) for x in previous[1])):
                    next_states[new_mask]=new_value
        states=next_states
    best_mask=min(states,key=lambda mask:(-mask.bit_count(),-states[mask][0],states[mask][1]))
    return states[best_mask][1]

def _score_non_oracle_detection(rows,iou_threshold=0.50,*,seed=0,bootstrap_replicates=500):
    if isinstance(iou_threshold,bool) or not isinstance(iou_threshold,(int,float)) or not math.isfinite(float(iou_threshold)) or not 0.0<float(iou_threshold)<=1.0:
        raise ValueError("iou_threshold must be finite and in (0,1]")
    if isinstance(seed,bool) or not isinstance(seed,int) or seed<0:
        raise ValueError("seed must be a non-negative integer")
    if isinstance(bootstrap_replicates,bool) or not isinstance(bootstrap_replicates,int) or bootstrap_replicates<1:
        raise ValueError("bootstrap_replicates must be a positive integer")
    def evaluate(selected_rows,threshold):
        tp=fp=fn=0; matched_ious=[]
        for row in selected_rows:
            truth=row["truth_boxes"]
            proposals=row.get("candidates")
            if proposals is None:
                proposals=[{"bbox_xyxy":b,"score":1.0} for b in row.get("candidate_boxes",[])]
            candidates=[p["bbox_xyxy"] for p in proposals if p.get("score",1.0)>=threshold]
            assignment=_maximum_iou_matching(candidates,truth,iou_threshold)
            matched_ious.extend(item[2] for item in assignment)
            tp+=len(assignment); fp+=len(candidates)-len(assignment); fn+=len(truth)-len(assignment)
        precision=tp/(tp+fp) if tp+fp else 0.0
        recall=tp/(tp+fn) if tp+fn else 0.0
        return {"true_positive":tp,"false_positive":fp,"false_negative":fn,
          "precision":precision,"recall":recall,
          "f1":2*precision*recall/(precision+recall) if precision+recall else 0.0,
          "mean_matched_iou":statistics.mean(matched_ious) if matched_ious else None,
          "scenes":len(selected_rows),"candidate_count":sum(
              sum(p.get("score",1.0)>=threshold for p in (r.get("candidates") or
                  [{"bbox_xyxy":b,"score":1.0} for b in r.get("candidate_boxes",[])]))
              for r in selected_rows),
          "truth_object_count":sum(len(r["truth_boxes"]) for r in selected_rows)}
    validation=[r for r in rows if r.get("split")=="validation"]
    test=[r for r in rows if r.get("split")=="test"]
    if validation and test:
        scores={p.get("score",1.0) for row in validation for p in row.get("candidates",[])}
        thresholds=sorted({0.0,*scores})
        evaluated=[(evaluate(validation,t),t) for t in thresholds]
        best_metrics,best_threshold=max(evaluated,key=lambda item:(
            item[0]["f1"],item[0]["precision"],item[1]))
        test_metrics=evaluate(test,best_threshold)
        grouped={}
        for row in test:
            family=row.get("scene_family_id",row["scene_id"])
            grouped.setdefault(family,[]).append(row)
        families=sorted(grouped)
        rng=random.Random(seed+991)
        samples={"precision":[],"recall":[],"f1":[]}
        for _ in range(bootstrap_replicates):
            selected=[]
            for family in (rng.choice(families) for _ in families):
                selected.extend(grouped[family])
            metrics=evaluate(selected,best_threshold)
            for key in samples: samples[key].append(metrics[key])
        intervals={key:{"lower_2_5":_percentile(values,.025),
                        "upper_97_5":_percentile(values,.975)}
                   for key,values in samples.items()}
        return {"inference":"RGB and depth only; no simulator instance mask or labels",
          "matching":"exact maximum-cardinality one-to-one assignment; maximum total IoU tie-break",
          "threshold_selection":"validation-family F1; locked test families used once",
          "selected_score_threshold":best_threshold,"iou_threshold":float(iou_threshold),
          **test_metrics,"validation_metrics":best_metrics,
          "test_family_count":len(families),
          "family_cluster_bootstrap_95":{"method":"test-family percentile bootstrap",
            "replicates":bootstrap_replicates,"families":len(families),"intervals":intervals}}
    metrics=evaluate(rows,0.0)
    return {"inference":"RGB and depth only; no simulator instance mask or labels",
      "matching":"exact maximum-cardinality one-to-one assignment; maximum total IoU tie-break",
      "threshold_selection":"not performed; caller supplied no validation/test split",
      "iou_threshold":float(iou_threshold),**metrics}

def _standardize(train,rows):
    n=len(train[0]); mu=[sum(x[j] for x in train)/len(train) for j in range(n)]
    sd=[max(1e-6,math.sqrt(sum((x[j]-mu[j])**2 for x in train)/len(train))) for j in range(n)]
    return [[(x[j]-mu[j])/sd[j] for j in range(n)] for x in rows]
def _dist(a,b): return math.sqrt(sum((x-y)**2 for x,y in zip(a,b)))
def _percentile(xs,p):
    xs=sorted(xs)
    return xs[min(len(xs)-1,max(0,math.ceil(p*len(xs))-1))] if xs else float("inf")

def _select_ood_threshold(distances, labels, min_known_acceptance=0.90):
    """Select OOD threshold on validation only: maximize unknown rejection subject to known coverage."""
    if len(distances) != len(labels) or not distances:
        raise ValueError("distances and labels must be non-empty and have equal length")
    if isinstance(min_known_acceptance,bool) or not isinstance(min_known_acceptance,(int,float)) or not 0<min_known_acceptance<=1:
        raise ValueError("min_known_acceptance must be in (0,1]")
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
    feasible=[]
    for threshold in candidates:
        known_accept=sum(x<=threshold for x in known)/len(known)
        unknown_reject=sum(x>threshold for x in unknown)/len(unknown)
        if known_accept+1e-12>=min_known_acceptance:
            feasible.append((unknown_reject,known_accept,-threshold,threshold))
    best=max(feasible)
    return best[3], {"method":"validation_max_unknown_rejection_at_minimum_known_coverage",
        "validation_known":len(known),"validation_unknown":len(unknown),
        "minimum_known_acceptance_target":float(min_known_acceptance),
        "known_acceptance_rate":best[1],"unknown_rejection_rate":best[0],
        "unknown_false_acceptance_rate":1.0-best[0],
        "threshold":best[3],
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
def run(families=200,seed=20261229,*,width=80,height=60,palette_mode="class_correlated",shape_mode="class_correlated",detector_only=False,detector_bootstrap_replicates=500):
    if isinstance(families,bool) or not isinstance(families,int) or families<30: raise ValueError("families must be >=30")
    if isinstance(seed,bool) or not isinstance(seed,int) or seed<0: raise ValueError("seed must be non-negative")
    if palette_mode not in ("class_correlated","label_independent"):
        raise ValueError("palette_mode must be class_correlated or label_independent")
    if shape_mode not in ("class_correlated","label_independent"):
        raise ValueError("shape_mode must be class_correlated or label_independent")
    rng=random.Random(seed); records=[]; feature_by_scene={}; detection_rows=[]
    kcam={"width":width,"height":height,"fx":72.0,"fy":72.0,"cx":(width-1)/2,"cy":(height-1)/2}
    for fi in range(families):
        family=f"v1-family-{seed}-{fi:06d}"; split=_split(family)
        for ci,label in enumerate((*KNOWN,"unknown")):
            sid=f"v1-{seed}-{fi:06d}-{ci}"
            scene_seed=seed+fi*17+ci
            shape_ranges={"young_green":(.75,1.05),"mature_green":(.90,1.20),
              "yellow":(1.05,1.35),"brown_aging":(1.20,1.50)}
            lateral=rng.uniform(.18,.26)
            if shape_mode=="label_independent":
                # Counterfactual control: all classes, including unknown, share the same morphology prior.
                shape_aspect=rng.uniform(.65,1.60)
            elif label=="unknown":
                # Open-set test: unknown morphology is deliberately outside known-class support.
                shape_aspect=rng.uniform(.50,.60) if rng.random()<.5 else rng.uniform(1.70,1.90)
            else:
                shape_aspect=rng.uniform(*shape_ranges[label])
            radii=[lateral,lateral*shape_aspect,lateral*rng.uniform(.85,1.15)]
            hue_center=rng.random() if label=="unknown" or palette_mode=="label_independent" else (CLASS_HUE[label]+rng.uniform(-.055,.055))%1.0
            config={"scene_id":sid,"scene_family_id":family,"seed":scene_seed,"width":width,"height":height,
              "intrinsics":kcam,"trunk_z_m":5.0,"fruits":[{"object_id":"fruit","center_m":[rng.uniform(-.22,.22),rng.uniform(-.16,.16),rng.uniform(3.2,4.2)],
              "radii_m":radii,"euler_xyz_rad":[rng.uniform(-.5,.5),rng.uniform(-.5,.5),rng.uniform(-math.pi,math.pi)],
              "appearance_class":label,"appearance_hue_center":hue_center,
              "blemish_probability":_sample_texture_blemish_rate(rng)}]}
            base=render_scene(config)
            nuisance={"illumination_level":rng.uniform(.20,1.0),"occlusion_fraction":rng.uniform(0,.24),
              "texture_strength":rng.uniform(.02,.20)}
            scene=apply_nuisance(base,**nuisance,seed=scene_seed)
            # Independent detector inference: RGB-D only. Instance masks are used
            # below solely to score proposals, never to generate them.
            proposals=detect_fruit_candidates(scene["rgb"],scene["depth_m"],min_depth_m=2.5,max_depth_m=4.7)
            truth_boxes=[obj["bbox_xyxy_pixels"] for obj in scene["ground_truth"]["objects"] if obj.get("bbox_xyxy_pixels")]
            detection_rows.append({"scene_id":sid,"scene_family_id":family,"split":split,"truth_boxes":truth_boxes,
                "candidates":proposals["candidates"]})
            if detector_only:
                npix=sum(1 for row in scene["instance_id"] for object_id in row if object_id==1)
            else:
                feat,npix=_features(scene)
                feature_by_scene[sid]=feat
            records.append({"scene_id":sid,"scene_family_id":family,"split":split,"ground_truth":label,
              "nuisance":nuisance,"roi_pixels":npix,"seed":scene_seed,
              "texture_blemish_probability":config["fruits"][0]["blemish_probability"],"shape_aspect_ratio":shape_aspect})
    split_counts={s:sum(r["split"]==s for r in records) for s in ("train","validation","test")}
    if not all(split_counts.values()): raise ValueError("family split produced an empty partition")
    results={}; prediction_bundle={}
    for mode in (() if detector_only else ("histogram","moments","texture","morphology","without_morphology","without_texture","combined")):
        train=[r for r in records if r["split"]=="train" and r["ground_truth"] in KNOWN]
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
          "train_known":len(train),"validation_known":len(val),"test_scenes":len(test),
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
    shape_ranges={"young_green":(.75,1.05),"mature_green":(.90,1.20),
      "yellow":(1.05,1.35),"brown_aging":(1.20,1.50)}
    shape_ranges["unknown"]=(0.65,1.60) if shape_mode=="label_independent" else (0.50,1.90)
    shape_prior=(0.65,1.60) if shape_mode=="label_independent" else None
    shape_summary={label:{"n":sum(r["ground_truth"]==label for r in records),
      "prior":list(shape_prior if shape_prior is not None else shape_ranges[label]),
      "mean":statistics.mean([r["shape_aspect_ratio"] for r in records if r["ground_truth"]==label]),
      "minimum":min([r["shape_aspect_ratio"] for r in records if r["ground_truth"]==label]),
      "maximum":max([r["shape_aspect_ratio"] for r in records if r["ground_truth"]==label])}
      for label in CLASSES}
    texture_summary={label:{"n":sum(r["ground_truth"]==label for r in records),"prior":list(TEXTURE_BLEMISH_PRIOR),
      "mean":statistics.mean([r["texture_blemish_probability"] for r in records if r["ground_truth"]==label]),
      "minimum":min([r["texture_blemish_probability"] for r in records if r["ground_truth"]==label]),
      "maximum":max([r["texture_blemish_probability"] for r in records if r["ground_truth"]==label])}
      for label in CLASSES}
    return {"experiment":"V1_non_oracle_rgbd_detector_campaign" if detector_only else "V1_3D_nuisance_integrated_appearance_benchmark","detector_only":bool(detector_only),"seed":seed,
      "families":families,"scenes":len(records),"split_counts":split_counts,"known_classes":list(KNOWN),"palette_mode":palette_mode,"shape_mode":shape_mode,"appearance_hue_policy":("all classes including unknown draw hue independently of label" if palette_mode=="label_independent" else "known classes sample overlapping per-object hue centres around class priors; unknown samples draw hue uniformly across [0,1]"),
      "unknown_policy":"unknown is never forced into a known class; validation threshold maximizes unknown rejection subject to at least 90% known acceptance",
      "appearance_texture_policy":"one shared class-independent synthetic blemish-rate prior [0.02,0.24]; nuisance is sampled per scene and recorded; texture cues are not botanical maturity labels",
      "appearance_shape_policy":("known classes use overlapping elongation ranges; unknown uses out-of-support [0.50,0.60] or [1.70,1.90]; depth-derived 3D covariance ratios; synthetic codes only" if shape_mode=="class_correlated" else "all classes including unknown use shared class-independent elongation prior [0.65,1.60]; depth-derived 3D covariance ratios; synthetic codes only"),
      "shape_aspect_by_class":shape_summary,
      "feature_ablation_definitions":{"histogram":"RGB channel histograms","moments":"RGB channel means and standard deviations only","texture":"within-ROI local RGB contrast nuisance features","morphology":"depth-derived 3D covariance eigenvalue ratios plus 2D silhouette aspect/PCA/fill/compactness and depth spread","combined":"all available appearance features"},
      "texture_blemish_by_class":texture_summary,
      "roi_policy":"simulator instance mask defines an oracle-ROI upper bound for the appearance classifier only",
      "research_scope":"software-only synthetic image/depth processing and evaluation; no mechanical product design, factory engineering, or physical robot validation is claimed",
      "non_oracle_detection":_score_non_oracle_detection(detection_rows,seed=seed,bootstrap_replicates=detector_bootstrap_replicates),
      "detector":"class_agnostic_rgbd_connected_components_v1",
      "renderer":"coconut_3d_scene + render_nuisance","ablations":results,"predictions_by_ablation":prediction_bundle,
      "limitations":["synthetic only; no biological maturity or field validity",
        "class appearance codes remain simulator-defined, not botanical labels",
        "oracle instance-mask ROI is an upper bound, not a deployed detector",
        "simple foreground-bar occlusion and multiplicative lighting are not calibrated natural image formation",
        "no real camera, cultivar, season, orchard or sensor transfer evidence"]}
def main():
    p=argparse.ArgumentParser(description=__doc__); p.add_argument("--families",type=int,default=200); p.add_argument("--seed",type=int,default=20261229); p.add_argument("--palette-mode",choices=("class_correlated","label_independent"),default="class_correlated"); p.add_argument("--shape-mode",choices=("class_correlated","label_independent"),default="class_correlated"); p.add_argument("--detector-only",action="store_true"); p.add_argument("--output",type=Path,required=True)
    a=p.parse_args(); result=run(a.families,a.seed,palette_mode=a.palette_mode,shape_mode=a.shape_mode,detector_only=a.detector_only); a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\n",encoding="utf-8"); print(json.dumps({k:v for k,v in result.items() if k!="ablations"},indent=2,sort_keys=True))
if __name__=="__main__": main()
