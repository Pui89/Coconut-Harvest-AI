import json
from tools.coconut_c02_synthetic_localisation import run
def test_c02_autogt_is_reproducible_and_injects_faults(tmp_path):
 a=run(tmp_path/"a.json",scenes=60,seed=123);b=run(tmp_path/"b.json",scenes=60,seed=123)
 ja=json.loads((tmp_path/"a.json").read_text());jb=json.loads((tmp_path/"b.json").read_text())
 assert ja["records"]==jb["records"]
 assert a["valid_estimates"]>0 and len(a["faults"])>=3
 assert ja["claim_limit"].startswith("Synthetic")
