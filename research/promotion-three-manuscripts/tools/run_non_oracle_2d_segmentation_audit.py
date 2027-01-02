#!/usr/bin/env python3
"""Non-oracle RGB segmentation baseline for the 800-scene 2D render audit.
Usage: python run_non_oracle_2d_segmentation_audit.py EXTRACTED_ARTIFACT_DIR OUTPUT_JSON
Requires Pillow and NumPy. The instance mask is used only to train/evaluate;
inference receives RGB pixels only.
"""
from __future__ import annotations
import argparse, hashlib, json, math, pathlib, platform
import numpy as np
from PIL import Image

def sha256(path):
 h=hashlib.sha256()
 with pathlib.Path(path).open("rb") as f:
  for block in iter(lambda:f.read(1<<20),b""):h.update(block)
 return h.hexdigest()

def components(binary,min_area):
 h,w=binary.shape;seen=np.zeros((h,w),dtype=bool);out=[]
 for y in range(h):
  for x in range(w):
   if not binary[y,x] or seen[y,x]:continue
   stack=[(y,x)];seen[y,x]=True;pts=[]
   while stack:
    yy,xx=stack.pop();pts.append((yy,xx))
    for dy in (-1,0,1):
     for dx in (-1,0,1):
      if not (dy or dx):continue
      ny,nx=yy+dy,xx+dx
      if 0<=ny<h and 0<=nx<w and binary[ny,nx] and not seen[ny,nx]:
       seen[ny,nx]=True;stack.append((ny,nx))
   if len(pts)>=min_area:out.append(pts)
 return out

def load_data(root):
 manifest_path=root/"rendered"/"render_manifest.json";metadata_path=root/"appearance-scenes.jsonl"
 manifest=json.loads(manifest_path.read_text(encoding="utf-8"))
 metadata={r["scene_id"]:r for r in (json.loads(x) for x in metadata_path.read_text(encoding="utf-8").splitlines() if x.strip())}
 if len(manifest)!=800 or len(metadata)!=800:raise ValueError("expected exactly 800 rendered and metadata records")
 rows=[]
 for item in manifest:
  sid=item["scene_id"];m=metadata[sid];images={}
  for role in ("rgb","instance_mask"):
   info=item["files"][role];p=root/"rendered"/info["path"]
   if sha256(p)!=info["sha256"]:raise ValueError("hash mismatch: "+info["path"])
   images[role]=np.asarray(Image.open(p),dtype=np.uint8)
  rgb=images["rgb"];mask=images["instance_mask"]>0
  if rgb.shape!=(64,64,3) or mask.shape!=(64,64):raise ValueError("invalid image shape: "+sid)
  rows.append({"sid":sid,"split":m["split"],"family":m["scene_family_id"],"label":m["appearance_code"],"rgb":rgb,"mask":mask})
 family_splits={}
 for r in rows:
  old=family_splits.setdefault(r["family"],r["split"])
  if old!=r["split"]:raise ValueError("family leakage: "+r["family"])
 return rows,{"render_manifest_sha256":sha256(manifest_path),"appearance_scenes_sha256":sha256(metadata_path),
              "render_audit_sha256":sha256(root/"render-audit.json")}

def fit_pixel_model(train):
 sums=np.zeros((2,3));sums2=np.zeros((2,3));counts=np.zeros(2,dtype=np.int64)
 for r in train:
  pix=r["rgb"].reshape(-1,3).astype(np.float64);mask=r["mask"].reshape(-1)
  idx=np.arange(len(mask));keep=mask|((~mask)&(idx%5==0))
  for cls,sel in ((0,keep&(~mask)),(1,keep&mask)):
   x=pix[sel];counts[cls]+=len(x);sums[cls]+=x.sum(axis=0);sums2[cls]+=(x*x).sum(axis=0)
 means=sums/counts[:,None];variances=np.maximum(25.0,sums2/counts[:,None]-means*means)
 return means,variances,counts

def score_map(rgb,means,variances):
 x=rgb.astype(np.float64);ll=[]
 for cls in (0,1):
  ll.append(-0.5*np.sum(np.log(2*math.pi*variances[cls])+(x-means[cls])**2/variances[cls],axis=2))
 return ll[1]-ll[0]

def cache(rows,means,variances):return [(r,score_map(r["rgb"],means,variances)) for r in rows]

