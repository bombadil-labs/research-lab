"""Independent rational verification of the two-branch thin-family dual.

Standard library only. Run beside tiling-thin-family-certificate.json.
No LP, numerical solver, reconstruction imports, or local preparation files.
"""
from fractions import Fraction as Q
from itertools import product
from math import prod
from pathlib import Path
from hashlib import sha256
import copy
import json

HERE=Path(__file__).parent
P=(41,43,47,53); N=prod(P)
S=list(product(range(5),repeat=4)); O=(4,4,4,4); TARGET=(1,1,1,1)
PROPER=[a for a in product((0,1),repeat=4) if 0<sum(a)<4]
T2={(3,0,0,d) for d in range(1,5)}
C2={(3,0,b,d) for b in range(1,5) for d in range(1,5)}
CERT=HERE/'tiling-thin-family-certificate.json'
H=tuple(p**3 for p in P)
BOXES=[[( (0,1),(62369,H[1]),(0,21),(0,H[3]) )],
       [( (0,1),(0,1),(21,H[2]),(0,H[3]) )],
       [( (1,H[0]),(0,62369),(0,1),(0,H[3]) )],
       [( (0,1),(0,62369),(0,21),(0,1) ),
        ( (1,H[0]),(62369,H[1]),(21,H[2]),(0,1) )]]


def residue_count(interval,residue,modulus):
    a,b=interval
    return (b-1-residue)//modulus-(a-1-residue)//modulus


def interval_graph(p,left,right,beta):
    if beta==4:
        overlap=max(0,min(left[1],right[1])-max(left[0],right[0]))
        return overlap,int(overlap>0),int(overlap>0)
    modulus=p**(beta-1)
    edges=dl=dr=0
    for residue in range(modulus):
        lc=residue_count(left,residue,modulus)
        rc=residue_count(right,residue,modulus)
        edges+=lc*rc
        for sub in range(p):
            rr=residue+sub*modulus
            ls=residue_count(left,rr,p*modulus)
            rs=residue_count(right,rr,p*modulus)
            edges-=ls*rs
            if ls: dl=max(dl,rc-rs)
            if rs: dr=max(dr,lc-ls)
    return edges,dl,dr


