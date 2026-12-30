import csv,hashlib
from PIL import Image
from tools.coconut_dataset_forensics import audit
FIELDS=["record_id","source_page_url","creator","license_as_displayed","license_url","local_filename","sha256","rights_decision","training_approved","split_group","split"]
def make(tmp,items):
 p=tmp/"m.csv"
 with p.open("w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(items)
 return p
def rec(i,name,split="train",group="tree-a"):
 h=hashlib.sha256((PathRoot/name).read_bytes()).hexdigest()
 return dict(record_id=i,source_page_url="https://example.org",creator="author",license_as_displayed="CC BY 4.0",license_url="https://creativecommons.org/licenses/by/4.0/",local_filename=name,sha256=h,rights_decision="APPROVED",training_approved="true",split_group=group,split=split)
from pathlib import Path
PathRoot=None
def test_audit_passes_one_valid_image(tmp_path):
 global PathRoot;PathRoot=tmp_path
 Image.new("RGB",(40,40),(10,90,30)).save(tmp_path/"a.png")
 r=audit(make(tmp_path,[rec("a","a.png")]),tmp_path)
 assert r["eligible_records"]==1 and r["gate"]=="PASS_DATA_INTEGRITY_ONLY"
def test_exact_duplicate_cross_split_fails(tmp_path):
 global PathRoot;PathRoot=tmp_path
 Image.new("RGB",(40,40),(10,90,30)).save(tmp_path/"a.png")
 a=rec("a","a.png","train","tree1");b=dict(a,record_id="b",split="test",split_group="tree2")
 r=audit(make(tmp_path,[a,b]),tmp_path)
 assert r["exact_duplicate_cross_split"] and r["gate"]=="FAIL_SPLIT_LEAKAGE"
def test_group_split_leakage_fails(tmp_path):
 global PathRoot;PathRoot=tmp_path
 Image.new("RGB",(40,40),(10,90,30)).save(tmp_path/"a.png")
 a=rec("a","a.png","train","same-tree");b=dict(a,record_id="b",split="test",local_filename="a.png")
 r=audit(make(tmp_path,[a,b]),tmp_path)
 assert r["split_group_cross_split"]
