#!/usr/bin/env python3
"""Five-seed coordinated Fast Track across C01/C02/C03.

All records are synthetic/simulation outputs. This runner preserves each seed's
raw result, summarizes between-seed variation, and emits reproducible Markdown
and SVG figures from the machine-readable experiment results.
"""
from __future__ import annotations
import argparse, json, math, statistics
from pathlib import Path
try:
    from .run_v1_3d_benchmark import run as run_v1
    from .run_v2_depth_stress import run as run_v2
    from .run_v3_observed_forecast_campaign import run as run_v3_forecast
    from .run_v3_planner_comparison import run as run_v3_planner
    from .run_dynamic_retreat_campaign import run_campaign as run_v3_geometry
    from .run_v3_motion_stress_campaign import run as run_v3_motion_stress
except ImportError:
    from run_v1_3d_benchmark import run as run_v1
    from run_v2_depth_stress import run as run_v2
    from run_v3_observed_forecast_campaign import run as run_v3_forecast
    from run_v3_planner_comparison import run as run_v3_planner
    from run_dynamic_retreat_campaign import run_campaign as run_v3_geometry
    from run_v3_motion_stress_campaign import run as run_v3_motion_stress

DEFAULT_SEEDS=(20270101,20270102,20270103,20270104,20270105)

def _stats(values):
    vals=[float(v) for v in values if v is not None and math.isfinite(float(v))]
    if not vals: return {"n":0,"mean":None,"sd":None,"ci95_t":None,"min":None,"max":None}
    mean=statistics.mean(vals)
    sd=statistics.stdev(vals) if len(vals)>1 else 0.0
    # Two-sided 95% Student-t critical values for n=2..10; five seeds uses 2.776.
    critical={2:12.706,3:4.303,4:3.182,5:2.776,6:2.571,7:2.447,8:2.365,9:2.306,10:2.262}.get(len(vals),1.96)
    half=critical*sd/math.sqrt(len(vals)) if len(vals)>1 else None
    return {"n":len(vals),"mean":mean,"sd":sd,
            "ci95_t":[mean-half,mean+half] if half is not None else None,
            "min":min(vals),"max":max(vals)}

