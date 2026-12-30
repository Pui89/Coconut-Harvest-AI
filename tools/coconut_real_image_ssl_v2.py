#!/usr/bin/env python3
"""Resumable, rights-gated real-image SSL with encoder-only export."""
from __future__ import annotations
import argparse,csv,hashlib,json,random
from pathlib import Path
from PIL import Image,ImageEnhance,ImageFilter
import torch
from torch import nn
from torch.utils.data import Dataset,DataLoader

FIELDS={"record_id","local_filename","source_page_url","creator","license_as_displayed","license_url","sha256","rights_decision","training_approved","split_group","split"}
ALLOW={"CC BY 4.0","CC BY-SA 4.0","CC BY 3.0","CC BY-SA 3.0","CC0 1.0"}
def load_records(manifest,image_root):
 root=Path(image_root).resolve()
 with Path(manifest).open(newline="",encoding="utf-8-sig") as f:
  rd=csv.DictReader(f);missing=FIELDS-set(rd.fieldnames or [])
  if missing:raise ValueError("missing columns: "+", ".join(sorted(missing)))
  rows=list(rd)
 ok=[];bad=[];ids=set();groups={};hashes={}
 for r in rows:
  rid=(r.get("record_id") or "").strip();why=[]
  if not rid or rid in ids:why.append("record_id_missing_or_duplicate")
  ids.add(rid)
  for k in ("source_page_url","license_url"):
   if not (r.get(k) or "").startswith("https://"):why.append(k+"_missing")
  if not (r.get("creator") or "").strip():why.append("creator_missing")
  if r.get("license_as_displayed","").strip() not in ALLOW:why.append("license_not_allowlisted")
  if r.get("rights_decision","").strip().upper()!="APPROVED" or r.get("training_approved","").strip().lower()!="true":why.append("rights_not_approved")
  name=(r.get("local_filename") or "").strip();p=Path(name)
  fp=(root/p).resolve() if name and not p.is_absolute() else None
  if fp is None or root not in fp.parents:why.append("unsafe_path")
  elif not fp.is_file():why.append("image_bytes_missing")
  expected=(r.get("sha256") or "").strip().lower()
  actual=None
  if fp and fp.is_file():
   h=hashlib.sha256(fp.read_bytes()).hexdigest();actual=h
   if h!=expected:why.append("sha256_mismatch")
   try:
    with Image.open(fp) as im:im.verify()
   except Exception:why.append("image_decode_failed")
  group=(r.get("split_group") or "").strip();split=(r.get("split") or "").strip().lower()
  if not group:why.append("split_group_missing")
  if split not in {"train","validation","test"}:why.append("invalid_split")
  if group:groups.setdefault(group,set()).add(split)
  if actual:hashes.setdefault(actual,set()).add(split)
  if why:bad.append({"record_id":rid,"reasons":why})
  else:ok.append({"record_id":rid,"path":str(fp),"sha256":actual,"split_group":group,"split":split})
 leaks={g:sorted(s) for g,s in groups.items() if len(s)>1}
 hash_leaks={h:sorted(s) for h,s in hashes.items() if len(s)>1}
 if leaks or hash_leaks:raise ValueError("split leakage: "+json.dumps({"groups":leaks,"exact_hashes":hash_leaks},sort_keys=True))
 splits={s:[r for r in ok if r["split"]==s] for s in ("train","validation","test")}
 return splits,bad
def manifest_digest(splits):
 rows=sum((splits[s] for s in ("train","validation","test")),[])
 raw="\n".join("|".join(str(r[k]) for k in ("record_id","sha256","split_group","split")) for r in sorted(rows,key=lambda x:x["record_id"]))
 return hashlib.sha256(raw.encode()).hexdigest()
class Encoder(nn.Module):
 def __init__(self):
  super().__init__();self.f=nn.Sequential(nn.Conv2d(3,32,3,2,1),nn.BatchNorm2d(32),nn.ReLU(),nn.Conv2d(32,64,3,2,1),nn.BatchNorm2d(64),nn.ReLU(),nn.Conv2d(64,128,3,2,1),nn.BatchNorm2d(128),nn.ReLU(),nn.Conv2d(128,192,3,2,1),nn.BatchNorm2d(192),nn.ReLU(),nn.AdaptiveAvgPool2d(1),nn.Flatten())
  self.p=nn.Sequential(nn.Linear(192,192),nn.ReLU(),nn.Linear(192,128))
 def forward(self,x):return nn.functional.normalize(self.p(self.f(x)),dim=1)
class PairSet(Dataset):
 def __init__(self,records,size):self.records=records;self.size=size
 def aug(self,im):
  im=im.convert("RGB").resize((self.size,self.size))
  if random.random()<.8:im=ImageEnhance.Color(im).enhance(random.uniform(.6,1.4))
  if random.random()<.8:im=ImageEnhance.Brightness(im).enhance(random.uniform(.7,1.3))
  if random.random()<.5:im=ImageEnhance.Contrast(im).enhance(random.uniform(.7,1.3))
  if random.random()<.25:im=im.filter(ImageFilter.GaussianBlur(random.uniform(0,.8)))
  if random.random()<.5:im=im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
  import numpy as np
  return torch.from_numpy(np.asarray(im,dtype="float32").copy()/255).permute(2,0,1)
 def __len__(self):return len(self.records)
 def __getitem__(self,i):
  with Image.open(self.records[i]["path"]) as im:return self.aug(im),self.aug(im)
def ntxent(a,b,temp=.2):
 z=torch.cat([a,b]);n=len(a);logits=z@z.T/temp
 logits=logits.masked_fill(torch.eye(2*n,dtype=torch.bool,device=z.device),-1e9)
 target=torch.cat([torch.arange(n,2*n),torch.arange(n)]).to(z.device)
 return nn.functional.cross_entropy(logits,target)
