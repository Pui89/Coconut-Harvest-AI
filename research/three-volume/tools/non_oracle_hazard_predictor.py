#!/usr/bin/env python3
"""Fail-closed constant-velocity hazard predictor using past observations only.

This is a transparent synthetic baseline, not a learned predictor or a safety
assurance system. Future occupancy is never an input.
"""
from __future__ import annotations
import math


def predict_occupancy(history, *, horizon, uncertainty_growth=0.5, max_uncertainty_radius=3):
    """Predict a conservative grid-cell tube from timestamped past positions.

    history: at least two ordered observations, each {"t": int, "cells": [[x,y],...]}.
    Forecast is constant velocity per tracked cell, rounded to the nearest grid
    cell. The uncertainty radius grows with forecast step; every cell in the
    Chebyshev-radius tube is marked blocked. Insufficient/invalid observations
    fail closed with status ABSTAIN and no predicted schedule.
    """
    if isinstance(horizon, bool) or not isinstance(horizon, int) or horizon < 1:
        raise ValueError("horizon must be a positive integer")
    if (isinstance(uncertainty_growth, bool) or not isinstance(uncertainty_growth, (int,float))
            or not math.isfinite(float(uncertainty_growth)) or uncertainty_growth < 0):
        raise ValueError("uncertainty_growth must be finite and non-negative")
    if (isinstance(max_uncertainty_radius, bool) or not isinstance(max_uncertainty_radius, int)
            or max_uncertainty_radius < 0):
        raise ValueError("max_uncertainty_radius must be a non-negative integer")
    if not isinstance(history, (list,tuple)) or len(history) < 2:
        return {"status":"ABSTAIN","reason":"insufficient_past_observations",
                "predicted_blocked_by_t":[],"uses_future_occupancy":False}
    observations=[]
    for item in history:
        if not isinstance(item,dict) or not isinstance(item.get("t"),int) or isinstance(item.get("t"),bool):
            return {"status":"ABSTAIN","reason":"invalid_observation","predicted_blocked_by_t":[],"uses_future_occupancy":False}
        cells=item.get("cells")
        if not isinstance(cells,(list,tuple)):
            return {"status":"ABSTAIN","reason":"invalid_observation","predicted_blocked_by_t":[],"uses_future_occupancy":False}
        parsed=set()
        for cell in cells:
            if (not isinstance(cell,(list,tuple)) or len(cell)!=2 or
                any(isinstance(v,bool) or not isinstance(v,int) for v in cell)):
                return {"status":"ABSTAIN","reason":"invalid_observation","predicted_blocked_by_t":[],"uses_future_occupancy":False}
            parsed.add((cell[0],cell[1]))
        observations.append((item["t"],parsed))
    if any(observations[i][0] >= observations[i+1][0] for i in range(len(observations)-1)):
        return {"status":"ABSTAIN","reason":"timestamps_not_strictly_increasing",
                "predicted_blocked_by_t":[],"uses_future_occupancy":False}
    (t0,previous),(t1,current)=observations[-2:]
    dt=t1-t0
    # Associate cells by sorted order only for the declared single/multi-cell
    # synthetic baseline; mismatched cardinality is ambiguous and fail-closed.
    if not current or len(previous)!=len(current):
        return {"status":"ABSTAIN","reason":"ambiguous_track_association",
                "predicted_blocked_by_t":[],"uses_future_occupancy":False}
    prev_sorted=sorted(previous); curr_sorted=sorted(current)
    velocities=[((b[0]-a[0])/dt,(b[1]-a[1])/dt) for a,b in zip(prev_sorted,curr_sorted)]
    schedule=[]
    for step in range(1,horizon+1):
        radius=min(max_uncertainty_radius,int(math.ceil(float(uncertainty_growth)*step)))
        blocked=set()
        for (x,y),(vx,vy) in zip(curr_sorted,velocities):
            px=int(round(x+vx*step)); py=int(round(y+vy*step))
            for dx in range(-radius,radius+1):
                for dy in range(-radius,radius+1):
                    blocked.add((px+dx,py+dy))
        schedule.append([list(p) for p in sorted(blocked)])
    return {"status":"PREDICTED","reason":"constant_velocity_uncertainty_tube",
            "observed_t_range":[t0,t1],"forecast_steps":horizon,
            "uncertainty_growth_cells_per_step":float(uncertainty_growth),
            "max_uncertainty_radius_cells":max_uncertainty_radius,
            "predicted_blocked_by_t":schedule,"uses_future_occupancy":False,
            "limitations":["constant velocity baseline","sorted-cell association is not identity tracking",
                           "grid-cell uncertainty tube is not a calibrated probability region",
                           "no physical robot dynamics or safety guarantee"]}
