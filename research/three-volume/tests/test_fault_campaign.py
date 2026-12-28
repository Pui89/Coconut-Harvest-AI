import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.fault_campaign import generate_campaign

class FaultCampaignTests(unittest.TestCase):
    def test_deterministic_fault_events(self):
        a=generate_campaign(30,77); b=generate_campaign(30,77)
        self.assertEqual(a,b)
        self.assertTrue(all(x["simulation_only"] and not x["actuator_commands_emitted"] for x in a))
    def test_known_faults_fail_closed(self):
        rows=generate_campaign(7,1)
        self.assertTrue(all(x["decision"]=="STOP_HOLD" for x in rows))
    def test_retreat_is_not_counted_as_fault_injection(self):
        retreat=generate_campaign(8,1)[7]
        self.assertFalse(retreat["fault_injected"])
        self.assertTrue(retreat["recovery_attempted"])
        if retreat["retreat_path_verified"]:
            self.assertEqual(retreat["decision"],"SAFE_RETREAT_SIMULATION")
        else:
            self.assertEqual(retreat["decision"],"STOP_HOLD")

if __name__=="__main__": unittest.main()
