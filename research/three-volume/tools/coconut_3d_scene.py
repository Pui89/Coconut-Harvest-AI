#!/usr/bin/env python3
"""Deterministic, dependency-free 3D coconut/orchard point-splat renderer.

Low-fidelity geometric simulator for reproducible synthetic experiments. It is
not photorealistic, calibrated hardware, biological ground truth, or a robot
digital twin. Camera coordinates: x-right, y-down, z-forward (metres).
"""
from __future__ import annotations
import argparse, hashlib, json, math, random
from pathlib import Path

CLASSES=("young_green","mature_green","yellow","brown_aging","unknown")
CLASS_HUE={"young_green":0.30,"mature_green":0.27,"yellow":0.14,"brown_aging":0.075,"unknown":0.48}

def _finite(v):
    return not isinstance(v,bool) and isinstance(v,(int,float)) and math.isfinite(float(v))

def _vec(v,n,name):
    if not isinstance(v,(list,tuple)) or len(v)!=n or not all(_finite(x) for x in v):
        raise ValueError(f"{name} must be a finite {n}-vector")
    return [float(x) for x in v]

def _stable_seed(master,scene_id,subsystem):
    payload=f"{int(master)}|{scene_id}|{subsystem}".encode("utf-8")
    return int.from_bytes(hashlib.sha256(payload).digest()[:8],"big")

def _hsv(h,s,v):
    i=int(h*6.0)%6; f=h*6.0-math.floor(h*6.0)
    p,q,t=v*(1-s),v*(1-f*s),v*(1-(1-f)*s)
    rgb=((v,t,p),(q,v,p),(p,v,t),(p,q,v),(t,p,v),(v,p,q))[i]
    return tuple(max(0,min(255,int(round(c*255)))) for c in rgb)

def _rotate(point,angles):
    x,y,z=point; ax,ay,az=angles
    cx,sx=math.cos(ax),math.sin(ax); cy,sy=math.cos(ay),math.sin(ay); cz,sz=math.cos(az),math.sin(az)
    x1,y1,z1=x,cx*y-sx*z,sx*y+cx*z
    x2,y2,z2=cy*x1+sy*z1,y1,-sy*x1+cy*z1
    return [cz*x2-sz*y2,sz*x2+cz*y2,z2]

def _project(p,k):
    x,y,z=p
    if z<=1e-6: return None
    return (int(round(k["fx"]*x/z+k["cx"])),int(round(k["fy"]*y/z+k["cy"])),z)

def _splat(canvas,depth,mask,u,v,z,color,instance,radius):
    h,w=len(depth),len(depth[0]); r=max(0,min(12,int(radius)))
    for yy in range(max(0,v-r),min(h,v+r+1)):
        for xx in range(max(0,u-r),min(w,u+r+1)):
            if (xx-u)**2+(yy-v)**2>r*r+0.5: continue
            if depth[yy][xx]==0 or z<depth[yy][xx]:
                depth[yy][xx]=z; canvas[yy][xx]=color; mask[yy][xx]=instance

def _fibonacci_sphere(n):
    golden=math.pi*(3-math.sqrt(5))
    for i in range(n):
        y=1-(i/max(1,n-1))*2; radius=math.sqrt(max(0,1-y*y)); theta=golden*i
        yield (math.cos(theta)*radius,y,math.sin(theta)*radius)

