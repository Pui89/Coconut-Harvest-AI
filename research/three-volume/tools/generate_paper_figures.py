#!/usr/bin/env python3
"""Deterministically regenerate six publication SVGs from a versioned evidence manifest."""
import argparse, hashlib, html, json
from pathlib import Path
W,H=900,520
FILL=['#374151','#9ca3af','#d1d5db']
def chart(title,subtitle,cats,vals,ymax,unit,meta,errs=None):
    left,right,top,bottom=90,25,90,105; pw=W-left-right; ph=H-top-bottom; n=len(cats); slot=pw/n; bw=min(52,slot*.55)
    z=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">',f'<title>{html.escape(title)}</title>',f'<desc>{html.escape(subtitle)}</desc>',f'<metadata>{html.escape(json.dumps(meta,sort_keys=True,separators=(",",":")))}</metadata>','<rect width="100%" height="100%" fill="#fff"/>',f'<text x="{left}" y="38" font-family="Arial" font-size="24" font-weight="bold">{html.escape(title)}</text>',f'<text x="{left}" y="62" font-family="Arial" font-size="13" fill="#4b5563">{html.escape(subtitle)}</text>']
    for k in range(6):
        v=ymax*k/5; y=top+ph-v/ymax*ph; z.append(f'<line x1="{left}" y1="{y:.1f}" x2="{W-right}" y2="{y:.1f}" stroke="#e5e7eb"/>'); z.append(f'<text x="{left-10}" y="{y+4:.1f}" text-anchor="end" font-family="Arial" font-size="11">{v:.2f}</text>')
    z.append(f'<line x1="{left}" y1="{top+ph}" x2="{W-right}" y2="{top+ph}" stroke="#111827"/>')
    for i,(cat,val) in enumerate(zip(cats,vals)):
        x=left+slot*(i+.5)-bw/2; bh=max(0,val/ymax*ph); y=top+ph-bh; z.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bw:.1f}" height="{bh:.1f}" fill="{FILL[i%3]}" stroke="#111827" stroke-width=".7"/>')
        if errs:
            lo,hi=errs[i]; yy1=top+ph-hi/ymax*ph; yy2=top+ph-lo/ymax*ph; cx=x+bw/2; z.append(f'<line x1="{cx:.1f}" y1="{yy1:.1f}" x2="{cx:.1f}" y2="{yy2:.1f}" stroke="#111827" stroke-width="1.5"/><line x1="{cx-6:.1f}" y1="{yy1:.1f}" x2="{cx+6:.1f}" y2="{yy1:.1f}" stroke="#111827"/><line x1="{cx-6:.1f}" y1="{yy2:.1f}" x2="{cx+6:.1f}" y2="{yy2:.1f}" stroke="#111827"/>')
        z.append(f'<text x="{x+bw/2:.1f}" y="{max(top+12,y-7):.1f}" text-anchor="middle" font-family="Arial" font-size="10">{val:.2f}</text>'); z.append(f'<text x="{left+slot*(i+.5):.1f}" y="{top+ph+25}" text-anchor="middle" font-family="Arial" font-size="11">{html.escape(cat)}</text>')
    z.append(f'<text x="18" y="{top+ph/2}" transform="rotate(-90 18 {top+ph/2})" text-anchor="middle" font-family="Arial" font-size="13">{html.escape(unit)}</text>'); z.append('</svg>'); return '\n'.join(z)+'\n'
def generate(d,manifest_sha):
    meta={'manifest_sha256':manifest_sha,'source_artifact_ids':[x['artifact_id'] for x in d['source_artifacts']],'source_commits':d['source_commits']}; out={}
    a=d['c01']['paired_histogram']; out['v1_macro_f1_ci.svg']=chart('C01 palette shortcut effect','Paired histogram macro-F1 difference; 95% family-cluster intervals',[str(x['seed'])[-2:] for x in a],[x['delta'] for x in a],.65,'Macro-F1 difference',meta,[x['delta_ci'] for x in a])
    c=d['c02']['conditions']; cats=[]; vals=[]; err=[]
    for x in c:
        for label,key,ci in [('P','precision','precision_ci'),('R','recall','recall_ci'),('F1','f1','f1_ci')]: cats.append(x['name'][0]+'-'+label); vals.append(x[key]); err.append(x[ci])
    out['v2_localization_precision_recall.svg']=chart('C02 held-out localization metrics','Pooled across seeds; family-cluster 95% intervals',cats,vals,1.0,'Score',meta,err)
    cats=[x['name'][0] for x in c]; raw=[x['raw_xyz'][2] for x in c]; cal=[x['cal_xyz'][2] for x in c]
    out['v2_uncertainty_coverage.svg']=chart('C02 marginal z-axis coverage','Raw versus validation-only corrected; not joint 3D coverage',[v+' raw' for v in cats]+[v+' corrected' for v in cats],raw+cal,1.0,'Coverage',meta)
    p=d['c03']['planner']; out['v3_planner_collision_rate.svg']=chart('C03 dynamic planner collision rate','Oracle receives exact future occupancy; predictor sees two past observations',['Static200','Oracle200','Static400','Predict400','Oracle400'],[p['static_200'],p['oracle_200'],p['static_400'],p['predicted_400'],p['oracle_400']],.5,'Collision rate',meta)
    r=d['c03']['retreat']; out['v3_dynamic_retreat_outcomes.svg']=chart('C03 generic-arm retreat outcomes','500 synthetic scenarios; sampled temporal reference',['Verified','STOP_HOLD','Ref collision','Conservative'],[r['verified'],r['stop_hold'],r['reference_collision'],r['conservative_stops']],300,'Scenarios',meta)
    f=d['c03']['fault']; out['v3_compound_fault_outcomes.svg']=chart('C03 compound-fault supervisor','500 scenarios; 1,400 injected events; no actuator commands',['Fault events','STOP_HOLD','False-safe'],[f['fault_events'],f['stop_hold'],f['false_safe']],1500,'Count',meta)
    return out
def main():
    p=argparse.ArgumentParser(); p.add_argument('--inputs',default='figure_inputs_20261231.json'); p.add_argument('--output-dir',default='figures'); p.add_argument('--check',action='store_true'); a=p.parse_args(); raw=Path(a.inputs).read_bytes(); d=json.loads(raw); out=generate(d,hashlib.sha256(raw).hexdigest()); dest=Path(a.output_dir); dest.mkdir(parents=True,exist_ok=True); bad=[]
    for n,c in out.items():
        f=dest/n
        if a.check:
            if not f.exists() or f.read_text(encoding='utf-8')!=c: bad.append(n)
        else: f.write_text(c,encoding='utf-8')
    if bad: raise SystemExit('regeneration mismatch: '+', '.join(bad))
    print(json.dumps({'mode':'check' if a.check else 'write','count':len(out),'files':sorted(out)},indent=2))
if __name__=='__main__': main()
