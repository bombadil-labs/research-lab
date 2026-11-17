#!/usr/bin/env python3
"""IG26-B-U1 frozen Rule54 finite census; Python stdlib, deterministic output.
Usage: python3 eca54_exact.py > eca54_output.json
"""
import json
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from math import log2
N=12
M=1<<N
CAPS={"none":1,"S0":4,"SH0":8,"SH1":8,"SX2":8,"SH2":16,"full":4096}
K={"Y1":4,"Y2":4,"Y12":16}
def f(l,c,r): return (54>>(4*l+2*c+r))&1
def step(x):
    return sum(f((x>>((i-1)%N))&1,(x>>i)&1,(x>>((i+1)%N))&1)<<i for i in range(N))
def frac(q): return f"{q.numerator}/{q.denominator}"
def val(q): return {"rational":frac(q),"decimal":float(q)}
def count(records,feat,target):
    d=defaultdict(Counter)
    for r in records:d[r["S"][feat]][r["Y"][target]]+=1
    return d
def census(rs,feat,target):
    cs=count(rs,feat,target); total=Fraction(0); worst=Fraction(0); entropy=0.
    for d in cs.values():
        n=sum(d.values())
        total+=n-Fraction(sum(v*v for v in d.values()),n)
        worst=max(worst,*[1-Fraction(v,n) for v in d.values()])
        for v in d.values(): entropy-=v/M*log2(v/n)
    return {"E":val(total/M),"E_max":val(worst),"H_bits":round(entropy,12)}
def heldout(train,test,feat,target,k):
    cs=count(train,feat,target); loss=Fraction(0); unseen=set()
    for r in test:
        label=r["S"][feat]; d=cs.get(label); n=sum(d.values()) if d else 0
        v=d[r["Y"][target]] if d else 0
        if d is None:unseen.add(label)
        loss+=1-Fraction(v+1,n+k)
    return {"risk":val(loss/len(test)),"unseen_labels":len(unseen),
       "unseen_examples":sum(r["S"][feat] in unseen for r in test)}
def pair(rs,feat):
    seen={}
    for r in rs:
        label=r["S"][feat]
        if label in seen and r["Y"]["Y12"]!=seen[label]["Y"]["Y12"]:
            a=seen[label]
            return {"s0_pair":[a["s0"],r["s0"]],"x3_pair":[a["x3"],r["x3"]],
               "shared_label":label,"joint_outcome_pair":[[a["Y"]["Y1"],a["Y"]["Y2"]],
               [r["Y"]["Y1"],r["Y"]["Y2"]]]}
        seen.setdefault(label,r)
    return None
def cell(rs,feat):
    cs=count(rs,feat,"Y12")
    _,n,label,d=max((len(d),sum(d.values()),label,d) for label,d in cs.items())
    return {"label":label,"n":n,"joint_histogram":{str(y):v for y,v in sorted(d.items())},
       "joint_conditional":{str(y):frac(Fraction(v,n)) for y,v in sorted(d.items())}}
def main():
    assert [f(*map(int,f"{i:03b}")) for i in range(7,-1,-1)]==[0,0,1,1,0,1,1,0]
    rs=[]
    for s0 in range(M):
        a=step(s0);b=step(a);c=step(b);d=step(c);e=step(d)
        C2=b&3;C3=c&3;C4=d&3;C5=e&3
        hold=int(sha256(f"IG26-B-U1:{s0}".encode("ascii")).hexdigest(),16)%5==0
        S={"none":0,"S0":C3,"SH0":2*C3+(C2&1),"SH1":2*C3+((C2>>1)&1),
           "SX2":2*C3+((c>>2)&1),"SH2":4*C3+C2,"full":c}
        rs.append({"s0":s0,"x3":c,"holdout":hold,"S":S,
            "Y":{"Y1":C4,"Y2":C5,"Y12":4*C4+C5}})
    train=[r for r in rs if not r["holdout"]]
    test=[r for r in rs if r["holdout"]]
    out={"config":{"rule":54,"cells":12,"boundary":"periodic",
        "observation_time":3,"prior":"uniform all 4096 starting states",
        "split":"SHA256 ASCII IG26-B-U1:<decimal_s0> mod5 ==0",
        "alpha":1,"targets":["Y1","Y2","Y12"]},
        "count":{"all":len(rs),"train":len(train),"heldout":len(test),
        "distinct_x3":len({r["x3"] for r in rs})},
        "representations":{},"witnesses":{}}
    for feat,cap in CAPS.items():
        labels={r["S"][feat] for r in rs}
        out["representations"][feat]={"cap":cap,"occupied":len(labels),
            "log2_occupied":round(log2(len(labels)),12),"census":{},
            "heldout":{}}
        for target,k in K.items():
            out["representations"][feat]["census"][target]=census(rs,feat,target)
            if feat!="full":out["representations"][feat]["heldout"][target]=heldout(train,test,feat,target,k)
        out["witnesses"][feat]={"pair":pair(rs,feat),"cell":cell(rs,feat)}
    e0=Fraction(out["representations"]["S0"]["census"]["Y12"]["E"]["rational"])
    h0=Fraction(out["representations"]["S0"]["heldout"]["Y12"]["risk"]["rational"])
    for feat in ("SH0","SH1","SX2","SH2"):
        r=out["representations"][feat]
        eh=Fraction(r["census"]["Y12"]["E"]["rational"])
        ht=Fraction(r["heldout"]["Y12"]["risk"]["rational"])
        r["relative_joint_gain"]=val((e0-eh)/e0) if e0 else None
        r["heldout_joint_improvement"]=val(h0-ht)
        r["promising"]=(feat in ("SH0","SH1") and e0>0 and
            (e0-eh)/e0>=Fraction(1,20) and ht<h0 and r["occupied"]<=8)
    out["checks"]={"truth_table":True,"full_oracle_zero":
        all(out["representations"]["full"]["census"][y]["E"]["rational"]=="0/1" for y in K),
        "joint_code":all(r["Y"]["Y12"]==4*r["Y"]["Y1"]+r["Y"]["Y2"] for r in rs),
        "normalized_witnesses":all(sum(Fraction(v) for v in out["witnesses"][s]["cell"]["joint_conditional"].values())==1 for s in CAPS)}
    assert len(rs)==4096 and len(test)+len(train)==4096
    assert all(out["checks"].values())
    print(json.dumps(out,indent=2,sort_keys=True))
if __name__=="__main__":main()
