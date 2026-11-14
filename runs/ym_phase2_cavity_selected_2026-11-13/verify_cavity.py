#!/usr/bin/env python3
"""Exact source-shaped cavity falsifiers and a restricted SU(2) noise analogue.

This is NOT a Yang–Mills History.Selected construction.
It tests the algebraic scope of a proposed per-address cavity hypothesis.
"""
from fractions import Fraction as Q
from itertools import product
from math import exp, asin, pi, sin, log
import json
from pathlib import Path

OUT=Path(__file__).with_name('verification.json')

def q8():
    unit=[(1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1)]
    return [tuple(a*s for a in v) for v in unit for s in (1,-1)]
def mul(a,b):
    a0,a1,a2,a3=a;b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3,
            a0*b1+a1*b0+a2*b3-a3*b2,
            a0*b2-a1*b3+a2*b0+a3*b1,
            a0*b3+a1*b2-a2*b1+a3*b0)
def inv(g):return (g[0],-g[1],-g[2],-g[3])

def test_q8_source_form_noise():
    # Literal kappa=log(2), price(g)=1-Re(g) restricted to the Q8 subgroup.
    # e^{-kappa*price} = 2^{-price} is rational.
    G=q8()
    assert len(G)==8
    raw={g:Q(1,2**(1-g[0])) for g in G}
    Z=sum(raw.values(),Q(0))/8
    assert Z==Q(17,32)
    k=lambda v,q:raw[mul(v,inv(q))]/Z
    assert all(sum((k(v,q) for q in G),Q(0))/8==1 for v in G)
    assert all(sum((k(v,q) for v in G),Q(0))/8==1 for q in G)
    # Four output links are independent Haar if four predictions are iid Haar;
    # the plaquette product is Haar: P(chord > 1)=7/8.
    counts={g:0 for g in G}
    for a,b,c,d in product(G,repeat=4):counts[mul(mul(mul(a,b),c),d)]+=1
    assert set(counts.values())=={8**3}
    return {'subgroup':'Q8 subset SU2','kappa':'log 2',
            'normalizer':str(Z),'conditional_noise_mechanism':'source form restricted to finite group',
            'output_Haar_if_predictions_Haar':'exact check 64 link mixtures and 4096 plaquettes',
            'plaquette_bad_probability_t1':'7/8',
            'scope':'not continuous SU2 Haar or actual source prediction map'}

def marked_bipartition(k,s,theta,Tmode):
    """k distant realizable centre-link flag stars reduced to binary occupancy.
    Local forced star labels have weight s; a long bridge is theta*s^k,
    including theta=0: a dormant (zero-weight) address. The selected forms
    of the reference action are NOT supplied by actual PathActions.Bounds.
    """
    bits=list(product((0,1),repeat=k))
    def ff(x):return sum(x)
    def G(x):return s**ff(x)*(1+theta if all(x) else 1)
    def E(x):return Q(1) if Tmode=='neutral_T=0' else s**(-ff(x))
    d={x:E(x)*G(x)/Q(2**k) for x in bits}
    Z=sum(d.values(),Q(0));assert Z>0
    prob_first=sum((d[x] for x in bits if x[0]),Q(0))/Z
    localO=lambda x: s**(ff(x)-1) if x[0] else Q(0)
    bridgeO=lambda x: Q(1) if all(x) else Q(0)
    Rlocal=sum((E(x)*localO(x)/Q(2**k) for x in bits),Q(0))/Z
    Rbridge=sum((E(x)*bridgeO(x)/Q(2**k) for x in bits),Q(0))/Z
    # Marked exact-cover algebra, signed coeff theta allowed.
    for x in bits:
        marked=(s*localO(x) if x[0] else Q(0))+(theta*s**k*bridgeO(x) if all(x) else Q(0))
        assert marked == (G(x) if x[0] else 0)
    assert s*Rlocal +theta*s**k*Rbridge == prob_first
    marked_abs=s*Rlocal + abs(theta)*s**k*Rbridge
    assert marked_abs >= prob_first
    weighted_bridge=abs(theta)*s**k*Rbridge
    p_last=sum((d[x] for x in bits if x[-1]),Q(0))/Z
    p_pair=sum((d[x] for x in bits if x[0] and x[-1]),Q(0))/Z
    end_cov=p_pair-prob_first*p_last
    if Tmode=='compensating_T=log(s)*#flags':
        a=theta/Q(2**k)
        assert end_cov==a/(4*(1+a)**2)
    if Tmode=='compensating_T=log(s)*#flags':
        assert Z == 1+theta/Q(2**k)
        assert Rlocal == Q(1,2)/s/Z
        assert Rbridge == (Q(1,2)/s)**k/Z
        assert weighted_bridge == abs(theta)*Q(1,2**k)/Z
    else:
        assert Z==(1+s)**k/Q(2**k)+theta*s**k/Q(2**k)
        assert Rbridge==Q(1,2**k)/Z
    return {'sites':k,'local_s':str(s),'theta':str(theta),'mode':Tmode,
            'Z':str(Z),'flag_probability_first':str(prob_first),
            'R_local':str(Rlocal),'R_bridge':str(Rbridge),
            'R_bridge_scientific':f'{float(Rbridge):.6g}',
            'weighted_signed_marked_mass':str(marked_abs),
            'weighted_absolute_bridge_mass':str(weighted_bridge),
            'physical_abstract_endpoint_covariance':str(end_cov),
            'weighted_bridge_scientific':f'{float(weighted_bridge):.6g}',
            'local_flag_balance_check':'passed',
            'evidence':'exact Fraction; abstract binary flag law on SU2-centre-realizable star patterns; NOT selected history'}

