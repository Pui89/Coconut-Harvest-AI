#!/usr/bin/env python3
"""Time-aligned dynamic-hazard verification for DH-arm retreat trajectories.

Simulation-only separate checker. Links are capsules, hazards are spheres.
Each interval is checked at substep midpoints with conservative obstacle
inflation from an upper bound on robot and hazard motion. This is not a
continuous collision proof, dynamics model, or physical safety controller.
"""
from __future__ import annotations
import math
try:
    from .robot_kinematics import _validate, collision_check
except ImportError:
    from robot_kinematics import _validate, collision_check

def _finite(x):
    return not isinstance(x, bool) and isinstance(x, (int, float)) and math.isfinite(float(x))

def _vec3(value, field):
    if not isinstance(value, (list, tuple)) or len(value) != 3 or not all(_finite(x) for x in value):
        raise ValueError(f"{field} must be a finite 3-vector")
    return [float(x) for x in value]

def _robot_motion_bound(joints, q0, q1):
    """Upper bound on displacement of any point on the arm over one substep."""
    bound = 0.0
    for i, joint in enumerate(joints):
        delta = abs(float(q1[i]) - float(q0[i]))
        if joint["type"] == "revolute":
            downstream = sum(math.hypot(float(j["a"]), float(j["d"])) for j in joints[i:])
            bound += delta * downstream
        else:
            bound += delta
    return bound

