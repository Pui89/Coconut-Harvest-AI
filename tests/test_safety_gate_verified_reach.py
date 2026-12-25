"""Regression tests for the fail-closed 0–20 m product envelope."""
from coconut_harvest_robot.safety_gate import (
    ActionCandidate, SafetyDecision, SafetyLimits, validate_action,
)


def candidate(**overrides):
    values = dict(
        target_id="bunch-001", confidence=0.95, clearance_m=0.5,
        speed_mps=0.2, force_n=100.0, height_m=10.0,
    )
    values.update(overrides)
    return ActionCandidate(**values)


def test_default_limits_do_not_authorise_unverified_mechanical_reach():
    result = validate_action(candidate())
    assert result.decision is SafetyDecision.BLOCK
    assert "mechanical reachability is not verified" in result.reasons


def test_verified_reach_can_only_be_configured_within_twenty_metre_scope():
    limits = SafetyLimits(reachability_verified=True, reachability_evidence_ref="review-record-001", max_workspace_height_m=20.0)
    result = validate_action(candidate(height_m=20.0), limits)
    assert result.decision is SafetyDecision.APPROVE


def test_height_above_product_scope_is_blocked_even_if_limit_is_misconfigured():
    limits = SafetyLimits(reachability_verified=True, reachability_evidence_ref="review-record-001", max_workspace_height_m=20.1)
    result = validate_action(candidate(height_m=20.0), limits)
    assert result.decision is SafetyDecision.BLOCK


def test_target_above_configured_verified_workspace_is_blocked():
    limits = SafetyLimits(reachability_verified=True, reachability_evidence_ref="review-record-001", max_workspace_height_m=12.0)
    result = validate_action(candidate(height_m=12.01), limits)
    assert result.decision is SafetyDecision.BLOCK


def test_malformed_safety_flags_fail_closed():
    result = validate_action(candidate(emergency_stop="false"))
    assert result.decision is SafetyDecision.BLOCK
    assert "safety state flags are invalid" in result.reasons


def test_missing_action_or_limits_fail_closed():
    assert validate_action(None).decision is SafetyDecision.BLOCK
    assert validate_action(candidate(), None).decision is SafetyDecision.BLOCK


def test_verified_flag_without_evidence_reference_still_blocks():
    limits = SafetyLimits(reachability_verified=True, max_workspace_height_m=20.0)
    result = validate_action(candidate(height_m=10.0), limits)
    assert result.decision is SafetyDecision.BLOCK
    assert "mechanical reachability evidence reference is missing" in result.reasons
