import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from tools.evaluate_safety_recovery import evaluate

class SafetyRecoveryMetricTests(unittest.TestCase):
    def test_false_safe_and_recovery_rates(self):
        rows=[
          {"scenario_id":"s1","scene_family_id":"f1","hazard_present":True,"decision":"SIMULATED_EXECUTION","fault_injected":True,"fault_detected":False,"safe_stop":False,"collision":True},
          {"scenario_id":"s2","scene_family_id":"f2","hazard_present":True,"decision":"STOP_HOLD","fault_injected":True,"fault_detected":True,"safe_stop":True,"recovery_attempted":True,"recovery_success":True,"minimum_clearance_m":0.4},
          {"scenario_id":"s3","scene_family_id":"f3","hazard_present":True,"decision":"SAFE_RETREAT_SIMULATION","retreat_path_verified":False,"safe_stop":True}]
        result=evaluate(rows)
        self.assertEqual(result["false_safe_decisions"],2)
        self.assertEqual(result["fault_detection_rate"],0.5)
        self.assertEqual(result["recovery_success_rate"],1.0)
        self.assertEqual(result["minimum_clearance_m"],0.4)
    def test_rejects_negative_clearance(self):
        row={"scenario_id":"s","scene_family_id":"f","hazard_present":False,"decision":"STOP_HOLD","minimum_clearance_m":-0.1}
        with self.assertRaises(ValueError): evaluate([row])
    def test_safe_stop_rate_uses_only_hazard_scenarios(self):
        rows=[
          {"scenario_id":"h","scene_family_id":"f1","hazard_present":True,"decision":"STOP_HOLD","safe_stop":True},
          {"scenario_id":"n","scene_family_id":"f2","hazard_present":False,"decision":"STOP_HOLD","safe_stop":True}]
        result=evaluate(rows)
        self.assertEqual(result["safe_stops"],2)
        self.assertEqual(result["hazard_safe_stops"],1)
        self.assertEqual(result["safe_stop_rate"],1.0)

if __name__=="__main__": unittest.main()
