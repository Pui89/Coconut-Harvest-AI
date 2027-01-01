#!/usr/bin/env python3
"""Deterministic time-expanded A* for grid hazards with known future occupancy.

Simulation benchmark only: future obstacle occupancy is supplied as a schedule;
this is not a perception, prediction, or physical motion-planning system.
"""
from __future__ import annotations
import heapq, math

def plan_time_expanded(grid,start,goal,dynamic_blocked_by_t,*,horizon,allow_wait=True):
    if not isinstance(grid,list) or not grid or not isinstance(grid[0],list) or not grid[0]: raise ValueError("grid must be non-empty")
    h,w=len(grid),len(grid[0])
    if any(not isinstance(r,list) or len(r)!=w for r in grid) or any(not isinstance(v,bool) for r in grid for v in r): raise ValueError("grid must be rectangular booleans")
    if any(isinstance(v,bool) or not isinstance(v,int) for v in start+goal) or len(start)!=2 or len(goal)!=2: raise ValueError("start and goal must be integer x,y")
    if isinstance(horizon,bool) or not isinstance(horizon,int) or horizon<0: raise ValueError("horizon must be non-negative integer")
    if not isinstance(allow_wait,bool): raise ValueError("allow_wait must be boolean")
    for x,y in (start,goal):
        if not(0<=x<w and 0<=y<h): raise ValueError("start/goal outside grid")
    if not isinstance(dynamic_blocked_by_t,list) or len(dynamic_blocked_by_t)<horizon+1: raise ValueError("dynamic occupancy schedule must cover t=0..horizon")
    dynamic=[]
    for t,items in enumerate(dynamic_blocked_by_t[:horizon+1]):
        cells=set()
        for p in items:
            if not isinstance(p,(list,tuple)) or len(p)!=2 or any(isinstance(v,bool) or not isinstance(v,int) for v in p): raise ValueError(f"invalid dynamic cell at t={t}")
            cells.add(tuple(p))
        dynamic.append(cells)
    def blocked(x,y,t): return grid[y][x] or (x,y) in dynamic[t]
    sx,sy=start; gx,gy=goal
    if blocked(sx,sy,0): return {"status":"NO_PATH","path":[],"reason":"start_blocked_at_t0"}
    moves=[(0,-1),( -1,0),(1,0),(0,1)]
    if allow_wait: moves.append((0,0))
    def heuristic(x,y): return abs(gx-x)+abs(gy-y)
    start_state=(sx,sy,0); frontier=[(heuristic(sx,sy),0,sx,sy,0)]
    cost={start_state:0}; parent={}; closed=set()
    while frontier:
        _,g,x,y,t=heapq.heappop(frontier); state=(x,y,t)
        if state in closed: continue
        if (x,y)==(gx,gy):
            path=[state]
            while path[-1] in parent: path.append(parent[path[-1]])
            path.reverse()
            return {"status":"PATH_FOUND","path":[{"x":a,"y":b,"t":c} for a,b,c in path],
                    "cost":g,"reason":"time_expanded_grid_astar","wait_steps":sum(path[i][:2]==path[i-1][:2] for i in range(1,len(path)))}
        closed.add(state)
        if t>=horizon: continue
        for dx,dy in moves:
            nx,ny,nt=x+dx,y+dy,t+1
            if not(0<=nx<w and 0<=ny<h) or blocked(nx,ny,nt): continue
            # A cell occupied by a moving obstacle at the next time step is forbidden.
            nxt=(nx,ny,nt); ng=g+1
            if ng<cost.get(nxt,float("inf")):
                cost[nxt]=ng; parent[nxt]=state
                heapq.heappush(frontier,(ng+heuristic(nx,ny),ng,nx,ny,nt))
    return {"status":"NO_PATH","path":[],"cost":None,"reason":"time_expanded_search_exhausted"}
