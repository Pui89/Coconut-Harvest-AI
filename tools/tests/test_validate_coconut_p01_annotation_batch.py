import importlib.util,pathlib,unittest
p=pathlib.Path(__file__).parents[1]/"validate_coconut_p01_annotation_batch.py"
s=importlib.util.spec_from_file_location("validator",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
def row(who,split="TRAIN",group="tree-1",conf="0.7"):
 return {"batch_id":"b","sample_id":"s","fruit_id":"f","view_id":"v","parent_asset_id":"a","orchard_id_pseudonymous":"o","tree_id_pseudonymous":"t","split_group_id":group,"annotator_id_pseudonymous":who,"rubric_version":"r1","label":"MATURE_GREEN","confidence_0_to_1":conf,"evidence_observed":"evidence","evidence_ref":"local","annotation_status":"SUBMITTED","adjudicator_id_pseudonymous":"","adjudication_status":"PENDING","final_label":"","split":split}
class Tests(unittest.TestCase):
 def test_pass(self): self.assertEqual(m.validate([row("x"),row("y")]),[])
 def test_leak(self): self.assertTrue(any("leakage" in e for e in m.validate([row("x"),row("y","TEST")])))
 def test_duplicate(self): self.assertTrue(any("duplicate" in e for e in m.validate([row("x"),row("x")])))
 def test_confidence(self): self.assertTrue(any("confidence" in e for e in m.validate([row("x",conf="2"),row("y")])))
if __name__=="__main__": unittest.main()
