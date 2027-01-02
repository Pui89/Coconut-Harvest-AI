#!/usr/bin/env python3
"""Supplementary observable constant-velocity hazard prediction benchmark.
Pure Python standard library; family-disjoint validation/test; separate from oracle CI campaign.
"""
from __future__ import annotations
import argparse,heapq,json,math,pathlib,random
W=20;H=20;START=(1,10);GOAL=(18,10);HORIZON=30
def true_hazard_path(variant,turn_at):
 path=[(10,1)]
 for t in range(1,HORIZON+1):
  x,y=path[-1]
  if variant==0:y=min(H-1,y+1)
  elif variant==1:
   if t<=turn_at or t%2==0:y=min(H-1,y+1)
  elif variant==2:y=max(0,y-1) if t>turn_at else min(H-1,y+1)
  else:
   if t<=turn_at:y=min(H-1,y+1)
   else:x=min(W-1,x+5)
  path.append((x,y))
 return path
def predict_path():return [(10,min(H-1,1+t)) for t in range(HORIZON+1)]
def inflate(path,radius):
 out=[]
 for x,y in path:
  cells=set()
  for dx in range(-radius,radius+1):
   for dy in range(-radius,radius+1):
    xx,yy=x+dx,y+dy
    if 0<=xx<W and 0<=yy<H:cells.add((xx,yy))
  out.append(cells)
 return out
def astar(dynamic_occ=None,allow_wait=False):
 start=(START[0],START[1],0);pq=[(34,0,start)];parent={};cost={start:0};found=None
 moves=[(1,0),(-1,0),(0,1),(0,-1)]+([(0,0)] if allow_wait else [])
 while pq:
  _,g,s=heapq.heappop(pq);x,y,t=s
  if g!=cost.get(s):continue
  if (x,y)==GOAL:found=s;break
  if t>=HORIZON:continue
  nt=t+1
  for dx,dy in moves:
   nx,ny=x+dx,y+dy
   if not(0<=nx<W and 0<=ny<H):continue
   if dynamic_occ is not None and ((nx,ny) in dynamic_occ[nt] or ((x,y) in dynamic_occ[nt] and (nx,ny) in dynamic_occ[t])):continue
   ns=(nx,ny,nt);ng=g+1
   if ng<cost.get(ns,10**9):
    cost[ns]=ng;parent[ns]=s;h=abs(GOAL[0]-nx)+abs(GOAL[1]-ny);heapq.heappush(pq,(ng+h,ng,ns))
 if found is None:return None
 path=[];s=found
 while True:
  path.append((s[0],s[1]))
  if s==start:break
  s=parent[s]
 return list(reversed(path))
def actual_collision(path,true_occ):
 if path is None:return None
 for t,p in enumerate(path):
  if t<len(true_occ) and p in true_occ[t]:return {'time_step':t,'robot_cell':list(p),'hazard_cells':[list(c) for c in sorted(true_occ[t])]}
  if t>0 and t<len(true_occ) and path[t-1] in true_occ[t] and p in true_occ[t-1]:return {'time_step':t,'edge_swap':True}
 return None
def scenario_rows():
 rows=[]
 for family in range(50):
  turn=6+(family%5)
  for variant in range(4):
   truth=true_hazard_path(variant,turn);rows.append({'scenario_id':f'family-{family:03d}-variant-{variant}','family_id':f'family-{family:03d}','family_index':family,'variant':variant,'turn_at':turn,'true_path':truth,'true_occupancy':[{p} for p in truth]})
 return rows
def evaluate(rows,radius):
 pred=predict_path();pred_occ=inflate(pred,radius);out=[]
 for r in rows:
  st=astar(None,False);pr=astar(pred_occ,True);oracle=astar(r['true_occupancy'],True);row={k:v for k,v in r.items() if k not in ('true_path','true_occupancy')}
  for name,path in (('static',st),('predicted',pr),('oracle',oracle)):
   row[name+'_path_found']=path is not None;row[name+'_path_length']=len(path)-1 if path else None;row[name+'_collision']=actual_collision(path,r['true_occupancy'])
  row['predicted_wait_steps']=sum(pr[i]==pr[i-1] for i in range(1,len(pr))) if pr else None
  row['prediction_rmse_cells']=math.sqrt(sum((pred[t][0]-r['true_path'][t][0])**2+(pred[t][1]-r['true_path'][t][1])**2 for t in range(HORIZON+1))/(HORIZON+1))
  row['prediction_max_error_cells']=max(math.dist(pred[t],r['true_path'][t]) for t in range(HORIZON+1));row['inflation_radius_cells']=radius;out.append(row)
 return out
