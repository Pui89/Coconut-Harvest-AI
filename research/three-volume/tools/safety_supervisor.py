#!/usr/bin/env python3
"""Fail-closed simulation decision gate. Never emits actuator commands."""
from __future__ import annotations
import math

REQUIRED = ("timestamp_valid", "localization_valid", "calibration_valid",
    "communications_valid", "base_stable", "path_clear", "exclusion_zone_clear",
    "target_uncertainty_acceptable", "collection_system_ready")

def assess(state):
    """Legacy boolean-only gate retained for compatibility; output is review-only."""
    if not isinstance(state, dict):
        return {"decision":"STOP_HOLD","reason":"invalid_state_type","simulation_only":True}
    missing=[key for key in REQUIRED if key not in state]
    if missing:
        return {"decision":"STOP_HOLD","reason":"missing_inputs:"+",".join(missing),"simulation_only":True}
    invalid=[key for key in REQUIRED if not isinstance(state[key],bool)]
    if invalid:
        return {"decision":"STOP_HOLD","reason":"non_boolean_inputs:"+",".join(invalid),"simulation_only":True}
    failed=[key for key in REQUIRED if state[key] is not True]
    if failed:
        return {"decision":"STOP_HOLD","reason":"failed_preconditions:"+",".join(failed),"simulation_only":True}
    return {"decision":"REVIEW_REQUIRED","reason":"all_boolean_preconditions_passed; timestamp freshness and independent safety verification still required","simulation_only":True}

def assess_timestamped(state, now_s):
    """Strict gate requiring finite timestamp age and all boolean preconditions."""
    if isinstance(now_s,bool) or not isinstance(now_s,(int,float)) or not math.isfinite(float(now_s)):
        return {"decision":"STOP_HOLD","reason":"invalid_current_time","simulation_only":True}
    if not isinstance(state,dict):
        return {"decision":"STOP_HOLD","reason":"invalid_state_type","simulation_only":True}
    missing=[k for k in REQUIRED+("state_timestamp_s","max_state_age_s") if k not in state]
    if missing:
        return {"decision":"STOP_HOLD","reason":"missing_inputs:"+",".join(missing),"simulation_only":True}
    invalid=[k for k in REQUIRED if not isinstance(state[k],bool)]
    if invalid:
        return {"decision":"STOP_HOLD","reason":"non_boolean_inputs:"+",".join(invalid),"simulation_only":True}
    numeric=[]
    for key in ("state_timestamp_s","max_state_age_s"):
        value=state[key]
        if isinstance(value,bool) or not isinstance(value,(int,float)) or not math.isfinite(float(value)):
            return {"decision":"STOP_HOLD","reason":"invalid_numeric_input:"+key,"simulation_only":True}
        numeric.append(float(value))
    timestamp,max_age=numeric
    if max_age<=0 or timestamp>float(now_s):
        return {"decision":"STOP_HOLD","reason":"invalid_timestamp_or_age_limit","simulation_only":True}
    age=float(now_s)-timestamp
    if age>max_age:
        return {"decision":"STOP_HOLD","reason":"stale_state","state_age_s":age,"simulation_only":True}
    failed=[k for k in REQUIRED if state[k] is not True]
    if failed:
        return {"decision":"STOP_HOLD","reason":"failed_preconditions:"+",".join(failed),"simulation_only":True}
    return {"decision":"REVIEW_REQUIRED","reason":"preconditions_and_freshness_passed; independent verification and supervised authorization still required","state_age_s":age,"simulation_only":True}

def recovery_transition(event, retreat_path_verified=False):
    if event in {"sensor_fault","stale_state","localization_jump","obstacle","communications_loss","emergency_stop","unknown_event"}:
        return "STOP_HOLD"
    if event=="retreat_requested":
        return "SAFE_RETREAT_SIMULATION" if retreat_path_verified is True else "STOP_HOLD"
    if event=="reset_requested":
        return "SUPERVISED_RESET_REQUIRED"
    return "STOP_HOLD"
