#!/usr/bin/env python3
"""Local-only image intake: preserve original bytes, capture provenance and hash."""
from __future__ import annotations
import argparse,csv,hashlib,os
from pathlib import Path
from PIL import Image
ALLOW={"CC BY 4.0","CC BY-SA 4.0","CC BY 3.0","CC BY-SA 3.0","CC0 1.0"}
FIELDS=["record_id","existing_project_candidate_id","source_title","source_page_url","creator","license_as_displayed","license_url","attribution_text","source_metadata_status","source_page_recheck_date","local_filename","download_status","original_width_px","original_height_px","byte_size","sha256","domain_context","visual_class_hypothesis","biological_maturity_label","visible_husk_colour","visual_suitability_status","annotation_status","annotation_reviewer","independent_label_reviewer","rights_reviewer","rights_decision","training_approved","split_group","split","review_notes"]
def sha256(path):
 h=hashlib.sha256()
 with Path(path).open("rb") as f:
  for b in iter(lambda:f.read(1<<20),b""):h.update(b)
 return h.hexdigest()
def ingest(source,manifest,image_root,record_id,source_url,creator,license_name,license_url,attribution,
           rights_decision="PENDING",training_approved=False,rights_reviewer="",split_group="",split="",
           source_title="",domain_context="",visual_class_hypothesis="unassigned",visible_husk_colour="unknown",review_notes=""):
 src=Path(source).resolve();root=Path(image_root).resolve();manifest=Path(manifest)
 if not src.is_file():raise FileNotFoundError(src)
 if src.suffix.lower() not in {".jpg",".jpeg",".png",".webp",".tif",".tiff",".bmp"}:raise ValueError("unsupported image extension")
 if src.stat().st_size>100*1024*1024:raise ValueError("image exceeds 100 MiB intake limit")
 if not record_id.strip() or not source_url.startswith("https://") or not creator.strip() or not license_url.startswith("https://"):raise ValueError("record ID, HTTPS source, creator and HTTPS licence URL are required")
 decision=rights_decision.upper()
 if decision not in {"PENDING","APPROVED","REJECTED"}:raise ValueError("invalid rights decision")
 if training_approved and (decision!="APPROVED" or license_name not in ALLOW or not rights_reviewer.strip() or not split_group.strip() or split not in {"train","validation","test"}):
  raise ValueError("training approval requires APPROVED rights, allowlisted licence, reviewer, split_group and fixed split")
 if manifest.exists():
  with manifest.open(newline="",encoding="utf-8-sig") as f:
   rd=csv.DictReader(f)
   if rd.fieldnames!=FIELDS:raise ValueError("manifest schema mismatch; do not rewrite existing register")
   rows=list(rd)
  if any(r.get("record_id")==record_id for r in rows):raise ValueError("record_id already exists")
 else:
  manifest.parent.mkdir(parents=True,exist_ok=True);rows=[]
 digest=sha256(src);ext=src.suffix.lower();dest=root/"original"/(digest+ext)
 dest.parent.mkdir(parents=True,exist_ok=True)
 if dest.exists() and sha256(dest)!=digest:raise RuntimeError("content-addressed destination collision")
 if not dest.exists():
  with src.open("rb") as r,dest.open("xb") as w:
   for block in iter(lambda:r.read(1<<20),b""):w.write(block)
   w.flush();os.fsync(w.fileno())
 if sha256(dest)!=digest:raise RuntimeError("copied original bytes failed SHA-256 verification")
 with Image.open(dest) as im:
  im.verify()
 with Image.open(dest) as im:width,height=im.size;fmt=im.format
 rel=dest.relative_to(root).as_posix()
 row={"record_id":record_id,"source_title":source_title,"source_page_url":source_url,"creator":creator,
  "license_as_displayed":license_name,"license_url":license_url,"attribution_text":attribution,
  "source_metadata_status":"source_metadata_recorded","source_page_recheck_date":"","local_filename":rel,
  "download_status":"locally_ingested_original_bytes","original_width_px":width,"original_height_px":height,
  "byte_size":dest.stat().st_size,"sha256":digest,"domain_context":domain_context,
  "visual_class_hypothesis":visual_class_hypothesis,"biological_maturity_label":"unknown",
  "visible_husk_colour":visible_husk_colour,"visual_suitability_status":"pending_full_resolution_review",
  "annotation_status":"not_started","annotation_reviewer":"","independent_label_reviewer":"",
  "rights_reviewer":rights_reviewer,"rights_decision":decision,"training_approved":str(bool(training_approved)).lower(),
  "split_group":split_group,"split":split,"review_notes":review_notes}
 with manifest.open("w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=FIELDS);w.writeheader();w.writerows(rows+[row])
 return {"record_id":record_id,"stored_original":str(dest),"local_filename":rel,"sha256":digest,"width":width,"height":height,"format":fmt,"bytes":dest.stat().st_size,"rights_decision":decision,"training_approved":bool(training_approved),"status":"INGESTED_NOT_AUTOMATICALLY_APPROVED"}
def main():
 p=argparse.ArgumentParser(description=__doc__)
 for name in ("source","manifest","image-root","record-id","source-url","creator","license","license-url","attribution"):p.add_argument("--"+name,required=True)
 p.add_argument("--rights-decision",choices=["PENDING","APPROVED","REJECTED"],default="PENDING");p.add_argument("--training-approved",action="store_true")
 for name in ("rights-reviewer","split-group","split","source-title","domain-context","visual-class-hypothesis","visible-husk-colour","review-notes"):p.add_argument("--"+name,default="")
 a=p.parse_args()
 r=ingest(a.source,a.manifest,a.image_root,a.record_id,a.source_url,a.creator,a.license,a.license_url,a.attribution,a.rights_decision,a.training_approved,a.rights_reviewer,a.split_group,a.split,a.source_title,a.domain_context,a.visual_class_hypothesis,a.visible_husk_colour,a.review_notes)
 import json;print(json.dumps(r,indent=2));return 0
if __name__=="__main__":raise SystemExit(main())
