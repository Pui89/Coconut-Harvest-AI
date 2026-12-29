"""Coconut harvester preliminary boom, hydraulic and stability calculators."""
import math
G=9.80665
def _p(n,x,z=False):
    if not isinstance(x,(int,float)) or not math.isfinite(x) or x<0 or (x==0 and not z): raise ValueError(f"{n} invalid")
    return float(x)
def boom_root_moment_nm(payload_mass_kg,reach_m,boom_mass_kg,boom_cg_distance_m,wind_force_n=0.0,wind_lever_arm_m=0.0):
    mp=_p("payload_mass_kg",payload_mass_kg,True); L=_p("reach_m",reach_m); mb=_p("boom_mass_kg",boom_mass_kg,True); x=_p("boom_cg_distance_m",boom_cg_distance_m,True); Fw=_p("wind_force_n",wind_force_n,True); xw=_p("wind_lever_arm_m",wind_lever_arm_m,True)
    if x>L: raise ValueError("boom_cg_distance_m cannot exceed reach_m")
    return mp*G*L + mb*G*x + Fw*xw
def cantilever_tip_deflection_m(point_load_n,length_m,youngs_modulus_pa,second_moment_area_m4):
    F=_p("point_load_n",point_load_n,True); L=_p("length_m",length_m); E=_p("youngs_modulus_pa",youngs_modulus_pa); I=_p("second_moment_area_m4",second_moment_area_m4)
    return F*L**3/(3*E*I)
def bending_stress_pa(root_moment_nm,section_modulus_m3):
    M=_p("root_moment_nm",root_moment_nm,True); Z=_p("section_modulus_m3",section_modulus_m3)
    return M/Z
def hydraulic_force_n(pressure_pa,piston_area_m2):
    p=_p("pressure_pa",pressure_pa); A=_p("piston_area_m2",piston_area_m2)
    return p*A
def static_stability_factor(restoring_moment_nm,overturning_moment_nm):
    mr=_p("restoring_moment_nm",restoring_moment_nm); mo=_p("overturning_moment_nm",overturning_moment_nm)
    return math.inf if mo==0 else mr/mo
