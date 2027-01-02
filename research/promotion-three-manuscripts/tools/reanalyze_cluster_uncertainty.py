#!/usr/bin/env python3
"""Reproduce stored family-cluster intervals and paired sensitivity from CI artifact.
Usage: python reanalyze_cluster_uncertainty.py EXTRACTED_ARTIFACT_DIR [OUTPUT_JSON]
Python standard library only; does not rerun experiments.
"""
from __future__ import annotations
import json, math, pathlib, random, statistics, sys
root=pathlib.Path(sys.argv[1]); ir=root/"integrated"
out=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else root/"cluster_reanalysis.json"
def q_linear(xs,p):
 xs=sorted(xs); pos=(len(xs)-1)*p; lo=int(pos); hi=min(lo+1,len(xs)-1); f=pos-lo
 return xs[lo]*(1-f)+xs[hi]*f
def q_nearest(xs,p):
 xs=sorted(xs); return xs[min(len(xs)-1,max(0,math.ceil(p*len(xs))-1))]
v1=json.loads((ir/"v1-3d.json").read_text()); classes=v1["known_classes"]; modes=("histogram","moments","combined")
def v1_f1(rows):
 known=[r for r in rows if r.get("ground_truth") in classes]; scores=[]
 for c in classes:
  tp=sum(r.get("ground_truth")==c and r.get("prediction")==c for r in known)
  fp=sum(r.get("ground_truth")!=c and r.get("prediction")==c for r in known)
  fn=sum(r.get("ground_truth")==c and r.get("prediction")!=c for r in known)
  p=tp/(tp+fp) if tp+fp else 0; rec=tp/(tp+fn) if tp+fn else 0
  scores.append(2*p*rec/(p+rec) if p+rec else 0)
 return sum(scores)/len(classes)
groups1={m:{} for m in modes}
for m in modes:
 for r in v1["predictions_by_ablation"][m]:groups1[m].setdefault(r["scene_family_id"],[]).append(r)
v1verify={}
for m in modes:
 fam=sorted(groups1[m]);rng=random.Random(20261231+len(m)); vals=[]
 for _ in range(500):
  draw=[fam[rng.randrange(len(fam))] for _ in fam]
  vals.append(v1_f1([x for fid in draw for x in groups1[m][fid]]))
 stored=v1["ablations"][m]["family_cluster_bootstrap_95"]["intervals_95_percent"]["macro_f1_with_abstention_penalty"]
 ci=[q_linear(vals,.025),q_linear(vals,.975)]
 v1verify[m]={"families":len(fam),"replicates":500,"recomputed_ci":ci,
 "stored_ci":[stored["lower_2_5"],stored["upper_97_5"]],
 "matches":all(math.isclose(a,b,rel_tol=0,abs_tol=1e-12) for a,b in zip(ci,[stored["lower_2_5"],stored["upper_97_5"]]))}
# Paired V1 ablation sensitivity (exploratory)
rng=random.Random(20270102); reps=10000; fam=sorted(groups1["moments"]); v1paired={}
for a,b in (("moments","histogram"),("moments","combined")):
 ds=[]
 for _ in range(reps):
  draw=[fam[rng.randrange(len(fam))] for _ in fam]
  ds.append(v1_f1([x for fid in draw for x in groups1[a][fid]])-v1_f1([x for fid in draw for x in groups1[b][fid]]))
 point=v1_f1([x for fid in fam for x in groups1[a][fid]])-v1_f1([x for fid in fam for x in groups1[b][fid]])
 v1paired[a+"_minus_"+b]={"point_difference":point,"replicates":reps,
 "ci95":[q_nearest(ds,.025),q_nearest(ds,.975)],
 "fraction_difference_le_zero":sum(x<=0 for x in ds)/reps,
 "interpretation":"exploratory, not a confirmatory p-value or multiplicity-adjusted"}
# V2 exact source bootstrap
v2verify={}; v2groups={}
for fname in ("v2-nominal.json","v2-stress.json"):
 d=json.loads((ir/fname).read_text()); rows=[r for r in d["scenario_log"] if "split" not in r]; groups={}
 for row in rows:groups.setdefault(row["scene_family_id"],[]).append(row)
 fam=sorted(groups);rng=random.Random(20261238); samples={k:[] for k in ("precision","recall","f1","mean_error_m")}
 for _ in range(500):
  draw=[fam[rng.randrange(len(fam))] for _ in fam]; batch=[r for fid in draw for r in groups[fid]]
  tp=sum(r["tp"] for r in batch);fp=sum(r["fp"] for r in batch);fn=sum(r["fn"] for r in batch)
  p=tp/(tp+fp) if tp+fp else 0;rec=tp/(tp+fn) if tp+fn else 0
  errs=[e for r in batch for e in r["matched_errors_m"]]
  samples["precision"].append(p);samples["recall"].append(rec);samples["f1"].append(2*p*rec/(p+rec) if p+rec else 0)
  if errs:samples["mean_error_m"].append(statistics.mean(errs))
 ci={k:[q_nearest(v,.025),q_nearest(v,.975)] for k,v in samples.items()}
 stored=d["family_cluster_bootstrap_95"]["intervals_95"]
 v2verify[fname]={"families":len(fam),"replicates":500,"recomputed":ci,
 "stored":{k:[v["lower"],v["upper"]] for k,v in stored.items()},
 "all_match":all(all(math.isclose(a,b,rel_tol=0,abs_tol=1e-12) for a,b in zip(ci[k],[stored[k]["lower"],stored[k]["upper"]])) for k in ci)}
 v2groups[fname]=groups