def wilson(k,n):
 z=1.959963984540054;p=k/n;den=1+z*z/n;mid=(p+z*z/(2*n))/den;half=z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/den
 return [mid-half,mid+half]
def summarize(rows):
 s={}
 for name in ('static','predicted','oracle'):
  found=[r for r in rows if r[name+'_path_found']];coll=[r for r in found if r[name+'_collision'] is not None]
  s[name]={'scenarios':len(rows),'paths_found':len(found),'no_path':len(rows)-len(found),'actual_collisions':len(coll),'collision_rate_found':len(coll)/len(found) if found else None,'collision_free_paths':len(found)-len(coll),'mean_path_length':sum(r[name+'_path_length'] for r in found)/len(found) if found else None,'wilson_95':wilson(len(coll),len(found))}
 s['prediction']={'mean_rmse_cells':sum(r['prediction_rmse_cells'] for r in rows)/len(rows),'max_error_cells':max(r['prediction_max_error_cells'] for r in rows),'uncertainty_inflation_cells':rows[0]['inflation_radius_cells'] if rows else None}
 return s
def main():
 ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('output_json',type=pathlib.Path);a=ap.parse_args()
 allrows=scenario_rows();val=[r for r in allrows if r['family_index']<10];test=[r for r in allrows if r['family_index']>=10];validation={}
 for radius in (0,1,2,3):validation[str(radius)]=summarize(evaluate(val,radius))
 selected=min((validation[str(r)]['predicted']['actual_collisions'],validation[str(r)]['predicted']['mean_path_length'],r) for r in (0,1,2,3))[2]
 testrows=evaluate(test,selected);bootstrap={};families=sorted({r['family_id'] for r in testrows})
 for name in ('static','predicted','oracle'):
  groups={f:[r for r in testrows if r['family_id']==f] for f in families};rng=random.Random(20270102+len(name));vals=[]
  for _ in range(2000):
   draw=[families[rng.randrange(len(families))] for _ in families];sample=[r for f in draw for r in groups[f] if r[name+'_path_found']]
   vals.append(sum(r[name+'_collision'] is not None for r in sample)/len(sample) if sample else 0)
  vals.sort();bootstrap[name]={'replicates':2000,'family_count':len(families),'collision_rate_ci95':[vals[49],vals[1949]]}
 report={'benchmark':'observable constant-velocity hazard prediction versus oracle future occupancy','grid':[W,H],'start':START,'goal':GOAL,'horizon':HORIZON,
 'observations_available_to_predictor':{'t_minus_1':[10,0],'t0':[10,1]},'scenarios_total':len(allrows),'families_total':50,'variants_per_family':4,
 'split':{'validation_families':10,'validation_scenarios':len(val),'test_families':40,'test_scenarios':len(test)},
 'validation_radius_sensitivity':validation,'selected_inflation_radius_cells':selected,'held_out_test_summary':summarize(testrows),'held_out_family_bootstrap':bootstrap,
 'predicted_zero_collision_exact_one_sided_95_upper':1-0.05**(1/len(testrows)),
 'variant_breakdown':{str(v):{'scenarios':sum(r['variant']==v for r in testrows),'static_collisions':sum(r['variant']==v and r['static_collision'] is not None for r in testrows),'predicted_collisions':sum(r['variant']==v and r['predicted_collision'] is not None for r in testrows),'oracle_collisions':sum(r['variant']==v and r['oracle_collision'] is not None for r in testrows)} for v in range(4)},
 'held_out_test_raw_scenarios':testrows,
 'limitations':['Minimal deterministic grid crossing benchmark, not a realistic orchard simulator.','Predictor receives only two observed positions and extrapolates constant velocity; a Chebyshev cell radius is selected on validation families.','Oracle planner receives true future occupancy and is a non-deployable upper-bound baseline.','No sensor noise, occlusion, human/animal models, robot dynamics, braking or continuous geometry.','Validation and test share the same four motion-pattern families and turn-time range; no real distribution shift or field validation.','Supplementary result; do not pool with or replace the original CI planner campaign.']}
 a.output_json.parent.mkdir(parents=True,exist_ok=True);a.output_json.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n',encoding='utf-8');print(json.dumps({'selected_radius':selected,'test':report['held_out_test_summary'],'exact_upper':report['predicted_zero_collision_exact_one_sided_95_upper']},indent=2))
if __name__=='__main__':main()
