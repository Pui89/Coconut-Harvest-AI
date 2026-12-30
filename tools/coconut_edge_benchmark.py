#!/usr/bin/env python3
"""Measure CPU inference latency, process RSS and exported encoder size."""
from __future__ import annotations
import argparse,json,os,time
from pathlib import Path
def main():
 p=argparse.ArgumentParser();p.add_argument("--checkpoint",required=True);p.add_argument("--output",default="edge_benchmark.json");p.add_argument("--image-size",type=int,default=160);p.add_argument("--warmup",type=int,default=20);p.add_argument("--iterations",type=int,default=200);p.add_argument("--threads",type=int,default=1)
 a=p.parse_args()
 import torch
 from torch import nn
 torch.set_num_threads(a.threads);torch.set_num_interop_threads(1)
 class Encoder(nn.Module):
  def __init__(self):
   super().__init__();self.f=nn.Sequential(nn.Conv2d(3,32,3,2,1),nn.BatchNorm2d(32),nn.ReLU(),nn.Conv2d(32,64,3,2,1),nn.BatchNorm2d(64),nn.ReLU(),nn.Conv2d(64,128,3,2,1),nn.BatchNorm2d(128),nn.ReLU(),nn.Conv2d(128,192,3,2,1),nn.BatchNorm2d(192),nn.ReLU(),nn.AdaptiveAvgPool2d(1),nn.Flatten())
  def forward(self,x):return self.f(x)
 ck=torch.load(a.checkpoint,map_location="cpu",weights_only=False);m=Encoder().eval()
 sd=ck.get("model_state_dict",{});m.load_state_dict({k.removeprefix("f."):v for k,v in sd.items() if k.startswith("f.")},strict=True)
 x=torch.zeros(1,3,a.image_size,a.image_size)
 try:
  import psutil
  proc=psutil.Process(os.getpid());rss0=proc.memory_info().rss
 except Exception:proc=None;rss0=None
 with torch.inference_mode():
  for _ in range(a.warmup):m(x)
  samples=[];peak_rss=rss0
  for _ in range(a.iterations):
   t=time.perf_counter();m(x);samples.append((time.perf_counter()-t)*1000)
   if proc is not None:
    try:peak_rss=max(peak_rss,proc.memory_info().rss)
    except Exception:pass
 try:rss1=proc.memory_info().rss if proc else None
 except Exception:rss1=None
 samples.sort();pct=lambda q:samples[min(len(samples)-1,int((len(samples)-1)*q))]
 r={"schema":"pui89-coconut-edge-benchmark-v1","device":"CPU","torch_version":torch.__version__,"threads":a.threads,"image_size_px":a.image_size,"warmup":a.warmup,"iterations":a.iterations,"latency_ms":{"mean":sum(samples)/len(samples),"p50":pct(.5),"p95":pct(.95),"p99":pct(.99)},"rss_before_bytes":rss0,"rss_after_bytes":rss1,"peak_rss_bytes":peak_rss,"rss_delta_bytes":None if rss0 is None or rss1 is None else rss1-rss0,"checkpoint_bytes":Path(a.checkpoint).stat().st_size,"encoder_parameter_count":sum(v.numel() for v in m.parameters()),"encoder_fp32_parameter_bytes":sum(v.numel()*v.element_size() for v in m.parameters()),"target_hardware":"Not measured; this is the current host CPU only","status":"MEASURED_ON_CURRENT_HOST"}
 Path(a.output).write_text(json.dumps(r,indent=2)+"\n",encoding="utf-8");print(json.dumps(r,indent=2));return 0
if __name__=="__main__":raise SystemExit(main())
