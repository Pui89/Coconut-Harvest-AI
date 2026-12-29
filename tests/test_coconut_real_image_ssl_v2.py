import csv,hashlib
from PIL import Image
import pytest
from tools.coconut_real_image_ssl_v2 import load_records
FIELDS=["record_id","local_filename","source_page_url","creator","license_as_displayed","license_url","sha256","rights_decision","training_approved","split_group","split"]
def row(i,file,split,group,h):
 return dict(record_id=i,local_filename=file,source_page_url="https://example.org",creator="creator",license_as_displayed="CC BY 4.0",license_url="https://creativecommons.org/licenses/by/4.0/",sha256=h,rights_decision="APPROVED",training_approved="true",split_group=group,split=split)
def write(tmp,rows):
 p=tmp/"m.csv"
 with p.open("w",newline="") as f:w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(rows)
 return p
def test_v2_accepts_only_verified_bytes(tmp_path):
 Image.new("RGB",(32,32),(1,2,3)).save(tmp_path/"a.png");h=hashlib.sha256((tmp_path/"a.png").read_bytes()).hexdigest()
 p=write(tmp_path,[row("a","a.png","train","t1",h)])
 splits,bad=load_records(p,tmp_path)
 assert len(splits["train"])==1 and not bad
def test_v2_rejects_exact_hash_split_leakage(tmp_path):
 Image.new("RGB",(32,32),(1,2,3)).save(tmp_path/"a.png");h=hashlib.sha256((tmp_path/"a.png").read_bytes()).hexdigest()
 p=write(tmp_path,[row("a","a.png","train","t1",h),row("b","a.png","test","t2",h)])
 with pytest.raises(ValueError,match="split leakage"):load_records(p,tmp_path)
