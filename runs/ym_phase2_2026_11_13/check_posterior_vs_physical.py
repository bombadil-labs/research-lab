#!/usr/bin/env python3
"""Exact finite latent-mixture control: posterior uncertainty shrinks while observed correlation persists.
This is a toy probability model, not selected SU(2) Yang--Mills.
"""
from fractions import Fraction
from math import comb
import json
p=Fraction(1,10)
a=1-p

# H uniform on {-1,+1}; n independent observations X_i=H with probability a.
# Exact average posterior Var(H|X) over all n observations, grouped by number of plus signs.
# E[(H-E[H|X])^2] = E[Var(H|X)] = 1-E[E(H|X)^2].
def posterior_variance(n):
    total=Fraction(0)
    for k in range(n+1):
        like_plus=(a**k)*(p**(n-k))
        like_minus=(p**k)*(a**(n-k))
        evidence=(like_plus+like_minus)/2
        mean=(like_plus-like_minus)/(like_plus+like_minus)
        total+=comb(n,k)*evidence*(1-mean*mean)
    return total

# Endpoint observable correlations are independent of n for n>=2:
# E[Xi]=0; E[Xi Xj] = E[E[Xi|H] E[Xj|H]] = (a-p)^2.
physical_cov=(a-p)**2
rows=[]
for n in (2,4,8,12,16,24):
    pv=posterior_variance(n)
    rows.append(dict(n=n,annealed_posterior_variance=str(pv),approx=float(pv),physical_endpoint_covariance=str(physical_cov),physical_approx=float(physical_cov)))
assert all(Fraction(r['physical_endpoint_covariance'])==Fraction(16,25) for r in rows)
assert all(rows[i]['approx']>rows[i+1]['approx'] for i in range(len(rows)-1))
assert rows[-1]['approx']<1e-5
print(json.dumps({'model':'binary shared latent, symmetric independent output noise p=1/10','rows':rows,'checks':'PASS','scope':'toy counterexample to naive sufficiency of averaged hidden posterior covariance; not an SU(2) law'},indent=2))
