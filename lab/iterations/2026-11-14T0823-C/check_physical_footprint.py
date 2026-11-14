#!/usr/bin/env python3
"""Exact rational audit of YM.Next.UVStress.available at growing physical radii.
Arithmetic control only; not a YM simulation, selected history or Lean replay.
One test schedule: block L_m=3 and clock J_m=4+m, which obeys the geometric
L>=3, oddness, J>=4 and J_(m+1)<=J_m+1 assumptions used by Influence.
"""
from fractions import Fraction as Q
import json

def a(k): return Q(1, 3**k)
def J(k): return 4+k
def patch_radius(k): return 3*(J(k)+3)
def advance(k, r, m):
    assert m >= k
    x = r
    for j in range(k, m):
        x = 3*x + 9*patch_radius(j)
    return x
def available(k, r, m):
    return a(m)*(advance(k,r,m) + 24*(J(m)+4))
def ceil_q(x):
    return -(-x.numerator // x.denominator)

def check(ell):
    h = 1
    target = a(h)
    rows = []
    for k in range(h,18):
        r = ceil_q(ell/a(k))
        E = available(k, r, k)
        upper = ell + a(k) + Q(24*(J(0)+4), 2**k)
        assert ell <= E <= upper, (k,E,ell,upper)
        assert all(available(k,r,m) <= E for m in range(k,k+6)), k
        rows.append(dict(k=k,r=r,E=str(E),
                         decimal=round(float(E),10),
                         certifies=2*E<target))
    return {
        "ell":str(ell), "h":h, "a_h":str(target),
        "eventual_certificate":str(2*ell<target),
        "first_successful_k":next((z["k"] for z in rows if z["certifies"]),None),
        "k_1":rows[0], "k_8":rows[7], "k_17":rows[-1],
        "all_checks_passed":True
    }

results = {
    "model":"Geometric arithmetic schedule L=3,J_m=4+m; no YM measure",
    "fixed_r_one":[str(available(k,1,k)) for k in (1,4,8,12,17)],
    "cases":[check(Q(1,8)),check(Q(1,4))],
    "what_was_checked":"Exact rational bounds and next-6-stage squeezed inequality"
}
print(json.dumps(results, indent=2))