def verify_dynamic_joint_retreat(
    joints, joint_waypoints, hazard_schedule, *,
    max_joint_step=0.05, uncertainty_margin_m=0.02, max_samples=100000
):
    """Return RETREAT_VERIFIED_SAMPLED or STOP_HOLD for a time-aligned retreat.

    joint_waypoints must contain one configuration per hazard-schedule time
    step (horizon_steps + 1). A hazard active at either interval endpoint is
    treated as active throughout that interval. The checker samples the
    interval midpoint and inflates each hazard by the full per-substep motion
    bound of the robot and hazard, plus the supplied uncertainty margin.
    """
    if not isinstance(joints, list) or not joints or not isinstance(joint_waypoints, (list, tuple)) or len(joint_waypoints) < 2:
        return {"decision": "STOP_HOLD", "verified": False, "reason": "retreat_or_robot_model_missing"}
    _validate(joints)
    if not _finite(max_joint_step) or max_joint_step <= 0 or not _finite(uncertainty_margin_m) or uncertainty_margin_m < 0:
        return {"decision": "STOP_HOLD", "verified": False, "reason": "invalid_verifier_parameters"}
    if isinstance(max_samples, bool) or not isinstance(max_samples, int) or max_samples < 1:
        return {"decision": "STOP_HOLD", "verified": False, "reason": "invalid_sample_budget"}
    if not isinstance(hazard_schedule, dict) or hazard_schedule.get("coordinate_frame") != "world_xyz_m":
        return {"decision": "STOP_HOLD", "verified": False, "reason": "hazard_schedule_missing_or_wrong_frame"}
    horizon = hazard_schedule.get("horizon_steps")
    hazards = hazard_schedule.get("hazards")
    if isinstance(horizon, bool) or not isinstance(horizon, int) or horizon < 1 or not isinstance(hazards, list) or not hazards:
        return {"decision": "STOP_HOLD", "verified": False, "reason": "hazard_schedule_empty_or_invalid"}
    if len(joint_waypoints) != horizon + 1:
        return {"decision": "STOP_HOLD", "verified": False, "reason": "trajectory_horizon_mismatch"}
    normalized = []
    for index, q in enumerate(joint_waypoints):
        if not isinstance(q, (list, tuple)) or len(q) != len(joints) or not all(_finite(v) for v in q):
            return {"decision": "STOP_HOLD", "verified": False, "reason": f"invalid_joint_waypoint_{index}"}
        q = [float(v) for v in q]
        for joint, value in zip(joints, q):
            if value < joint["q_min"] - 1e-9 or value > joint["q_max"] + 1e-9:
                return {"decision": "STOP_HOLD", "verified": False, "reason": "joint_limit_violation"}
        normalized.append(q)
    normalized_hazards = []
    for h_index, hazard in enumerate(hazards):
        if not isinstance(hazard, dict) or not isinstance(hazard.get("samples"), list) or len(hazard["samples"]) < horizon + 1:
            return {"decision": "STOP_HOLD", "verified": False, "reason": f"incomplete_hazard_{h_index}"}
        samples = []
        for s_index, sample in enumerate(hazard["samples"][:horizon + 1]):
            if not isinstance(sample, dict) or not isinstance(sample.get("active"), bool):
                return {"decision": "STOP_HOLD", "verified": False, "reason": f"invalid_hazard_activity_{h_index}_{s_index}"}
            try:
                center = _vec3(sample.get("center_world_xyz_m"), "hazard center")
            except ValueError:
                return {"decision": "STOP_HOLD", "verified": False, "reason": f"invalid_hazard_center_{h_index}_{s_index}"}
            radius = sample.get("radius_m")
            if not _finite(radius) or radius < 0:
                return {"decision": "STOP_HOLD", "verified": False, "reason": f"invalid_hazard_radius_{h_index}_{s_index}"}
            samples.append({"active": sample["active"], "center": center, "radius": float(radius)})
        normalized_hazards.append({"hazard_id": str(hazard.get("hazard_id", h_index)), "samples": samples})
    checked_configurations = 0
    checked_hazard_pairs = 0
    for segment, (start, end) in enumerate(zip(normalized, normalized[1:])):
        max_delta = max(abs(b - a) for a, b in zip(start, end))
        steps = max(1, math.ceil(max_delta / float(max_joint_step)))
        if checked_configurations + steps > max_samples:
            return {"decision": "STOP_HOLD", "verified": False, "reason": "sample_budget_exceeded",
                    "checked_configurations": checked_configurations}
        for substep in range(steps):
            alpha0, alpha1 = substep / steps, (substep + 1) / steps
            alpha_mid = (alpha0 + alpha1) / 2
            q0 = [a + (b - a) * alpha0 for a, b in zip(start, end)]
            q1 = [a + (b - a) * alpha1 for a, b in zip(start, end)]
            q_mid = [a + (b - a) * alpha_mid for a, b in zip(start, end)]
            robot_bound = _robot_motion_bound(joints, q0, q1)
            obstacles = []
            for hazard in normalized_hazards:
                s0, s1 = hazard["samples"][segment], hazard["samples"][segment + 1]
                if not (s0["active"] or s1["active"]):
                    continue
                center = [(s0["center"][i] + s1["center"][i]) / 2 for i in range(3)]
                hazard_motion = math.dist(s0["center"], s1["center"]) / steps
                radius = max(s0["radius"], s1["radius"]) + float(uncertainty_margin_m) + robot_bound + hazard_motion
                obstacles.append({"center_m": center, "radius_m": radius})
            checked_configurations += 1
            checked_hazard_pairs += len(obstacles)
            if obstacles and not collision_check(joints, q_mid, obstacles)["collision_free"]:
                return {"decision": "STOP_HOLD", "verified": False, "reason": "dynamic_robot_link_hazard_intersection",
                        "segment_index": segment, "substep_index": substep,
                        "checked_configurations": checked_configurations,
                        "checked_hazard_pairs": checked_hazard_pairs,
                        "scope": "conservative sampled DH capsule/sphere screen only"}
    return {"decision": "RETREAT_VERIFIED_SAMPLED", "verified": True,
            "checked_configurations": checked_configurations,
            "checked_hazard_pairs": checked_hazard_pairs,
            "scope": "conservative sampled DH capsule/sphere screen only; not continuous proof, dynamics, or physical safety"}
