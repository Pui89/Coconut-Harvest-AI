import json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/"research"/"three-volume"/"tools"))
from summarize_v1_factorial_palette_shape import analyze

class V1FactorialPaletteShapeTests(unittest.TestCase):
 def _write(self,root,name,palette,shape,pred_a,pred_u):
  rows=[]
  for i in range(4):
   rows.extend([
    {"scene_id":f"f{i}-a","scene_family_id":f"f{i}","ground_truth":"A","prediction":pred_a},
    {"scene_id":f"f{i}-u","scene_family_id":f"f{i}","ground_truth":"unknown","prediction":pred_u},
   ])
  obj={"seed":11,"families":40,"known_classes":["A","B"],"palette_mode":palette,
   "shape_mode":shape,"roi_policy":"simulator instance mask is oracle ROI",
   "predictions_by_ablation":{"combined":rows,"histogram":rows}}
  path=root/f"{name}.json"; path.write_text(json.dumps(obj),encoding="utf-8"); return str(path)
 def test_paired_factorial_effects_and_cluster_bootstrap(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp)
   paths={
    "hue_correlated_shape_correlated":self._write(root,"hcsc","class_correlated","class_correlated","A","A"),
    "hue_independent_shape_correlated":self._write(root,"hisc","label_independent","class_correlated",None,None),
    "hue_correlated_shape_independent":self._write(root,"hcsi","class_correlated","label_independent","B","A"),
    "hue_independent_shape_independent":self._write(root,"hisi","label_independent","label_independent","A",None)}
   result=analyze(paths,replicates=100,seed=7)
   self.assertEqual(result["experiment"],"C01_paired_2x2_hue_shape_factorial")
   self.assertEqual(set(result["ablations"]),{"combined","histogram"})
   self.assertEqual(result["ablations"]["combined"]["heldout_test_families"],4)
   self.assertIn("hue_independent_minus_correlated",
    result["ablations"]["combined"]["factorial_effects"]["macro_f1_abstention_penalized"])
   self.assertEqual(result["ablations"]["combined"]["bootstrap_replicates"],100)
 def test_rejects_unpaired_scene_records(self):
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp)
   paths={
    "hue_correlated_shape_correlated":self._write(root,"hcsc","class_correlated","class_correlated","A",None),
    "hue_independent_shape_correlated":self._write(root,"hisc","label_independent","class_correlated","A",None),
    "hue_correlated_shape_independent":self._write(root,"hcsi","class_correlated","label_independent","A",None),
    "hue_independent_shape_independent":self._write(root,"hisi","label_independent","label_independent","A",None)}
   obj=json.loads(Path(paths["hue_independent_shape_independent"]).read_text())
   obj["predictions_by_ablation"]["combined"][0]["scene_id"]="different"
   Path(paths["hue_independent_shape_independent"]).write_text(json.dumps(obj))
   with self.assertRaises(ValueError): analyze(paths,replicates=100)
if __name__=="__main__": unittest.main()
