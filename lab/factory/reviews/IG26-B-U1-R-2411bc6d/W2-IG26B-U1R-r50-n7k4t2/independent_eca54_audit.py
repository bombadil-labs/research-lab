"""Independent state-tuple audit of IG26-B-U1 exact finite ECA54 claims.
Recomputes via lookup-table tuple evolution (not source's bit-shift rule),
uniform initial-state census, exact Fraction risks, and salted SHA256 holdout.
"""
from collections import Counter, defaultdict
from fractions import Fraction
from hashlib import sha256
from math import log2
import json

N=12
M=1<<N
TABLE={'111':0,'110':0,'101':1,'100':1,'011':0,'010':1,'001':1,'000':0}

def step(bits):
    return tuple(TABLE[f'{bits[(i-1)%N]}{bits[i]}{bits[(i+1)%N]}'] for i in range(N))

def make_records():
    rows=[]
    for z in range(M):
        initial=tuple((z>>i)&1 for i in range(N))
        states=[initial]
        for _ in range(5):
            states.append(step(states[-1]))
        def obs(t): return states[t][0]+2*states[t][1]
        curr,past=obs(3),obs(2)
        feat={'none':0,'S0':curr,'SH0':(curr,past&1),'SH1':(curr,past>>1),
              'SX2':(curr,states[3][2]),'SH2':(curr,past),'full':states[3]}
        y1,y2=obs(4),obs(5)
        target={'Y1':y1,'Y2':y2,'Y12':(y1,y2)}
        hold=int.from_bytes(sha256(f'IG26-B-U1:{z}'.encode('ascii')).digest(),'big')%5==0
        rows.append((z,feat,target,hold))
    return rows

def score(rows,feat,target):
    hist=defaultdict(Counter)
    for _,f,t,_ in rows:hist[f[feat]][t[target]]+=1
    expected_correct=sum((Fraction(sum(v*v for v in h.values()),sum(h.values())) for h in hist.values()),Fraction())
    err=1-expected_correct/len(rows)
    worst=max(1-Fraction(v,sum(h.values())) for h in hist.values() for v in h.values())
    train=[r for r in rows if not r[3]]
    held=[r for r in rows if r[3]]
    tr=defaultdict(Counter)
    for _,f,t,_ in train:tr[f[feat]][t[target]]+=1
    cats=16 if target=='Y12' else 4
    risk=sum((1-Fraction(tr[f[feat]][t[target]]+1,sum(tr[f[feat]].values())+cats) for _,f,t,_ in held),Fraction())/len(held)
    return {'E':str(err),'worst':str(worst),'holdout':str(risk),'occupied':len(hist),
            'unseen_heldout_labels':len(set(r[1][feat] for r in held)-set(tr))}

def main():
    rows=make_records()
    out={feat:{k:score(rows,feat,k) for k in ('Y1','Y2','Y12')} for feat in ('none','S0','SH0','SH1','SX2','SH2','full')}
    assert len(rows)==4096
    assert len({r[1]['full'] for r in rows})==1001
    assert sum(r[3] for r in rows)==818
    assert all(out['full'][k]['E']=='0' for k in ('Y1','Y2','Y12'))
    assert out['S0']['Y12']['occupied']==4
    assert out['SH0']['Y12']['occupied']==7
    assert out['SH1']['Y12']['occupied']==7
    assert out['SX2']['Y12']['occupied']==8
    assert out['SH2']['Y12']['occupied']==9
    assert out['SH0']['Y12']['E']==out['SH1']['Y12']['E']
    gain=(Fraction(out['S0']['Y12']['E'])-Fraction(out['SH0']['Y12']['E']))/Fraction(out['S0']['Y12']['E'])
    expected={'none':'3607071/4194304','S0':'3218010445/4448567296',
              'SH0':'3135098984893/4575567462400','SH1':'3135098984893/4575567462400',
              'SX2':'122257980367/226579292160','SH2':'2118306173/3140403200'}
    assert all(out[f]['Y12']['E']==v for f,v in expected.items())
    assert gain==Fraction('1009709877679764/19121176713406625')
    print(json.dumps({'counts':{'initial':len(rows),'train':len(rows)-sum(r[3] for r in rows),
                                'heldout':sum(r[3] for r in rows),'x3_distinct':len({r[1]['full'] for r in rows})},
                      'metrics':out,'one_bit_joint_relative_gain':str(gain),
                      'one_bit_joint_relative_gain_pct':float(gain*100),
                      'checks':'passed'},indent=2))

if __name__=='__main__':main()