def evaluate(cached,threshold,min_area):
 tp=fp=fn=pix_tp=pix_fp=pix_fn=inter_total=union_total=0
 for r,scores in cached:
  pred=scores>threshold;gt=r["mask"];comps=components(pred,min_area)
  pix_tp+=int(np.logical_and(pred,gt).sum());pix_fp+=int(np.logical_and(pred,~gt).sum());pix_fn+=int(np.logical_and(~pred,gt).sum())
  best=0.0
  for comp in comps:
   inter=sum(bool(gt[y,x]) for y,x in comp);union=int(gt.sum())+len(comp)-inter
   best=max(best,inter/union if union else 0.0)
  matched=best>=0.5
  if matched:tp+=1
  else:fn+=1
  fp+=len(comps)-(1 if matched else 0)
  inter_total+=int(np.logical_and(pred,gt).sum());union_total+=int(np.logical_or(pred,gt).sum())
 precision=tp/(tp+fp) if tp+fp else 0.0;recall=tp/(tp+fn) if tp+fn else 0.0
 pp=pix_tp/(pix_tp+pix_fp) if pix_tp+pix_fp else 0.0;pr=pix_tp/(pix_tp+pix_fn) if pix_tp+pix_fn else 0.0
 return {"images":len(cached),"TP":tp,"FP":fp,"FN":fn,"object_precision":precision,"object_recall":recall,
 "object_F1":2*precision*recall/(precision+recall) if precision+recall else 0.0,
 "pixel_TP":pix_tp,"pixel_FP":pix_fp,"pixel_FN":pix_fn,"pixel_precision":pp,"pixel_recall":pr,
 "pixel_F1":2*pp*pr/(pp+pr) if pp+pr else 0.0,"pixel_IoU":inter_total/union_total if union_total else 0.0}

def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument("artifact_dir",type=pathlib.Path);ap.add_argument("output_json",type=pathlib.Path)
 ap.add_argument("--artifact-id",type=int,default=18270791114);ap.add_argument("--artifact-zip-sha256",default="a6563617092098646e0dbe01a428caed2c168e630690640c17061267d3a22b22")
 a=ap.parse_args();rows,input_hashes=load_data(a.artifact_dir)
 train=[r for r in rows if r["split"]=="train"];val=[r for r in rows if r["split"]=="validation"];test=[r for r in rows if r["split"]=="test"]
 means,variances,counts=fit_pixel_model(train);val_cache=cache(val,means,variances);test_cache=cache(test,means,variances)
 best=None
 for threshold in (-4,-2,0,2,4,6,8):
  for min_area in (4,8,12,20):
   m=evaluate(val_cache,threshold,min_area);key=(m["object_F1"],m["object_precision"],threshold)
   if best is None or key>best[0]:best=(key,threshold,min_area,m)
 _,threshold,min_area,val_metrics=best;test_metrics=evaluate(test_cache,threshold,min_area)
 report={"experiment":"non-oracle RGB pixel segmentation and connected-component detection on separate 2D toy renderer",
 "artifact_id":a.artifact_id,"artifact_zip_sha256":a.artifact_zip_sha256,"input_hashes":input_hashes,
 "environment":{"python":platform.python_version(),"numpy":np.__version__,"pillow":Image.__version__},
 "dataset":{"total":len(rows),"train":len(train),"validation":len(val),"test":len(test),
 "train_families":len({r["family"] for r in train}),"validation_families":len({r["family"] for r in val}),"test_families":len({r["family"] for r in test})},
 "training_pixel_counts":{"background":int(counts[0]),"fruit":int(counts[1])},"gaussian_means_rgb":means.tolist(),"gaussian_variances_rgb":variances.tolist(),
 "validation_selected":{"log_likelihood_ratio_threshold":threshold,"minimum_component_area_pixels":min_area,"metrics":val_metrics},
 "held_out_test":test_metrics,"inference_contract":"RGB only; instance mask is not supplied to predictor. Masks are used only for supervised training/evaluation.",
 "limitations":["Separate 2D toy-renderer audit; not the 3D integrated V1 benchmark and must not be pooled with its metrics.",
 "Simple shapes/class-dependent synthetic colours; perfect object detection indicates a highly separable toy domain, not field generalization.",
 "Diagonal Gaussian pixel classifier plus 8-connected components; no learned neural detector or real images.",
 "Family-disjoint split is preserved; threshold and component-size settings selected on validation only.",
 "No biological maturity or real orchard claim is supported."]}
 a.output_json.parent.mkdir(parents=True,exist_ok=True);a.output_json.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n",encoding="utf-8")
 print(json.dumps(report,indent=2,sort_keys=True))
if __name__=="__main__":main()