def haar_ball(r):
    theta=2*asin(r/2)
    return (theta-sin(2*theta)/2)/pi

def step(x,i,k,N):
    y=list(x);y[i]=(y[i]+k)%N;return tuple(y)
def center_flags(N,neg_edges):
    candidates=set()
    for x,i in neg_edges:
        for j in range(4):
            if i!=j:
                a,b=sorted((i,j))
                candidates.add((x,a,b));candidates.add((step(x,j,-1,N),a,b))
    bad=set();flagged=set()
    for x,i,j in candidates:
        a=step(x,i,1,N);b=step(x,j,1,N)
        edges=((x,i),(a,j),(b,i),(x,j))
        if sum(e in neg_edges for e in edges)%2:
            bad.add((x,i,j));flagged.update((x,a,b,step(a,j,1,N)))
    return frozenset(flagged),frozenset(bad)
def connected(sites,N):
    if not sites:return True
    remain=set(sites);todo=[remain.pop()]
    while todo:
        x=todo.pop()
        for i in range(4):
            for k in (-1,1):
                y=step(x,i,k,N)
                if y in remain:remain.remove(y);todo.append(y)
    return not remain
def verify_center_geometry_and_budget(s):
    sigma=0.3; w=0.001;out=[]
    for k in (2,4,8,12):
        N=12*(k+5)
        centers=[(4+4*i,N//2,N//2,N//2) for i in range(k)]
        edges=[(c,0) for c in centers]
        stars=[]
        for edge in edges:
            flags,bad=center_flags(N,{edge})
            assert len(flags)==14 and len(bad)==6
            assert connected(flags,N)
            stars.append(flags)
        assert all(not(stars[i]&stars[j]) for i in range(k) for j in range(i+1,k))
        corridor=set().union(*stars)
        for x in range(centers[0][0],centers[-1][0]+2):
            corridor.add((x,N//2,N//2,N//2))
        corridor=frozenset(corridor)
        assert connected(corridor,N)
        combined,bad=center_flags(N,set(edges))
        assert combined==frozenset().union(*stars) and len(bad)==6*k
        # Conservative envelope: coverNumber_B(S)<=|S| for connected S.
        bound=float(s)*exp(sigma*14)+float(s**k)*exp(sigma*len(corridor))
        assert bound<w,(k,bound)
        # A hypothetical tau<=sigma and coverNumber_B(corridor)<=|corridor|
        # implies R_bridge*exp(-tau*coverNumber) >= R_bridge*exp(-sigma*|corridor|).
        Rbridge=(Q(1,2)/s)**k/(1+Q(1,2**k))
        log_normalized_lower=log(float(Rbridge))-sigma*len(corridor)
        out.append({'k':k,'torus_side':N,'stars':k,'star_cardinality':14,'bad_plaquettes':6*k,
                    'bridge_support_cardinality':len(corridor),'bridge_support_connected':True,
                    'conservative_per_site_KBound_upper':bound,'illustrative_budget_cap':w,
                    'log_Rbridge_minus_sigma_support_cardinality':log_normalized_lower})
    assert all(x['log_Rbridge_minus_sigma_support_cardinality']>0 for x in out)
    assert out[-1]['log_Rbridge_minus_sigma_support_cardinality']>out[0]['log_Rbridge_minus_sigma_support_cardinality']
    return out

def run():
    records=[];s=Q(1,10**6)
    for k in (2,4,8,12):
        for theta in (Q(0),Q(1),Q(-1,2)):
            for mode in ('neutral_T=0','compensating_T=log(s)*#flags'):
                records.append(marked_bipartition(k,s,theta,mode))
    geom = verify_center_geometry_and_budget(s)
    # Stage volume bound geometric ingredient: if each link chord<t/8,
    # the four-link plaquette chord <t, giving the Haar-good lower mass.
    r=Q(1,8); ball=haar_ball(float(r));
    assert 0<ball<1
    # Under SU2 Haar, bad plaquette chord>1 has exact area 2/3+sqrt(3)/(4*pi)
    bad_t1=Q(2,3)+3**0.5/(4*pi)
    assert .804<bad_t1<.805
    row={'date':'2026-11-13','cases':len(records),'s':str(s),
         'source_form_finite_group_noise':test_q8_source_form_noise(),
         'su2_haar_small_ball_chord_lt_1_over_8':ball,
         'minus_log_haar_small_ball':-log(ball),
         'su2_haar_bad_plaquette_t1':float(bad_t1),
         'label_cavity_examples':records,'center_geometry_and_budget':geom,
         'scopes':[
           'source-derived marker and finite-volume algebra are separate written arguments',
           'binary flag patterns correspond to disjoint SU2 centre-link flagged stars, but weighting/reference are abstract',
           'neither Tmode is certified PathActions.Bounds or History.Selected',
           'source-form central output noise restricted to Q8 has no nonlinear patch predictor',
           'all products/normalizers/marked cancellations are exact rational tests']}
    OUT.write_text(json.dumps(row,indent=2)+'\n')
    print('PASS',len(records),'exact cavity cases, Q8 central-noise mixture, SU2 Haar geometry')
    for k in (2,4,8,12):
        m=[x for x in records if x['sites']==k and x['theta']=='1' and x['mode'].startswith('compensating')][0]
        print('k=',k,'R_bridge=',m['R_bridge_scientific'],'|K_bridge|R_bridge=',m['weighted_bridge_scientific'])
    print('a_1/8=',ball,'-log(a_1/8)=',-log(ball))
    print('wrote',OUT)
if __name__=='__main__':run()
