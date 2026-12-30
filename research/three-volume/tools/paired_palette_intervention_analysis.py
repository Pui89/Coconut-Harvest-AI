#!/usr/bin/env python3
"""Paired scene-family bootstrap for C01 palette-independence counterfactual."""
import argparse,json,math,random
from pathlib import Path

def score(rows,classes):
 m={c:{p:0 for p in classes} for c in classes}; abst={c:0 for c in classes}; un=ur=0
 for r in rows:
  gt=r["ground_truth"]; pred=r["prediction"]
  if gt=="unknown": un+=1; ur+=int(pred is None)
  elif pred is None: abst[gt]+=1
  else: m[gt][pred]+=1
 f=[]
 for c in classes:
  tp=m[c][c]; fp=sum(m[x][c] for x in classes if x!=c)
  fn=sum(m[c][x] for x in classes if x!=c)+abst[c]
  p=tp/(tp+fp) if tp+fp else 0.; q=tp/(tp+fn) if tp+fn else 0.
  f.append(2*p*q/(p+q) if p+q else 0.)
 known=sum(sum(v.values())+abst[k] for k,v in m.items()); accepted=sum(sum(v.values()) for v in m.values())
 correct=sum(m[k][k] for k in classes)
 return {"macro_f1_abstention_penalized":sum(f)/len(f),"known_coverage":accepted/known if known else None,
  "accepted_known_accuracy":correct/accepted if accepted else None,"unknown_rejection_rate":ur/un if un else None,
  "unknown_false_acceptance_rate":(un-ur)/un if un else None}
def nr(xs,p):
 a=sorted(xs); return a[max(0,math.ceil(p*len(a))-1)]
def analyze(corr_path,ind_path,replicates=10000,seed=20261236):
 c=json.loads(Path(corr_path).read_text()); i=json.loads(Path(ind_path).read_text())
 if c["seed"]!=i["seed"] or c["families"]!=i["families"]: raise ValueError("seed/family count mismatch")
 if c.get("palette_mode")!="class_correlated" or i.get("palette_mode")!="label_independent": raise ValueError("palette modes mismatch")
 a=c["predictions_by_ablation"]["histogram"]; b=i["predictions_by_ablation"]["histogram"]
 key=lambda r:(r["scene_id"],r["scene_family_id"],r["ground_truth"])
 if sorted(map(key,a))!=sorted(map(key,b)): raise ValueError("test records are not paired")
 classes=c["known_classes"]; fam=sorted({r["scene_family_id"] for r in a})
 aa={f:[r for r in a if r["scene_family_id"]==f] for f in fam}; bb={f:[r for r in b if r["scene_family_id"]==f] for f in fam}
 pa,pb=score(a,classes),score(b,classes); rng=random.Random(seed); df=[]; du=[]
 for _ in range(replicates):
  sampled=[rng.choice(fam) for __ in fam]
  x=score([r for f in sampled for r in aa[f]],classes); y=score([r for f in sampled for r in bb[f]],classes)
  df.append(x["macro_f1_abstention_penalized"]-y["macro_f1_abstention_penalized"])
  du.append(x["unknown_rejection_rate"]-y["unknown_rejection_rate"])
 return {"seed":c["seed"],"families_generated":c["families"],"heldout_test_families":len(fam),"heldout_test_records":len(a),
  "feature_mode":"histogram","bootstrap_unit":"scene_family_id","bootstrap_replicates":replicates,"bootstrap_seed":seed,
  "class_correlated":pa,"label_independent":pb,"paired_difference_correlated_minus_independent":{
   "macro_f1_abstention_penalized":pa["macro_f1_abstention_penalized"]-pb["macro_f1_abstention_penalized"],
   "macro_f1_family_cluster_95_interval":[nr(df,.025),nr(df,.975)],
   "unknown_rejection_rate":pa["unknown_rejection_rate"]-pb["unknown_rejection_rate"],
   "unknown_rejection_family_cluster_95_interval":[nr(du,.025),nr(du,.975)]}}
def main():
 p=argparse.ArgumentParser(); p.add_argument("--correlated",required=True); p.add_argument("--independent",required=True)
 p.add_argument("--replicates",type=int,default=10000); p.add_argument("--seed",type=int,default=20261236); p.add_argument("--output",required=True)
 a=p.parse_args(); r=analyze(a.correlated,a.independent,a.replicates,a.seed)
 Path(a.output).write_text(json.dumps(r,indent=2,sort_keys=True)+"\n"); print(json.dumps(r,indent=2,sort_keys=True))
if __name__=="__main__": main()
