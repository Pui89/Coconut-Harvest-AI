#!/usr/bin/env python3
"""Paired 2x2 hue/shape shortcut analysis for the C01 synthetic benchmark."""
from __future__ import annotations
import argparse, json, math, random
from pathlib import Path

CONDITIONS = {
    "hue_correlated_shape_correlated": ("class_correlated", "class_correlated"),
    "hue_independent_shape_correlated": ("label_independent", "class_correlated"),
    "hue_correlated_shape_independent": ("class_correlated", "label_independent"),
    "hue_independent_shape_independent": ("label_independent", "label_independent"),
}
METRICS = ("macro_f1_abstention_penalized", "known_coverage",
           "accepted_known_accuracy", "unknown_rejection_rate",
           "unknown_false_acceptance_rate")

def _quantile(values, p):
    if not values:
        return None
    ordered = sorted(values)
    return ordered[max(0, min(len(ordered)-1, math.ceil(p*len(ordered))-1))]

def _load(paths):
    data = {}
    for name, path in paths.items():
        obj = json.loads(Path(path).read_text(encoding="utf-8"))
        expected = CONDITIONS[name]
        if (obj.get("palette_mode"), obj.get("shape_mode")) != expected:
            raise ValueError(f"{name}: palette/shape mode mismatch")
        data[name] = obj
    seeds = {obj.get("seed") for obj in data.values()}
    if len(seeds) != 1:
        raise ValueError("all four conditions must use the same seed")
    classes = data["hue_correlated_shape_correlated"].get("known_classes")
    if not isinstance(classes, list) or not classes:
        raise ValueError("known_classes must be a non-empty list")
    ablations = set(data["hue_correlated_shape_correlated"].get("predictions_by_ablation", {}))
    if not ablations:
        raise ValueError("predictions_by_ablation is empty")
    for name, obj in data.items():
        if obj.get("known_classes") != classes or set(obj.get("predictions_by_ablation", {})) != ablations:
            raise ValueError(f"{name}: known classes or ablations differ")
    return data, classes, sorted(ablations)

def _score(rows, classes):
    confusion = {g:{p:0 for p in classes} for g in classes}
    abstained = {g:0 for g in classes}
    unknown_by_prediction = {p:0 for p in classes}
    unknown_n = unknown_rejected = known_n = known_accepted = correct = 0
    families = set()
    for row in rows:
        gt, pred = row.get("ground_truth"), row.get("prediction")
        families.add(row["scene_family_id"])
        if gt == "unknown":
            unknown_n += 1
            if pred is None:
                unknown_rejected += 1
            elif pred in classes:
                unknown_by_prediction[pred] += 1
            else:
                raise ValueError("unknown prediction must be a known class or null")
        elif gt in classes:
            known_n += 1
            if pred is None:
                abstained[gt] += 1
            elif pred in classes:
                confusion[gt][pred] += 1
                known_accepted += 1
                correct += int(gt == pred)
            else:
                raise ValueError("known prediction must be a known class or null")
        else:
            raise ValueError(f"unexpected ground-truth label: {gt!r}")
    f1s=[]
    for cls in classes:
        tp=confusion[cls][cls]
        fp=sum(confusion[g][cls] for g in classes if g!=cls)+unknown_by_prediction[cls]
        fn=sum(confusion[cls][p] for p in classes if p!=cls)+abstained[cls]
        precision=tp/(tp+fp) if tp+fp else 0.0
        recall=tp/(tp+fn) if tp+fn else 0.0
        f1s.append(2*precision*recall/(precision+recall) if precision+recall else 0.0)
    return {
        "macro_f1_abstention_penalized":sum(f1s)/len(f1s),
        "known_coverage":known_accepted/known_n if known_n else None,
        "accepted_known_accuracy":correct/known_accepted if known_accepted else None,
        "unknown_rejection_rate":unknown_rejected/unknown_n if unknown_n else None,
        "unknown_false_acceptance_rate":(unknown_n-unknown_rejected)/unknown_n if unknown_n else None,
        "known_samples":known_n,"accepted_known_samples":known_accepted,
        "unknown_samples":unknown_n,"test_families":len(families),
    }

