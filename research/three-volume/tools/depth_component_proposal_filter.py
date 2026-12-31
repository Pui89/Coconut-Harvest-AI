"""Geometry-only false-proposal filter for depth connected components.

Uses component pixel count and 2D bounding-box geometry only. Thresholds are
predeclared configuration, not learned from the held-out test set. This is a
candidate-screening baseline, not a semantic coconut detector.
"""
from __future__ import annotations
import math


def filter_depth_components(candidates, *, min_pixels=8, max_pixels=900,
                            min_fill_ratio=0.08, max_aspect_ratio=4.0):
    if not isinstance(candidates,list):
        raise ValueError("candidates must be a list")
    if isinstance(min_pixels,bool) or not isinstance(min_pixels,int) or min_pixels<1:
        raise ValueError("min_pixels must be a positive integer")
    if isinstance(max_pixels,bool) or not isinstance(max_pixels,int) or max_pixels<min_pixels:
        raise ValueError("max_pixels must be an integer >= min_pixels")
    if isinstance(min_fill_ratio,bool) or not isinstance(min_fill_ratio,(int,float)) or not math.isfinite(float(min_fill_ratio)) or not 0<=min_fill_ratio<=1:
        raise ValueError("min_fill_ratio must be finite in [0,1]")
    if isinstance(max_aspect_ratio,bool) or not isinstance(max_aspect_ratio,(int,float)) or not math.isfinite(float(max_aspect_ratio)) or max_aspect_ratio<1:
        raise ValueError("max_aspect_ratio must be finite and >=1")
    accepted=[]; rejected=[]
    for index,candidate in enumerate(candidates):
        if not isinstance(candidate,dict):
            raise ValueError(f"candidate {index} must be an object")
        count=candidate.get("pixel_count")
        bbox=candidate.get("bbox_xyxy")
        if isinstance(count,bool) or not isinstance(count,int) or count<0:
            raise ValueError(f"candidate {index} has invalid pixel_count")
        if not isinstance(bbox,(list,tuple)) or len(bbox)!=4 or any(isinstance(v,bool) or not isinstance(v,int) for v in bbox):
            raise ValueError(f"candidate {index} has invalid bbox_xyxy")
        x0,y0,x1,y1=bbox
        if x1<x0 or y1<y0:
            raise ValueError(f"candidate {index} has inverted bbox")
        width=x1-x0+1; height=y1-y0+1
        area=width*height
        fill=min(1.0,count/area)
        aspect=max(width/height,height/width)
        reasons=[]
        if count<min_pixels: reasons.append("too_few_pixels")
        if count>max_pixels: reasons.append("too_many_pixels")
        if fill<min_fill_ratio: reasons.append("low_bbox_fill_ratio")
        if aspect>max_aspect_ratio: reasons.append("elongated_bbox")
        row=dict(candidate)
        row["proposal_geometry"]={"bbox_area_pixels":area,"bbox_fill_ratio":fill,"aspect_ratio":aspect}
        if reasons:
            rejected.append({"candidate":row,"reasons":reasons})
        else:
            accepted.append(row)
    return {"accepted":accepted,"rejected":rejected,
            "configuration":{"min_pixels":min_pixels,"max_pixels":max_pixels,
                "min_fill_ratio":float(min_fill_ratio),"max_aspect_ratio":float(max_aspect_ratio)},
            "method":"fixed_geometry_only_predeclared_thresholds"}
