import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"tools"))
from run_v2_joint_uncertainty_campaign import run_campaign

class JointUncertaintyCampaignTests(unittest.TestCase):
    def test_multiseed_correlated_campaign_is_deterministic_and_complete(self):
        a=run_campaign(seeds=(7,8),correlations=(-0.5,0.0,0.5),samples=500)
        b=run_campaign(seeds=(7,8),correlations=(-0.5,0.0,0.5),samples=500)
        self.assertEqual(a,b)
        self.assertEqual(len(a["results_by_correlation"]),3)
        for group in a["results_by_correlation"].values():
            self.assertEqual(group["runs"],2)
            for row in group["per_seed_results"]:
                self.assertEqual(row["status"],"computed")
                self.assertEqual(row["valid_samples"],500)
                self.assertEqual(len(row["coverage_95_percent_wilson_95_ci"]),2)
    def test_rejects_invalid_correlation_and_duplicate_seeds(self):
        with self.assertRaises(ValueError): run_campaign(seeds=(1,1),samples=100)
        with self.assertRaises(ValueError): run_campaign(seeds=(1,),correlations=(1.0,),samples=100)
if __name__=="__main__": unittest.main()
