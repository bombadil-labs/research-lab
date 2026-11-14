#!/usr/bin/env python3
"""Exact-cover local-domino control, NOT a selected Yang-Mills-history simulation.
Standard library only. Run: python3 local_domino.py
"""
from fractions import Fraction as Q
from decimal import Decimal, localcontext
from functools import lru_cache

def star_sites(center, side):
    """Vertices of the 6 plaquettes touching a positive axis-0 link."""
    base=(center % side,0,0,0)
    def shift(x,axis,amount=1):
        y=list(x); y[axis]=(y[axis]+amount)%side
        return tuple(y)
    touched=set()
    for axis in (1,2,3):
        for foot in (base,shift(base,axis,-1)):
            touched.update((foot,shift(foot,0),shift(foot,axis),
                            shift(shift(foot,0),axis)))
    return frozenset(touched)

def geometry(k):
    nclusters=2*k
    side=6*nclusters
    stars=[star_sites(6*i,side) for i in range(nclusters)]
    assert all(len(c)==14 for c in stars)
    assert len(set.union(*map(set,stars)))==14*nclusters
    flags=frozenset().union(*stars)
    supports=[]
    for i in range(nclusters):
        bridge={((6*i+t)%side,0,0,0) for t in range(1,7)}
        supports.append(stars[i]|stars[(i+1)%nclusters]|bridge)
    for i,s in enumerate(supports):
        assert s & flags == stars[i]|stars[(i+1)%nclusters]
    for i in range(nclusters):
        for j in range(i+1,nclusters):
            neighbors=(j==(i+1)%nclusters or i==(j+1)%nclusters)
            assert bool(supports[i]&supports[j])==neighbors,(i,j)
    special_b=2*(k//2)
    d=min((6*special_b)%side,(-6*special_b)%side)
    assert d>=6*(k-1)
    return {"k":k,"nclusters":nclusters,"side":side,"flags":len(flags),
            "support_sizes":sorted(set(map(len,supports))),
            "separation":d}

def partition(k,x,y,eps,delta):
    """2k flag clusters; each all-singleton cluster has weight u=delta**14;
    a domino covers two adjacent clusters, weight eps*f_i.
    This is exactly the finite Holds-shaped hard-cover sum.
    """
    n=2*k
    u=delta**14
    special_b=2*(k//2)
    w=[eps*(x if i==0 else y if i==special_b else 1) for i in range(n)]
    @lru_cache(None)
    def path(i,j):
        if i==j: return Q(1)
        out=u*path(i+1,j)
        if i+1<j: out+=w[i]*path(i+2,j)
        return out
    return u*path(1,n)+w[0]*path(2,n)+w[-1]*path(1,n-1)

def fmt(q):
    with localcontext() as ctx:
        ctx.prec=12
        return str(Decimal(q.numerator)/Decimal(q.denominator))

def experiment(k,eps=Q(1,1000),delta=None):
    if delta is None: delta=Q(1,10**(k+3))
    g=geometry(k)
    z11=partition(k,1,1,eps,delta)
    z12=partition(k,1,2,eps,delta)
    z21=partition(k,2,1,eps,delta)
    z22=partition(k,2,2,eps,delta)
    S=z11+z12+z21+z22
    cov=(z22*z11-z21*z12)/(S*S)
    ideal=[2*eps**k,3*eps**k,3*eps**k,5*eps**k]
    residual=max(abs(z-z0) for z,z0 in zip((z11,z12,z21,z22),ideal))/eps**k
    rho=delta**28/eps
    eta=4*2**(2*k)*rho
    floor=Q(63999,11102224) # when eta<=1/256; derived analytically
    assert eta<=Q(1,256)
    assert cov>=floor and residual<=eta
    return {**g,"eps":str(eps),"delta":str(delta),
            "cov":fmt(cov),"cross_ratio":fmt(z22*z11/(z21*z12)),
            "ideal_cov":"1/169","uniform_cov_lower_bound":str(floor),
            "max_relative_nonperfect_mass":fmt(residual),
            "analytic_error_bound":fmt(eta)}

if __name__=="__main__":
    for k in (4,6,8,12):
        print(experiment(k))
