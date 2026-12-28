#!/usr/bin/env python3
"""Scene-family cluster bootstrap uncertainty for synthetic appearance predictions."""
from __future__ import annotations
import argparse, json, random
from pathlib import Path

def load_jsonl(path):
    rows=[]
    for n,line in enumerate(Path(path).read_text(encoding="utf-8").splitlines(),1):
        if line.strip():
            try: rows.append(json.loads(line))
            except json.JSONDecodeError as exc: raise ValueError(f"invalid JSONL at line {n}") from exc
    return rows

def _metrics(rows, classes):
    known=[r for r in rows if r.get("ground_truth") in classes]
    if not known: return {"coverage":0.0,"accuracy_covered":None,"accuracy_all":0.0,"macro_f1_with_abstention_penalty":0.0,"support":0}
    classified=[r for r in known if r.get("prediction") in classes]
    correct=sum(r["prediction"]==r["ground_truth"] for r in classified)
    f1=[]
    for cls in classes:
        tp=sum(r.get("ground_truth")==cls and r.get("prediction")==cls for r in known)
        fp=sum(r.get("ground_truth")!=cls and r.get("prediction")==cls for r in known)
        fn=sum(r.get("ground_truth")==cls and r.get("prediction")!=cls for r in known)
        p=tp/(tp+fp) if tp+fp else 0.0
        recall=tp/(tp+fn) if tp+fn else 0.0
        f1.append(2*p*recall/(p+recall) if p+recall else 0.0)
    return {"coverage":len(classified)/len(known),"accuracy_covered":correct/len(classified) if classified else None,
            "accuracy_all":correct/len(known),"macro_f1_with_abstention_penalty":sum(f1)/len(classes),"support":len(known)}

def family_cluster_bootstrap(predictions, records, *, classes, replicates=2000, seed=20261228):
    if not classes or len(set(classes))!=len(classes): raise ValueError("classes must be unique and non-empty")
    if isinstance(replicates,bool) or not isinstance(replicates,int) or replicates<100: raise ValueError("replicates must be an integer >= 100")
    if isinstance(seed,bool) or not isinstance(seed,int) or seed<0: raise ValueError("seed must be a non-negative integer")
    family_by_scene={}
    for r in records:
        sid=r.get("scene_id"); family=r.get("scene_family_id")
        if not isinstance(sid,str) or not sid or not isinstance(family,str) or not family: raise ValueError("records require scene_id and scene_family_id")
        if sid in family_by_scene: raise ValueError("duplicate scene_id in records")
        family_by_scene[sid]=family
    groups={}
    for p in predictions:
        sid=p.get("scene_id")
        if sid not in family_by_scene: raise ValueError(f"prediction scene_id missing from records: {sid}")
        groups.setdefault(family_by_scene[sid],[]).append(p)
    if len(groups)<2: raise ValueError("at least two independent scene families are required")
    family_ids=sorted(groups)
    observed=[p for fid in family_ids for p in groups[fid]]
    point=_metrics(observed,classes)
    rng=random.Random(seed)
    keys=("coverage","accuracy_covered","accuracy_all","macro_f1_with_abstention_penalty")
    samples={k:[] for k in keys}
    for _ in range(replicates):
        draw=[family_ids[rng.randrange(len(family_ids))] for _ in family_ids]
        batch=[p for fid in draw for p in groups[fid]]
        m=_metrics(batch,classes)
        for k in keys:
            if m[k] is not None: samples[k].append(m[k])
    def quantile(values,q):
        values=sorted(values)
        if not values: return None
        pos=(len(values)-1)*q; lo=int(pos); hi=min(lo+1,len(values)-1); frac=pos-lo
        return values[lo]*(1-frac)+values[hi]*frac
    intervals={k:{"lower_2_5":quantile(v,0.025),"upper_97_5":quantile(v,0.975),"valid_replicates":len(v)} for k,v in samples.items()}
    return {"method":"nonparametric_scene_family_cluster_bootstrap_percentile","seed":seed,"replicates":replicates,
            "independent_scene_families":len(family_ids),"prediction_records":len(observed),"point_estimates":point,
            "intervals_95_percent":intervals,
            "limitations":"Intervals quantify variation across supplied synthetic scene families only; they do not establish real-orchard, cultivar, sensor, site, season, or biological generalization."}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("predictions",type=Path); ap.add_argument("records",type=Path)
    ap.add_argument("--classes",nargs="+",required=True); ap.add_argument("--replicates",type=int,default=2000)
    ap.add_argument("--seed",type=int,default=20261228); ap.add_argument("--output",type=Path,required=True)
    a=ap.parse_args()
    report=family_cluster_bootstrap(load_jsonl(a.predictions),load_jsonl(a.records),classes=a.classes,replicates=a.replicates,seed=a.seed)
    a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps(report,indent=2,sort_keys=True))
if __name__=="__main__": main()
