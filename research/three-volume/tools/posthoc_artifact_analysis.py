#!/usr/bin/env python3
"""Post-hoc reanalysis of retained synthetic CI artifacts; standard library only."""
import argparse,json,math,random,statistics
from collections import defaultdict
from pathlib import Path
C=("brown_aging","mature_green","yellow","young_green")
def q(v,p):
 v=sorted(v);return v[min(len(v)-1,max(0,math.ceil(p*len(v))-1))]
def wilson(k,n,z=1.959963984540054):
 p=k/n;d=1+z*z/n;m=(p+z*z/(2*n))/d;h=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/d
 return [max(0,m-h),min(1,m+h)]
def vm(rows):
 tp={c:0 for c in C};fp={c:0 for c in C};fn={c:0 for c in C};ab={c:0 for c in C};u=[]
 for x in rows:
  g,p=x["ground_truth"],x["prediction"]
  if g=="unknown":u.append(p is None)
  elif p is None:ab[g]+=1
  elif p==g:tp[g]+=1
  else:fn[g]+=1;fp[p]+=1
 fs=[]
 for c in C:
  p=tp[c]/(tp[c]+fp[c]) if tp[c]+fp[c] else 0;r=tp[c]/(tp[c]+fn[c]+ab[c]) if tp[c]+fn[c]+ab[c] else 0
  fs.append(2*p*r/(p+r) if p+r else 0)
 n=sum(tp[c]+fn[c]+ab[c] for c in C);a=sum(tp.values())+sum(fp.values());rej=sum(u)/len(u)
 return {"macro_f1":statistics.mean(fs),"known_coverage":a/n,"accepted_accuracy":sum(tp.values())/a,"unknown_rejection":rej,"unknown_false_acceptance":1-rej}
def boot(rows,fn,reps,seed):
 g=defaultdict(list)
 for x in rows:g[x["scene_family_id"]].append(x)
 fam=sorted(g);r=random.Random(seed);v=[]
 for _ in range(reps):
  s=[x for _ in fam for x in g[fam[r.randrange(len(fam))]]];v.append(fn(s))
 return [q(v,.025),q(v,.975)]
def v1(d,reps):
 out={}
 for mode,rows in d["predictions_by_ablation"].items():
  slices={}
  cuts=[("illum_low",lambda x:x["nuisance"]["illumination_level"]<.45),("illum_mid",lambda x:.45<=x["nuisance"]["illumination_level"]<.75),("illum_high",lambda x:x["nuisance"]["illumination_level"]>=.75),("occ_low",lambda x:x["nuisance"]["occlusion_fraction"]<.08),("occ_high",lambda x:x["nuisance"]["occlusion_fraction"]>=.08)]
  for name,fn in cuts:
   z=[x for x in rows if fn(x)];slices[name]={"n":len(z),"metrics":vm(z),"ci95":boot(z,lambda s:vm(s)["macro_f1"],reps,300+len(name))}
  thresholds={}
  for t in (.7,.8,.9,1.):
   z=[]
   for x in rows:
    y=dict(x)
    if x["nearest_distance"]>x["ood_threshold_from_validation"]*t:y["prediction"]=None
    z.append(y)
   thresholds[str(t)]=vm(z)
  out[mode]={"metrics":vm(rows),"ci95":boot(rows,lambda s:vm(s)["macro_f1"],reps,12345),"slices":slices,"threshold_tightening_only":thresholds}
 return out
