"""Observation-only velocity/acceleration hazard forecasting for Volume 3.

Forecasts use timestamped past observations only. A quadratic constant-
acceleration fit can represent simple curved/turning trajectories; excessive
observation gaps and explicit identity switches fail closed. The conservative
XY grid remains a simulation proxy, not a physical safety controller or
continuous collision proof.
"""
from __future__ import annotations
import math


def _finite(value):
    return not isinstance(value, bool) and isinstance(value, (int, float)) and math.isfinite(float(value))


def _solve3(matrix, vector):
    """Solve a 3x3 linear system by pivoted Gauss-Jordan elimination."""
    a=[list(map(float,row))+[float(vector[i])] for i,row in enumerate(matrix)]
    for col in range(3):
        pivot=max(range(col,3),key=lambda row:abs(a[row][col]))
        if abs(a[pivot][col])<1e-12:
            raise ValueError("degenerate_quadratic_track_fit")
        a[col],a[pivot]=a[pivot],a[col]
        scale=a[col][col]
        a[col]=[v/scale for v in a[col]]
        for row in range(3):
            if row==col: continue
            factor=a[row][col]
            a[row]=[a[row][j]-factor*a[col][j] for j in range(4)]
    return [a[i][3] for i in range(3)]


def forecast_grid_occupancy(
    tracks, *, width, height, origin_xy_m, cell_size_m, horizon_steps,
    step_dt_s, robot_radius_m=0.0, safety_margin_m=0.0,
    process_noise_m_per_sqrt_s=0.0, min_observations=2,
    motion_model="constant_velocity", max_observation_gap_s=None,
):
    """Forecast blocked grid cells from past-only track observations.

    tracks is a list of {track_id, radius_m, observations:[{time_s,x_m,y_m}]}.
    At least min_observations distinct timestamps are required per track.
    motion_model selects least-squares constant velocity or quadratic
    constant acceleration. Residual RMS and process noise inflate obstacle
    radius. Excessive gaps and explicit track-ID changes fail closed.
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
    if motion_model not in ("constant_velocity","constant_acceleration"):
        raise ValueError("motion_model must be constant_velocity or constant_acceleration")
    if max_observation_gap_s is not None and (not _finite(max_observation_gap_s) or max_observation_gap_s<=0):
        raise ValueError("max_observation_gap_s must be finite and positive")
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
        if motion_model=="constant_acceleration" and len(points)<max(3,min_observations):
            return {"status":"STOP_HOLD","reason":"insufficient_history_for_acceleration_fit","track_id":tid,
                    "dynamic_blocked_by_t":[],"track_forecasts":[]}
        for item in obs:
            if "track_id" in item and str(item["track_id"])!=tid:
                return {"status":"STOP_HOLD","reason":"track_identity_switch","track_id":tid,
                        "dynamic_blocked_by_t":[],"track_forecasts":[]}
        if max_observation_gap_s is not None and any((b[0]-a[0])>max_observation_gap_s for a,b in zip(points,points[1:])):
            return {"status":"STOP_HOLD","reason":"missed_detection_gap_exceeded","track_id":tid,
                    "dynamic_blocked_by_t":[],"track_forecasts":[]}
        if len({p[0] for p in points}) != len(points):
            return {"status":"STOP_HOLD","reason":"duplicate_observation_timestamps","track_id":tid,
                    "dynamic_blocked_by_t":[],"track_forecasts":[]}
        t0=points[-1][0]
        ts=[p[0]-t0 for p in points]
        if any(b<=a for a,b in zip([p[0] for p in points],[p[0] for p in points][1:])):
            return {"status":"STOP_HOLD","reason":"non_monotonic_observations","track_id":tid,
                    "dynamic_blocked_by_t":[],"track_forecasts":[]}
        if motion_model=="constant_acceleration":
            sums=[sum(t**power for t in ts) for power in range(5)]
            design=[[sums[4],sums[3],sums[2]],[sums[3],sums[2],sums[1]],[sums[2],sums[1],len(ts)]]
            coefficients=[]
            for axis in (1,2):
                target=[sum((ts[i]**power)*points[i][axis] for i in range(len(points))) for power in (2,1,0)]
                coefficients.append(_solve3(design,target))
            acceleration=[2.0*coefficients[axis][0] for axis in range(2)]
            slopes=[coefficients[axis][1] for axis in range(2)]
            position=[coefficients[axis][2] for axis in range(2)]
            def predict(axis,t): return coefficients[axis][0]*t*t+coefficients[axis][1]*t+coefficients[axis][2]
        else:
            mean_t=sum(ts)/len(ts)
            denom=sum((t-mean_t)**2 for t in ts)
            if denom <= 1e-12:
                return {"status":"STOP_HOLD","reason":"degenerate_track_timestamps","track_id":tid,
                        "dynamic_blocked_by_t":[],"track_forecasts":[]}
            means=[sum(p[k] for p in points)/len(points) for k in (1,2)]
            slopes=[]
            for axis in (1,2):
                slopes.append(sum((ts[i]-mean_t)*(points[i][axis]-means[axis-1]) for i in range(len(points)))/denom)
            position=[means[i]-slopes[i]*mean_t for i in range(2)]
            acceleration=[0.0,0.0]
            def predict(axis,t): return position[axis]+slopes[axis]*t
        residuals=[]
        for t,x,y in points:
            residuals.append(math.hypot(x-predict(0,t-t0),y-predict(1,t-t0)))
        residual_rms=math.sqrt(sum(v*v for v in residuals)/len(residuals))
        normalized.append({"track_id":tid,"radius_m":float(radius),"last_time_s":t0,
                           "position":position,"velocity":slopes,"acceleration":acceleration,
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
            cx=track["position"][0]+track["velocity"][0]*t+0.5*track["acceleration"][0]*t*t
            cy=track["position"][1]+track["velocity"][1]*t+0.5*track["acceleration"][1]*t*t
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
        centres=[]
        for step in range(horizon_steps+1):
            t=step*float(step_dt_s)
            centres.append([track["position"][axis]+track["velocity"][axis]*t+0.5*track["acceleration"][axis]*t*t for axis in range(2)])
        summaries.append({"track_id":track["track_id"],"estimated_velocity_xy_m_s":track["velocity"],
                          "estimated_acceleration_xy_m_s2":track["acceleration"],
                          "predicted_centres_xy_m":centres,"fit_residual_rms_m":track["residual_rms_m"]})
    return {"status":"FORECAST_READY","reason":"past_observation_"+motion_model+"_with_inflation",
            "forecast_steps":horizon_steps+1,"dynamic_blocked_by_t":blocked,
            "track_forecasts":summaries,
            "motion_model":motion_model,"uncertainty_model":"fit_residual_rms_plus_process_noise_sqrt_time",
            "limitations":["quadratic constant-acceleration fitting is a simplified model, not arbitrary maneuver prediction",
                           "silent identity switches cannot be detected without trustworthy track identity metadata",
                           "missed-detection gaps above the declared threshold fail closed; recovery after long occlusion is not modeled",
                           "grid rasterization is a conservative XY proxy, not swept-volume verification",
                           "simulation benchmark only; not a physical safety controller"]}
