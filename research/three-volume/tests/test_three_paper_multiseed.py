import sys
import tempfile
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from run_three_paper_multiseed import run, write_outputs

class ThreePaperMultiSeedTests(unittest.TestCase):
    def test_two_seed_replay_contract_and_generated_artifacts(self):
        result=run([31,32],c01_families=30,c02_families=30,c03_scenarios=20,c03_geometry_scenarios=2)
        self.assertEqual(result["seeds"],[31,32])
        self.assertEqual(result["between_seed_summary"]["C01.end_to_end_macro_f1"]["n"],2)
        self.assertIn("C02_nominal.precision_delta",result["between_seed_summary"])
        self.assertIn("C03.geometry_false_safe_rate",result["between_seed_summary"])
        self.assertIn("C03.acceleration_horizon_error_m",result["between_seed_summary"])
        self.assertIn("C03_motion",result["per_seed"][0])
        with tempfile.TemporaryDirectory() as tmp:
            write_outputs(result,tmp)
            for name in ("multi_seed_results.json","MULTI_SEED_RESULTS_APPENDIX.md",
                         "figure_C01_multiseed.svg","figure_C02_multiseed.svg","figure_C03_multiseed.svg",
                         "figure_C03_motion_multiseed.svg","seed_31_full_results.json","seed_32_full_results.json"):
                self.assertTrue((Path(tmp)/name).is_file(),name)
            import json
            saved=json.loads((Path(tmp)/"multi_seed_results.json").read_text(encoding="utf-8"))
            self.assertEqual(saved["seeds"],[31,32])

    def test_duplicate_seeds_rejected(self):
        with self.assertRaises(ValueError):
            run([1,1],c01_families=30,c02_families=30,c03_scenarios=20)

if __name__=="__main__":
    unittest.main()
