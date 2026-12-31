#!/usr/bin/env python3
"""Validate toy-renderer PPM/PGM manifest, dimensions, hashes and depth-mask consistency."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path

def digest(path):
    h=hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda:stream.read(65536),b""):
            h.update(chunk)
    return h.hexdigest()

def tokens(path):
    values=[]
    for line in path.read_text(encoding="ascii").splitlines():
        line=line.split("#",1)[0]
        values.extend(line.split())
    return values

def parse_image(path, expected_magic):
    parts=tokens(path)
    if len(parts)<4 or parts[0]!=expected_magic:
        raise ValueError(f"{path.name}: invalid {expected_magic} header")
    width,height,maxval=map(int,parts[1:4])
    if width<1 or height<1 or maxval<1 or maxval>65535:
        raise ValueError(f"{path.name}: invalid dimensions/maxval")
    data=[int(v) for v in parts[4:]]
    channels=3 if expected_magic=="P3" else 1
    if len(data)!=width*height*channels:
        raise ValueError(f"{path.name}: pixel count mismatch")
    if any(v<0 or v>maxval for v in data):
        raise ValueError(f"{path.name}: pixel outside maxval")
    return width,height,maxval,data

def audit(manifest_path):
    root=Path(manifest_path).resolve().parent
    manifest=json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    errors=[]
    if not isinstance(manifest,list) or not manifest:
        return {"scenes":0,"errors":["manifest must be a non-empty JSON array"],"passed":False}
    seen=set()
    for index,item in enumerate(manifest):
        try:
            scene=item["scene_id"]
            if not isinstance(scene,str) or not scene or scene in seen:
                raise ValueError("empty or duplicate scene_id")
            seen.add(scene)
            files=item["files"]
            if set(files)!={"rgb","depth","instance_mask"}:
                raise ValueError("manifest must contain rgb, depth and instance_mask")
            resolved={}
            for kind,entry in files.items():
                rel=entry["path"]
                if not isinstance(rel,str) or Path(rel).name!=rel:
                    raise ValueError(f"{kind}: unsafe/non-local file path")
                path=(root/rel).resolve()
                if path.parent!=root or not path.is_file():
                    raise ValueError(f"{kind}: file missing or outside manifest directory")
                if digest(path)!=entry.get("sha256"):
                    raise ValueError(f"{kind}: SHA-256 mismatch")
                resolved[kind]=path
            rgb=parse_image(resolved["rgb"],"P3")
            depth=parse_image(resolved["depth"],"P2")
            mask=parse_image(resolved["instance_mask"],"P2")
            if rgb[:2]!=depth[:2] or depth[:2]!=mask[:2]:
                raise ValueError("RGB/depth/mask dimensions differ")
            if rgb[:2]!=(64,64):
                raise ValueError("unexpected renderer dimensions")
            if depth[2]!=65535 or mask[2]!=1 or rgb[2]!=255:
                raise ValueError("unexpected image maxval")
            depth_pixels,mask_pixels=depth[3],mask[3]
            if not any(mask_pixels):
                raise ValueError("empty target instance mask")
            if any((d>0)!=(m==1) for d,m in zip(depth_pixels,mask_pixels)):
                raise ValueError("depth foreground does not match instance mask")
        except (KeyError,TypeError,ValueError,OSError,json.JSONDecodeError) as exc:
            errors.append(f"scene[{index}]: {exc}")
    return {"scenes":len(seen),"errors":errors,"passed":not errors}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest",type=Path)
    parser.add_argument("--report",type=Path)
    args=parser.parse_args()
    result=audit(args.manifest)
    output=json.dumps(result,indent=2,sort_keys=True)
    if args.report:
        args.report.parent.mkdir(parents=True,exist_ok=True)
        args.report.write_text(output+"\n",encoding="utf-8")
    print(output)
    return 0 if result["passed"] else 2

if __name__=="__main__":
    raise SystemExit(main())
