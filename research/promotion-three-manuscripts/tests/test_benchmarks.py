import importlib.util
import json
import pathlib
import unittest

BASE = pathlib.Path(__file__).resolve().parents[1]

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module

class ReferenceRobotTests(unittest.TestCase):
    def test_reference_arm_conservative_outcomes(self):
        module = load_module("reference_robot_benchmark", BASE / "tools" / "run_reference_robot_benchmark.py")
        model = json.loads((BASE / "REFERENCE_ROBOT_BENCHMARK_MODEL_20270102.json").read_text(encoding="utf-8"))
        result = module.run(model)
        self.assertEqual(result["target_count"], 100)
        self.assertEqual(result["status_counts"], {"reachable": 59, "unreachable": 0, "unknown": 41})
        self.assertEqual(result["workspace_sample"]["sampled_configurations"], 392)
        self.assertEqual(result["workspace_sample"]["collision_free_configurations"], 390)

class DynamicHazardTests(unittest.TestCase):
    def test_validation_selected_radius_and_held_out_results(self):
        module = load_module("dynamic_hazard_prediction_benchmark", BASE / "tools" / "run_dynamic_hazard_prediction_benchmark.py")
        rows = module.scenario_rows()
        validation = [row for row in rows if row["family_index"] < 10]
        test = [row for row in rows if row["family_index"] >= 10]
        summaries = {radius: module.summarize(module.evaluate(validation, radius)) for radius in (0, 1, 2, 3)}
        selected = min(
            (summaries[radius]["predicted"]["actual_collisions"],
             summaries[radius]["predicted"]["mean_path_length"], radius)
            for radius in (0, 1, 2, 3)
        )[2]
        self.assertEqual(selected, 2)
        result = module.summarize(module.evaluate(test, selected))
        self.assertEqual(len(test), 160)
        self.assertEqual(result["static"]["actual_collisions"], 88)
        self.assertEqual(result["predicted"]["actual_collisions"], 0)
        self.assertEqual(result["oracle"]["actual_collisions"], 0)
        self.assertEqual(result["predicted"]["mean_path_length"], 22.0)

if __name__ == "__main__":
    unittest.main()
