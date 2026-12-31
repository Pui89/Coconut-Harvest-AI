#!/usr/bin/env python3
"""Train/evaluate the appearance baseline on the repository's 2D synthetic renderer output.

No real images, human annotations, pseudo-labels or external weights are used.
This is a simulator-palette pipeline check, not field or biological validation.
"""
from __future__ import annotations
import argparse,json,math,statistics,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT))
from pui89_models.coconut_maturity import CLASSES,train,predict_features,save_model

def read_ppm_features(path):
    tokens=[]
    for line in Path(path).read_text(encoding="ascii").splitlines():
        tokens.extend(line.split("#",1)[0].split())
    if len(tokens)<4 or tokens[0]!="P3": raise ValueError("expected ASCII P3 PPM")
    width,height,maxval=map(int,tokens[1:4]); values=[int(x) for x in tokens[4:]]
    if width<1 or height<1 or maxval!=255 or len(values)!=width*height*3 or any(x<0 or x>255 for x in values):
        raise ValueError("invalid PPM payload")
    pixels=[values[i:i+3] for i in range(0,len(values),3)]
    feats=[]
    for channel in range(3):
        counts=[0]*8
        for pixel in pixels: counts[min(7,pixel[channel]*8//256)]+=1
        feats.extend(v/len(pixels) for v in counts)
    for channel in range(3): feats.append(statistics.mean(p[channel] for p in pixels)/255.0)
    for channel in range(3): feats.append(statistics.pstdev(p[channel] for p in pixels)/255.0)
    if len(feats)!=30 or not all(math.isfinite(x) for x in feats): raise ValueError("invalid feature vector")
    return feats

def run(records_path,render_dir,out_dir,epochs=160):
    records=[json.loads(x) for x in Path(records_path).read_text(encoding="utf-8").splitlines() if x.strip()]
    train_rows=[]; test_rows=[]; unknown_rows=[]
    for r in records:
        image=Path(render_dir)/(str(r["scene_id"])+".ppm")
        features=read_ppm_features(image)
        if r.get("appearance_class") in CLASSES:
            item=(features,r["appearance_class"],r["scene_id"])
            if r["split"]=="train": train_rows.append(item)
            elif r["split"]=="test": test_rows.append(item)
        elif r.get("appearance_code")=="unknown" and r["split"]=="test":
            unknown_rows.append((features,r["scene_id"]))
    if not train_rows or not test_rows: raise ValueError("train/test records missing")
    model=train([(x,label) for x,label,_ in train_rows],epochs=epochs)
    predictions=[]; matrix={a:{p:0 for p in CLASSES} for a in CLASSES}; abstained=0; abstained_by_class={a:0 for a in CLASSES}; correct=0
    for features,label,sid in test_rows:
        result=predict_features(model,features)
        pred=result["visual_class"] if result["status"]=="CLASSIFIED_NEEDS_HUMAN_CONFIRMATION" else None
        predictions.append({"scene_id":sid,"ground_truth":label,"prediction":pred,"status":result["status"]})
        if pred is None: abstained+=1; abstained_by_class[label]+=1
        else:
            matrix[label][pred]+=1; correct+=int(label==pred)
    unknown_rejected=0
    for features,sid in unknown_rows:
        result=predict_features(model,features)
        rejected=result["status"]=="UNCERTAIN_NEEDS_REVIEW"
        unknown_rejected+=int(rejected)
        predictions.append({"scene_id":sid,"ground_truth":"UNKNOWN","prediction":None if rejected else result["top_candidate"],"status":result["status"]})
    per_class={}
    for cls in CLASSES:
        tp=matrix[cls][cls]; fp=sum(matrix[a][cls] for a in CLASSES if a!=cls); fn=sum(matrix[cls][p] for p in CLASSES if p!=cls)+abstained_by_class[cls]
        pr=tp/(tp+fp) if tp+fp else 0; re=tp/(tp+fn) if tp+fn else 0
        per_class[cls]={"precision":pr,"recall":re,"f1":2*pr*re/(pr+re) if pr+re else 0,"support":sum(matrix[cls].values())}
    report={"training_records":len(train_rows),"heldout_known_records":len(test_rows),"known_abstentions":abstained,
      "known_coverage":(len(test_rows)-abstained)/len(test_rows),"known_accuracy_on_covered":correct/(len(test_rows)-abstained) if len(test_rows)>abstained else None,
      "macro_f1_with_abstention_penalty":sum(v["f1"] for v in per_class.values())/4,"per_class":per_class,
      "confusion_matrix":matrix,"heldout_unknown_records":len(unknown_rows),
      "unknown_rejection_count":unknown_rejected,"unknown_rejection_rate":unknown_rejected/len(unknown_rows) if unknown_rows else None,
      "renderer":"pui89-toy-orthographic-2d-0.1.0","model_version":"0.2.0",
      "scope":"Synthetic 2D palette classification only. No real imagery, biological maturity, calibrated camera, field generalization or harvest-readiness evidence."}
    out=Path(out_dir); out.mkdir(parents=True,exist_ok=True)
    save_model(model,out/"appearance_model.json")
    (out/"predictions.jsonl").write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in predictions),encoding="utf-8")
    (out/"metrics.json").write_text(json.dumps(report,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    return report

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("records",type=Path); ap.add_argument("render_dir",type=Path); ap.add_argument("--output-dir",type=Path,required=True); ap.add_argument("--epochs",type=int,default=160)
    a=ap.parse_args(); print(json.dumps(run(a.records,a.render_dir,a.output_dir,a.epochs),indent=2,sort_keys=True))
if __name__=="__main__": main()
