import json,sys,tempfile,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT.parent.parent))
from tools.generate_scene_records import generate
from tools.render_procedural_scenes import render_jsonl
from tools.train_synthetic_appearance import run

class SyntheticAppearancePipelineTests(unittest.TestCase):
    def test_render_train_heldout_evaluate_pipeline(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp); records=root/"records.jsonl"; rendered=root/"rendered"; out=root/"out"
            rows=generate(400,20261228)
            records.write_text("".join(json.dumps(r,sort_keys=True)+"\n" for r in rows),encoding="utf-8")
            render_jsonl(records,rendered)
            report=run(records,rendered,out,epochs=80)
            self.assertGreater(report["training_records"],0)
            self.assertGreater(report["heldout_known_records"],0)
            self.assertTrue(0<=report["known_coverage"]<=1)
            self.assertTrue(0<=report["macro_f1_with_abstention_penalty"]<=1)
            self.assertTrue((out/"appearance_model.json").is_file())
            self.assertTrue((out/"predictions.jsonl").is_file())
            self.assertTrue((out/"metrics.json").is_file())
            self.assertIn("Synthetic 2D palette",report["scope"])

if __name__=="__main__": unittest.main()
