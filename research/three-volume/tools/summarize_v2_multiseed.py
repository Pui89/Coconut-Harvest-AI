#!/usr/bin/env python3
"""Pool held-out C02 families across seeds and compute family-cluster intervals."""
import argparse,json,math,random
from pathlib import Path
def nr(xs,p):
 a=sorted(xs); return a[max(0,math.ceil(p*len(a))-1)]
def load(paths):
 rows=[]; unc=[]; seeds=[]
 for path in paths:
  d=json.loads(Path(path).read_text()); seeds.append(d["seed"])
  test=[r for r in d["scenario_log"] if "split" not in r]
  if not test or len({r["scene_family_id"] for r in test})!=d["heldout_test_families"]: raise ValueError("held-out family mismatch")
  rows.extend({**r,"source_seed":d["seed"]} for r in test)
  unc.extend({**r,"source_seed":d["seed"]} for r in d["uncertainty_log"])
 if len(set(seeds))!=len(seeds): raise ValueError("duplicate seeds")
 return rows,unc,seeds
def metrics(rows,unc):
 tp=sum(r["tp"] for r in rows); fp=sum(r["fp"] for r in rows); fn=sum(r["fn"] for r in rows)
 p=tp/(tp+fp) if tp+fp else 0.; r=tp/(tp+fn) if tp+fn else 0.; f=2*p*r/(p+r) if p+r else 0.
 errors=[e for x in rows for e in x.get("matched_errors_m",[])]
 raw=[[x["raw_axis_covered_95"][i] for x in unc] for i in range(3)]
 cal=[[x["calibrated_axis_covered_95"][i] for x in unc] for i in range(3)]
 return {"true_positive":tp,"false_positive":fp,"false_negative":fn,"precision":p,"recall":r,"f1":f,
  "matched_targets":len(errors),"mean_matched_centre_error_m":sum(errors)/len(errors) if errors else None,
  "p95_matched_centre_error_m":nr(errors,.95) if errors else None,
  "raw_marginal_95_coverage_xyz":[sum(v)/len(v) for v in raw],
  "validation_calibrated_marginal_95_coverage_xyz":[sum(v)/len(v) for v in cal]}
def summarize(paths,reps=10000,seed=20261236):
 rows,unc,seeds=load(paths); rb={}; ub={}
 for x in rows: rb.setdefault((x["source_seed"],x["scene_family_id"]),[]).append(x)
 for x in unc: ub.setdefault((x["source_seed"],x["scene_family_id"]),[]).append(x)
 fam=sorted(rb)
 if set(fam)!=set(ub): raise ValueError("scenario and uncertainty family sets differ")
 point=metrics(rows,unc); rng=random.Random(seed)
 keys=["precision","recall","f1","mean_matched_centre_error_m","p95_matched_centre_error_m"]; vals={k:[] for k in keys}
 for _ in range(reps):
  sample=[rng.choice(fam) for __ in fam]
  m=metrics([x for f in sample for x in rb[f]],[x for f in sample for x in ub[f]])
  for k in keys: vals[k].append(m[k])
 return {"condition":json.loads(Path(paths[0]).read_text())["sensor_model"],"seeds":seeds,"seed_count":len(seeds),
  "heldout_test_families":len(fam),"heldout_test_scenarios":len(rows),"bootstrap_unit":"(seed, scene_family_id)",
  "bootstrap_replicates":reps,"bootstrap_seed":seed,"pooled_heldout_metrics":point,
  "family_cluster_95_intervals":{k:[nr(v,.025),nr(v,.975)] for k,v in vals.items()},
  "interpretation":"Pooled across independent synthetic seeds with family-level resampling; simulator-domain only."}
def main():
 p=argparse.ArgumentParser(); p.add_argument("--inputs",nargs="+",required=True); p.add_argument("--replicates",type=int,default=10000)
 p.add_argument("--seed",type=int,default=20261236); p.add_argument("--output",required=True); a=p.parse_args()
 r=summarize(a.inputs,a.replicates,a.seed); Path(a.output).write_text(json.dumps(r,indent=2,sort_keys=True)+"\n"); print(json.dumps(r,indent=2,sort_keys=True))
if __name__=="__main__": main()
