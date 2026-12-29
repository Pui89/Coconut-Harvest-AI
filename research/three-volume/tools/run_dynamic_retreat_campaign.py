#!/usr/bin/env python3
"""Deterministic synthetic dynamic-retreat campaign for a generic DH arm.

The dense reference is a high-resolution temporal sampler, not a formal proof
or an independent physical safety validation. The robot is a generic fixture.
"""
from __future__ import annotations
import argparse, json, math, random
from pathlib import Path
try:
    from .dynamic_robot_retreat import verify_dynamic_joint_retreat
except ImportError:
    from dynamic_robot_retreat import verify_dynamic_joint_retreat

def _independent_planar_origins(joints,q):
    """Independent closed-form FK for the declared two-link planar DH reference fixture."""
    if len(joints)!=2 or len(q)!=2:
        raise ValueError("independent reference supports exactly two joints")
    if any(j["type"]!="revolute" or abs(j["alpha"])>1e-12 or abs(j["d"])>1e-12 for j in joints):
        raise ValueError("independent reference requires planar revolute DH joints with zero alpha and d")
    t1=q[0]+joints[0]["theta_offset"]
    t2=t1+q[1]+joints[1]["theta_offset"]
    x1=joints[0]["a"]*math.cos(t1); y1=joints[0]["a"]*math.sin(t1)
    x2=x1+joints[1]["a"]*math.cos(t2); y2=y1+joints[1]["a"]*math.sin(t2)
    return [[0.0,0.0,0.0],[x1,y1,0.0],[x2,y2,0.0]]

def _dense_reference_collision(joints, waypoints, hazards, horizon, subdivisions=50):
    """Independent closed-form planar FK plus dense temporal collision sampler; not a continuous proof."""
    for segment in range(horizon):
        for substep in range(subdivisions):
            alpha = (substep + 0.5) / subdivisions
            q = [waypoints[segment][j] + (waypoints[segment+1][j]-waypoints[segment][j])*alpha
                 for j in range(len(joints))]
            origins = _independent_planar_origins(joints, q)
            for hazard in hazards:
                s0, s1 = hazard["samples"][segment], hazard["samples"][segment+1]
                if not (s0["active"] or s1["active"]):
                    continue
                center = [s0["center_world_xyz_m"][j] + (s1["center_world_xyz_m"][j]-s0["center_world_xyz_m"][j])*alpha
                          for j in range(3)]
                radius = max(s0["radius_m"], s1["radius_m"])
                for link_index, (a, b) in enumerate(zip(origins, origins[1:])):
                    ab = [b[j]-a[j] for j in range(3)]
                    ac = [center[j]-a[j] for j in range(3)]
                    denom = sum(x*x for x in ab)
                    t = 0.0 if denom == 0 else max(0.0, min(1.0, sum(ab[j]*ac[j] for j in range(3))/denom))
                    closest = [a[j]+t*ab[j] for j in range(3)]
                    distance = math.sqrt(sum((closest[j]-center[j])**2 for j in range(3)))
                    if distance <= joints[link_index]["link_radius_m"] + radius:
                        return True
    return False

def _wilson(successes,total,z=1.96):
    if total<=0: return None
    p=successes/total; den=1+z*z/total
    centre=(p+z*z/(2*total))/den
    half=z*math.sqrt(p*(1-p)/total+z*z/(4*total*total))/den
    return [max(0.0,centre-half),min(1.0,centre+half)]

