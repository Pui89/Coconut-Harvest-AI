import csv,hashlib
from pathlib import Path
import pytest
from PIL import Image
from tools.coconut_real_image_ssl import load_approved_manifest
FIELDS=["record_id","local_filename","source_page_url","creator","license_as_displayed","license_url","sha256","rights_decision","training_approved","split_group","split"]
def write_manifest(tmp,rows):
 p=tmp/"m.csv"
 with p.open("w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(rows)
 return p
def row(rid,name,digest,split="train",group="tree1"):
 return dict(record_id=rid,local_filename=name,source_page_url="https://example.org/image",creator="creator",
 license_as_displayed="CC BY 4.0",license_url="https://creativecommons.org/licenses/by/4.0/",sha256=digest,
 rights_decision="APPROVED",training_approved="true",split_group=group,split=split)
def test_missing_bytes_rejected(tmp_path):
 p=write_manifest(tmp_path,[row("a","missing.jpg","0"*64)])
 _,bad=load_approved_manifest(p,tmp_path);assert "image_bytes_missing" in bad[0]["reasons"]
def test_verified_image_accepted(tmp_path):
 Image.new("RGB",(8,8),(20,100,40)).save(tmp_path/"x.png");h=hashlib.sha256((tmp_path/"x.png").read_bytes()).hexdigest()
 p=write_manifest(tmp_path,[row("a","x.png",h)]);splits,bad=load_approved_manifest(p,tmp_path)
 assert len(splits["train"])==1 and not bad
def test_hash_mismatch_rejected(tmp_path):
 (tmp_path/"x.png").write_bytes(b"changed");p=write_manifest(tmp_path,[row("a","x.png","0"*64)])
 _,bad=load_approved_manifest(p,tmp_path);assert "sha256_mismatch" in bad[0]["reasons"]
def test_split_group_leakage_fails_closed(tmp_path):
 Image.new("RGB",(8,8),(20,100,40)).save(tmp_path/"x.png");h=hashlib.sha256((tmp_path/"x.png").read_bytes()).hexdigest()
 p=write_manifest(tmp_path,[row("a","x.png",h,"train"),row("b","x.png",h,"test")])
 with pytest.raises(ValueError,match="split leakage"):load_approved_manifest(p,tmp_path)
def test_unapproved_rights_rejected(tmp_path):
 Image.new("RGB",(8,8),(20,100,40)).save(tmp_path/"x.png");h=hashlib.sha256((tmp_path/"x.png").read_bytes()).hexdigest();r=row("a","x.png",h);r["rights_decision"]="PENDING"
 p=write_manifest(tmp_path,[r]);_,bad=load_approved_manifest(p,tmp_path)
 assert "rights_decision_not_approved" in bad[0]["reasons"]
