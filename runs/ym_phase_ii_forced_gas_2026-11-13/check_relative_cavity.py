#!/usr/bin/env python3
"""Finite exact-cover normalization and actual SU(2) centre-link flag geometry.

This is NOT a selected Yang-Mills history, a Lean proof, or a continuum result.
It tests exact cover/inventory logic from RG/Activities and source geometry.
"""
from __future__ import annotations
from fractions import Fraction as Q
from itertools import combinations, product
from math import exp, log, comb
from pathlib import Path
import json

OUT = Path(__file__).with_name('verification.json')


def step(x,i,k,N):
    z=list(x); z[i]=(z[i]+k)%N; return tuple(z)


def center_flags(N,neg_edges):
    """Plaquette parity of SU(2) central signs (+I/-I), with exact vertices.

    Only plaquettes adjacent to a changed link can have odd parity, so
    this is exact without traversing the complete N^4 plaquette torus.
    """
    candidates=set()
    for x,i in neg_edges:
        for j in range(4):
            if i!=j:
                a,b=sorted((i,j))
                candidates.add((x,a,b))
                candidates.add((step(x,j,-1,N),a,b))
    bad=set()
    flags=set()
    for x,i,j in candidates:
        ea=step(x,i,1,N); eb=step(x,j,1,N)
        edges=((x,i),(ea,j),(eb,i),(x,j))
        if sum(e in neg_edges for e in edges)%2:
            bad.add((x,i,j))
            flags.update((x,ea,eb,step(ea,j,1,N)))
    return frozenset(flags),frozenset(bad)


def adjacent(x,y,N):
    return sum(a!=b for a,b in zip(x,y))==1 and any(
        (a-b)%N in (1,N-1) for a,b in zip(x,y) if a!=b)


def connected(sites,N):
    if not sites:return True
    unseen=set(sites);stack=[unseen.pop()]
    while stack:
        x=stack.pop()
        for i in range(4):
            for k in (-1,1):
                y=step(x,i,k,N)
                if y in unseen:unseen.remove(y);stack.append(y)
    return not unseen


def gas_cover(flags, labels):
    """Exact-cover recursion: branch on one uncovered flag, no optional empty term."""
    flags=frozenset(flags)
    allowed=[(inv,supp,w) for inv,supp,w in labels if (supp&flags)==inv and inv]
    def rec(remaining,used):
        if not remaining:return Q(1)
        x=next(iter(remaining))
        total=Q(0)
        for inv,supp,v in allowed:
            if x in inv and inv<=remaining and not supp&used:
                total+=v*rec(remaining-inv,used|supp)
        return total
    return rec(flags,frozenset())


def outside_gas(flags, excluded_support, labels):
    """Source's Planned.Forced.outsideGas in a finite address alphabet."""
    remain=frozenset(flags)-frozenset(excluded_support)
    available=[(inv,supp,w) for inv,supp,w in labels if not supp&excluded_support]
    return gas_cover(remain,available)


def deletion_terms(flags,x,labels):
    """K_i * outsideGas_i, for labels whose inventories contain marked flag x."""
    result=[]
    for inv,supp,w in labels:
        if x in inv:
            value=w*outside_gas(flags,supp,labels) if (supp&flags)==inv else Q(0)
            result.append(value)
    return result


