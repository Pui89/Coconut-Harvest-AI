#!/usr/bin/env python3
"""Deterministically generate six SVG figures from the versioned evidence manifest."""
import argparse, html, json, hashlib
from pathlib import Path
W,H=900,540
COLORS=['#374151','#9ca3af','#d1d5db','#6b7280']
def svg_chart(title,subtitle,categories,series,ymax,unit,meta,errors=None):
    left,right,top,bottom=90,30,85,105
    pw,ph=W-left-right,H-top-bottom
    n=len(categories); ns=len(series); group=pw/n; bw=min(44,group/(ns+1))
    parts=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',
      '<title>'+html.escape(title)+'</title>','<desc>'+html.escape(subtitle)+'</desc>',
      '<metadata>'+html.escape(json.dumps(meta,sort_keys=True,separators=(',',':')) )+'</metadata>',
      '<rect width="100%" height="100%" fill="#ffffff"/>',
      f'<text x="{left}" y="36" font-family="Arial,sans-serif" font-size="24" font-weight="bold">{html.escape(title)}</text>',
      f'<text x="{left}" y="61" font-family="Arial,sans-serif" font-size="13" fill="#4b5563">{html.escape(subtitle)}</text>']
    for t in range(6):
        v=ymax*t/5; y=top+ph-(v/ymax)*ph
        parts.append(f'<line x1="{left}" y1="{y:.1f}" x2="{W-right}" y2="{y:.1f}" stroke="#e5e7eb"/>')
        parts.append(f'<text x="{left-12}" y="{y+4:.1f}" text-anchor="end" font-family="Arial,sans-serif" font-size="12" fill="#374151">{v:.2f}</text>')
    parts.append(f'<line x1="{left}" y1="{top+ph}" x2="{W-right}" y2="{top+ph}" stroke="#111827"/>')
    for i,cat in enumerate(categories):
        center=left+group*(i+.5)
        for j,ser in enumerate(series):
            x=center+(j-(ns-1)/2)*bw*1.12-bw/2; val=ser['values'][i]; bh=max(0,val/ymax*ph); y=top+ph-bh
            parts.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{COLORS[j%len(COLORS)]}" stroke="#111827" stroke-width="0.7"/>')
            if ser.get('errors'):
                lo,hi=ser['errors'][i]; ylo=top+ph-(lo/ymax)*ph; yhi=top+ph-(hi/ymax)*ph; cx=x+bw/2
                parts.append(f'<line x1="{cx:.1f}" y1="{yhi:.1f}" x2="{cx:.1f}" y2="{ylo:.1f}" stroke="#111827" stroke-width="1.5"/><line x1="{cx-6:.1f}" y1="{yhi:.1f}" x2="{cx+6:.1f}" y2="{yhi:.1f}" stroke="#111827"/><line x1="{cx-6:.1f}" y1="{ylo:.1f}" x2="{cx+6:.1f}" y2="{ylo:.1f}" stroke="#111827"/>')
            parts.append(f'<text x="{x+bw/2:.1f}" y="{max(top+12,y-7):.1f}" text-anchor="middle" font-family="Arial,sans-serif" font-size="10" fill="#111827">{val:.2f}</text>')
        parts.append(f'<text x="{center:.1f}" y="{top+ph+25}" text-anchor="middle" font-family="Arial,sans-serif" font-size="12" fill="#111827">{html.escape(cat)}</text>')
    lx=left; ly=H-28
    for j,ser in enumerate(series):
        x=lx+j*190
        parts.append(f'<rect x="{x}" y="{ly-12}" width="14" height="14" fill="{COLORS[j%len(COLORS)]}" stroke="#111827" stroke-width="0.5"/>')
        parts.append(f'<text x="{x+21}" y="{ly}" font-family="Arial,sans-serif" font-size="12" fill="#111827">{html.escape(ser["name"])}</text>')
    parts.append(f'<text x="18" y="{top+ph/2}" transform="rotate(-90 18 {top+ph/2})" text-anchor="middle" font-family="Arial,sans-serif" font-size="13">{html.escape(unit)}</text>')
    parts.append('</svg>')
    return '\n'.join(parts)+'\n'
