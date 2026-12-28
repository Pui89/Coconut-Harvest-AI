import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.compound_fault_campaign import run_compound_campaign
from tools.safety_supervisor import REQUIRED,assess_timestamped

class CompoundFaultCampaignTests(unittest.TestCase):
    def test_compound_faults_are_deterministic_and_fail_closed(self):
        a=run_compound_campaign(150,seed=33,max_faults=4)
        self.assertEqual(a,run_compound_campaign(150,seed=33,max_faults=4))
        self.assertTrue(all(r["fail_closed"] and r["decision"]=="STOP_HOLD" for r in a))
        self.assertTrue(all(r["simulation_only"] and not r["actuator_commands_emitted"] for r in a))
        self.assertGreater(max(r["fault_count"] for r in a),1)

    def test_nominal_state_is_review_only_not_authorized(self):
        s={k:True for k in REQUIRED}; s.update({"state_timestamp_s":100.0,"max_state_age_s":2.0})
        self.assertEqual(assess_timestamped(s,101.0)["decision"],"REVIEW_REQUIRED")

    def test_invalid_configuration_rejected(self):
        with self.assertRaises(ValueError): run_compound_campaign(0)
        with self.assertRaises(ValueError): run_compound_campaign(10,max_faults=99)

if __name__=="__main__": unittest.main()