def run(seeds=DEFAULT_SEEDS,*,c01_families=300,c02_families=180,c03_scenarios=200,c03_geometry_scenarios=200):
    seeds=tuple(seeds)
    if len(seeds)<2 or len(set(seeds))!=len(seeds) or any(isinstance(s,bool) or not isinstance(s,int) or s<0 for s in seeds):
        raise ValueError("seeds must contain at least two unique non-negative integers")
    if c01_families<30 or c02_families<30 or c03_scenarios<20 or c03_geometry_scenarios<1:
        raise ValueError("experiment sizes are below their validated minimums")
    per_seed=[]; raw_experiments=[]
    for seed in seeds:
        c01=run_v1(c01_families,seed=seed)
        c02_nominal=run_v2(c02_families,seed=seed,depth_sigma_m=.005,dropout=.05)
        c02_stress=run_v2(c02_families,seed=seed,depth_sigma_m=.020,dropout=.25)
        c03_forecast=run_v3_forecast(c03_scenarios,seed=seed)
        c03_planner=run_v3_planner(c03_scenarios,seed=seed)
        c03_geometry=run_v3_geometry(c03_geometry_scenarios,seed=seed)
        c03_motion=run_v3_motion_stress(c03_scenarios,seed=seed)
        per_seed.append({
            "seed":seed,
            "C01":{"proposal_precision":c01["non_oracle_proposal_metrics"]["precision"],
                   "proposal_recall":c01["non_oracle_proposal_metrics"]["recall"],
                   "proposal_mean_best_iou":c01["non_oracle_proposal_metrics"]["mean_best_iou"],
                   "end_to_end_macro_f1":c01["ablations"]["combined"]["macro_f1_abstention_penalized"],
                   "end_to_end_known_coverage":c01["ablations"]["combined"]["known_coverage"],
                   "unknown_false_acceptance_rate":c01["ablations"]["combined"]["unknown_false_acceptance_rate"],
                   "test_families":c01["ablations"]["combined"]["test_families"]},
            "C02_nominal":{"raw_precision":c02_nominal["raw_unfiltered_test_metrics"]["precision"],
                   "filtered_precision":c02_nominal["test_metrics"]["precision"],
                   "raw_recall":c02_nominal["raw_unfiltered_test_metrics"]["recall"],
                   "filtered_recall":c02_nominal["test_metrics"]["recall"],
                   "calibrated_marginal_coverage_xyz":c02_nominal["test_metrics"]["validation_calibrated_marginal_95pct_axis_coverage_xyz"],
                   "calibrated_joint_3d_coverage":c02_nominal["test_metrics"]["joint_3d_coverage_95"]["validation_calibrated_coverage"],
                   "paired_filter_precision_delta":c02_nominal["paired_filter_effect_bootstrap_95"].get("precision_delta_filtered_minus_raw"),
                   "paired_filter_recall_delta":c02_nominal["paired_filter_effect_bootstrap_95"].get("recall_delta_filtered_minus_raw"),
                   "filter_claim_supported":c02_nominal["paired_filter_effect_bootstrap_95"].get("filter_claim_supported",False)},
            "C02_stress":{"raw_precision":c02_stress["raw_unfiltered_test_metrics"]["precision"],
                   "filtered_precision":c02_stress["test_metrics"]["precision"],
                   "raw_recall":c02_stress["raw_unfiltered_test_metrics"]["recall"],
                   "filtered_recall":c02_stress["test_metrics"]["recall"],
                   "calibrated_marginal_coverage_xyz":c02_stress["test_metrics"]["validation_calibrated_marginal_95pct_axis_coverage_xyz"],
                   "calibrated_joint_3d_coverage":c02_stress["test_metrics"]["joint_3d_coverage_95"]["validation_calibrated_coverage"],
                   "paired_filter_precision_delta":c02_stress["paired_filter_effect_bootstrap_95"].get("precision_delta_filtered_minus_raw"),
                   "paired_filter_recall_delta":c02_stress["paired_filter_effect_bootstrap_95"].get("recall_delta_filtered_minus_raw"),
                   "filter_claim_supported":c02_stress["paired_filter_effect_bootstrap_95"].get("filter_claim_supported",False)},
            "C03_forecast":{"static_collision_rate":c03_forecast["static_astar"]["collision_rate_among_paths"],
                   "observed_forecast_collision_rate":c03_forecast["observation_only_forecast_astar"]["collision_rate_among_paths"],
                   "observed_forecast_path_rate":c03_forecast["observation_only_forecast_astar"]["paths_found"]/c03_scenarios,
                   "oracle_upper_bound_collision_rate":c03_forecast["oracle_future_upper_bound_astar"]["collision_rate_among_paths"],
                   "oracle_upper_bound_path_rate":c03_forecast["oracle_future_upper_bound_astar"]["paths_found"]/c03_scenarios},
            "C03_geometry":{"false_safe_count":c03_geometry["false_safe_count_against_dense_reference"],
                   "false_safe_rate":c03_geometry["false_safe_count_against_dense_reference"]/c03_geometry_scenarios,
                   "verified_fraction":c03_geometry["verified_fraction"],
                   "scenarios":c03_geometry_scenarios},
            "C03_motion":{"acceleration_horizon_error_m":c03_motion["by_motion_type"]["acceleration"]["mean_horizon_error_m"],
                   "turning_horizon_error_m":c03_motion["by_motion_type"]["turning"]["mean_horizon_error_m"],
                   "missed_detection_fail_closed":c03_motion["by_motion_type"]["missed_detection"]["fail_closed_observed"],
                   "track_switch_fail_closed":c03_motion["by_motion_type"]["track_switch"]["fail_closed_observed"]},
            "C03_planner":{"static_collision_rate":c03_planner["static_astar"]["collision_rate_among_found"],
                   "time_expanded_collision_rate":c03_planner["time_expanded_astar_wait"]["collision_rate_among_found"]}
        })
        raw_experiments.append({"seed":seed,"C01":c01,"C02_nominal":c02_nominal,"C02_stress":c02_stress,
            "C03_forecast":c03_forecast,"C03_planner":c03_planner,"C03_geometry":c03_geometry,"C03_motion":c03_motion})
    metric_paths={
      "C01.end_to_end_macro_f1":lambda r:r["C01"]["end_to_end_macro_f1"],
      "C01.proposal_precision":lambda r:r["C01"]["proposal_precision"],
      "C01.proposal_recall":lambda r:r["C01"]["proposal_recall"],
      "C02_nominal.precision_delta":lambda r:r["C02_nominal"]["filtered_precision"]-r["C02_nominal"]["raw_precision"],
      "C02_nominal.recall_delta":lambda r:r["C02_nominal"]["filtered_recall"]-r["C02_nominal"]["raw_recall"],
      "C02_stress.precision_delta":lambda r:r["C02_stress"]["filtered_precision"]-r["C02_stress"]["raw_precision"],
      "C02_stress.recall_delta":lambda r:r["C02_stress"]["filtered_recall"]-r["C02_stress"]["raw_recall"],
      "C02_nominal.paired_filter_precision_delta":lambda r:r["C02_nominal"]["paired_filter_precision_delta"],
      "C02_nominal.filter_claim_supported":lambda r:float(bool(r["C02_nominal"]["filter_claim_supported"])),
      "C02_stress.paired_filter_precision_delta":lambda r:r["C02_stress"]["paired_filter_precision_delta"],
      "C02_stress.filter_claim_supported":lambda r:float(bool(r["C02_stress"]["filter_claim_supported"])),
      "C03.observed_forecast_collision_rate":lambda r:r["C03_forecast"]["observed_forecast_collision_rate"],
      "C03.geometry_false_safe_rate":lambda r:r["C03_geometry"]["false_safe_rate"],
      "C03.acceleration_horizon_error_m":lambda r:r["C03_motion"]["acceleration_horizon_error_m"],
      "C03.turning_horizon_error_m":lambda r:r["C03_motion"]["turning_horizon_error_m"]}
    summary={name:_stats([fn(row) for row in per_seed]) for name,fn in metric_paths.items()}
    return {"study":"PUI89-PSP-C01/C02/C03 coordinated five-seed synthetic Fast Track",
      "seeds":list(seeds),"configuration":{"c01_families_per_seed":c01_families,
      "c02_families_per_condition_per_seed":c02_families,"c03_forecast_and_planner_scenarios_per_seed":c03_scenarios,
      "c03_geometry_scenarios_per_seed":c03_geometry_scenarios},
      "per_seed":per_seed,"raw_experiments":raw_experiments,"between_seed_summary":summary,
      "statistical_note":"Between-seed t intervals summarize variability across the declared seeds; they do not replace family-clustered within-seed intervals or establish real-world generalization.",
      "limitations":["synthetic/simulation-only evidence","C01 appearance classes are simulator-defined and not biological maturity",
      "C02 pinhole/depth uncertainty assumes the declared input-noise model",
      "C03 geometry campaign uses a generic two-link DH arm and sampled dense reference, not the product robot or a continuous proof"]}

