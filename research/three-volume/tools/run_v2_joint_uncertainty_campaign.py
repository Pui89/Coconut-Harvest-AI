#!/usr/bin/env python3
"""Multi-seed correlated-input Monte Carlo validation for C02.

This evaluates numerical coverage under explicitly declared Gaussian input
covariance matrices. It is not a substitute for independent camera/sensor
calibration or field validation.
"""
from __future__ import annotations
import argparse,json,math,statistics
from pathlib import Path
try:
    from .validate_pose_uncertainty import run_monte_carlo
except ImportError:
    from validate_pose_uncertainty import run_monte_carlo

def _wilson(successes,total,z=1.959963984540054):
    if total<=0: return None
    p=successes/total; den=1+z*z/total
    center=(p+z*z/(2*total))/den
    half=z*math.sqrt(p*(1-p)/total+z*z/(4*total*total))/den
    return [max(0.0,center-half),min(1.0,center+half)]

def _covariance(rho):
    names=("u","v","z","fx","fy","cx","cy")
    variances={"u":0.25,"v":0.25,"z":0.0004,"fx":0.04,"fy":0.04,"cx":0.04,"cy":0.04}
    matrix=[[0.0]*7 for _ in range(7)]
    for i,name in enumerate(names): matrix[i][i]=variances[name]
    matrix[0][2]=matrix[2][0]=rho*math.sqrt(variances["u"]*variances["z"])
    return matrix

def run_campaign(seeds=(20270111,20270112,20270113,20270114,20270115),
                 correlations=(-0.5,0.0,0.5),samples=20000):
    seeds=tuple(seeds); correlations=tuple(float(x) for x in correlations)
    if not seeds or len(set(seeds))!=len(seeds) or any(isinstance(s,bool) or not isinstance(s,int) or s<0 for s in seeds):
        raise ValueError("seeds must be unique non-negative integers")
    if not correlations or any(not math.isfinite(r) or abs(r)>=1 for r in correlations):
        raise ValueError("correlations must be finite and strictly between -1 and 1")
    if isinstance(samples,bool) or not isinstance(samples,int) or samples<100:
        raise ValueError("samples must be an integer >=100")
    k={"fx":500.0,"fy":500.0,"cx":320.0,"cy":240.0}
    rows=[]
    for seed in seeds:
        for rho in correlations:
            result=run_monte_carlo(322.0,241.0,4.0,k,input_covariance=_covariance(rho),
                                   samples=samples,seed=seed)
            cov=result["joint_ellipsoid_coverage"]
            n=result["valid_samples"]
            rows.append({"seed":seed,"u_z_correlation":rho,"requested_samples":samples,
              "valid_samples":n,"variance_ratio_xyz":result["empirical_to_analytic_variance_ratio_xyz"],
              "joint_ellipsoid_coverage":cov["coverage"],
              "coverage_95_percent_wilson_95_ci":_wilson(round(cov["coverage"]["95_percent"]*n),n),
              "status":cov["status"]})
    grouped={}
    for rho in correlations:
        selected=[x for x in rows if x["u_z_correlation"]==rho]
        grouped[str(rho)]={"runs":len(selected),"mean_joint_coverage":{
          level:statistics.mean(x["joint_ellipsoid_coverage"][level] for x in selected)
          for level in selected[0]["joint_ellipsoid_coverage"]},
          "per_seed_results":selected}
    return {"experiment":"C02_correlated_input_joint_ellipsoid_multiseed",
      "nominal_projection":{"u_px":322.0,"v_px":241.0,"depth_m":4.0,"intrinsics":k},
      "seeds":list(seeds),"correlations_u_z":list(correlations),"samples_per_seed_correlation":samples,
      "covariance_policy":"diagonal variances u=v=0.25 px^2, z=0.0004 m^2, intrinsics=0.04; only u-z covariance varied at specified Pearson correlation",
      "results_by_correlation":grouped,
      "limitations":["declared Gaussian synthetic input errors only","first-order analytic covariance compared with nonlinear pinhole Monte Carlo",
        "no physical sensor calibration or field error distribution","nominal chi-square coverage is a numerical consistency diagnostic, not calibrated confidence coverage"]}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--samples",type=int,default=20000)
    p.add_argument("--seeds",type=int,nargs="+",default=[20270111,20270112,20270113,20270114,20270115])
    p.add_argument("--output",type=Path,required=True)
    a=p.parse_args(); result=run_campaign(a.seeds,samples=a.samples)
    a.output.parent.mkdir(parents=True,exist_ok=True)
    a.output.write_text(json.dumps(result,indent=2,sort_keys=True)+"\\n",encoding="utf-8")
    print(json.dumps({"seeds":result["seeds"],"correlations":result["correlations_u_z"],
      "runs":sum(x["runs"] for x in result["results_by_correlation"].values())},indent=2))
if __name__=="__main__": main()
