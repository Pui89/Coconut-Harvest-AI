#!/usr/bin/env python3
"""Deterministic synthetic Auto-GT for C01 appearance and C02 geometry.

Simulator truth is only valid for generated appearance/geometry parameters.
It is not biological maturity ground truth, real-orchard validation, or a
robot reachability label. Local CPU execution; no downloads or model weights.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, math, random
from pathlib import Path
from PIL import Image, ImageDraw

CLASSES=("young_green","mature_green","yellow","brown_aging")
CENTERS={"young_green":(112,174,78),"mature_green":(49,112,48),
         "yellow":(224,190,55),"brown_aging":(118,69,37)}

def _rgb_mean(im):
    roi=im.convert("RGB").crop((18,12,78,87))
    px=list(roi.get_flattened_data())
    return tuple(sum(p[i] for p in px)/len(px) for i in range(3))

def classify_rgb(mean,min_margin=12.0):
    d=sorted((math.dist(mean,rgb),label) for label,rgb in CENTERS.items())
    best,second=d[0][0],d[1][0]
    confidence=max(0.0,min(1.0,1.0-best/180.0))
    margin=second-best
    if margin<min_margin or confidence<0.35:
        return "UNKNOWN",confidence,margin
    return d[0][1],confidence,margin

def generate_crop(label,rng,size=96):
    base=CENTERS[label]; light=rng.uniform(.78,1.18)
    jitter=[rng.randint(-16,16) for _ in range(3)]
    fruit=tuple(max(0,min(255,int(c*light+j))) for c,j in zip(base,jitter))
    bgv=rng.randint(25,65); im=Image.new("RGB",(size,size),(bgv,bgv+8,bgv))
    dr=ImageDraw.Draw(im)
    dr.ellipse((size*.18,size*.12,size*.82,size*.90),fill=fruit,outline=(18,22,18),width=2)
    for _ in range(80):
        x,y=rng.randrange(size),rng.randrange(size)
        if (x-size*.5)**2/(size*.31)**2+(y-size*.51)**2/(size*.39)**2<1:
            shade=max(0,min(255,int(sum(fruit)/3+rng.randint(-10,10))))
            dr.point((x,y),fill=(shade,shade,shade))
    meta={"palette_rgb":list(base),"rendered_fruit_rgb":list(fruit),
          "illumination_gain":round(light,6),"channel_jitter":jitter,
          "background_rgb":[bgv,bgv+8,bgv],"object_mask_roi_xyxy_px":[18,12,78,87],
          "renderer_version":"c01-fruit-ellipse-v1"}
    return im,meta

def _metrics(rows):
    labels=list(CLASSES)+["UNKNOWN"]
    matrix={g:{p:0 for p in labels} for g in CLASSES}
    for truth,pred in rows: matrix[truth][pred]+=1
    per={}
    for label in CLASSES:
        tp=matrix[label][label]
        fp=sum(matrix[g][label] for g in CLASSES if g!=label)
        fn=sum(matrix[label][p] for p in labels if p!=label)
        pr=tp/(tp+fp) if tp+fp else 0.0
        re=tp/(tp+fn) if tp+fn else 0.0
        per[label]={"support":sum(matrix[label].values()),"precision":round(pr,6),
                    "recall":round(re,6),"f1":round(2*pr*re/(pr+re),6) if pr+re else 0.0}
    total=len(rows); unknown=sum(p=="UNKNOWN" for _,p in rows)
    correct=sum(g==p for g,p in rows)
    tp=sum(matrix[l][l] for l in CLASSES)
    fp=sum(matrix[g][p] for g in CLASSES for p in CLASSES if g!=p)
    fn=sum(matrix[g][p] for g in CLASSES for p in CLASSES if g!=p)+unknown
    mp=tp/(tp+fp) if tp+fp else 0.0; mr=tp/(tp+fn) if tp+fn else 0.0
    macro={k:round(sum(v[k] for v in per.values())/len(per),6) for k in ("precision","recall","f1")}
    return {"confusion_matrix":matrix,"per_class":per,"sample_count":total,
            "macro_average":macro,"micro_average":{"precision":round(mp,6),"recall":round(mr,6),
            "f1":round(2*mp*mr/(mp+mr),6) if mp+mr else 0.0},
            "accuracy_including_unknown_as_error":round(correct/total,6) if total else 0.0,
            "unknown_count":unknown,"unknown_rate":round(unknown/total,6) if total else 0.0,
            "scope_warning":"Synthetic appearance simulator only; not biological maturity or real-orchard performance."}

def run_c01(out,seed=8901,n_per_class=80):
    rng=random.Random(seed); out=Path(out); out.mkdir(parents=True,exist_ok=True)
    rows=[]; eval_rows=[]
    for label in CLASSES:
        for i in range(n_per_class):
            scene=f"{label}-{i:04d}"; split="test" if i%5==0 else "train"
            im,meta=generate_crop(label,rng); path=out/split/label/f"{scene}.png"
            path.parent.mkdir(parents=True,exist_ok=True); im.save(path)
            mean=_rgb_mean(im); pred,conf,margin=classify_rgb(mean)
            rows.append({"scene_id":scene,"split":split,"simulator_truth":label,
                "predicted_appearance":pred,"confidence_proxy":round(conf,6),
                "margin_rgb":round(margin,6),"mean_r":round(mean[0],4),
                "mean_g":round(mean[1],4),"mean_b":round(mean[2],4),
                "sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
                "render_metadata_json":json.dumps(meta,sort_keys=True)})
            if split=="test": eval_rows.append((label,pred))
    with (out/"c01_auto_gt_manifest.csv").open("w",newline="",encoding="utf-8") as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
    report={"schema":"pui89-c01-synthetic-auto-gt-v1","seed":seed,
        "samples_per_class":n_per_class,"split":"every fifth synthetic scene held out per class",
        "metrics":_metrics(eval_rows),"real_image_training_approved":0,"model_training_performed":False}
    (out/"c01_synthetic_evaluation.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    return report

def run_c02(out,seed=8902,scenes=120):
    rng=random.Random(seed); out=Path(out);out.mkdir(parents=True,exist_ok=True)
    records=[]; faults={}
    for i in range(scenes):
        height=round(rng.uniform(2,30),3); lateral=round(rng.uniform(-8,8),3)
        truth=[lateral,round(rng.uniform(1,8),3),round(height*rng.uniform(.72,.96),3)]
        occlusion=round(rng.random(),4); sigma=round(rng.uniform(.005,.08),4)
        fault="depth_dropout" if i%19==0 else "stale_timestamp" if i%23==0 else "calibration_missing" if i%29==0 else "none"
        faults[fault]=faults.get(fault,0)+1
        valid=0.0 if fault=="depth_dropout" else round(rng.uniform(.75,1),4)
        estimate=None if fault!="none" else [round(v+rng.gauss(0,sigma),4) for v in truth]
        error=None if estimate is None else round(math.dist(truth,estimate),5)
        camera=[round(rng.uniform(-2,2),3),round(rng.uniform(-3,0),3),round(rng.uniform(1,3),3)]
        fx=round(rng.uniform(700,1200),2);fy=round(rng.uniform(700,1200),2)
        records.append({"scene_id":f"c02-{i:05d}","timestamp_ns_sim":1800000000000000000+i*33333333,
          "tree_height_m_sim":height,"bunch_xyz_world_m_gt":truth,
          "bunch_dimensions_xyz_m_gt":[round(rng.uniform(.25,.75),3),round(rng.uniform(.25,.75),3),round(rng.uniform(.35,.9),3)],
          "bunch_orientation_rpy_rad_gt":[round(rng.uniform(-.5,.5),4) for _ in range(3)],
          "camera_intrinsics_px_sim":{"fx":fx,"fy":fy,"cx":640.0,"cy":360.0,"image_width":1280,"image_height":720},
          "camera_extrinsics_world_from_camera_sim":{"translation_xyz_m":camera,"rotation_rpy_rad":[0.0,round(rng.uniform(-.3,.3),4),0.0]},
          "occlusion_fraction_sim":occlusion,"depth_valid_fraction_sim":valid,
          "depth_noise_sigma_m_sim":sigma,"sensor_fault_state_sim":fault,
          "bunch_xyz_world_m_est_sim":estimate,"localization_error_m_sim":error,
          "ground_truth_source":"deterministic simulator parameters",
          "robot_reachability":"NOT_EVALUATED_NO_VERIFIED_ROBOT_WORKSPACE"})
    payload={"schema":"pui89-c02-synthetic-geometry-auto-gt-v1","seed":seed,"scene_count":scenes,
      "coordinate_frame":"world; x lateral, y depth, z up; metres","sensor_fault_counts":faults,
      "records":records,"limitations":["No real camera calibration","No real orchard geometry",
      "No verified robot kinematics or reachability","No physical validation"]}
    (out/"c02_geometry_auto_gt.json").write_text(json.dumps(payload,indent=2)+"\n",encoding="utf-8")
    return {"schema":payload["schema"],"scene_count":scenes,"seed":seed,
            "sensor_fault_counts":faults,"reachability_labels":"intentionally not generated"}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--output",required=True)
    p.add_argument("--seed",type=int,default=8901);p.add_argument("--samples-per-class",type=int,default=80)
    p.add_argument("--c02-scenes",type=int,default=120);a=p.parse_args()
    print(json.dumps({"c01":run_c01(Path(a.output)/"c01",a.seed,a.samples_per_class),
      "c02":run_c02(Path(a.output)/"c02",a.seed+1,a.c02_scenes)},indent=2));return 0
if __name__=="__main__": raise SystemExit(main())