def _coconut_points(center,radii,angles,n,rng,appearance,hue_center=None,blemish_probability=None):
    base_h=CLASS_HUE.get(appearance,CLASS_HUE["unknown"]) if hue_center is None else float(hue_center)
    # One shared prior for every appearance label: texture is a nuisance factor, not a class shortcut.
    blemish_rate=rng.uniform(0.02,0.24) if blemish_probability is None else float(blemish_probability)
    if not 0.0<=blemish_rate<=1.0: raise ValueError("blemish_probability must be in [0,1]")
    hue_shift=rng.uniform(-0.035,0.035); sat=rng.uniform(0.38,0.78); val=rng.uniform(0.42,0.82)
    for i,(sx,sy,sz) in enumerate(_fibonacci_sphere(n)):
        taper=1.0-0.12*sy
        local=(sx*radii[0]*taper,sy*radii[1],sz*radii[2]*taper)
        rot=_rotate(local,angles); point=[center[j]+rot[j] for j in range(3)]
        noise=rng.uniform(-0.045,0.045)+0.018*math.sin(i*0.73)
        value=max(0.2,min(0.95,val+rng.uniform(-0.10,0.10)))
        saturation=max(0.18,min(0.95,sat+rng.uniform(-0.08,0.08)))
        # Stochastic mottling is an independent synthetic appearance cue;
        # it is not a claim about botanical maturity or field prevalence.
        if rng.random()<blemish_rate:
            value*=rng.uniform(0.35,0.68)
            saturation*=rng.uniform(0.55,0.90)
        color=_hsv((base_h+hue_shift+noise)%1.0,saturation,max(0.08,value))
        yield point,color

def _frond_points(base,length,angle,elevation,count=48):
    bx,by,bz=base
    for i in range(count+1):
        t=i/count; radial=length*t
        yield [bx+math.cos(angle)*radial,by-math.sin(elevation)*radial-0.22*length*t*t,
               bz+math.sin(angle)*radial]

