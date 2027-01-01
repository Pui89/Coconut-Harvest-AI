#!/usr/bin/env python3
"""Deterministic 2D grid A* planner with conservative circular footprint inflation."""
from __future__ import annotations
import heapq, math

def plan(grid,start,goal,*,footprint_radius_cells=0,allow_diagonal=False):
    if not isinstance(grid,list) or not grid or not isinstance(grid[0],list) or not grid[0]: raise ValueError("grid must be a non-empty rectangular list")
    h,w=len(grid),len(grid[0])
    if any(not isinstance(row,list) or len(row)!=w for row in grid) or any(not isinstance(v,bool) for row in grid for v in row): raise ValueError("grid cells must be booleans; true=blocked")
    if isinstance(footprint_radius_cells,bool) or not isinstance(footprint_radius_cells,int) or footprint_radius_cells<0: raise ValueError("footprint radius must be a non-negative integer")
    for p in (start,goal):
        if not isinstance(p,(list,tuple)) or len(p)!=2 or any(isinstance(v,bool) or not isinstance(v,int) for v in p): raise ValueError("start/goal must be integer x,y")
    sx,sy=start; gx,gy=goal
    if not (0<=sx<w and 0<=gx<w and 0<=sy<h and 0<=gy<h): raise ValueError("start/goal outside grid")
    blocked=set()
    for y,row in enumerate(grid):
        for x,value in enumerate(row):
            if value:
                for dy in range(-footprint_radius_cells,footprint_radius_cells+1):
                    for dx in range(-footprint_radius_cells,footprint_radius_cells+1):
                        if dx*dx+dy*dy<=footprint_radius_cells**2:
                            xx,yy=x+dx,y+dy
                            if 0<=xx<w and 0<=yy<h: blocked.add((xx,yy))
    if (sx,sy) in blocked or (gx,gy) in blocked: return {"status":"NO_PATH","path":[],"cost":None,"reason":"start_or_goal_blocked_after_inflation"}
    moves=[(0,-1,1),( -1,0,1),(1,0,1),(0,1,1)]
    if allow_diagonal: moves += [(-1,-1,math.sqrt(2)),(1,-1,math.sqrt(2)),(-1,1,math.sqrt(2)),(1,1,math.sqrt(2))]
    def heuristic(x,y): return math.hypot(gx-x,gy-y) if allow_diagonal else abs(gx-x)+abs(gy-y)
    frontier=[(heuristic(sx,sy),0.0,sy,sx)]; cost={(sx,sy):0.0}; parent={}; closed=set()
    while frontier:
        _,g,y,x=heapq.heappop(frontier); p=(x,y)
        if p in closed: continue
        if p==(gx,gy):
            path=[p]
            while p in parent: p=parent[p]; path.append(p)
            path.reverse(); return {"status":"PATH_FOUND","path":[list(v) for v in path],"cost":g,"reason":"grid_astar_simulation"}
        closed.add(p)
        for dx,dy,step in moves:
            nx,ny=x+dx,y+dy
            if not(0<=nx<w and 0<=ny<h) or (nx,ny) in blocked or (nx,ny) in closed: continue
            if dx and dy and ((x+dx,y) in blocked or (x,y+dy) in blocked): continue
            ng=g+step
            if ng<cost.get((nx,ny),float("inf")):
                cost[(nx,ny)]=ng; parent[(nx,ny)]=(x,y); heapq.heappush(frontier,(ng+heuristic(nx,ny),ng,ny,nx))
    return {"status":"NO_PATH","path":[],"cost":None,"reason":"grid_astar_exhausted"}
