#!/usr/bin/env python3
"""Read-only, reproducible finite center-SU(2) flag and exact-cover controls.

This is NOT a simulation of the selected YM History or a Lean check.
Uses central +/-I links and source's oriented plaquette/flag convention.
"""
from itertools import combinations
from fractions import Fraction
from functools import lru_cache
from math import exp
import json

N, D = 12, 4
w = Fraction(1,1000)


def shift(x,j,step=1):
    y=list(x);y[j]=(y[j]+step)%N;return tuple(y)


def plaquettes():
    for x in __import__('itertools').product(range(N), repeat=D):
        for i,j in combinations(range(D),2):
            yield x,i,j


def flags(marked):
    out=set(); bad_count=0
    for x,i,j in plaquettes():
        # In central SU(2) all four contributions are +/-I, inverse same.
        private=((x,i),(shift(x,i),j),(shift(x,j),i),(x,j))
        if sum(e in marked for e in private)%2:
            bad_count+=1
            out.update((x,shift(x,i),shift(x,j),shift(shift(x,i),j)))
    return frozenset(out),bad_count


def corridor(a,b):
    x=a;path={x}
    for i in range(D):
        while x[i]!=b[i]:
            x=shift(x,i);path.add(x)
    return path


def sep(x,y):
    return max(min((a-b)%N,(b-a)%N) for a,b in zip(x,y))


def connected(S):
    start=next(iter(S)); seen={start}; todo=[start]
    while todo:
        u=todo.pop()
        for j in range(D):
            for di in (-1,1):
                v=shift(u,j,di)
                if v in S and v not in seen:seen.add(v);todo.append(v)
    return len(seen)==len(S)


class Label:
    def __init__(self,inv,supp,coeff):
        self.inv=frozenset(inv);self.supp=frozenset(supp);self.coeff=coeff


def exact_gas(F, FA,FB, bridge, eps,b):
    if not F:return Fraction(1)
    labels=[Label({x},{x},eps) for x in F]
    labels.extend([Label(FA,FA,eps),Label(FB,FB,eps), Label(FA|FB,bridge,b)])
    labels=[l for l in labels if l.inv and l.inv<=F and (l.supp&F)==l.inv]
    labels.sort(key=lambda l:(len(l.inv),sorted(l.inv)))
    @lru_cache(None)
    def scan(left,occupied):
        if not left: return Fraction(1)
        x=min(left)
        return sum((l.coeff*scan(left-l.inv,occupied|l.supp)
                    for l in labels if x in l.inv and l.inv<=left and not l.supp&occupied),Fraction(0))
    return scan(frozenset(F),frozenset())


def log_fraction(r):
    # Natural log of huge rational without float overflow/underflow.
    import mpmath as mp
    mp.mp.dps=80
    return float(mp.log(mp.mpf(r.numerator))-mp.log(mp.mpf(r.denominator)))


rows=[]
zero=frozenset()
A_edge=((0,0,0,0),0)
FA,numA=flags({A_edge})
assert len(FA)==14 and numA==6 and connected(FA)
for R in (3,4,5):
    Bsite=(R,)*4
    FB,numB=flags({(Bsite,0)})
    FAB,numAB=flags({A_edge,(Bsite,0)})
    assert numB==6 and numAB==12 and not FA&FB and FAB==FA|FB and connected(FB)
    supp=frozenset(set(FA)|set(FB)|corridor((0,)*4,Bsite))
    assert connected(supp)
    L=len(supp)
    # E.g. sigma=1, B>=1. Since supports here are 1-connected,
    # coverNumber_B(support) <= |support|; this budgets conservatively.
    b=w/(16*(2**(8*L)))
    eps=b*b
    g0=exact_gas(zero,FA,FB,supp,eps,b)
    gA=exact_gas(FA,FA,FB,supp,eps,b)
    gB=exact_gas(FB,FA,FB,supp,eps,b)
    gAB=exact_gas(FAB,FA,FB,supp,eps,b)
    assert g0==1 and gA==eps+eps**14 and gB==gA
    assert gAB==gA*gB+b
    # Upper-bound weighted KBound at any site with sigma=1.
    Bmax=exp(1)*float(eps)+2*exp(14)*float(eps)+exp(L)*float(b)
    assert Bmax<float(w)
    cross=gAB*g0/(gA*gB)
    Rsep=min(sep(x,y) for x in FA for y in FB)
    sigma=1; B=1
    # Corona.extent plus source KBound gives an absolute (not relative!)
    # bridge-gas crossing bound for supports hitting FA and FB.
    absolute_bridge_upper=float(w)*len(FA)*(1+float(w))**(len(FAB)-1) * exp(-sigma*max(0,Rsep-2*B)/(4*B+2))
    assert float(b)<=absolute_bridge_upper
    rows.append({"R":R,"n":N,"plaquettes_bad_each":6,"flags_each":len(FA),
                 "flags_joint":len(FAB),"bridge_support":L,"region_separation":Rsep,
                 "absolute_crossing_upper":absolute_bridge_upper,"actual_bridge_weight":float(b),
                 "weighted_budget_upper":Bmax,"budget_cap":float(w),
                 "log_cross_ratio":log_fraction(cross),
                 "bridge_over_local_product_log":log_fraction(b/(gA*gB)),
                 "epsilon_log10":log_fraction(eps)/__import__('math').log(10),
                 "bridge_log10":log_fraction(b)/__import__('math').log(10)})

# Bound on mask-specific gas from anchored exact-cover counting:
# |gas(F)| <= w (1+w)^{|F|-1} for any nonempty F.
for row in rows:
    R=row['R'];site=(R,)*4;FB,_=flags({(site,0)})
    supp=frozenset(set(FA)|set(FB)|corridor((0,)*4,site));L=len(supp)
    b=w/(16*(2**(8*L)));eps=b*b
    for F in (FA,FB,FA|FB):
        g=exact_gas(F,FA,FB,supp,eps,b)
        assert 0<g<= w*(1+w)**(len(F)-1)

# Check sharp one-link change bound in two-center mixture; the same inequality
# is pointwise in every hidden state of the source output kernel.
import math
for kappa in (0.01,0.2,1,4,12):
    for p in (0,0.15,0.5,0.9,1):
        # Simple two-state caricature for ratio test, not SU(2).
        # central endpoint possibilities have weights exp(-kappa*price)
        # for price either 0 or 2; swap them when output flips.
        before=p+(1-p)*math.exp(-2*kappa)
        after=p*math.exp(-2*kappa)+(1-p)
        assert math.exp(-2*kappa)-1e-12<=after/before<=math.exp(2*kappa)+1e-12

out={"source_pin":"3456e5e75cf8d4cd558955a5c7638fba2d68f464",
     "scope":"finite center-SU2 flags plus abstract exact-cover gas, not Selected",
     "all_checks_passed":True,"rows":rows}
with open('/mnt/data/ym_night_2026-11-13_0357/verification.json','w') as f:
    json.dump(out,f,indent=2)
print(json.dumps(out,indent=2))
