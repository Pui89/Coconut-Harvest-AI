import sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.cluster_bootstrap_metrics import family_cluster_bootstrap

class ClusterBootstrapTests(unittest.TestCase):
    def fixture(self):
        records=[]; predictions=[]
        for fam in range(4):
            for i,label in enumerate(("green","yellow")):
                sid=f"s{fam}-{i}"
                records.append({"scene_id":sid,"scene_family_id":f"family-{fam}"})
                predictions.append({"scene_id":sid,"ground_truth":label,"prediction":label if fam%2==0 else None})
        return predictions,records

    def test_deterministic_family_cluster_bootstrap(self):
        p,r=self.fixture()
        a=family_cluster_bootstrap(p,r,classes=["green","yellow"],replicates=500,seed=7)
        b=family_cluster_bootstrap(p,r,classes=["green","yellow"],replicates=500,seed=7)
        self.assertEqual(a,b)
        self.assertEqual(a["independent_scene_families"],4)
        self.assertEqual(a["prediction_records"],8)
        self.assertEqual(a["point_estimates"]["coverage"],0.5)
        for interval in a["intervals_95_percent"].values():
            self.assertGreaterEqual(interval["lower_2_5"],0.0)
            self.assertLessEqual(interval["upper_97_5"],1.0)

    def test_missing_family_mapping_rejected(self):
        with self.assertRaises(ValueError):
            family_cluster_bootstrap([{"scene_id":"missing","ground_truth":"green","prediction":"green"}],[],classes=["green"])

    def test_single_family_rejected(self):
        p,r=self.fixture()
        r=[dict(x,scene_family_id="only") for x in r]
        with self.assertRaises(ValueError): family_cluster_bootstrap(p,r,classes=["green","yellow"])

    def test_abstentions_reduce_coverage_and_all_sample_accuracy(self):
        p,r=self.fixture()
        m=family_cluster_bootstrap(p,r,classes=["green","yellow"],replicates=100,seed=1)["point_estimates"]
        self.assertEqual(m["coverage"],0.5)
        self.assertEqual(m["accuracy_all"],0.5)

if __name__=="__main__": unittest.main()
