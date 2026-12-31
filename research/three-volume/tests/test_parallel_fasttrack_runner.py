"""Contract tests for the six-campaign parallel fast-track orchestrator.

These tests stub campaign modules: they validate dispatch and configuration
without running scientific campaigns or consuming meaningful CPU time.
"""
from __future__ import annotations

import importlib.util
import json
import sys
import types
import tempfile
import unittest
from argparse import Namespace
from pathlib import Path
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / "tools" / "run_all_three_volumes_parallel.py"
SPEC = importlib.util.spec_from_file_location("pui89_parallel_runner", SCRIPT)
RUNNER = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(RUNNER)


class ParallelRunnerContractTests(unittest.TestCase):
    def test_build_jobs_has_six_stable_campaigns_and_seed_offsets(self):
        args = Namespace(seed=100, v1_families=30, v2_families=40,
                         v3_scenarios=50)
        jobs = RUNNER.build_jobs(args)
        self.assertEqual(
            [j["name"] for j in jobs],
            ["C01_appearance", "C02_depth_nominal", "C02_depth_stress",
             "C03_dynamic_planners", "C03_dynamic_retreat",
             "C03_compound_faults"],
        )
        self.assertEqual([j["seed"] for j in jobs], [100, 110, 111, 120, 121, 122])
        self.assertEqual([j["families"] for j in jobs[:3]], [30, 40, 40])
        self.assertEqual([j["scenarios"] for j in jobs[3:]], [50, 50, 50])
        self.assertEqual(jobs[-1]["max_faults"], 4)

    def _stub_module(self, name, function_name, return_value, calls):
        module = types.ModuleType(name)

        def fake(**kwargs):
            calls.append((name, kwargs))
            return return_value

        setattr(module, function_name, fake)
        return module

    def test_dispatch_contract_for_all_six_campaigns(self):
        calls = []
        modules = {
            "run_v1_3d_benchmark": self._stub_module(
                "run_v1_3d_benchmark", "run", {"campaign": "c01"}, calls),
            "run_v2_depth_stress": self._stub_module(
                "run_v2_depth_stress", "run", {"campaign": "c02"}, calls),
            "run_v3_planner_comparison": self._stub_module(
                "run_v3_planner_comparison", "run", {"campaign": "c03p"}, calls),
            "run_dynamic_retreat_campaign": self._stub_module(
                "run_dynamic_retreat_campaign", "run_campaign",
                {"campaign": "c03r"}, calls),
        }

        compound = types.ModuleType("run_compound_fault_campaign")

        def compound_run(**kwargs):
            calls.append(("run_compound_fault_campaign", kwargs))
            return [{"row": 1}], {"summary": "c03f"}

        compound.run = compound_run
        modules["run_compound_fault_campaign"] = compound

        jobs = [
            {"name": "C01_appearance", "seed": 1, "families": 30},
            {"name": "C02_depth_nominal", "seed": 2, "families": 31},
            {"name": "C02_depth_stress", "seed": 3, "families": 32},
            {"name": "C03_dynamic_planners", "seed": 4, "scenarios": 20},
            {"name": "C03_dynamic_retreat", "seed": 5, "scenarios": 21},
            {"name": "C03_compound_faults", "seed": 6, "scenarios": 22,
             "max_faults": 4},
        ]
        with patch.dict(sys.modules, modules):
            results = [RUNNER._run_job(job) for job in jobs]

        self.assertEqual([r["campaign"] for r in results[:5]],
                         ["c01", "c02", "c02", "c03p", "c03r"])
        self.assertEqual(results[5], {"summary": {"summary": "c03f"},
                                      "scenario_log": [{"row": 1}]})
        self.assertEqual(len(calls), 6)
        self.assertEqual(calls[1][1],
                         {"families": 31, "seed": 2,
                          "depth_sigma_m": 0.005, "dropout": 0.05})
        self.assertEqual(calls[2][1],
                         {"families": 32, "seed": 3,
                          "depth_sigma_m": 0.020, "dropout": 0.25})
        self.assertEqual(calls[5][1],
                         {"count": 22, "seed": 6, "max_faults": 4})

    def test_atomic_json_writer_replaces_file_with_valid_json(self):
        with tempfile.TemporaryDirectory() as directory:
            target = Path(directory) / "evidence.json"
            target.write_text("{\"old\": true}\\n", encoding="utf-8")
            RUNNER._atomic_write_json(target, {"new": [1, 2, 3]})
            self.assertEqual(json.loads(target.read_text(encoding="utf-8")),
                             {"new": [1, 2, 3]})
            self.assertFalse(target.with_name(target.name + ".tmp").exists())

    def test_unknown_campaign_fails_closed(self):
        with self.assertRaisesRegex(ValueError, "Unknown campaign"):
            RUNNER._run_job({"name": "UNREGISTERED", "seed": 1})


if __name__ == "__main__":
    unittest.main()
