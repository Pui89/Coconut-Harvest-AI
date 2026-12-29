import sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]; sys.path.insert(0,str(ROOT/"tools"))
from run_compound_fault_campaign import run
class CompoundFaultRunnerTests(unittest.TestCase):
 def test_campaign_retains_deterministic_fail_closed_metrics(self):
  rows,summary=run(80,seed=19,max_faults=4)
  self.assertEqual(len(rows),80); self.assertEqual(summary["scenarios"],80)
  self.assertEqual(summary["false_safe_scenarios"],0)
  self.assertEqual(summary["fail_closed_rate"],1.0)
  self.assertFalse(summary["actuator_commands_emitted"])
  self.assertIn("false_safe_rate_wilson_95",summary)
 def test_invalid_count_rejected(self):
  with self.assertRaises(ValueError): run(0)
if __name__=="__main__": unittest.main()