# Paired V2 nominal minus stress sensitivity
def v2metric(rows):
 tp=sum(x["tp"] for x in rows);fp=sum(x["fp"] for x in rows);fn=sum(x["fn"] for x in rows)
 p=tp/(tp+fp) if tp+fp else 0;r=tp/(tp+fn) if tp+fn else 0
 return p,r,2*p*r/(p+r) if p+r else 0
ng=v2groups["v2-nominal.json"];sg=v2groups["v2-stress.json"];fam=sorted(set(ng)&set(sg));rng=random.Random(20270103);reps=10000
pn=v2metric([x for f in fam for x in ng[f]]);ps=v2metric([x for f in fam for x in sg[f]]);v2paired={}
for i,name in enumerate(("precision","recall","f1")):
 ds=[]
 for _ in range(reps):
  draw=[fam[rng.randrange(len(fam))] for _ in fam]
  ds.append(v2metric([x for f in draw for x in ng[f]])[i]-v2metric([x for f in draw for x in sg[f]])[i])
 v2paired[name]={"point_difference":pn[i]-ps[i],"replicates":reps,"ci95":[q_nearest(ds,.025),q_nearest(ds,.975)],
 "fraction_difference_le_zero":sum(x<=0 for x in ds)/reps,
 "interpretation":"exploratory, not a confirmatory p-value or multiplicity-adjusted"}
# V3 exact source cluster bootstrap
v3=json.loads((ir/"v3-planner-comparison.json").read_text());rows=v3["scenario_log"];v3verify={}
for name,sk,ck,seed in (("static_astar","static_status","static_dynamic_collision",20261242),
 ("time_expanded_astar_wait","time_wait_status","time_wait_collision",20261244),
 ("time_expanded_astar_no_wait","time_no_wait_status","time_no_wait_collision",20261248)):
 groups={}
 for row in rows:groups.setdefault(row["scene_family_id"],[]).append(row)
 fam=sorted(groups);rng=random.Random(seed);rates=[]
 for _ in range(2000):
  draw=[fam[rng.randrange(len(fam))] for _ in fam]
  sample=[r for fid in draw for r in groups[fid] if r[sk]=="PATH_FOUND"]
  if sample:rates.append(sum(bool(r[ck]) for r in sample)/len(sample))
 ci=[q_nearest(rates,.025),q_nearest(rates,.975)];stored=v3["family_cluster_bootstrap_95"][name]["collision_rate_95_interval"]
 v3verify[name]={"families":len(fam),"replicates":2000,"recomputed_ci":ci,"stored_ci":stored,
 "matches":all(math.isclose(a,b,rel_tol=0,abs_tol=1e-12) for a,b in zip(ci,stored))}
a=sum(bool(r["static_dynamic_collision"]) and not bool(r["time_wait_collision"]) for r in rows)
b=sum(not bool(r["static_dynamic_collision"]) and bool(r["time_wait_collision"]) for r in rows)
mcnemar=1.0 if a+b==0 else min(1.0,2*sum(math.comb(a+b,k) for k in range(min(a,b)+1))/(2**(a+b)))
report={"V1_bootstrap_verification":v1verify,"V1_paired_sensitivity":v1paired,
"V2_bootstrap_verification":v2verify,"V2_paired_sensitivity":v2paired,"V3_bootstrap_verification":v3verify,
"V3_static_vs_time_wait_exact_mcnemar":{"discordant_static_only":a,"discordant_time_wait_only":b,"two_sided_exact_p":mcnemar},
"zero_false_safe_in_500_exact_one_sided_95_upper_bound":1-0.05**(1/500),
"limitations":["intervals quantify synthetic family variation only","paired sensitivity analyses are exploratory and not multiplicity-adjusted",
"no generator, renderer, planner, geometry or physical system was rerun"]}
out.write_text(json.dumps(report,indent=2,sort_keys=True)+"\n",encoding="utf-8")
print(json.dumps(report,indent=2,sort_keys=True))