def render_scene(config):
    if not isinstance(config,dict): raise ValueError("config must be an object")
    scene_id=config.get("scene_id")
    if not isinstance(scene_id,str) or not scene_id or Path(scene_id).name!=scene_id:
        raise ValueError("scene_id must be a safe non-empty filename stem")
    seed=config.get("seed",0)
    if isinstance(seed,bool) or not isinstance(seed,int): raise ValueError("seed must be an integer")
    width,height=config.get("width",160),config.get("height",120)
    if any(isinstance(x,bool) or not isinstance(x,int) or x<16 or x>1024 for x in (width,height)):
        raise ValueError("width/height must be integers in [16,1024]")
    k=config.get("intrinsics",{"width":width,"height":height,"fx":140.0,"fy":140.0,"cx":(width-1)/2,"cy":(height-1)/2})
    if not isinstance(k,dict) or k.get("width")!=width or k.get("height")!=height:
        raise ValueError("intrinsics width/height must match raster dimensions")
    if not all(_finite(k.get(x)) for x in ("fx","fy","cx","cy")) or k["fx"]<=0 or k["fy"]<=0:
        raise ValueError("invalid pinhole intrinsics")
    rng=random.Random(_stable_seed(seed,scene_id,"scene"))
    palette_mode=config.get("palette_mode","class_correlated")
    if palette_mode not in ("class_correlated","label_independent"):
        raise ValueError("palette_mode must be class_correlated or label_independent")
    rgb=[[(int(105+rng.random()*24),int(135+rng.random()*30),int(82+rng.random()*20)) for _ in range(width)] for _ in range(height)]
    depth=[[0.0 for _ in range(width)] for _ in range(height)]
    instance=[[0 for _ in range(width)] for _ in range(height)]
    trunk_x=float(config.get("trunk_x_m",0.0)); trunk_z=float(config.get("trunk_z_m",5.0))
    trunk_radius=float(config.get("trunk_radius_m",0.16)); trunk_height=float(config.get("trunk_height_m",4.0))
    if not all(_finite(x) and x>0 for x in (trunk_z,trunk_radius,trunk_height)):
        raise ValueError("trunk z/radius/height must be positive finite values")
    for j in range(120):
        a=2*math.pi*j/120
        for iy in range(48):
            y=-trunk_height*0.5+trunk_height*iy/47
            q=_project([trunk_x+trunk_radius*math.cos(a),y,trunk_z+trunk_radius*math.sin(a)],k)
            if q:
                u,v,z=q; _splat(rgb,depth,instance,u,v,z,(105,76,48),900,1)
    crown=[trunk_x,trunk_height*0.5-0.10,trunk_z]
    for fi in range(7):
        ang=2*math.pi*fi/7+rng.uniform(-0.12,0.12); length=rng.uniform(1.1,2.2); elev=rng.uniform(0.10,0.55)
        for idx,p in enumerate(_frond_points(crown,length,ang,elev)):
            q=_project(p,k)
            if q:
                u,v,z=q; shade=int(55+25*math.sin(idx*0.18+fi))
                _splat(rgb,depth,instance,u,v,z,(25,shade,36),901+fi,1)
    fruit_specs=config.get("fruits")
    if fruit_specs is None:
        fruit_specs=[{"object_id":f"coconut-{i+1:02d}",
          "center_m":[(i%3-1)*0.24,0.65-(i//3)*0.42,4.35+(i%2)*0.10],
          "radii_m":[0.105,0.16,0.105],"appearance_class":CLASSES[i%4],
          "euler_xyz_rad":[0.10*(i%3),0.08*(i%2),0.35*i]} for i in range(6)]
    if not isinstance(fruit_specs,list) or not fruit_specs or len(fruit_specs)>100:
        raise ValueError("fruits must be a non-empty list of at most 100 objects")
    objects=[]
    seen_object_ids=set()
    for idx,spec in enumerate(fruit_specs,1):
        if not isinstance(spec,dict): raise ValueError("fruit spec must be object")
        oid=spec.get("object_id",f"coconut-{idx:03d}")
        if not isinstance(oid,str) or not oid or len(oid)>80 or oid in seen_object_ids: raise ValueError("invalid or duplicate object_id")
        seen_object_ids.add(oid)
        center=_vec(spec.get("center_m"),3,"center_m"); radii=_vec(spec.get("radii_m",[0.105,0.16,0.105]),3,"radii_m")
        angles=_vec(spec.get("euler_xyz_rad",[0,0,0]),3,"euler_xyz_rad")
        if any(x<=0 or x>1 for x in radii): raise ValueError("coconut radii must be in (0,1] m")
        appearance=spec.get("appearance_class","unknown")
        if appearance not in CLASSES: raise ValueError("unsupported appearance_class")
        hue_center=spec.get("appearance_hue_center")
        if hue_center is not None and (not _finite(hue_center) or not 0.0<=float(hue_center)<=1.0):
            raise ValueError("appearance_hue_center must be finite and in [0,1]")
        if hue_center is None and palette_mode=="label_independent":
            # Palette is drawn independently of class; this explicitly removes
            # the class->hue shortcut while leaving shape/geometry unchanged.
            hue_center=rng.random()
        oid_num=idx; projected=[]; full=0
        blemish_probability=spec.get("blemish_probability")
        if blemish_probability is not None and (not _finite(blemish_probability) or not 0.0<=float(blemish_probability)<=1.0):
            raise ValueError("blemish_probability must be finite and in [0,1]")
        if blemish_probability is None:
            # Draw and retain the actual class-independent nuisance parameter.
            blemish_probability=rng.uniform(0.02,0.24)
        for p,color in _coconut_points(center,radii,angles,420,rng,appearance,hue_center,blemish_probability):
            q=_project(p,k)
            if q is None: continue
            u,v,z=q; rad=max(1,min(4,int(round(k["fx"]*max(radii)/z/7))))
            _splat(rgb,depth,instance,u,v,z,color,oid_num,rad)
            if 0<=u<width and 0<=v<height: full+=1
            projected.append((u,v,z))
        objects.append({"object_id":oid,"instance_id":oid_num,"class":appearance,"appearance_hue_center":hue_center,
          "center_camera_xyz_m":center,"radii_m":radii,"euler_xyz_rad":angles,
          "blemish_probability":blemish_probability,
          "projected_surface_samples_in_frame":full,"projected_samples":projected,
          "ground_truth_source":"deterministic_simulator_geometry"})
    for obj in objects:
        oid_num=obj["instance_id"]
        visible=sum(1 for u,v,z in obj.pop("projected_samples") if 0<=u<width and 0<=v<height and instance[v][u]==oid_num)
        pixels=[(x,y) for y,row in enumerate(instance) for x,value in enumerate(row) if value==oid_num]
        obj["visible_mask_pixels"]=len(pixels); obj["visible_projected_surface_samples"]=visible
        obj["visible_fraction_proxy"]=visible/max(1,obj["projected_surface_samples_in_frame"])
        obj["bbox_xyxy_pixels"]=[min(x for x,y in pixels),min(y for x,y in pixels),max(x for x,y in pixels),max(y for x,y in pixels)] if pixels else None
    return {"rgb":rgb,"depth_m":depth,"instance_id":instance,
      "ground_truth":{"scene_id":scene_id,"scene_family_id":str(config.get("scene_family_id",scene_id)),
       "seed":seed,"coordinate_frame":"camera_optical_x_right_y_down_z_forward_m","intrinsics":dict(k),"palette_mode":palette_mode,"objects":objects,
       "environment":{"trunk_centerline_xz_m":[trunk_x,trunk_z],"trunk_radius_m":trunk_radius,"trunk_height_m":trunk_height,"frond_count":7},
       "robot_reachability":"UNKNOWN_NO_DIMENSIONED_ROBOT_MODEL",
       "limitations":["low-fidelity point-splat renderer","synthetic labels are simulator truth only",
        "visible_fraction_proxy is raster-sample based","not calibrated sensor or photorealistic rendering",
        "no physical robot model or field validation"]}}

def _write_ppm(path,pixels):
    h,w=len(pixels),len(pixels[0])
    with path.open("w",encoding="ascii",newline="\n") as f:
        f.write(f"P3\n{w} {h}\n255\n")
        for row in pixels: f.write(" ".join(f"{r} {g} {b}" for r,g,b in row)+"\n")

def _write_pgm(path,pixels,maxval):
    h,w=len(pixels),len(pixels[0])
    with path.open("w",encoding="ascii",newline="\n") as f:
        f.write(f"P2\n{w} {h}\n{maxval}\n")
        for row in pixels: f.write(" ".join(str(v) for v in row)+"\n")

def render_jsonl(source,output):
    source,output=Path(source),Path(output); output.mkdir(parents=True,exist_ok=True); manifest=[]
    for line_no,line in enumerate(source.read_text(encoding="utf-8").splitlines(),1):
        if not line.strip(): continue
        config=json.loads(line); result=render_scene(config); sid=config["scene_id"]
        rgb=output/f"{sid}.ppm"; dep=output/f"{sid}.depth.pgm"; mask=output/f"{sid}.mask.pgm"; gt=output/f"{sid}.ground_truth.json"
        _write_ppm(rgb,result["rgb"])
        depth_mm=[[0 if z<=0 else min(65535,max(1,int(round(z*1000)))) for z in row] for row in result["depth_m"]]
        _write_pgm(dep,depth_mm,65535); _write_pgm(mask,result["instance_id"],max(907,len(result["ground_truth"]["objects"])))
        gt.write_text(json.dumps(result["ground_truth"],indent=2,sort_keys=True)+"\n",encoding="utf-8")
        files={}
        for name,path in (("rgb",rgb),("depth",dep),("instance_mask",mask),("ground_truth",gt)):
            files[name]={"path":path.name,"sha256":hashlib.sha256(path.read_bytes()).hexdigest()}
        manifest.append({"scene_id":sid,"scene_family_id":result["ground_truth"]["scene_family_id"],
          "renderer":"pui89-deterministic-3d-point-splat-0.1.0","files":files,
          "limitations":result["ground_truth"]["limitations"]})
    mp=output/"render_manifest.json"; mp.write_text(json.dumps(manifest,indent=2,sort_keys=True)+"\n",encoding="utf-8")
    return {"scenes_rendered":len(manifest),"manifest":str(mp),"renderer":"pui89-deterministic-3d-point-splat-0.1.0"}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("records",type=Path); ap.add_argument("--output-dir",type=Path,required=True)
    a=ap.parse_args(); print(json.dumps(render_jsonl(a.records,a.output_dir),indent=2))
if __name__=="__main__": main()
