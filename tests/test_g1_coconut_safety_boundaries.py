"""G1 regression checks for the Coconut Harvest AI software safety boundary.

These tests exercise software reference logic only; they do not validate a cutter,
boom, reach envelope, orchard operation or any physical safety controller.
"""
import math
import unittest

from coconut_harvest_robot.safety_gate import (
    ActionCandidate,
    SafetyDecision,
    SafetyLimits,
    validate_action,
)


def candidate(**overrides):
    values = dict(
        target_id="bunch-001",
        confidence=0.95,
        clearance_m=0.30,
        speed_mps=0.20,
        force_n=100.0,
        height_m=5.0,
    )
    values.update(overrides)
    return ActionCandidate(**values)


class CoconutG1SafetyBoundaryTests(unittest.TestCase):
    def test_in_range_software_candidate_passes_only_the_software_gate(self):
        unverified = validate_action(candidate())
        self.assertEqual(unverified.decision, SafetyDecision.BLOCK)
        self.assertIn("mechanical reachability is not verified", unverified.reasons)

        verified = validate_action(
            candidate(), SafetyLimits(reachability_verified=True, reachability_evidence_ref="review-record-001")
        )
        self.assertEqual(verified.decision, SafetyDecision.APPROVE)
        self.assertEqual(verified.reasons, ())

    def test_emergency_stop_blocks_candidate(self):
        result = validate_action(candidate(emergency_stop=True))
        self.assertEqual(result.decision, SafetyDecision.BLOCK)
        self.assertIn("emergency stop active", result.reasons)

    def test_person_in_exclusion_zone_blocks_candidate(self):
        result = validate_action(candidate(human_in_exclusion_zone=True))
        self.assertEqual(result.decision, SafetyDecision.BLOCK)
        self.assertIn("human detected in exclusion zone", result.reasons)

    def test_collision_check_failure_blocks_candidate(self):
        result = validate_action(candidate(collision_free=False))
        self.assertEqual(result.decision, SafetyDecision.BLOCK)
        self.assertIn("collision check failed", result.reasons)

    def test_non_finite_or_boolean_measurement_blocks_candidate(self):
        for field, value in (("speed_mps", math.nan), ("force_n", math.inf),
                             ("height_m", True), ("confidence", math.nan)):
            with self.subTest(field=field):
                result = validate_action(candidate(**{field: value}))
                self.assertEqual(result.decision, SafetyDecision.BLOCK)

    def test_invalid_configured_limit_blocks_candidate(self):
        result = validate_action(candidate(), SafetyLimits(max_speed_mps=math.nan))
        self.assertEqual(result.decision, SafetyDecision.BLOCK)


if __name__ == "__main__":
    unittest.main()
