"""Exact boundary dual check. Standard library only; no LP or reconstruction.

The accompanying written geometry, not this finite identity check, proves
that the 175 spatial zeros hold for arbitrary admissible equal partitions.
"""
from copy import deepcopy
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path
import hashlib
import json

PRIMES = (41,43,47,53)
MASS = prod(PRIMES)
SHELLS = tuple(product(range(5), repeat=4))
ORIGIN = (4,4,4,4)
TARGET = (1,1,1,1)
PROPER = {a for a in product((0,1), repeat=4) if 0<sum(a)<4}

def row(alpha, beta):
    value = F(1)
    for p,a,b in zip(PRIMES,alpha,beta):
        if a==b+1:
            value /= -(p-1)
        elif a>b+1:
            return F(0)
    return value

def required_shells():
    positive = {b for b in SHELLS if min(b)>0 and b[2] in (1,2,4)
                and (b[1]!=1 or b[2]==4) and b!=ORIGIN}
    cross = {(0,0,b,d) for b in (1,2,3) for d in (1,2,3,4)}
    cross |= {(0,1,0,d) for d in (1,2,3,4)}
    assert len(positive)==159 and len(cross)==16
    return positive | cross

def terms(items, allowed):
    out = {}
    for item in items:
        alpha = tuple(item['alpha'])
        assert alpha in allowed and alpha not in out
        out[alpha] = F(item['value'])
    return out

def verify(data, forced=None):
    assert data['schema']=='brooklyn-tiling-boundary-dual-v1'
    assert tuple(data['primes'])==PRIMES and data['mass']==MASS
    assert tuple(data['target'])==TARGET and F(data['target_multiplier'])==1
    lam = terms(data['fourier_multipliers'], set(SHELLS))
    z = terms(data['proper_equality_multipliers'], PROPER)
    assert all(v>=0 for v in lam.values())
    mass, origin = F(data['mass_multiplier']),F(data['origin_multiplier'])
    assert MASS*mass+origin==0
    forced = required_shells() if forced is None else forced
    negative = set()
    for beta in SHELLS:
        slack = (mass+origin*(beta==ORIGIN)
                 +sum(v*row(a,beta) for a,v in z.items())
                 -sum(v*row(a,beta) for a,v in lam.items())-row(TARGET,beta))
        if slack<0:
            negative.add(beta)
        assert beta in forced or slack>=0
    assert negative==required_shells()
    return len(lam),len(z)

def baseline():
    x = {b:prod(p-1 if e==0 else 1 for p,e in zip(PRIMES,b))
         for b in product((0,4),repeat=4)}
    assert sum(x.values())==MASS and x[ORIGIN]==1
    assert set(x).isdisjoint(required_shells())
    for alpha in SHELLS:
        g = sum(v*row(alpha,beta) for beta,v in x.items())
        assert g>=0
        if alpha in PROPER or alpha==TARGET:
            assert g==0

def geometry_arithmetic():
    # Uniform region: 1928<=d1<=68919, 1<=d3<=3697;
    # d2 is restricted only by the source bounds and equal-block quotas.
    assert 43**3-3697==75810>41*43**2
    assert 1928>41*47 and 53**3>41*53**2
    lower = F(1560,1681)
    pair12 = F(4418,34904)*F(42,41)+F(4418,1928*43)
    pair13 = F(2,75810)*F(48,47)+F(2,41)
    assert pair12<lower and pair13<lower
    # Fixed boundary example, independently of the uniform inequalities.
    h1,h2,h3,h4 = (p**3 for p in PRIMES)
    d1,d2,d3 = 10865,1505,47
    assert 1<=d1<h1-1 and 1<=d2<h2-1 and 1<=d3<h3-1
    assert 0<d1<h3 and 0<d2<h1 and 0<d3<h2
    sizes = ((h2-d3)*d1*h4,d2*(h3-d1)*h4,(h1-d2)*d3*h4,
             d1*d2*d3+(h1-d2)*(h2-d3)*(h3-d1))
    assert all(size%p==0 for size,p in zip(sizes,PRIMES))
    assert sum(p**3*size for p,size in zip(PRIMES,sizes))==MASS**3
    active = {r+1849*k for r in range(1,47) for k in range(1,43)}
    assert len(active)==1932 and min(active)>=47 and max(active)<h2
    assert active.isdisjoint(range(47,54))
    assert (1932*d1+6*d1+530)*h4==sizes[0]//41
    assert (h1-d2)*h4==sizes[2]//47
    return dict(pair12_rhs=str(pair12),pair13_rhs=str(pair13),
                common_lhs_lower_bound=str(lower),boundary_sizes=sizes,
                exact_hole_quotas='PASS')

def rejected(data, forced=None):
    try:
        verify(data,forced)
    except AssertionError:
        return
    raise AssertionError('Invalid certificate accepted')

def main():
    if not __debug__:
        raise RuntimeError('Run without -O; this checker uses assertions.')
    path = Path(__file__).with_name('tiling-boundary-certificate.json')
    data = json.loads(path.read_text(encoding='utf-8'))
    nlambda,nproper = verify(data)
    baseline()
    geometry = geometry_arithmetic()
    bad = deepcopy(data)
    bad['fourier_multipliers'][0]['value']='-1'
    rejected(bad)
    bad = deepcopy(data)
    bad['origin_multiplier']=str(F(bad['origin_multiplier'])+1)
    rejected(bad)
    rejected(data,required_shells()-{(0,0,1,1)})
    print(json.dumps(dict(status='PASS',columns=625,forced_columns=175,
          free_columns=450,nonnegative_fourier_multipliers=nlambda,
          proper_equality_multipliers=nproper,target_multiplier='1',
          affine_bound='0',feasible_baseline='PASS',rejected_corruptions=3,
          geometry_arithmetic=geometry,
          certificate_sha256=hashlib.sha256(path.read_bytes()).hexdigest(),
          checker_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
          scope='Exact rational identity; geometric applicability requires the written proof.'),indent=2))

if __name__=='__main__':
    main()