def _effects(values, metric):
    hcsc=values["hue_correlated_shape_correlated"][metric]
    hisc=values["hue_independent_shape_correlated"][metric]
    hcsi=values["hue_correlated_shape_independent"][metric]
    hisi=values["hue_independent_shape_independent"][metric]
    def delta(a,b):
        return a-b if a is not None and b is not None else None
    def mean(a,b):
        return (a+b)/2 if a is not None and b is not None else None
    return {
        "hue_independent_minus_correlated":mean(delta(hisc,hcsc),delta(hisi,hcsi)),
        "shape_independent_minus_correlated":mean(delta(hcsi,hcsc),delta(hisi,hisc)),
        "hue_shape_interaction":delta(delta(hisi,hisc),delta(hcsi,hcsc)),
    }

def analyze(paths, *, replicates=2000, seed=20270101):
    if isinstance(replicates,bool) or not isinstance(replicates,int) or replicates<100:
        raise ValueError("replicates must be an integer >=100")
    data, classes, ablations = _load(paths)
    conditions=list(CONDITIONS)
    result={"experiment":"C01_paired_2x2_hue_shape_factorial",
        "seed":next(iter(data.values()))["seed"],"known_classes":classes,
        "design":{k:{"palette_mode":v[0],"shape_mode":v[1]} for k,v in CONDITIONS.items()},
        "roi_policy":next(iter(data.values())).get("roi_policy"),
        "research_scope":"synthetic-only appearance classification; simulator ROI is an oracle upper bound",
        "ablations":{},"limitations":[
            "synthetic simulator codes are not botanical maturity labels",
            "appearance classifier receives simulator instance-mask ROI; not end-to-end detection",
            "non-oracle RGB-D proposal metrics are separate from appearance classification",
            "no real orchard, cultivar, season, camera or sensor transfer evidence"]}
    for ablation in ablations:
        rows={name:obj["predictions_by_ablation"][ablation] for name,obj in data.items()}
        keys=lambda rs:sorted((r["scene_id"],r["scene_family_id"],r["ground_truth"]) for r in rs)
        reference=keys(rows[conditions[0]])
        if not reference or any(keys(rows[name])!=reference for name in conditions[1:]):
            raise ValueError(f"{ablation}: test records are not paired across all four conditions")
        family_ids=sorted({r["scene_family_id"] for r in rows[conditions[0]]})
        by_family={name:{f:[r for r in rows[name] if r["scene_family_id"]==f] for f in family_ids}
                   for name in conditions}
        point={name:_score(rows[name],classes) for name in conditions}
        point_effects={metric:_effects(point,metric) for metric in METRICS}
        rng=random.Random(seed+sum(ord(ch) for ch in ablation))
        samples={metric:{effect:[] for effect in
            ("hue_independent_minus_correlated","shape_independent_minus_correlated","hue_shape_interaction")}
            for metric in METRICS}
        for _ in range(replicates):
            draw=[rng.choice(family_ids) for __ in family_ids]
            boot={name:_score([r for f in draw for r in by_family[name][f]],classes) for name in conditions}
            for metric in METRICS:
                effects=_effects(boot,metric)
                for effect,value in effects.items():
                    if value is not None and math.isfinite(value):
                        samples[metric][effect].append(value)
        intervals={metric:{effect:[_quantile(vals,.025),_quantile(vals,.975)]
            for effect,vals in effects.items()} for metric,effects in samples.items()}
        result["ablations"][ablation]={
            "condition_metrics":point,"factorial_effects":point_effects,
            "paired_family_bootstrap_95_intervals":intervals,
            "bootstrap_unit":"scene_family_id","bootstrap_replicates":replicates,
            "bootstrap_seed":seed,"heldout_test_families":len(family_ids),
            "heldout_test_records":len(reference)}
    return result

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--hue-correlated-shape-correlated",required=True)
    p.add_argument("--hue-independent-shape-correlated",required=True)
    p.add_argument("--hue-correlated-shape-independent",required=True)
    p.add_argument("--hue-independent-shape-independent",required=True)
    p.add_argument("--replicates",type=int,default=2000)
    p.add_argument("--seed",type=int,default=20270101)
    p.add_argument("--output",required=True)
    a=p.parse_args()
    paths={name:getattr(a,flag) for name,flag in [
      ("hue_correlated_shape_correlated","hue_correlated_shape_correlated"),
      ("hue_independent_shape_correlated","hue_independent_shape_correlated"),
      ("hue_correlated_shape_independent","hue_correlated_shape_independent"),
      ("hue_independent_shape_independent","hue_independent_shape_independent")]}
    result=analyze(paths,replicates=a.replicates,seed=a.seed)
    Path(a.output).parent.mkdir(parents=True,exist_ok=True)
    Path(a.output).write_text(json.dumps(result,indent=2,sort_keys=True)+chr(10),encoding="utf-8")
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":
    main()