def generate(data,manifest_sha):
    meta={'source_commits':data['source_commits'],'source_artifact_ids':[x['artifact_id'] for x in data['source_artifacts']],'source_manifest_sha256':manifest_sha,'generator':'research/three-volume/tools/generate_paper_figures.py'}
    out={}
    c1=data['c01']['paired_histogram']; out['v1_macro_f1_ci.svg']=svg_chart('C01 paired palette-independence effect','Histogram macro-F1 difference (class-correlated minus label-independent); 95% family-cluster intervals',[str(x['seed'])[-2:] for x in c1],[{'name':'Paired macro-F1 difference','values':[x['delta'] for x in c1],'errors':[x['delta_ci'] for x in c1]}],.65,'Macro-F1 difference',meta)
    c2=data['c02']['conditions']; out['v2_localization_precision_recall.svg']=svg_chart('C02 held-out localization metrics','Pooled across synthetic seeds; family-cluster 95% intervals',['Nominal','Intermediate','Stress'],[
      {'name':'Precision','values':[x['precision'] for x in c2],'errors':[x['precision_ci'] for x in c2]},
      {'name':'Recall','values':[x['recall'] for x in c2],'errors':[x['recall_ci'] for x in c2]},
      {'name':'F1','values':[x['f1'] for x in c2],'errors':[x['f1_ci'] for x in c2]}],1.0,'Score',meta)
    cats=[]; raw=[]; cal=[]
    for cond in c2:
      for ax,i in [('x',0),('y',1),('z',2)]: cats.append(cond['name']+' '+ax); raw.append(cond['raw_xyz'][i]); cal.append(cond['cal_xyz'][i])
    out['v2_uncertainty_coverage.svg']=svg_chart('C02 marginal 95% axis coverage','Raw versus validation-only corrected marginal coverage; not joint 3D coverage',cats,[{'name':'Raw','values':raw},{'name':'Corrected','values':cal}],1.0,'Coverage',meta)
    p=data['c03']['planner']; out['v3_planner_collision_rate.svg']=svg_chart('C03 dynamic planner collision rate','Oracle methods receive exact future occupancy; predicted method sees only two past observations', ['Static 200','Oracle 200','Static 400','Predicted 400','Oracle 400'],[{'name':'Collision rate','values':[p['static_200'],p['oracle_200'],p['static_400'],p['predicted_400'],p['oracle_400']]}],.5,'Collision rate',meta)
    r=data['c03']['retreat']; out['v3_dynamic_retreat_outcomes.svg']=svg_chart('C03 generic-arm retreat outcomes','500 synthetic scenarios; sampled temporal reference', ['Verified','STOP_HOLD','Ref collision','Conservative stop'],[{'name':'Scenario count','values':[r['verified'],r['stop_hold'],r['reference_collision'],r['conservative_stops']]}],300,'Scenarios',meta)
    f=data['c03']['fault']; out['v3_compound_fault_outcomes.svg']=svg_chart('C03 compound-fault supervisor','500 scenarios; 1,400 injected events; no actuator commands', ['Fault events','STOP_HOLD','False-safe'],[{'name':'Count','values':[f['fault_events'],f['stop_hold'],f['false_safe']]}],1500,'Count',meta)
    return out
def main():
 p=argparse.ArgumentParser(); p.add_argument('--inputs',default='figure_inputs_20261231.json'); p.add_argument('--output-dir',default='figures'); p.add_argument('--check',action='store_true'); a=p.parse_args()
 manifest_bytes=Path(a.inputs).read_bytes(); data=json.loads(manifest_bytes); manifest_sha=hashlib.sha256(manifest_bytes).hexdigest(); out=generate(data,manifest_sha); dest=Path(a.output_dir); dest.mkdir(parents=True,exist_ok=True)
 bad=[]
 for name,content in out.items():
  path=dest/name
  if a.check:
   if not path.exists() or path.read_text(encoding='utf-8')!=content: bad.append(name)
  else: path.write_text(content,encoding='utf-8')
 if bad: raise SystemExit('figure regeneration mismatch: '+', '.join(bad))
 print(json.dumps({'figures':sorted(out),'mode':'check' if a.check else 'write','count':len(out)},indent=2))
if __name__=='__main__': main()
