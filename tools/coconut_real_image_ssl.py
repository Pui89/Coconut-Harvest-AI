#!/usr/bin/env python3
"""Rights-gated, leakage-safe self-supervised learning on real coconut images."""
from __future__ import annotations
import argparse,csv,hashlib,json,random
from pathlib import Path
from collections import defaultdict
REQUIRED={"record_id","local_filename","source_page_url","creator","license_as_displayed","license_url","sha256","rights_decision","training_approved","split_group","split"}
SPLITS={"train","validation","test"}
ALLOWED_LICENSES={"CC BY 4.0","CC BY-SA 4.0","CC BY 3.0","CC BY-SA 3.0","CC0 1.0"}
def sha256_file(p):
 h=hashlib.sha256()
 with p.open("rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""):h.update(b)
 return h.hexdigest()
def load_approved_manifest(manifest,image_root):
 with Path(manifest).open(newline="",encoding="utf-8-sig") as f:
  rd=csv.DictReader(f); missing=REQUIRED-set(rd.fieldnames or [])
  if missing: raise ValueError("manifest missing columns: "+", ".join(sorted(missing)))
  rows=list(rd)
 accepted=[]; rejected=[]; ids=set(); groups=defaultdict(set); hash_splits=defaultdict(set)
 for r in rows:
  rid=(r.get("record_id") or "").strip(); why=[]
  if not rid or rid in ids: why.append("missing_or_duplicate_record_id")
  ids.add(rid)
  if (r.get("rights_decision") or "").strip().upper()!="APPROVED":why.append("rights_decision_not_approved")
  if (r.get("training_approved") or "").strip().lower()!="true":why.append("training_not_approved")
  if not (r.get("source_page_url") or "").startswith("https://"):why.append("source_url_missing")
  if not (r.get("creator") or "").strip():why.append("creator_missing")
  if not (r.get("license_url") or "").startswith("https://"):why.append("license_url_missing")
  if (r.get("license_as_displayed") or "").strip() not in ALLOWED_LICENSES:why.append("license_not_allowlisted_or_needs_review")
  name=(r.get("local_filename") or "").strip(); p=Path(name)
  if not name or p.is_absolute() or ".." in p.parts: why.append("unsafe_or_missing_local_filename"); fp=None
  else:
   fp=Path(image_root)/p
   if not fp.is_file():why.append("image_bytes_missing")
  digest=(r.get("sha256") or "").strip().lower()
  if len(digest)!=64 or any(c not in "0123456789abcdef" for c in digest):why.append("invalid_sha256")
  elif fp is not None and fp.is_file():
   if sha256_file(fp)!=digest:why.append("sha256_mismatch")
   else:
    hash_splits[digest].add((r.get("split") or "").strip().lower())
    try:
     from PIL import Image
     with Image.open(fp) as im: im.verify()
    except Exception:why.append("invalid_image_bytes")
  group=(r.get("split_group") or "").strip(); split=(r.get("split") or "").strip().lower()
  if not group:why.append("split_group_missing")
  if split not in SPLITS:why.append("invalid_split")
  if group and split in SPLITS:groups[group].add(split)
  if why:rejected.append({"record_id":rid,"reasons":why})
  else:accepted.append({"record_id":rid,"path":str(fp),"sha256":digest,"split_group":group,"split":split})
 leakage={g:sorted(s) for g,s in groups.items() if len(s)>1}
 if leakage:raise ValueError("split leakage: "+json.dumps(leakage,sort_keys=True))
 return {s:[r for r in accepted if r["split"]==s] for s in sorted(SPLITS)},rejected
def manifest_digest(rows):
 raw="\n".join("|".join(str(r[k]) for k in ("record_id","sha256","split_group","split")) for r in sorted(rows,key=lambda x:x["record_id"]))
 return hashlib.sha256(raw.encode()).hexdigest()
def train(manifest,image_root,output,epochs,batch_size,image_size,seed):
 import torch
 from torch import nn
 from torch.utils.data import Dataset,DataLoader
 from PIL import Image,ImageEnhance,ImageFilter
 import numpy as np
 random.seed(seed);torch.manual_seed(seed)
 if torch.cuda.is_available():torch.cuda.manual_seed_all(seed)
 torch.use_deterministic_algorithms(True,warn_only=True)
 splits,rejected=load_approved_manifest(manifest,image_root); tr=splits["train"]
 if len(tr)<2:raise RuntimeError(f"blocked: need >=2 rights-approved train images; got {len(tr)}; rejected={json.dumps(rejected)}")
 if not splits["validation"] or not splits["test"]:raise RuntimeError("blocked: approved validation and test splits required")
 class Pairs(Dataset):
  def __init__(self,records):self.records=records
  def __len__(self):return len(self.records)
  def aug(self,im):
   im=im.convert("RGB").resize((image_size,image_size))
   if random.random()<.8:im=ImageEnhance.Color(im).enhance(random.uniform(.6,1.4))
   if random.random()<.8:im=ImageEnhance.Brightness(im).enhance(random.uniform(.7,1.3))
   if random.random()<.5:im=ImageEnhance.Contrast(im).enhance(random.uniform(.7,1.3))
   if random.random()<.25:im=im.filter(ImageFilter.GaussianBlur(random.uniform(0,.8)))
   if random.random()<.5:im=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
   return torch.from_numpy(np.asarray(im,dtype=np.float32).copy()/255).permute(2,0,1)
  def __getitem__(self,i):
   with Image.open(self.records[i]["path"]) as im:return self.aug(im),self.aug(im)
 class Encoder(nn.Module):
  def __init__(self):
   super().__init__()
   self.f=nn.Sequential(nn.Conv2d(3,32,3,2,1),nn.BatchNorm2d(32),nn.ReLU(),
    nn.Conv2d(32,64,3,2,1),nn.BatchNorm2d(64),nn.ReLU(),
    nn.Conv2d(64,128,3,2,1),nn.BatchNorm2d(128),nn.ReLU(),
    nn.Conv2d(128,192,3,2,1),nn.BatchNorm2d(192),nn.ReLU(),
    nn.AdaptiveAvgPool2d(1),nn.Flatten())
   self.p=nn.Sequential(nn.Linear(192,192),nn.ReLU(),nn.Linear(192,128))
  def forward(self,x):return nn.functional.normalize(self.p(self.f(x)),dim=1)
 def loss_fn(a,b,temp=.2):
  z=torch.cat([a,b]); logits=z@z.T/temp; n=len(a)
  logits=logits.masked_fill(torch.eye(2*n,dtype=torch.bool,device=z.device),-1e9)
  target=torch.cat([torch.arange(n,2*n),torch.arange(n)]).to(z.device)
  return nn.functional.cross_entropy(logits,target)
 device=torch.device("cuda" if torch.cuda.is_available() else "cpu"); model=Encoder().to(device)
 ds=Pairs(tr); loader=DataLoader(ds,batch_size=min(batch_size,len(ds)),shuffle=True,num_workers=0,drop_last=True,generator=torch.Generator().manual_seed(seed))
 if not len(loader):raise RuntimeError("need at least two train images per batch")
 opt=torch.optim.AdamW(model.parameters(),lr=3e-4,weight_decay=1e-4); history=[]
 for ep in range(epochs):
  model.train();ls=[]
  for a,b in loader:
   a,b=a.to(device),b.to(device);opt.zero_grad(set_to_none=True)
   loss=loss_fn(model(a),model(b));loss.backward();opt.step();ls.append(float(loss.detach().cpu()))
  history.append({"epoch":ep+1,"nt_xent_loss":sum(ls)/len(ls)})
 output=Path(output);output.mkdir(parents=True,exist_ok=True);allrows=sum((splits[s] for s in SPLITS),[])
 ck={"schema":"pui89-coconut-real-image-ssl-v1","model_state_dict":model.cpu().state_dict(),
  "architecture":"small-cnn-192d-projection-128d","seed":seed,"epochs":epochs,"image_size":image_size,
  "batch_size":batch_size,"loss":"NT-Xent temperature 0.2","optimizer":"AdamW 3e-4",
  "train_records":[r["record_id"] for r in tr],"validation_records":[r["record_id"] for r in splits["validation"]],
  "test_records":[r["record_id"] for r in splits["test"]],"manifest_digest":manifest_digest(allrows),
  "training_image_hashes":{r["record_id"]:r["sha256"] for r in tr},"history":history,
  "labels_used":False,"pseudo_labels_used":False,"pretrained_weights_used":False}
 torch.save(ck,output/"coconut_real_image_ssl.pt")
 report={"status":"TRAINED_SELF_SUPERVISED_REAL_IMAGES","device":str(device),"train_count":len(tr),
  "validation_count":len(splits["validation"]),"test_count":len(splits["test"]),"rejected_count":len(rejected),
  "manifest_digest":ck["manifest_digest"],"history":history,
  "claim_limit":"Representation pretraining only; no maturity accuracy, biological maturity, harvest readiness, or field performance claim."}
 (output/"training_report.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8");return report
def main():
 p=argparse.ArgumentParser();p.add_argument("--manifest",type=Path,required=True);p.add_argument("--image-root",type=Path,required=True)
 p.add_argument("--output",type=Path,required=True);p.add_argument("--epochs",type=int,default=50);p.add_argument("--batch-size",type=int,default=16)
 p.add_argument("--image-size",type=int,default=160);p.add_argument("--seed",type=int,default=8903);p.add_argument("--audit-only",action="store_true")
 a=p.parse_args();splits,rejected=load_approved_manifest(a.manifest,a.image_root)
 if a.audit_only:print(json.dumps({"approved_counts":{k:len(v) for k,v in splits.items()},"rejected":rejected},indent=2));return 0
 print(json.dumps(train(a.manifest,a.image_root,a.output,a.epochs,a.batch_size,a.image_size,a.seed),indent=2));return 0
if __name__=="__main__":raise SystemExit(main())
