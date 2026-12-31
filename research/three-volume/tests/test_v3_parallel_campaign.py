import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from run_v3_parallel_campaign import run_campaign

class V3ParallelCampaignTests(unittest.TestCase):
    def test_multiseed_campaign_reports_all_ood_families(self):
        result=run_campaign(seeds=(77,78),scenarios=20)
        self.assertEqual(result["seeds"],[77,78])
        self.assertEqual(len(result["per_seed_results"]),2)
        for run in result["per_seed_results"]:
            self.assertEqual(set(run["out_of_family_motion_sensitivity"]["modes"]),
                {"direction_reversal","stop_go","accelerating"})
            self.assertEqual(run["scenarios"],20)
    def test_rejects_duplicate_seeds(self):
        with self.assertRaises(ValueError): run_campaign(seeds=(1,1),scenarios=20)
if __name__=="__main__": unittest.main()
