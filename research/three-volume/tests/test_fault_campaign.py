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

if __name__=="__main__": unittest.main()
