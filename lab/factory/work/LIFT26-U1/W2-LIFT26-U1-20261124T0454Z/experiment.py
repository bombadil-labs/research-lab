#!/usr/bin/env python3
"""Exact finite comparison of ECA evolution with block-parity scale maps.
Source-bounded prototype for LIFT26-U1. No automorphic or RH implications.
"""
import json
import random
from collections import Counter

RULES=(54,90,110)
SIZES=(8,12)
DEPTH=4

def evolve(s, n, rule):
    out=0
    for i in range(n):
        neighborhood=(((s>>((i-1)%n))&1)<<2)|(((s>>i)&1)<<1)|((s>>((i+1)%n))&1)
        out|=((rule>>neighborhood)&1)<<i
    return out

def parity_blocks(s, n):
    assert n%2==0
    return sum(((((s>>(2*i))&1)^((s>>(2*i+1))&1))<<i) for i in range(n//2))

def derivative(s,n):
    return sum((((s>>i)&1)^((s>>((i+1)%n))&1))<<i for i in range(n))

def rank(bits):
    pivots={}
    for x in bits:
        while x:
            hi=x.bit_length()-1
            if hi not in pivots:
                pivots[hi]=x
                break
            x ^= pivots[hi]
    return len(pivots)

def truth_rank(cols,N):
    patterns=[]
    for col in cols:
        x=0
        for k,y in enumerate(col):
            x |= (int(y)&1)<<k
        patterns.append(x)
    return rank(patterns)

def analyze(rule,n,seed=20261124):
    N=1<<n
    coarse=n//2
    full=[s for s in range(N)]
    small=[parity_blocks(s,n) for s in full]
    res=[]
    fine=[full]
    pred=[small]
    for t in range(1,DEPTH+1):
        fine.append([evolve(s,n,rule) for s in fine[-1]])
        pred.append([evolve(s,coarse,rule) for s in pred[-1]])
        res.append([parity_blocks(fine[t][i],n)^pred[t][i] for i in range(N)])
    cumcols=[]
    survivors=set(range(N))
    results=[]
    rng=random.Random(seed+rule*100+n)
    shuffled_cols=[]
    shuffled_survivors=set(range(N))
    for t,R in enumerate(res,1):
        columns=[[((r>>j)&1) for r in R] for j in range(coarse)]
        oldrank=truth_rank(cumcols,N) if cumcols else 0
        cumcols += columns
        newrank=truth_rank(cumcols,N)
        survivors={i for i in survivors if R[i]==0}
        shuffled=R[:]
        rng.shuffle(shuffled)
        shuffled_survivors={i for i in shuffled_survivors if shuffled[i]==0}
        shuffled_cols += [[((r>>j)&1) for r in shuffled] for j in range(coarse)]
        shufrank=truth_rank(shuffled_cols,N)
        results.append({'t':t,'rank':newrank,'increment':newrank-oldrank,
                        'zero_count_t':R.count(0),
                        'nested_zero_count':len(survivors),
                        'shuffled_nested_zero_count':len(shuffled_survivors),
                        'shuffled_rank':shufrank,
                        'defect_distribution':sorted(Counter(R).items())})
    Dw=[derivative(s,n) for s in full]
    deriv_comm=[derivative(evolve(s,n,rule),n)^evolve(Dw[s],n,rule) for s in full]
    deriv_rank=truth_rank([[((r>>j)&1) for r in deriv_comm] for j in range(n)],N)
    double=None
    if n%4==0:
        coarse2=n//4
        small2=[parity_blocks(v,coarse) for v in small]
        fine2=full[:]
        pred2=small2[:]
        double=[]
        for t in range(1,DEPTH+1):
            fine2=[evolve(s,n,rule) for s in fine2]
            pred2=[evolve(s,coarse2,rule) for s in pred2]
            diff=[parity_blocks(parity_blocks(fine2[i],n),coarse)^pred2[i] for i in range(N)]
            double.append({'t':t,'zero_count':diff.count(0),'output_bits':coarse2})
    return {'rule':rule,'n':n,'states':N,'coarse_bits':coarse,
            'derivative_commutator_rank':deriv_rank,
            'depths':results,'two_scales':double}

if __name__=='__main__':
    data={'schema':'finite-lift-scale-test-v1',
          'scope':'exact finite ECA; theta lifts only motivational analogy',
          'rule_convention':'bit i updates from bits i-1,i,i+1, rule bit 4*left+2*center+right',
          'projection':'P2(s)[i] = s[2*i] xor s[2*i+1]',
          'controls':'depth-wise shuffled vector defect labels; same-scale binary derivative mismatch',
          'results':[analyze(rule,n) for n in SIZES for rule in RULES]}
    print(json.dumps(data,indent=2))
