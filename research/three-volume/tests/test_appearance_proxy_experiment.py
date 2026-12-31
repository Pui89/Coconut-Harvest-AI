import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from tools.appearance_proxy_experiment import generate,run,CLASSES

class AppearanceProxyTests(unittest.TestCase):
    def test_family_split_and_determinism(self):
        self.assertEqual(generate(400,7),generate(400,7))
        self.assertEqual({r["split"] for r in generate(400,7)},{"train","validation","test"})
        self.assertEqual({r["label"] for r in generate(400,7)},set(CLASSES))
    def test_train_and_test_evaluation(self):
        result=run(1200,31)
        self.assertGreater(result["train_records"],0)
        self.assertGreater(result["test_records"],0)
        self.assertTrue(0<=result["macro_f1"]<=1)
        self.assertIn("synthetic numeric RGB",result["evidence_scope"])

if __name__=="__main__": unittest.main()
