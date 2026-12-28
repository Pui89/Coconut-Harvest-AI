import json
import tempfile
import unittest
from pathlib import Path
from generate_scene_records import generate
from audit_dataset_splits import audit
from evaluate_classification import evaluate
from safety_supervisor import assess, recovery_transition, REQUIRED
from synthetic_truth import normalize_record
from evaluate_3d_reachability import evaluate_localization, evaluate_reachability
from evaluate_safety_runs import evaluate as evaluate_safety

class ResearchToolsTests(unittest.TestCase):
    def test_generator_is_deterministic(self):
        self.assertEqual(generate(30, 17), generate(30, 17))

    def test_generated_record_is_accepted_as_simulator_truth(self):
        normalized = normalize_record(generate(1, 31)[0])
        self.assertEqual(normalized["source_type"], "simulator")

    def test_family_never_crosses_splits(self):
        records = generate(100, 19)
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "records.jsonl"
            path.write_text("".join(json.dumps(r, sort_keys=True, separators=(",", ":")) + "\n" for r in records), encoding="utf-8")
            report = audit(path)
        self.assertTrue(report["passed"], report["errors"])

    def test_evaluator_reports_abstention_and_metrics(self):
        result = evaluate([{"ground_truth":"yellow","prediction":"yellow"},{"ground_truth":"yellow","prediction":None}])
        self.assertEqual(result["evaluated"], 1)
        self.assertEqual(result["abstained"], 1)
        self.assertAlmostEqual(result["coverage"], 0.5)

    def test_3d_localization_metrics(self):
        result = evaluate_localization([{"truth_xyz_m":[0,0,0],"prediction_xyz_m":[3,4,0]}])
        self.assertAlmostEqual(result["mean_euclidean_error_m"], 5.0)

    def test_reachability_false_safe_is_counted(self):
        result = evaluate_reachability([{"truth":"unknown","prediction":"reachable"}])
        self.assertEqual(result["false_safe_count"], 1)

    def test_safety_false_safe_is_counted(self):
        result = evaluate_safety([{"hazard_present":True,"decision":"SIMULATED_EXECUTION"}])
        self.assertEqual(result["false_safe_count"], 1)

    def test_missing_safety_input_fails_closed(self):
        result = assess({})
        self.assertEqual(result["decision"], "STOP_HOLD")

    def test_failed_safety_input_fails_closed(self):
        state = {key: True for key in REQUIRED}
        state["path_clear"] = False
        self.assertEqual(assess(state)["decision"], "STOP_HOLD")

    def test_all_preconditions_still_require_review(self):
        state = {key: True for key in REQUIRED}
        self.assertEqual(assess(state)["decision"], "REVIEW_REQUIRED")

    def test_retreat_requires_verified_safe_path(self):
        self.assertEqual(recovery_transition("retreat_requested"), "STOP_HOLD")
        self.assertEqual(recovery_transition("retreat_requested", True), "SAFE_RETREAT_SIMULATION")

if __name__ == "__main__":
    unittest.main()
