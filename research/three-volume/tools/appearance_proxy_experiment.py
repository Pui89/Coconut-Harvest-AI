#!/usr/bin/env python3
"""Synthetic numeric-RGB proxy experiment for Volume 1; not an image renderer."""
from __future__ import annotations
import argparse, hashlib, json, math, random
from pathlib import Path

CLASSES=("young_green","mature_green","yellow","brown_aging")
PALETTE={"young_green":(0.18,0.48,0.16),"mature_green":(0.30,0.43,0.12),"yellow":(0.82,0.70,0.16),"brown_aging":(0.38,0.22,0.10)}

def split_family(family):
    b=int(hashlib.sha256(family.encode()).hexdigest()[:8],16)%100
    return "train" if b<80 else ("validation" if b<90 else "test")

def generate(count=4000,seed=20261228):
    if count<100 or seed<0: raise ValueError("count must be >=100 and seed non-negative")
    rng=random.Random(seed); rows=[]
    for i in range(count):
        label=CLASSES[i%4]; family=f"appearance-family-{seed}-{i//4:06d}"
        base=PALETTE[label]; light=rng.uniform(.55,1.35); noise=rng.uniform(.005,.045)
        rgb=[max(0.0,min(1.0,base[j]*light+rng.gauss(0,noise))) for j in range(3)]
        occlusion=rng.random(); exposure=rng.uniform(.75,1.25)
        rgb=[max(0.0,min(1.0,v*exposure)) for v in rgb]
        features=rgb+[sum(rgb)/3,max(rgb)-min(rgb),rgb[1]-rgb[0],rgb[0]-rgb[2],occlusion,exposure]
        rows.append({"sample_id":f"appearance-{seed}-{i:07d}","scene_family_id":family,
          "split":split_family(family),"label":label,"features":[round(v,8) for v in features],
          "lighting_factor":round(light,6),"occlusion_fraction":round(occlusion,6),"seed":seed})
    return rows

def _softmax(z):
    m=max(z); e=[math.exp(max(-60,min(60,x-m))) for x in z]; s=sum(e); return [v/s for v in e]

def train(rows,epochs=180,lr=.7,l2=.01):
    train_rows=[r for r in rows if r["split"]=="train"]
    if not train_rows: raise ValueError("no train rows")
    n=len(train_rows[0]["features"]); means=[sum(r["features"][j] for r in train_rows)/len(train_rows) for j in range(n)]
    scales=[max(1e-6,math.sqrt(sum((r["features"][j]-means[j])**2 for r in train_rows)/len(train_rows))) for j in range(n)]
    x=[([(r["features"][j]-means[j])/scales[j] for j in range(n)],CLASSES.index(r["label"])) for r in train_rows]
    w=[[0.0]*n for _ in CLASSES]; b=[0.0]*len(CLASSES)
    for _ in range(epochs):
        gw=[[0.0]*n for _ in CLASSES]; gb=[0.0]*len(CLASSES)
        for v,y in x:
            p=_softmax([b[c]+sum(w[c][j]*v[j] for j in range(n)) for c in range(len(CLASSES))])
            for c in range(len(CLASSES)):
                e=p[c]-(c==y); gb[c]+=e
                for j in range(n): gw[c][j]+=e*v[j]
        rate=lr/len(x)
        for c in range(len(CLASSES)):
            b[c]-=rate*gb[c]
            for j in range(n): w[c][j]-=rate*(gw[c][j]+l2*w[c][j])
    return {"mean":means,"scale":scales,"weights":w,"biases":b,"epochs":epochs}

def evaluate(rows,model):
    matrix={a:{p:0 for p in CLASSES} for a in CLASSES}
    test=[r for r in rows if r["split"]=="test"]
    for r in test:
        v=[(r["features"][j]-model["mean"][j])/model["scale"][j] for j in range(len(model["mean"]))]
        p=_softmax([model["biases"][c]+sum(model["weights"][c][j]*v[j] for j in range(len(v))) for c in range(len(CLASSES))])
        matrix[r["label"]][CLASSES[max(range(4),key=lambda k:p[k])]]+=1
    scores=[]
    for c in CLASSES:
        tp=matrix[c][c]; fp=sum(matrix[a][c] for a in CLASSES if a!=c); fn=sum(matrix[c][p] for p in CLASSES if p!=c)
        precision=tp/(tp+fp) if tp+fp else 0; recall=tp/(tp+fn) if tp+fn else 0
        scores.append(2*precision*recall/(precision+recall) if precision+recall else 0)
    return {"train_records":sum(r["split"]=="train" for r in rows),"validation_records":sum(r["split"]=="validation" for r in rows),
      "test_records":len(test),"confusion_matrix":matrix,"per_class_f1":dict(zip(CLASSES,scores)),
      "macro_f1":sum(scores)/len(scores),"evidence_scope":"synthetic numeric RGB feature proxy only; not rendered images, real imagery, biological maturity, or field performance"}

def run(count=4000,seed=20261228):
    rows=generate(count,seed); model=train(rows); result=evaluate(rows,model)
    result.update({"seed":seed,"generator":"appearance-proxy-0.1","model":"standard-library multinomial logistic regression"})
    return result

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--count",type=int,default=4000); ap.add_argument("--seed",type=int,default=20261228); ap.add_argument("--output",type=Path)
    a=ap.parse_args(); result=run(a.count,a.seed); s=json.dumps(result,indent=2,sort_keys=True)
    if a.output: a.output.parent.mkdir(parents=True,exist_ok=True); a.output.write_text(s+"\n",encoding="utf-8")
    print(s)
if __name__=="__main__": main()
