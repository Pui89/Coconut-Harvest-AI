# Coconut encoder CPU / edge benchmark v1.0

Status: benchmark utility implemented; no checkpoint exists, so no runtime, RAM or model-size measurement is claimed.

After a rights-approved real-image SSL run, execute:
```powershell
python tools/coconut_edge_benchmark.py --checkpoint artifacts/real_image_ssl/coconut_real_image_ssl.pt --output reports/coconut_cpu_edge_benchmark.json --warmup 20 --iterations 200 --threads 1
```
The utility measures current-host CPU inference mean/p50/p95/p99, process RSS before/after, checkpoint bytes and encoder parameter bytes. It does not measure target edge hardware, camera-to-decision end-to-end latency, thermal throttling, power, memory under a complete robot workload, or sustained field duty. Record exact CPU model, OS, Python/PyTorch versions and thread count alongside each run. Never transfer laptop figures to an embedded target.
