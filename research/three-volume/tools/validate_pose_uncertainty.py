#!/usr/bin/env python3
"""Seeded Monte Carlo check of first-order pinhole pose covariance.

This compares the analytic covariance to samples from the declared independent
Gaussian input-error model. It is a numerical consistency check, not sensor
calibration or evidence that real sensor errors are Gaussian/independent.
"""
from __future__ import annotations
import argparse, json, math, random
try:
    from .pose_uncertainty import propagate_pixel_depth_covariance
except ImportError:
    from pose_uncertainty import propagate_pixel_depth_covariance

def _normal(rng):
    # Box-Muller; deterministic for a fixed Python random implementation/seed.
    u1=max(1e-15,rng.random()); u2=rng.random()
    return math.sqrt(-2.0*math.log(u1))*math.cos(2.0*math.pi*u2)

def _project(u,v,z,k):
    return [(u-k["cx"])*z/k["fx"],(v-k["cy"])*z/k["fy"],z]

def _covariance(rows):
    n=len(rows); means=[sum(r[j] for r in rows)/n for j in range(3)]
    return [[sum((r[i]-means[i])*(r[j]-means[j]) for r in rows)/(n-1) for j in range(3)] for i in range(3)]

def run_monte_carlo(u,v,z,intrinsics,input_variances,*,samples=10000,seed=20261229):
    if isinstance(samples,bool) or not isinstance(samples,int) or samples<100:
        raise ValueError("samples must be an integer >= 100")
    if isinstance(seed,bool) or not isinstance(seed,int) or seed<0:
        raise ValueError("seed must be a non-negative integer")
    analytic=propagate_pixel_depth_covariance(u,v,z,intrinsics,input_variances)
    names=("u","v","z","fx","fy","cx","cy")
    nominal=dict(zip(names,(u,v,z,intrinsics["fx"],intrinsics["fy"],intrinsics["cx"],intrinsics["cy"])))
    rng=random.Random(seed); points=[]
    for _ in range(samples):
        draw={}
        for name in names:
            sd=math.sqrt(float(input_variances[name]))
            draw[name]=nominal[name]+sd*_normal(rng)
        if draw["z"]<=0 or draw["fx"]<=0 or draw["fy"]<=0:
            continue
        k={"fx":draw["fx"],"fy":draw["fy"],"cx":draw["cx"],"cy":draw["cy"]}
        points.append(_project(draw["u"],draw["v"],draw["z"],k))
    if len(points)<100:
        raise ValueError("too few valid Monte Carlo draws")
    empirical=_covariance(points); predicted=analytic["covariance_m2"]
    ratios=[]
    for i in range(3):
        p=predicted[i][i]; e=empirical[i][i]
        ratios.append(None if p<=0 else e/p)
    return {"method":"seeded_independent_gaussian_input_monte_carlo",
      "seed":seed,"requested_samples":samples,"valid_samples":len(points),
      "analytic_covariance_m2":predicted,"empirical_covariance_m2":empirical,
      "empirical_to_analytic_variance_ratio_xyz":ratios,
      "limitations":"Numerical consistency under the assumed independent Gaussian pinhole input model only; no real sensor calibration, correlated errors, distortion, segmentation, occlusion, or non-Gaussian validation."}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--samples",type=int,default=10000); p.add_argument("--seed",type=int,default=20261229)
    p.add_argument("--output",required=True)
    a=p.parse_args()
    k={"fx":500.0,"fy":500.0,"cx":320.0,"cy":240.0}
    variances={"u":0.25,"v":0.25,"z":0.0004,"fx":0.04,"fy":0.04,"cx":0.04,"cy":0.04}
    result=run_monte_carlo(320.0,240.0,4.0,k,variances,samples=a.samples,seed=a.seed)
    with open(a.output,"w",encoding="utf-8") as f: json.dump(result,f,indent=2,sort_keys=True); f.write("\\n")
    print(json.dumps({k:v for k,v in result.items() if k not in ("analytic_covariance_m2","empirical_covariance_m2")},indent=2))
if __name__=="__main__": main()