def export_encoder(model,out,size):
 path=Path(out);path.parent.mkdir(parents=True,exist_ok=True)
 model.eval().cpu()
 torch.save({"schema":"pui89-coconut-edge-encoder-v1","architecture":"cnn-192d","encoder_state_dict":model.f.state_dict(),"input_shape":[1,3,size,size],"output_dim":192},path.with_suffix(".encoder.pt"))
 dummy=torch.zeros(1,3,size,size)
 try:
  torch.onnx.export(model.f,dummy,str(path.with_suffix(".onnx")),input_names=["rgb"],output_names=["embedding"],dynamic_axes={"rgb":{0:"batch"},"embedding":{0:"batch"}},opset_version=17)
  return {"pytorch_encoder":str(path.with_suffix(".encoder.pt")),"onnx_encoder":str(path.with_suffix(".onnx")),"onnx_status":"EXPORTED"}
 except Exception as e:
  return {"pytorch_encoder":str(path.with_suffix(".encoder.pt")),"onnx_status":"NOT_EXPORTED","onnx_reason":str(e)}
def run(manifest,image_root,out,epochs,batch,size,seed,resume=False,export=False):
 if epochs<1 or batch<2 or size<32:raise ValueError("epochs>=1, batch>=2 and image-size>=32 required")
 splits,rejected=load_records(manifest,image_root)
 if len(splits["train"])<2 or not splits["validation"] or not splits["test"]:
  raise RuntimeError("blocked: need >=2 approved train images plus non-empty validation and test; "+json.dumps({k:len(v) for k,v in splits.items()}))
 random.seed(seed);torch.manual_seed(seed);torch.use_deterministic_algorithms(True,warn_only=True)
 model=Encoder();opt=torch.optim.AdamW(model.parameters(),lr=3e-4,weight_decay=1e-4);start=0;history=[]
 out=Path(out);out.mkdir(parents=True,exist_ok=True);ckpt=out/"coconut_real_image_ssl_v2.pt"
 if resume:
  if not ckpt.is_file():raise FileNotFoundError("resume requested but checkpoint does not exist")
  state=torch.load(ckpt,map_location="cpu",weights_only=False)
  if state.get("manifest_digest")!=manifest_digest(splits):raise ValueError("resume blocked: manifest digest changed")
  if state.get("image_size")!=size or state.get("seed")!=seed:raise ValueError("resume blocked: image_size/seed mismatch")
  model.load_state_dict(state["model_state_dict"]);opt.load_state_dict(state["optimizer_state_dict"])
  start=int(state["completed_epochs"]);history=list(state.get("history",[]))
  random.setstate(state["python_rng_state"]);torch.set_rng_state(state["torch_rng_state"])
 ds=PairSet(splits["train"],size);gen=torch.Generator().manual_seed(seed+start)
 if resume and state.get("loader_rng_state") is not None:gen.set_state(state["loader_rng_state"])
 loader=DataLoader(ds,batch_size=min(batch,len(ds)),shuffle=True,num_workers=0,drop_last=True,generator=gen)
 if not len(loader):raise RuntimeError("no full training batch; add approved images")
 for ep in range(start,epochs):
  model.train();losses=[]
  for a,b in loader:
   opt.zero_grad(set_to_none=True);loss=ntxent(model(a),model(b));loss.backward();opt.step();losses.append(float(loss.detach()))
  history.append({"epoch":ep+1,"nt_xent_loss":sum(losses)/len(losses)})
  state={"schema":"pui89-coconut-real-image-ssl-v2","model_state_dict":model.state_dict(),"optimizer_state_dict":opt.state_dict(),"completed_epochs":ep+1,"seed":seed,"image_size":size,"manifest_digest":manifest_digest(splits),"history":history,"python_rng_state":random.getstate(),"torch_rng_state":torch.get_rng_state(),"loader_rng_state":gen.get_state(),"training_hashes":{r["record_id"]:r["sha256"] for r in splits["train"]}}
  torch.save(state,ckpt)
 report={"schema":"pui89-coconut-real-image-ssl-run-v2","status":"TRAINED_SELF_SUPERVISED_REAL_IMAGES","epochs_completed":len(history),"resumed":resume,"train_count":len(splits["train"]),"validation_count":len(splits["validation"]),"test_count":len(splits["test"]),"rejected_count":len(rejected),"manifest_digest":manifest_digest(splits),"history":history,"checkpoint":str(ckpt),"labels_used":False,"pseudo_labels_used":False,"pretrained_weights_used":False,"claim_limit":"Representation pretraining only; no maturity accuracy, biological maturity, harvest readiness or field performance claim."}
 if export:report["export"]=export_encoder(model,out/"coconut_edge_encoder",size)
 (out/"training_report_v2.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8");return report
def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument("--manifest",required=True);p.add_argument("--image-root",required=True);p.add_argument("--output",required=True);p.add_argument("--epochs",type=int,default=50);p.add_argument("--batch-size",type=int,default=16);p.add_argument("--image-size",type=int,default=160);p.add_argument("--seed",type=int,default=8903);p.add_argument("--resume",action="store_true");p.add_argument("--export-encoder",action="store_true");p.add_argument("--audit-only",action="store_true")
 a=p.parse_args()
 if a.audit_only:
  s,b=load_records(a.manifest,a.image_root);print(json.dumps({"approved_counts":{k:len(v) for k,v in s.items()},"rejected":b},indent=2));return 0
 print(json.dumps(run(a.manifest,a.image_root,a.output,a.epochs,a.batch_size,a.image_size,a.seed,a.resume,a.export_encoder),indent=2));return 0
if __name__=="__main__":raise SystemExit(main())