def _svg_chart(title,items,path):
    width=900; height=100+len(items)*58
    maximum=max([1.0]+[max(0.0,float(v)) for _,v in items])
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
      '<rect width="100%" height="100%" fill="white"/>',
      f'<text x="24" y="34" font-family="sans-serif" font-size="20" font-weight="bold">{title}</text>']
    for i,(label,value) in enumerate(items):
        y=72+i*58; bar=max(0.0,float(value))/maximum*520
        parts.append(f'<text x="24" y="{y+20}" font-family="sans-serif" font-size="14">{label}</text>')
        parts.append(f'<rect x="320" y="{y}" width="{bar:.2f}" height="28" fill="#4779a8"/>')
        parts.append(f'<text x="{330+bar:.2f}" y="{y+20}" font-family="sans-serif" font-size="14">{float(value):.3f}</text>')
    parts.append('</svg>')
    Path(path).write_text("\n".join(parts)+"\n",encoding="utf-8")

def write_outputs(result,out_dir):
    out=Path(out_dir); out.mkdir(parents=True,exist_ok=True)
    summary_payload={k:v for k,v in result.items() if k!="raw_experiments"}
    (out/"multi_seed_results.json").write_text(json.dumps(summary_payload,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    for raw in result["raw_experiments"]:
        (out/f"seed_{raw['seed']}_full_results.json").write_text(json.dumps(raw,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    rows=result["per_seed"]; summary=result["between_seed_summary"]
    lines=["# Three-paper multi-seed results appendix","",
      f"Seeds: {', '.join(str(x) for x in result['seeds'])}.",
      "All values below are synthetic/simulation results. Do not interpret as field or physical validation.","",
      "| Metric | n seeds | Mean | SD | Between-seed 95% t interval |",
      "|---|---:|---:|---:|---|"]
    for name,s in summary.items():
        ci=s["ci95_t"]
        lines.append(f"| {name} | {s['n']} | {s['mean']:.4f} | {s['sd']:.4f} | {('['+format(ci[0],'.4f')+', '+format(ci[1],'.4f')+']') if ci else 'n/a'} |")
    lines.extend(["","## Per-seed source metrics","",
      "| Seed | C01 proposal P/R | C01 end-to-end macro-F1 | C02 nominal ΔP/ΔR | C02 stress ΔP/ΔR | C03 forecast collision | C03 acceleration/turn error | C03 geometry false-safe |",
      "|---:|---:|---:|---:|---:|---:|---:|---:|"])
    for r in rows:
        a=r["C01"]; n=r["C02_nominal"]; s=r["C02_stress"]; f=r["C03_forecast"]; g=r["C03_geometry"]
        m=r["C03_motion"]
        lines.append(f"| {r['seed']} | {a['proposal_precision']:.3f}/{a['proposal_recall']:.3f} | {a['end_to_end_macro_f1']:.3f} | {n['filtered_precision']-n['raw_precision']:+.3f}/{n['filtered_recall']-n['raw_recall']:+.3f} | {s['filtered_precision']-s['raw_precision']:+.3f}/{s['filtered_recall']-s['raw_recall']:+.3f} | {f['observed_forecast_collision_rate'] if f['observed_forecast_collision_rate'] is not None else 'n/a'} | {m['acceleration_horizon_error_m']:.3f}/{m['turning_horizon_error_m']:.3f} | {g['false_safe_rate']:.3f} |")
    lines.extend(["","## Interpretation and limitations","",
      result["statistical_note"],"",
      *("- "+x for x in result["limitations"]),
      "","This appendix is generated from the machine-readable multi_seed_results.json by the same experiment run. It is not a complete journal manuscript or a publication-readiness approval."])
    (out/"MULTI_SEED_RESULTS_APPENDIX.md").write_text("\n".join(lines)+"\n",encoding="utf-8")
    _svg_chart("C01 — End-to-end macro F1",[(str(r["seed"]),r["C01"]["end_to_end_macro_f1"]) for r in rows],out/"figure_C01_multiseed.svg")
    _svg_chart("C02 — Nominal filtered precision",[(str(r["seed"]),r["C02_nominal"]["filtered_precision"]) for r in rows],out/"figure_C02_multiseed.svg")
    _svg_chart("C03 — Observation-only forecast collision rate",[(str(r["seed"]),r["C03_forecast"]["observed_forecast_collision_rate"] or 0.0) for r in rows],out/"figure_C03_multiseed.svg")
    _svg_chart("C03 — Acceleration and turning horizon error",[(str(r["seed"]),max(r["C03_motion"]["acceleration_horizon_error_m"] or 0.0,r["C03_motion"]["turning_horizon_error_m"] or 0.0)) for r in rows],out/"figure_C03_motion_multiseed.svg")

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--seeds",type=int,nargs="+",default=list(DEFAULT_SEEDS))
    ap.add_argument("--c01-families",type=int,default=300)
    ap.add_argument("--c02-families",type=int,default=180)
    ap.add_argument("--c03-scenarios",type=int,default=200)
    ap.add_argument("--c03-geometry-scenarios",type=int,default=200)
    ap.add_argument("--output-dir",type=Path,required=True)
    a=ap.parse_args()
    result=run(a.seeds,c01_families=a.c01_families,c02_families=a.c02_families,
      c03_scenarios=a.c03_scenarios,c03_geometry_scenarios=a.c03_geometry_scenarios)
    write_outputs(result,a.output_dir)
    print(json.dumps({"seeds":result["seeds"],"summary":result["between_seed_summary"]},indent=2,sort_keys=True))
if __name__=="__main__": main()
