#!/usr/bin/env python3
"""Generate reproducible, labelled synthetic benchmark visual assets for PUI89-PSP C01-C03.
Standard-library only. Outputs SVG frames, JSONL ground truth, CSV index and SHA-256 manifest.
All outputs are synthetic simulation proxies, never field or physical-sensor evidence.
"""
from __future__ import annotations
import argparse, csv, hashlib, json, random
from pathlib import Path

VERSION = "1.0.0"
PAPER = {"C01":"PUI89-PSP-C01", "C02":"PUI89-PSP-C02", "C03":"PUI89-PSP-C03"}
PALETTES = ["#4f8f59", "#b99a45", "#8a5a3b", "#557c9c", "#9a6d8d", "#777777"]
LABELS = ["appearance_code_A", "appearance_code_B", "appearance_code_C"]

def sha(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""): h.update(chunk)
    return h.hexdigest()

def svg_doc(title: str, body: str, metadata: dict, w: int=960, h: int=640) -> str:
    meta=json.dumps(metadata,sort_keys=True,separators=(",",":")).replace("&","&amp;").replace("<","&lt;")
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">'
            f'<title>{title}</title><metadata>{meta}</metadata><rect width="100%" height="100%" fill="#f7f8fa"/>'
            f'{body}<rect x="20" y="590" width="920" height="30" fill="#fff" stroke="#cbd5e1"/>'
            '<text x="32" y="611" font-family="Arial" font-size="14" font-weight="bold" fill="#a33">SYNTHETIC / SIMULATION-GENERATED — NOT FIELD DATA</text></svg>')

def c01(rng, i, out, seed):
    cls=LABELS[i%len(LABELS)]; color=rng.choice(PALETTES)
    bg=rng.choice(["#dce7d6","#d9e1ea","#eee2d2","#cbd5c0","#f1eeee"])
    angle=rng.randint(-35,35); rx=rng.randint(42,66); ry=rng.randint(58,88)
    x=rng.randint(150,810); y=rng.randint(190,420); occluded=rng.random()<0.45
    light=rng.choice(["low","mid","high"]); texture=rng.randint(3,11)
    bits=[f'<rect x="0" y="0" width="960" height="560" fill="{bg}"/>']
    for k in range(18):
        xx=(k*137+rng.randint(0,70))%960; yy=(k*79+rng.randint(0,45))%540
        bits.append(f'<circle cx="{xx}" cy="{yy}" r="{rng.randint(8,24)}" fill="#758b67" opacity="0.16"/>')
    bits.append(f'<g transform="translate({x} {y}) rotate({angle})"><ellipse rx="{rx}" ry="{ry}" fill="{color}" stroke="#344054" stroke-width="4"/>')
    for _ in range(texture):
        tx,ty=rng.randint(-rx+8,rx-8),rng.randint(-ry+8,ry-8)
        bits.append(f'<circle cx="{tx}" cy="{ty}" r="3" fill="#253b2d" opacity="0.38"/>')
    bits.append('</g>')
    if occluded:
        ox,oy=x+rng.randint(-50,45),y+rng.randint(-35,30)
        bits.append(f'<path d="M {ox-65} {oy+35} Q {ox} {oy-85} {ox+75} {oy+45} L {ox+70} {oy+90} L {ox-60} {oy+90} Z" fill="#647b55" opacity="0.88"/>')
    if light=="low": bits.append('<rect width="960" height="560" fill="#172033" opacity="0.25"/>')
    if light=="high": bits.append('<rect width="960" height="560" fill="#fff" opacity="0.18"/>')
    bits.append(f'<text x="28" y="48" font-family="Arial" font-size="22" fill="#172033">C01 scene {i:03d} | view={angle} deg | light={light}</text>')
    md={"paper_id":PAPER["C01"],"scene_id":f"C01-{i:03d}","seed":seed,"label":cls,"palette":color,"palette_independent_of_label":True,"background":bg,"view_angle_deg":angle,"occluded":occluded,"illumination":light,"texture_marks":texture,"instance_bbox_xywh":[x-rx,y-ry,2*rx,2*ry],"instance_center_xy":[x,y],"synthetic_only":True,"generator_version":VERSION}
    p=out/"C01"/f"{i:03d}.svg"; p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(svg_doc(f"C01 synthetic appearance frame {i}",''.join(bits),md),encoding="utf-8")
    return md