def v2(d,reps,seed):
 rows=[x for x in d["scenario_log"] if "split" not in x];fam=sorted({x["scene_family_id"] for x in rows})
 if len(fam)!=d["heldout_test_families"]:raise ValueError("held-out test family count mismatch")
 g=defaultdict(list)
 for x in rows:g[x["scene_family_id"]].append(x)
 def agg(s):
  tp=sum(x["tp"] for x in s);fp=sum(x["fp"] for x in s);fn=sum(x["fn"] for x in s);p=tp/(tp+fp);r=tp/(tp+fn)
  return {"precision":p,"recall":r,"f1":2*p*r/(p+r),"false_positives":fp,"false_negatives":fn}
 rng=random.Random(seed);v={k:[] for k in ("precision","recall","f1","fp_per_family")}
 for _ in range(reps):
  s=[x for _ in fam for x in g[fam[rng.randrange(len(fam))]]];m=agg(s)
  for k in ("precision","recall","f1"):v[k].append(m[k])
  v["fp_per_family"].append(m["false_positives"]/len(fam))
 u=d["uncertainty_log"];cov={}
 for label,key in (("raw","raw_axis_covered_95"),("calibrated","calibrated_axis_covered_95")):
  cov[label]={}
  for i,a in enumerate("xyz"):
   k=sum(bool(x[key][i]) for x in u);cov[label][a]={"covered":k,"n":len(u),"rate":k/len(u),"wilson95":wilson(k,len(u))}
 eg=defaultdict(list)
 for x in u:eg[x["scene_family_id"]].append(math.sqrt(sum(z*z for z in x["raw_axis_abs_error_m"])))
 ef=sorted(eg);rr=random.Random(seed+9);means=[]
 for _ in range(reps):
  es=[e for _ in ef for e in eg[ef[rr.randrange(len(ef))]]];means.append(statistics.mean(es))
 fps=[sum(x["fp"] for x in g[f]) for f in fam]
 return {"test_families":len(fam),"point_metrics":agg(rows),"bootstrap95":{k:[q(z,.025),q(z,.975)] for k,z in v.items()},"fp_per_family":{"mean":statistics.mean(fps),"median":statistics.median(fps),"max":max(fps)},"matched_3d_error_ci95":[q(means,.025),q(means,.975)],"axiswise_coverage":cov}
def v3(p,r,f):
 rows=p["scenario_log"];a=sum(x["static_dynamic_collision"] and not x["time_no_wait_collision"] for x in rows);b=sum((not x["static_dynamic_collision"]) and x["time_no_wait_collision"] for x in rows);n=a+b
 pv=min(1,2*sum(math.comb(n,k) for k in range(min(a,b)+1))/(2**n)) if n else 1;upper=lambda n:1-.05**(1/n)
 return {"planner":{"scenarios":len(rows),"families":len({x["scene_family_id"] for x in rows}),"static_collisions":sum(x["static_dynamic_collision"] for x in rows),"time_expanded_collisions":sum(x["time_no_wait_collision"] for x in rows),"discordant":[a,b],"mcnemar_p":pv,"oracle_future_occupancy":True},"retreat":{"scenarios":r["scenarios"],"false_safe":r["false_safe_count_against_dense_reference"],"upper95_one_sided":upper(r["scenarios"]),"verified_retreats":r["verified_retreat_scenarios"],"stop_hold":r["stop_hold_scenarios"],"subdivisions":r["dense_reference_subdivisions_per_interval"]},"faults":{"scenarios":f["scenarios"],"events":f["injected_fault_events"],"stop_hold":f["fail_closed_scenarios"],"false_safe":f["false_safe_scenarios"],"actuator_commands":f["actuator_commands_emitted"],"upper95_one_sided":upper(f["scenarios"])}}
def main():
 ap=argparse.ArgumentParser();ap.add_argument("artifact_dir",type=Path);ap.add_argument("--replicates",type=int,default=10000);ap.add_argument("--output",type=Path,required=True);a=ap.parse_args();b=a.artifact_dir/"integrated";load=lambda n:json.loads((b/n).read_text())
 out={"confirmatory":False,"replicates":a.replicates,"v1":v1(load("v1-3d.json"),a.replicates),"v2_nominal":v2(load("v2-nominal.json"),a.replicates,4001),"v2_stress":v2(load("v2-stress.json"),a.replicates,4002),"v3":v3(load("v3-planner-comparison.json"),load("v3-dynamic-retreat.json"),load("v3-compound-fault-summary.json"))}
 a.output.parent.mkdir(parents=True,exist_ok=True);a.output.write_text(json.dumps(out,indent=2,sort_keys=True)+"\n");print("wrote",a.output)
if __name__=="__main__":main()
