import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.run_grid_safety_campaign import run_campaign
from tools.evaluate_safety_recovery import evaluate

class GridSafetyCampaignTests(unittest.TestCase):
    def test_campaign_deterministic_and_fail_closed(self):
        a=run_campaign(40,91); b=run_campaign(40,91)
        self.assertEqual(a,b)
        self.assertTrue(all(r["simulation_only"] and not r["actuator_commands_emitted"] for r in a))
        self.assertTrue(all(r["decision"] in ("STOP_HOLD","PATH_VERIFIED_SIMULATION") for r in a))
        self.assertTrue(all(r["path_clear_after_update"] for r in a))
    def test_metrics_have_no_false_safe_or_grid_collision(self):
        rows=run_campaign(60,20261228)
        result=evaluate(rows)
        self.assertEqual(result["false_safe_decisions"],0)
        self.assertEqual(result["collisions"],0)
        self.assertGreater(result["faults_injected"],0)
        self.assertEqual(result["fault_detection_rate"],1.0)

if __name__=="__main__": unittest.main()
