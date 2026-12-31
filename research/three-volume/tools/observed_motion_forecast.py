"""Observation-only constant-velocity hazard forecasting for Volume 3.

This module replaces oracle future-occupancy inputs with forecasts derived
only from timestamped past observations. It rasterizes conservative XY hazard
tubes for the existing time-expanded grid planner. It is a simulation
benchmark component, not a physical safety controller or collision proof.
"""
from __future__ import annotations
import math


def _finite(value):
    return not isinstance(value, bool) and isinstance(value, (int, float)) and math.isfinite(float(value))


def forecast_grid_occupancy(
    tracks, *, width, height, origin_xy_m, cell_size_m, horizon_steps,
    step_dt_s, robot_radius_m=0.0, safety_margin_m=0.0,
    process_noise_m_per_sqrt_s=0.0, min_observations=2,
):
    """Forecast blocked grid cells from past-only track observations.

    tracks is a list of {track_id, radius_m, observations:[{time_s,x_m,y_m}]}.
    At least min_observations distinct timestamps are required per track.
    A least-squares constant-velocity fit is used. Residual RMS and a
    process-noise term inflate the obstacle radius with forecast horizon.
    Missing/invalid track history fails closed with STOP_HOLD.
    """
    ints = (("width", width), ("height", height), ("horizon_steps", horizon_steps),
            ("min_observations", min_observations))
    for name, value in ints:
        if isinstance(value, bool) or not isinstance(value, int) or value < (0 if name == "horizon_steps" else 1):
            raise ValueError(name + " has invalid integer value")
    floats = (("cell_size_m", cell_size_m), ("step_dt_s", step_dt_s),
              ("robot_radius_m", robot_radius_m), ("safety_margin_m", safety_margin_m),
              ("process_noise_m_per_sqrt_s", process_noise_m_per_sqrt_s))
    for name, value in floats:
        if not _finite(value) or (value <= 0 if name in ("cell_size_m", "step_dt_s") else value < 0):
            raise ValueError(name + " has invalid numeric value")
    if not isinstance(origin_xy_m, (list, tuple)) or len(origin_xy_m) != 2 or not all(_finite(v) for v in origin_xy_m):
        raise ValueError("origin_xy_m must be a finite [x,y] pair")
    if not isinstance(tracks, list) or not tracks:
        return {"status":"STOP_HOLD","reason":"no_observed_tracks","dynamic_blocked_by_t":[],"track_forecasts":[]}
    normalized=[]
    seen=set()
    for track in tracks:
        if not isinstance(track, dict) or not isinstance(track.get("observations"), list):
            return {"status":"STOP_HOLD","reason":"invalid_track_record","dynamic_blocked_by_t":[],"track_forecasts":[]}
        tid=str(track.get("track_id",""))
        radius=track.get("radius_m")
        obs=track["observations"]
        if not tid or tid in seen or not _finite(radius) or radius < 0 or len(obs) < min_observations:
            return {"status":"STOP_HOLD","reason":"insufficient_or_invalid_track_history","track_id":tid,
                    "dynamic_blocked_by_t":[],"track_forecasts":[]}
        seen.add(tid)
        points=[]
        for item in obs:
            if not isinstance(item,dict) or not all(_finite(item.get(k)) for k in ("time_s","x_m","y_m")):
                return {"status":"STOP_HOLD","reason":"invalid_observation","track_id":tid,
                        "dynamic_blocked_by_t":[],"track_forecasts":[]}
            points.append((float(item["time_s"]),float(item["x_m"]),float(item["y_m"])))
        points.sort()
        if len({p[0] for p in points}) != len(points):
            return {"status":"STOP_HOLD","reason":"duplicate_observation_timestamps","track_id":tid,
                    "dynamic_blocked_by_t":[],"track_forecasts":[]}
        t0=points[-1][0]
        ts=[p[0]-t0 for p in points]
        if any(b<=a for a,b in zip([p[0] for p in points],[p[0] for p in points][1:])):
            return {"status":"STOP_HOLD","reason":"non_monotonic_observations","track_id":tid,
                    "dynamic_blocked_by_t":[],"track_forecasts":[]}
        mean_t=sum(ts)/len(ts)
        denom=sum((t-mean_t)**2 for t in ts)
        if denom <= 1e-12:
            return {"status":"STOP_HOLD","reason":"degenerate_track_timestamps","track_id":tid,
                    "dynamic_blocked_by_t":[],"track_forecasts":[]}
        means=[sum(p[k] for p in points)/len(points) for k in (1,2)]
        slopes=[]
        for axis in (1,2):
            slopes.append(sum((ts[i]-mean_t)*(points[i][axis]-means[axis-1]) for i in range(len(points)))/denom)
        intercept=[means[i]-slopes[i]*mean_t for i in range(2)]
        residuals=[]
        for t,x,y in points:
            residuals.append(math.hypot(x-(intercept[0]+slopes[0]*(t-t0)),y-(intercept[1]+slopes[1]*(t-t0))))
        residual_rms=math.sqrt(sum(v*v for v in residuals)/len(residuals))
        normalized.append({"track_id":tid,"radius_m":float(radius),"last_time_s":t0,
                           "position":[points[-1][1],points[-1][2]],"velocity":slopes,
                           "residual_rms_m":residual_rms})
    ox,oy=map(float,origin_xy_m)
    # Conservative cell-square rasterization: expand by half a cell diagonal so
    # a hazard touching a cell corner is not silently omitted by centre-only tests.
    cell_cover_radius=math.sqrt(2.0)*float(cell_size_m)/2.0
    blocked=[]
    summaries=[]
    for step in range(horizon_steps+1):
        t=step*float(step_dt_s)
        cells=set()
        for track in normalized:
            cx=track["position"][0]+track["velocity"][0]*t
            cy=track["position"][1]+track["velocity"][1]*t
            uncertainty=track["residual_rms_m"] + float(process_noise_m_per_sqrt_s)*math.sqrt(t)
            radius=track["radius_m"]+float(robot_radius_m)+float(safety_margin_m)+uncertainty+cell_cover_radius
            min_x=max(0,math.floor((cx-radius-ox)/cell_size_m))
            max_x=min(width-1,math.ceil((cx+radius-ox)/cell_size_m))
            min_y=max(0,math.floor((cy-radius-oy)/cell_size_m))
            max_y=min(height-1,math.ceil((cy+radius-oy)/cell_size_m))
            for gy in range(min_y,max_y+1):
                for gx in range(min_x,max_x+1):
                    px=ox+(gx+0.5)*cell_size_m
                    py=oy+(gy+0.5)*cell_size_m
                    if math.hypot(px-cx,py-cy)<=radius:
                        cells.add((gx,gy))
        blocked.append([[x,y] for x,y in sorted(cells)])
    for track in normalized:
        summaries.append({"track_id":track["track_id"],"estimated_velocity_xy_m_s":track["velocity"],
                          "fit_residual_rms_m":track["residual_rms_m"]})
    return {"status":"FORECAST_READY","reason":"past_observation_constant_velocity_with_inflation",
            "forecast_steps":horizon_steps+1,"dynamic_blocked_by_t":blocked,
            "track_forecasts":summaries,
            "uncertainty_model":"fit_residual_rms_plus_process_noise_sqrt_time",
            "limitations":["constant-velocity extrapolation; abrupt acceleration is not modeled",
                           "track association and missed detections are outside this module",
                           "grid rasterization is a conservative XY proxy, not swept-volume verification",
                           "simulation benchmark only; not a physical safety controller"]}