def geometry(k):
    N=12*(k+5)
    centers=[(4+4*i,N//2,N//2,N//2) for i in range(k)]
    es=[(c,0) for c in centers]
    stars=[]
    for e in es:
        s,p=center_flags(N,{e})
        assert len(s)==14 and len(p)==6,(len(s),len(p))
        assert connected(s,N)
        stars.append(s)
    assert not any(stars[i]&stars[j] for i in range(k) for j in range(i+1,k))
    corridor=set().union(*stars)
    for x in range(centers[0][0],centers[-1][0]+2):
        corridor.add((x,N//2,N//2,N//2))
    corridor=frozenset(corridor)
    assert connected(corridor,N)
    union=frozenset().union(*stars)
    flags,plaquettes=center_flags(N,set(es))
    assert flags==union and len(plaquettes)==6*k
    # Verify all subsets for small k; this is a source-centre geometry claim,
    # not a claim that every possible flag configuration is covered.
    subsets=range(1<<k) if k<=7 else [0,(1<<k)-1,1,2,3,5,(1<<(k-1))]
    for mask in subsets:
        selected={es[i] for i in range(k) if mask>>i&1}
        f,_=center_flags(N,selected)
        assert f==frozenset().union(*(stars[i] for i in range(k) if mask>>i&1))
    return N,es,stars,corridor


def run():
    sigma=Q(3,10);s=Q(1,10**6);w=Q(1,100)
    rows=[]
    for k in (2,3,4,6,8,12,20):
        N,edges,stars,corridor=geometry(k)
        interior=frozenset().union(*stars[1:-1])
        A,B=stars[0],stars[-1]
        # For a connected support S, covers(M,S,S) witnesses coverNumber_M(S) <= |S|.
        # Thus this is a conservative certifiable bound on the actual p.mass weight.
        weighted_site_upper=float(s)*exp(float(sigma)*len(stars[0])) + float(s**k)*exp(float(sigma)*len(corridor))
        assert weighted_site_upper<float(w),(k,weighted_site_upper)
        # Binary occupancy of the REAL central-link star geometries.
        for theta in (Q(1),Q(-1,2),Q(-99,100)):
            labels=[(S,S,s) for S in stars] + [(frozenset().union(*stars),corridor,theta*s**k)]
            G00=gas_cover(interior,labels)
            G10=gas_cover(interior|A,labels)
            G01=gas_cover(interior|B,labels)
            G11=gas_cover(interior|A|B,labels)
            assert G00==s**(k-2) and G10==G01==s**(k-1)
            assert G11==s**k*(1+theta) and all(z>0 for z in (G00,G10,G01,G11))
            ratio=G11*G00/(G10*G01)
            assert ratio==1+theta
            # The exact *marked* forced-gas deletion formula is checked even
            # when coefficients are signed and when a marked flag is absent.
            x=next(iter(A))
            terms=deletion_terms(interior|A|B,x,labels)
            assert sum(terms,Q(0))==G11
            assert len(terms)==2
            assert terms[0]==s**k and terms[1]==theta*s**k
            pointwise_signed_variation=sum(map(abs,terms),Q(0))/G11
            assert pointwise_signed_variation==(1+abs(theta))/(1+theta)
            if k<=8:
                for mm in range(1<<k):
                    F=frozenset().union(*(stars[i] for i in range(k) if mm>>i&1))
                    termsF=deletion_terms(F,x,labels)
                    assert sum(termsF,Q(0))==gas_cover(F,labels)*int(bool(mm&1))
            # Exterior all-middle-flags event under the normalized ABSTRACT
            # binary flag law with weights G(S), uniform base counting measure.
            Z=(1+s)**k+theta*s**k
            event=s**(k-2)*(1+s)**2+theta*s**k
            event_prob=event/Z
            # Annealed signed-cavity identities: multiplying normalized
            # 1/G contributions by the genuine (toy) G/Z law cancels the
            # potentially tiny pointwise denominator exactly.
            bridge_annealed=abs(theta)*s**k/Z
            bridge_relative_partition=Q(1)/Z  # only all-bad has eligible bridge
            signed_annealed_total=(s*(1+s)**(k-1)+abs(theta)*s**k)/Z
            marked_prob=(s*(1+s)**(k-1)+theta*s**k)/Z
            assert bridge_annealed==abs(theta)*s**k*bridge_relative_partition
            assert signed_annealed_total>=marked_prob>0
            # Its endpoint covariance (binary variables A,B) can be calculated exactly.
            q=(s*(1+s)**(k-1)+theta*s**k)/Z
            both=(s*s*(1+s)**(k-2)+theta*s**k)/Z
            cov=both-q*q
            # Bernoulli combinatorial partition check, feasible up to k=8.
            if k<=8:
                Z_enum=Q(0);ev_enum=Q(0);e1=Q(0);e2=Q(0);ejoint=Q(0)
                for mask in range(1<<k):
                    F=frozenset().union(*(stars[i] for i in range(k) if mask>>i&1))
                    g=gas_cover(F,labels)
                    assert g==s**(mask.bit_count())*(1+theta if mask==(1<<k)-1 else 1)
                    Z_enum+=g
                    if mask>>1 & ((1<<(k-2))-1)==((1<<(k-2))-1):ev_enum+=g
                    if mask&1:e1+=g
                    if mask>>(k-1)&1:e2+=g
                    if (mask&1) and (mask>>(k-1)&1):ejoint+=g
                assert Z_enum==Z and ev_enum==event
                assert e1==e2 and e1/Z==q and ejoint/Z-q*q==cov
            # Mixed log response is constant in this bad corridor background;
            # its weighted occurrence is exponentially small in this MODEL.
            avg_abs=float(event_prob)*abs(log(float(ratio)))
            R=min(max(min(abs(a-b),N-abs(a-b)) for a,b in zip(x,y)) for x in A for y in B)
            rows.append({'k':k,'theta':str(theta),'N':N,'distance_between_end_flags':R,
                'flag_sites_total':14*k,'bad_plaquettes':6*k,'bridge_support_cardinality':len(corridor),
                'bridge_connected':True,'local_star_flag_sites':14,'local_coefficient':str(s),
                'bridge_coefficient':str(theta*s**k),'per_site_KBound_conservative_upper':weighted_site_upper,
                'KBound_cap_example':float(w),'G00':str(G00),'G10':str(G10),'G01':str(G01),'G11':str(G11),
                'exact_ratio':str(ratio),'log_cross_ratio':log(float(ratio)),
                'signed_pointwise_cavity_total_variation_all_bad':str(pointwise_signed_variation),
                'toy_annealed_abs_bridge_probability':float(bridge_annealed),
                'toy_bridge_relative_partition_ratio':str(bridge_relative_partition),
                'toy_annealed_signed_cavity_mass_at_first_block':float(signed_annealed_total),
                'toy_first_block_flag_probability':float(marked_prob),
                'abstract_binary_Z':str(Z),'middle_flags_probability':float(event_prob),
                'annealed_abs_mixed_log':avg_abs,'abstract_endpoint_covariance':float(cov),
                'fixed_unforced_deletion_factor':1,
                'source_scope':'centre SU2 flags exact, signed exact-cover finite model, NOT Valid Moves or History.Selected'})
    assert all(r['exact_ratio']=='2' for r in rows if r['theta']=='1')
    assert all(r['exact_ratio']=='1/2' for r in rows if r['theta']=='-1/2')
    assert all(r['exact_ratio']=='1/100' for r in rows if r['theta']=='-99/100')
    assert rows[-1]['middle_flags_probability']<rows[1]['middle_flags_probability']
    out={'date':'2026-11-13','method':'literal finite exact cover with actual SU2 centre-link plaquette flags, exact Fraction calculations',
         'sigma':str(sigma),'local_s':str(s),'site_budget_w':str(w),'cases':rows,
         'source_limits':['KBound upper bound is conservative using connected-support coverNumber <= support cardinality',
           'payloads are compatible with eligibility and flags reads on the tested configurations',
           'not a full source Valid: Moves/symmetry and all SU2 configurations are not constructed',
           'not a selected SU2 history or physical normalized law','annealed part is only an abstract binary occupancy law'],
         'deletion_control':'For absent unforced activities u=0, f=0, ordinary unforced gas Y(B)=1 for every B; Gas.omitted then has deletion l=0, while forced gas has cross ratio !=1.'}
    OUT.write_text(json.dumps(out,indent=2))
    print(f'PASS: {len(rows)} geometric exact-cover controls; output {OUT}')
    for r in rows:
        print('k',r['k'],'theta',r['theta'],'distance',r['distance_between_end_flags'],
              'ratio',r['exact_ratio'],'budget',f"{r['per_site_KBound_conservative_upper']:.3g}",
              'P(middle)',f"{r['middle_flags_probability']:.3g}")

if __name__=='__main__':run()