def run_campaign(count=500, seed=901, *, horizon=10, subdivisions=50):
    if isinstance(count, bool) or not isinstance(count, int) or count < 1:
        raise ValueError("count must be a positive integer")
    if isinstance(seed, bool) or not isinstance(seed, int) or seed < 0:
        raise ValueError("seed must be a non-negative integer")
    joints = [
        {"a":0.60,"d":0.0,"alpha":0.0,"theta_offset":0.0,"q_min":-2.5,"q_max":2.5,"type":"revolute","link_radius_m":0.025},
        {"a":0.40,"d":0.0,"alpha":0.0,"theta_offset":0.0,"q_min":-2.5,"q_max":2.5,"type":"revolute","link_radius_m":0.020},
    ]
    rng = random.Random(seed)
    rows = []
    for index in range(count):
        q_start = [rng.uniform(-1.5,1.5), rng.uniform(-1.5,1.5)]
        q_end = [rng.uniform(-1.5,1.5), rng.uniform(-1.5,1.5)]
        waypoints = [[q_start[j] + (q_end[j]-q_start[j])*step/horizon for j in range(2)]
                     for step in range(horizon+1)]
        hazards = []
        for hazard_index in range(rng.randint(1,3)):
            start = [rng.uniform(-0.8,0.8),rng.uniform(-0.8,0.8),rng.uniform(-0.3,0.3)]
            velocity = [rng.uniform(-0.12,0.12),rng.uniform(-0.12,0.12),rng.uniform(-0.03,0.03)]
            radius = rng.uniform(0.06,0.22)
            samples = [{"active":True,
                        "center_world_xyz_m":[start[j]+velocity[j]*step for j in range(3)],
                        "radius_m":radius} for step in range(horizon+1)]
            hazards.append({"hazard_id":f"H{hazard_index}","samples":samples})
        schedule = {"coordinate_frame":"world_xyz_m","horizon_steps":horizon,"hazards":hazards}
        result = verify_dynamic_joint_retreat(joints, waypoints, schedule,
                                              max_joint_step=0.04, uncertainty_margin_m=0.01)
        reference_collision = _dense_reference_collision(joints, waypoints, hazards, horizon, subdivisions)
        rows.append({"scenario_id":f"dynamic-retreat-{seed}-{index:05d}",
                     "decision":result["decision"],"verified":result["verified"],
                     "dense_reference_collision":reference_collision,
                     "checked_configurations":result.get("checked_configurations",0),
                     "checked_hazard_pairs":result.get("checked_hazard_pairs",0)})
    collision_count = sum(row["dense_reference_collision"] for row in rows)
    verified_count = sum(row["verified"] for row in rows)
    false_safe = sum(row["verified"] and row["dense_reference_collision"] for row in rows)
    conservative_stops = sum((not row["verified"]) and (not row["dense_reference_collision"]) for row in rows)
    return {
        "campaign":"generic_DH_arm_dynamic_sphere_hazards",
        "seed":seed,"scenarios":count,"horizon_steps":horizon,
        "dense_reference_subdivisions_per_interval":subdivisions,
        "dense_reference_samples_per_scenario":horizon*subdivisions,
        "robot_model":{"type":"generic_two_revolute_joint_DH_fixture","link_lengths_m":[0.60,0.40],
                       "link_radii_m":[0.025,0.020]},
        "verifier":{"max_joint_step_rad":0.04,"uncertainty_margin_m":0.01,
                    "method":"midpoint sampling with robot/hazard motion-inflated spheres"},
        "dense_reference_collision_scenarios":collision_count,
        "verified_retreat_scenarios":verified_count,
        "stop_hold_scenarios":count-verified_count,
        "false_safe_count_against_dense_reference":false_safe,
        "conservative_stop_without_dense_reference_collision":conservative_stops,
        "verified_fraction":verified_count/count,
        "verified_fraction_wilson_95":_wilson(verified_count,count),
        "false_safe_rate_wilson_95":_wilson(false_safe,count),
        "reference_collision_rate_wilson_95":_wilson(collision_count,count),
        "total_checked_hazard_pairs":sum(row["checked_hazard_pairs"] for row in rows),
        "limitations":["generic robot fixture, not a coconut-harvester product model",
                       "synthetic spherical hazards and prescribed future occupancy",
                       "dense reference is sampled, not a formal continuous proof",
                       "no dynamics, perception, actuator, stability, or physical safety validation"],
        "scenario_log":rows,
    }

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--count",type=int,default=500)
    ap.add_argument("--seed",type=int,default=901)
    ap.add_argument("--output",type=Path)
    args=ap.parse_args()
    report=run_campaign(args.count,args.seed)
    payload=json.dumps(report,indent=2,sort_keys=True)
    if args.output:
        args.output.parent.mkdir(parents=True,exist_ok=True)
        args.output.write_text(payload+"\n",encoding="utf-8")
    summary=dict(report)
    summary.pop("scenario_log",None)
    print(json.dumps(summary,indent=2,sort_keys=True))

if __name__=="__main__":
    main()