def c02(rng, i, out, seed):
    w,h=6,4; z0=2.2+rng.uniform(-0.45,0.65); noise=rng.choice([0.005,0.01,0.02]); dropout=rng.choice([0.02,0.08,0.18])
    cx,cy=rng.randint(1,4),rng.randint(1,2); rad=rng.randint(1,2); vals=[]; cells=[]
    for yy in range(h):
        row=[]
        for xx in range(w):
            z=z0+rng.gauss(0,noise) if (xx-cx)**2+(yy-cy)**2<=rad**2 else z0+0.5+rng.uniform(-0.15,0.15)
            valid=rng.random()>=dropout; row.append(round(z,5) if valid else None)
            if valid:
                X=(xx-2.5)*z/85.0; Y=(yy-1.5)*z/85.0; cells.append((xx,yy,z,X,Y))
        vals.append(row)
    gt=[(cx-2.5)*z0/85.0,(cy-1.5)*z0/85.0,z0]; raster_paths={}
    for yy,row in enumerate(vals):
        for xx,z in enumerate(row):
            if z is None: fill="#f4f5f7"
            else:
                t=max(0,min(1,(z-1.5)/2.0)); c=int(45+170*t); fill=f"#{c:02x}{min(220,c+15):02x}{min(240,c+30):02x}"
            raster_paths.setdefault(fill,[]).append(f'M{70+xx*22} {110+yy*22}h21v21h-21z')
    rects=''.join(f'<path d="{"".join(parts)}" fill="{fill}"/>' for fill,parts in sorted(raster_paths.items()))
    points=''.join(f'<circle cx="{560+X*120}" cy="{300-Y*120}" r="2.4" fill="#2d7198" opacity="0.75"/>' for _,_,z,X,Y in cells[::max(1,len(cells)//180)])
    body=(f'<text x="40" y="50" font-family="Arial" font-size="22">C02 depth raster (m), scene {i:03d}</text>'+rects
          +'<text x="560" y="75" font-family="Arial" font-size="22">Back-projected point sample</text>'
          +f'<rect x="540" y="100" width="360" height="420" fill="#fff" stroke="#94a3b8"/>{points}'
          +f'<text x="70" y="535" font-family="Arial" font-size="16">noise sigma={noise:.3f} m | dropout={dropout:.2f}</text>')
    md={"paper_id":PAPER["C02"],"scene_id":f"C02-{i:03d}","seed":seed,"width":w,"height":h,"fx":85.0,"fy":85.0,"cx":2.5,"cy":1.5,"frame":"x-right_y-down_z-forward_m","target_center_px":[cx,cy],"ground_truth_center_xyz_m":[round(v,6) for v in gt],"nominal_depth_m":round(z0,6),"depth_noise_sigma_m":noise,"dropout_probability":dropout,"valid_depth_pixels":len(cells),"depth_map_m":vals,"synthetic_only":True,"generator_version":VERSION}
    p=out/"C02"/f"{i:03d}.svg"; p.parent.mkdir(parents=True,exist_ok=True)
    svg_md={k:v for k,v in md.items() if k != "depth_map_m"}
    p.write_text(svg_doc(f"C02 synthetic RGB-D frame {i}",body,svg_md),encoding="utf-8")
    return md

def c03(rng, i, out, seed):
    w,h=18,12; sx,sy=1,6; gx,gy=16,6; hx,hy=rng.randint(6,12),rng.randint(2,9)
    walls={(8,y) for y in range(1,11) if y not in (5,6)}
    obstacles={(rng.randint(3,14),rng.randint(1,10)) for _ in range(8)}-walls-{(sx,sy),(gx,gy)}
    grid=[]
    for x in range(w+1): grid.append(f'M{45+x*28} 100v336')
    for y in range(h+1): grid.append(f'M45 {100+y*28}h504')
    def cells_path(items):
        return ''.join(f'M{45+x*28} {100+y*28}h27v27h-27z' for x,y in sorted(items))
    route=f'M {59+sx*28} {114+sy*28} L {59+5*28} {114+sy*28} L {59+5*28} {114+4*28} L {59+9*28} {114+4*28} L {59+9*28} {114+gy*28} L {59+gx*28} {114+gy*28}'
    body=(f'<text x="35" y="55" font-family="Arial" font-size="22">C03 dynamic occupancy scene {i:03d}</text>'
          +f'<path d="{"".join(grid)}" fill="none" stroke="#d5dbe3" stroke-width="1"/>'
          +f'<path d="{cells_path(walls)}" fill="#64748b" stroke="#d5dbe3"/>'
          +f'<path d="{cells_path(obstacles)}" fill="#cbd5e1" stroke="#d5dbe3"/>'
          +f'<rect x="{45+sx*28}" y="{100+sy*28}" width="27" height="27" fill="#7dbb88"/>'
          +f'<rect x="{45+gx*28}" y="{100+gy*28}" width="27" height="27" fill="#7aa7d8"/>'
          +f'<path d="{route}" fill="none" stroke="#286eaa" stroke-width="5" stroke-dasharray="7 5"/>'
          +f'<circle cx="{59+hx*28}" cy="{114+hy*28}" r="10" fill="#b91c1c" stroke="#fff" stroke-width="3"/>'
          +'<text x="590" y="155" font-family="Arial" font-size="19">Legend</text><text x="590" y="195" font-family="Arial" font-size="16">Green: start | Blue: goal</text><text x="590" y="230" font-family="Arial" font-size="16">Grey: static obstacle / wall</text><text x="590" y="265" font-family="Arial" font-size="16">Red: dynamic hazard at t</text><text x="590" y="315" font-family="Arial" font-size="15">Route is an illustrative path only.</text><text x="590" y="345" font-family="Arial" font-size="15">No collision-free claim is made.</text>')
    md={"paper_id":PAPER["C03"],"scene_id":f"C03-{i:03d}","seed":seed,"grid_width":w,"grid_height":h,"start_xy":[sx,sy],"goal_xy":[gx,gy],"static_walls_xy":[list(p) for p in sorted(walls)],"static_obstacles_xy":[list(p) for p in sorted(obstacles)],"dynamic_hazard_xy_t0":[hx,hy],"illustrative_route_only":True,"planner_verified":False,"synthetic_only":True,"generator_version":VERSION}
    p=out/"C03"/f"{i:03d}.svg"; p.parent.mkdir(parents=True,exist_ok=True)
    p.write_text(svg_doc(f"C03 synthetic occupancy frame {i}",body,md),encoding="utf-8")
    return md

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--out",type=Path,default=Path("research/three-volume/synthetic_benchmark_assets")); ap.add_argument("--seed",type=int,default=20270101); ap.add_argument("--per-paper",type=int,default=12); a=ap.parse_args()
    if a.per_paper<1: ap.error("--per-paper must be >= 1")
    rng=random.Random(a.seed); records=[]
    for i in range(a.per_paper): records.append(c01(rng,i,a.out,a.seed))
    for i in range(a.per_paper): records.append(c02(rng,i,a.out,a.seed))
    for i in range(a.per_paper): records.append(c03(rng,i,a.out,a.seed))
    (a.out/"ground_truth.jsonl").write_text("".join(json.dumps(r,sort_keys=True)+"\n" for r in records),encoding="utf-8")
    with (a.out/"index.csv").open("w",newline="",encoding="utf-8") as f:
        fields=["paper_id","scene_id","seed","synthetic_only","generator_version"]; w=csv.DictWriter(f,fieldnames=fields,lineterminator="\\n"); w.writeheader(); w.writerows({k:r.get(k) for k in fields} for r in records)
    files=sorted(p for p in a.out.rglob("*") if p.is_file() and p.name!="SHA256SUMS.json")
    manifest={"schema_version":"1.0","generator_version":VERSION,"seed":a.seed,"per_paper":a.per_paper,"record_count":len(records),"synthetic_only":True,"files":[{"path":p.relative_to(a.out).as_posix(),"bytes":p.stat().st_size,"sha256":sha(p)} for p in files]}
    (a.out/"SHA256SUMS.json").write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    print(json.dumps({"record_count":len(records),"svg_count":sum(1 for p in files if p.suffix==".svg"),"seed":a.seed},sort_keys=True))
if __name__=="__main__": main()
