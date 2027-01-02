#!/usr/bin/env python3
"""Independent standard-library aggregation audit for Coconut CI artifact.
Usage: python reanalyze_artifact.py EXTRACTED_ARTIFACT_DIR [OUTPUT_JSON]
"""
from __future__ import annotations
import collections, hashlib, json, math, pathlib, sys
root=pathlib.Path(sys.argv[1])
if not root.is_dir(): raise SystemExit(f"artifact directory not found: {root}")
out=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else root/"independent_reanalysis.json"
ir=root/"integrated"
report={"audit":"independent standard-library aggregation of retained CI artifact",
"source_commit_recorded_in_artifact":(ir/"commit.txt").read_text().strip(),
"results":{},"file_sha256":{},"limitations":[
"This is an independent aggregation check, not a fresh generator/renderer/planner rerun.",
"It does not independently validate the scientific realism of synthetic scenarios.",
"V2 aggregate metrics are recomputed from TP/FP/FN; proposals and geometric matching are not regenerated.",
"No physical, field, biological, product reachability, or safety certification evidence is created."]}
v1=json.loads((ir/"v1-3d.json").read_text()); known_classes=set(v1["known_classes"])
for name in ("histogram","moments","combined"):
 rows=v1["predictions_by_ablation"][name]
 known=[r for r in rows if r["ground_truth"] in known_classes]
 unknown=[r for r in rows if r["ground_truth"] not in known_classes]
 covered=[r for r in known if r["prediction"] is not None]
 correct=sum(r["prediction"]==r["ground_truth"] for r in covered)
 rejected=sum(r["prediction"] is None for r in unknown); d=v1["ablations"][name]
 vals={"prediction_rows":len(rows),"known_n":len(known),"unknown_n":len(unknown),
 "covered_known_n":len(covered),"correct_covered_known_n":correct,"unknown_rejected_n":rejected,
 "known_coverage_recomputed":len(covered)/len(known),
 "accepted_known_accuracy_recomputed":correct/len(covered),
 "unknown_rejection_recomputed":rejected/len(unknown),
 "unknown_false_acceptance_recomputed":1-rejected/len(unknown),
 "macro_f1_abstention_penalized_recorded":d["macro_f1_abstention_penalized"],
 "macro_f1_family_cluster_95_recorded":d["family_cluster_bootstrap_95"]["intervals_95_percent"]["macro_f1_with_abstention_penalty"]}
 for key,stored in (("known_coverage_recomputed",d["known_coverage"]),("accepted_known_accuracy_recomputed",d["accepted_known_accuracy"]),("unknown_rejection_recomputed",d["unknown_rejection_rate"])):
  vals[key+"_matches_recorded"]=math.isclose(vals[key],stored,rel_tol=0,abs_tol=1e-12)
 report["results"]["V1_"+name]=vals
for fname in ("v2-nominal.json","v2-stress.json"):
 d=json.loads((ir/fname).read_text()); m=d["test_metrics"]; tp,fp,fn=m["true_positive"],m["false_positive"],m["false_negative"]
 p=tp/(tp+fp) if tp+fp else 0; r=tp/(tp+fn) if tp+fn else 0; f=2*p*r/(p+r) if p+r else 0
 report["results"][fname]={"TP":tp,"FP":fp,"FN":fn,"precision_recomputed":p,"recall_recomputed":r,"F1_recomputed":f,
 "mean_matched_centre_error_m_recorded":m["mean_matched_centre_error_m"],"p95_matched_centre_error_m_recorded":m["p95_matched_centre_error_m"],
 "raw_marginal_axis_coverage_xyz_recorded":m["marginal_95pct_axis_coverage_xyz"],
 "validation_calibrated_marginal_axis_coverage_xyz_recorded":m["validation_calibrated_marginal_95pct_axis_coverage_xyz"],
 "matching_descriptor":d["matching"],"bootstrap_95_recorded":d["family_cluster_bootstrap_95"]["intervals_95"]}
v3=json.loads((ir/"v3-planner-comparison.json").read_text()); rows=v3["scenario_log"]
for name,field in (("static_astar","static_dynamic_collision"),("time_expanded_astar_no_wait","time_no_wait_collision"),("time_expanded_astar_wait","time_wait_collision")):
 c=sum(bool(x[field]) for x in rows); report["results"]["V3_"+name]={"scenarios":len(rows),"collisions_recomputed":c,"collision_rate_recomputed":c/len(rows),
 "wilson_95_recorded":v3[name]["collision_rate_wilson_95"],"family_cluster_95_recorded":v3["family_cluster_bootstrap_95"][name]["collision_rate_95_interval"]}
d=json.loads((ir/"v3-dynamic-retreat.json").read_text()); rows=d["scenario_log"]
report["results"]["V3_dynamic_retreat"]={"scenarios":len(rows),
"verified_retreats_recomputed":sum(x["decision"]=="RETREAT_VERIFIED_SAMPLED" for x in rows),
"STOP_HOLD_recomputed":sum(x["decision"]=="STOP_HOLD" for x in rows),
"reference_collision_scenarios_recomputed":sum(bool(x["dense_reference_collision"]) for x in rows),
"false_safe_recomputed":sum(x["decision"]=="RETREAT_VERIFIED_SAMPLED" and bool(x["dense_reference_collision"]) for x in rows),
"conservative_stops_recorded":d["conservative_stop_without_dense_reference_collision"],
"hazard_pairs_checked_recorded":d["total_checked_hazard_pairs"],"verification_method_recorded":d["verifier"]["method"]}
rows=[json.loads(x) for x in (ir/"v3-compound-faults.jsonl").read_text().splitlines() if x.strip()]
report["results"]["V3_compound_faults"]={"scenarios":len(rows),"fail_closed_recomputed":sum(bool(x["fail_closed"]) for x in rows),
"fault_events_recomputed":sum(int(x["fault_count"]) for x in rows),
"actuator_command_scenarios_recomputed":sum(bool(x["actuator_commands_emitted"]) for x in rows),
"decisions":dict(collections.Counter(x["decision"] for x in rows))}
for p in sorted(ir.iterdir()):
 if p.is_file(): report["file_sha256"][p.name]={"bytes":p.stat().st_size,"sha256":hashlib.sha256(p.read_bytes()).hexdigest()}
out.write_text(json.dumps(report,indent=2,sort_keys=True)+"\\n",encoding="utf-8")
print(json.dumps(report,indent=2,sort_keys=True))
