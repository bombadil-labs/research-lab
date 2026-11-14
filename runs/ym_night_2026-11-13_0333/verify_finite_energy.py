#!/usr/bin/env python3
"""Independent checks for source-specific coarse-noise finite-energy arguments.

Not a Lean proof, not a YM construction. Exact combinatorial edge/vertex packing;
analytic SU(2) Haar integrals; deterministic numerical checks; Z2 latent mixture.
"""
from math import pi, sqrt, asin, exp, log, tanh
import numpy as np
from scipy.special import iv


def add(x, j, n):
    y = list(x); y[j] = (y[j]+1) % n
    return tuple(y)


def pack(n):
    import itertools
    assert n % 2 == 0 and n >= 4
    coords = range(n)
    boxes = (tuple(x) for x in itertools.product(range(0,n,2),range(0,n,2),coords,coords))
    out = []
    for x in boxes:
        edges = {(x,0),(x,1),(add(x,0,n),1),(add(x,1,n),0)}
        vertices = {x,add(x,0,n),add(x,1,n),add(add(x,0,n),1,n)}
        out.append((edges,vertices))
    assert len(out)==n**4//4
    assert len(set().union(*(e for e,_ in out))) == 4*len(out), 'edge overlap'
    assert len(set().union(*(v for _,v in out))) == 4*len(out), 'vertex overlap'
    assert all(len(e)==4 and len(v)==4 for e,v in out)
    return len(out)


def haar_bad(t):
    assert 0 <= t <= 2
    x = 1-t*t/2
    return 0.5+(asin(x)+x*sqrt(max(0,1-x*x)))/pi


def z_su2(k):
    if k==0: return 1.0
    return exp(-k)*2*iv(1,k)/k


def noise_floor(k):
    assert k >= 0
    return exp(-2*k)/z_su2(k)


def allgood_upper(k,t,n):
    c=noise_floor(k)*haar_bad(t)
    M=n**4//4
    return exp(M*np.log1p(-c)) if c<1 else 0, c


def z2_anticorrelation_test(k,M):
    # Shared global hidden holonomy H=+/-1 over all separated plaquettes,
    # with four conditionally independent noisy Z2 edges per plaquette.
    r=tanh(k)
    a=(1+r**4)/2
    b=(1-r**4)/2
    exact=(a**M+b**M)/2
    q=2*exp(-2*k)/(1+exp(-2*k))
    c=q/2
    assert exact <= (1-c)**M+1e-15
    return exact,(1-c)**M


def run():
    packed={str(n):pack(n) for n in [4,6,8,12]}
    print('EXACT PACKING:', packed)
    import sympy as sp
    exact=sp.Rational(2,3)+sp.sqrt(3)/(4*sp.pi)
    assert abs(haar_bad(1)-float(exact))<1e-14
    print('SU2 Haar P(chord>1) = 2/3 + sqrt(3)/(4 pi) =',haar_bad(1))
    # This is an independent sample of S3 Haar via Gaussian normalization.
    rng=np.random.default_rng(261113)
    v=rng.normal(size=(200000,4));v=v/np.linalg.norm(v,axis=1)[:,None]
    mc={}
    for t in [0.5,1.0]:
        observed=float(np.mean(np.sqrt(2-2*v[:,0])>t))
        expected=haar_bad(t)
        sd=sqrt(expected*(1-expected)/len(v))
        assert abs(observed-expected)<5*sd
        mc[str(t)]={'observed':observed,'exact':expected,'sigma':sd}
    print('HAAR NUMERIC:', mc)
    for k in [0.0,0.5,2.0,5.0]:
        q=noise_floor(k)
        assert q>=exp(-2*k)-1e-14
        vals=np.exp(-k*(1-v[:2000,0]))/z_su2(k)
        assert vals.min()>=q-1e-14
        print(f'k={k:4.1f}, Z={z_su2(k):.9g}, q={q:.9g}, c(t=1)={q*haar_bad(1):.9g}, log P0 upper at n=8: {(8**4//4)*np.log1p(-q*haar_bad(1)):.6g}')
    for k in [0.5,2.0,5.0]:
        for M in [16,64,256]:
            exact,bound=z2_anticorrelation_test(k,M)
            print(f'Z2 hidden mixture k={k}, M={M}, P(no flagged selected faces)={exact:.8g}, floor bound={bound:.8g}')
    import json
    summary={'packing':packed,'su2_haar_bad_t1':haar_bad(1),'haar_test':mc,'kappa2':{'Z':z_su2(2),'q_min':noise_floor(2),'c_t1':noise_floor(2)*haar_bad(1),'n8_log_allgood_upper':(8**4//4)*np.log1p(-noise_floor(2)*haar_bad(1))}}
    with open('/mnt/data/ym_night_2026-11-13_0333/checks.json','w') as f:json.dump(summary,f,indent=2)
    print('ALL CHECKS PASSED')

if __name__=='__main__': run()
