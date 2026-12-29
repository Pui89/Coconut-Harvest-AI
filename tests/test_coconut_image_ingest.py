import csv,hashlib
from PIL import Image
import pytest
from tools.coconut_image_ingest import ingest,FIELDS
def test_ingest_preserves_bytes_and_records_provenance(tmp_path):
 src=tmp_path/"source.png";Image.new("RGB",(12,9),(3,4,5)).save(src)
 m=tmp_path/"data.csv";root=tmp_path/"images"
 r=ingest(src,m,root,"img-1","https://example.org/image","creator","CC BY 4.0","https://creativecommons.org/licenses/by/4.0/","creator, source, CC BY 4.0")
 assert r["status"]=="INGESTED_NOT_AUTOMATICALLY_APPROVED" and r["training_approved"] is False
 stored=root/r["local_filename"];assert hashlib.sha256(stored.read_bytes()).hexdigest()==r["sha256"]
 with m.open(newline="") as f:rows=list(csv.DictReader(f))
 assert rows[0]["rights_decision"]=="PENDING" and rows[0]["biological_maturity_label"]=="unknown"
def test_training_approval_requires_review_and_split(tmp_path):
 src=tmp_path/"s.png";Image.new("RGB",(12,9)).save(src)
 with pytest.raises(ValueError,match="training approval"):
  ingest(src,tmp_path/"m.csv",tmp_path/"images","img-2","https://example.org","creator","CC BY 4.0","https://creativecommons.org/licenses/by/4.0/","credit",rights_decision="APPROVED",training_approved=True)
def test_duplicate_record_id_rejected(tmp_path):
 src=tmp_path/"s.png";Image.new("RGB",(12,9)).save(src);m=tmp_path/"m.csv";root=tmp_path/"images"
 args=(src,m,root,"img-1","https://example.org","creator","CC BY 4.0","https://creativecommons.org/licenses/by/4.0/","credit")
 ingest(*args)
 with pytest.raises(ValueError,match="already exists"):ingest(*args)