def verify_geometry(data):
    sizes=[sum(prod(b-a for a,b in box) for box in family) for family in BOXES]
    assert all(size%p==0 for size,p in zip(sizes,P))
    quotas=[size//p for size,p in zip(sizes,P)]
    # Forty-four diagonal points force two equal colors among43 colors.
    # The largest active-coordinate steps fit inside the actual Q2 box.
    assert H[2]-21>43*47**2 and H[3]>43*53**2
    assert sum(h*size for h,size in zip(H,sizes))==N**3
    assert Q(42,43)*H[3]>53**2
    assert all(1<=41**2*j<H[0] for j in range(1,41))
    # Eight one-zero shells use connected nonbipartite residue graphs.
    # Each component contains a factor43 for Q2 /47 for Q3, whereas
    # its equal-color quota does not. Inactive coordinates stay fixed.
    assert (H[2]-21)%43==0 and (H[2]-21)%43**2!=0
    assert 62369%47==0 and 62369%47**2!=0
    assert quotas[1]%43!=0 and quotas[2]%47!=0
    assert H[2]-21>=3*47 and 62369>=3*43
    required={b for b in base_shells() if b.count(0)==2}
    witnesses=data['cross_family_witnesses']
    assert len(witnesses)==54
    assert {tuple(w['shell']) for w in witnesses}==required
    minimum=None
    for w in witnesses:
        i,j=(a-1 for a in w['pair']); b=tuple(w['shell'])
        assert 0<=i<j<4 and b[i]==b[j]==0
        li,ri=w['components']
        left,right=BOXES[i][li],BOXES[j][ri]
        axes=[a for a in range(4) if a not in (i,j)]
        assert all(b[a] in (1,2,3,4) for a in axes)
        graphs=[interval_graph(P[a],left[a],right[a],b[a]) for a in axes]
        left_private=left[j][1]-left[j][0]
        right_private=right[i][1]-right[i][0]
        edges=left_private*right_private*prod(g[0] for g in graphs)
        dl=right_private*prod(g[1] for g in graphs)
        dr=left_private*prod(g[2] for g in graphs)
        margin=edges-quotas[i]*dl-quotas[j]*dr
        assert [edges,dl,dr,margin]==[w[k] for k in ('edges','max_left','max_right','margin')]
        assert margin>0
        minimum=margin if minimum is None else min(minimum,margin)
    return dict(positive_clique_shells=63,component_shells=8,
                recounted_cross_shells=54,minimum_cross_margin=minimum,
                full_family_quotas=quotas)


def R(alpha,beta):
    value=Q(1)
    for p,a,b in zip(P,alpha,beta):
        if a>b+1: return Q(0)
        if a==b+1: value/=1-p
    return value


def base_shells():
    positive={b for b in S if b[0]==4 and min(b)>0 and b!=O}
    one={(4,0,1,d) for d in range(1,5)}|{(4,1,0,d) for d in range(1,5)}
    cross={(0,0,c,d) for c in (1,2) for d in range(1,5)}
    cross|={(0,b,0,d) for b in (1,2,3) for d in range(1,5)}
    cross|={(a,0,0,d) for a in (1,2) for d in range(1,5)}
    cross|={(0,b,c,0) for b in range(1,5) for c in (1,2)}
    cross|={(a,0,c,0) for a in (1,2) for c in range(1,5)}
    cross|={(a,b,0,0) for a in range(1,5) for b in (1,2,3)}
    cross-={(1,3,0,0),(2,3,0,0)}
    assert (len(positive),len(one),len(cross))==(63,8,54)
    assert len(positive|one|cross)==125
    return positive|one|cross


def verify(certificate):
    assert tuple(certificate['primes'])==P
    assert certificate['thresholds']==[21,1,62369]
    verify_geometry(certificate)
    base=base_shells()
    assert {tuple(b) for b in certificate['unconditional_zero_shells']}==base
    assert len(certificate['branches'])==2
    checked=[]
    used_base=set()
    for data,extra in zip(certificate['branches'],(T2,C2)):
        assert {tuple(b) for b in data['conditional_zero_shells']}==extra
        assert Q(data['target_multiplier'])==1
        lam=[(tuple(item['alpha']),Q(item['value'])) for item in data['fourier_multipliers']]
        z=[(tuple(item['alpha']),Q(item['value'])) for item in data['proper_equalities']]
        assert len({a for a,v in lam})==len(lam) and all(a in S and v>0 for a,v in lam)
        assert len({a for a,v in z})==len(z) and all(a in PROPER for a,v in z)
        mass,origin=Q(data['mass_equality']),Q(data['origin_equality'])
        assert N*mass+origin==0
        slack=[mass+origin*(b==O)+sum((v*R(a,b) for a,v in z),Q(0))
               -R(TARGET,b)-sum((v*R(a,b) for a,v in lam),Q(0)) for b in S]
        forced=base|extra
        assert all(v>=0 for b,v in zip(S,slack) if b not in forced)
        negative={b for b,v in zip(S,slack) if v<0}
        assert negative-base==extra
        used_base |= negative&base
        checked.append(dict(name=data['name'],fourier_multipliers=len(lam),
                            proper_equality_multipliers=len(z),columns=625,
                            forced_columns=len(forced),negative_columns=len(negative),
                            used_base_columns=len(negative&base),
                            minimum_free_slack=str(min(v for b,v in zip(S,slack) if b not in forced)),
                            direct_order_N_multiplier='1',other_target_multipliers='all zero',
                            affine_bound='0'))
    assert used_base==base
    # The same product complement lies in both branches; no infeasibility trick.
    baseline=[prod(Q(p-1) if b==0 else Q(1) if b==4 else Q(0) for p,b in zip(P,beta)) for beta in S]
    assert sum(baseline)==N and baseline[S.index(O)]==1
    support=[(b,v) for b,v in zip(S,baseline) if v]
    for extra in (T2,C2): assert all(baseline[S.index(b)]==0 for b in base|extra)
    g=[sum((v*R(a,b) for b,v in support),Q(0)) for a in S]
    assert min(g)>=0 and g[S.index(TARGET)]==0 and all(g[S.index(a)]==0 for a in PROPER)
    return checked


def main():
    if not __debug__: raise RuntimeError('Assertions required.')
    data=json.loads(CERT.read_text(encoding='utf-8')); checks=verify(data)
    rejected=0
    for kind in range(3):
        bad=copy.deepcopy(data)
        if kind==0: bad['branches'][0]['fourier_multipliers'][0]['value']='-1'
        elif kind==1: bad['branches'][0]['mass_equality']=str(Q(bad['branches'][0]['mass_equality'])+1)
        else: bad['branches'][1]['conditional_zero_shells'].pop()
        try: verify(bad)
        except AssertionError: rejected+=1
    assert rejected==3
    output=dict(status='PASS exact two-branch order-N obstruction',unconditional_shells=125,
                unconditional_types=dict(positive=63,one_zero=8,cross_family=54),
                geometry=verify_geometry(data),branches=checks,baseline_verified=True,rejected_corruptions=rejected,
                solver_calls_in_this_checker=0,
                certificate_sha256=sha256(CERT.read_bytes()).hexdigest(),
                checker_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    print(json.dumps(output))


if __name__=='__main__': main()
