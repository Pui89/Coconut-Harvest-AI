#!/usr/bin/env python3
"""Fail-closed simulation decision gate. Never emits actuator commands."""
from __future__ import annotations

REQUIRED = ("timestamp_valid", "localization_valid", "calibration_valid", "communications_valid", "base_stable", "path_clear", "exclusion_zone_clear", "target_uncertainty_acceptable", "collection_system_ready")

def assess(state):
    if not isinstance(state, dict):
        return {"decision": "STOP_HOLD", "reason": "invalid_state_type", "simulation_only": True}
    missing = [key for key in REQUIRED if key not in state]
    if missing:
        return {"decision": "STOP_HOLD", "reason": "missing_inputs:" + ",".join(missing), "simulation_only": True}
    invalid = [key for key in REQUIRED if not isinstance(state[key], bool)]
    if invalid:
        return {"decision": "STOP_HOLD", "reason": "non_boolean_inputs:" + ",".join(invalid), "simulation_only": True}
    failed = [key for key in REQUIRED if state[key] is not True]
    if failed:
        return {"decision": "STOP_HOLD", "reason": "failed_preconditions:" + ",".join(failed), "simulation_only": True}
    return {"decision": "REVIEW_REQUIRED", "reason": "all_simulated_preconditions_passed; human supervised review still required", "simulation_only": True}

def recovery_transition(event, retreat_path_verified=False):
    if event in {"sensor_fault", "stale_state", "localization_jump", "obstacle", "communications_loss", "emergency_stop", "unknown_event"}:
        return "STOP_HOLD"
    if event == "retreat_requested":
        return "SAFE_RETREAT_SIMULATION" if retreat_path_verified is True else "STOP_HOLD"
    if event == "reset_requested":
        return "SUPERVISED_RESET_REQUIRED"
    return "STOP_HOLD"
