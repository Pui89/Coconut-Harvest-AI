#!/usr/bin/env python3
"""First-order cantilever/stability sensitivity only; not a released engineering design."""
from __future__ import annotations
import argparse,csv,json
from pathlib import Path
def evaluate(length_m=20.0,outer_m=.25,wall_m=.01,density=7850.0,E=200e9,
             tip_mass_kg=50.0,base_mass_kg=800.0,outrigger_halfspan_m=2.0,safety_factor=1.5):
 if not(length_m>0 and outer_m>2*wall_m>0 and E>0 and safety_factor>1):raise ValueError("invalid assumptions")
 inner=outer_m-2*wall_m;area=outer_m**2-inner**2;I=(outer_m**4-inner**4)/12
 boom_mass=area*density*length_m;w=area*density*9.81;tip=tip_mass_kg*9.81
 M=w*length_m**2/2+tip*length_m
 stress=M*(outer_m/2)/I
 dself=w*length_m**4/(8*E*I);dtip=tip*length_m**3/(3*E*I)
 restore=base_mass_kg*9.81*outrigger_halfspan_m;ratio=restore/M
 return {"assumptions":{"model":"uniform square hollow cantilever; fixed root; no telescopic overlap/joint flexibility",
  "length_m":length_m,"outer_m":outer_m,"wall_m":wall_m,"density_kg_m3":density,"young_modulus_pa":E,
  "tip_mass_kg":tip_mass_kg,"base_mass_kg":base_mass_kg,"outrigger_halfspan_m":outrigger_halfspan_m,
  "overturning_safety_factor_target":safety_factor},
  "derived":{"area_m2":area,"second_moment_m4":I,"boom_mass_kg":boom_mass,
  "base_root_bending_moment_Nm":M,"nominal_bending_stress_MPa":stress/1e6,
  "elastic_tip_deflection_m_linear_superposition":dself+dtip,"self_weight_deflection_m":dself,
  "tip_load_deflection_m":dtip,"restoring_moment_Nm":restore,"overturning_moment_Nm":M,
  "overturning_ratio_restoring_to_overturning":ratio,"required_restoring_moment_Nm":M*safety_factor},
  "gate":"FAIL_SCREENING_ONLY" if restore<M*safety_factor else "SCREENING_PASS_NOT_DESIGN_APPROVAL",
  "warning":"Illustrative static sensitivity only; no rating, certification, wind/dynamic/fatigue/buckling/soil/joint verification."}
def sweep(path):
 rows=[]
 for L in (10,15,20):
  for side,wall in ((.25,.01),(.4,.02),(.6,.03)):
   r=evaluate(length_m=L,outer_m=side,wall_m=wall);d=r["derived"]
   rows.append({"length_m":L,"section_outer_m":side,"wall_m":wall,"boom_mass_kg":round(d["boom_mass_kg"],2),
    "deflection_m":round(d["elastic_tip_deflection_m_linear_superposition"],3),"stress_MPa":round(d["nominal_bending_stress_MPa"],2),
    "overturning_ratio":round(d["overturning_ratio_restoring_to_overturning"],4),"gate":r["gate"]})
 path=Path(path);path.parent.mkdir(parents=True,exist_ok=True)
 with path.open("w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
 return rows
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("--output",default="mechanical_sensitivity.csv")
 p.add_argument("--length",type=float,default=20);p.add_argument("--section",type=float,default=.25);p.add_argument("--wall",type=float,default=.01)
 a=p.parse_args();r=evaluate(length_m=a.length,outer_m=a.section,wall_m=a.wall);rows=sweep(a.output)
 print(json.dumps({"single_case":r,"sweep_rows":len(rows)},indent=2));return 0
if __name__=="__main__":raise SystemExit(main())
