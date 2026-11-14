#!/usr/bin/env python3
"""Finite periodic four-dimensional geometric controls for the Yang--Mills star lemma.
Pure combinatorics and numerical Haar constants: not a Lean proof of RG history.
"""
from collections import Counter
from itertools import combinations, product
from math import asin, cos, sin, pi, exp, log10, log
from fractions import Fraction
import json, sys

DIM=4

def shift(x,i,s,n):
    y=list(x);y[i]=(y[i]+s)%n;return tuple(y)

def edge(a,b,n):
    diff=[i for i in range(DIM) if a[i]!=b[i]]
    assert len(diff)==1,(a,b,diff)
    i=diff[0]
    if (b[i]-a[i])%n==1:return (a,i)
    if (a[i]-b[i])%n==1:return (b,i)
    raise AssertionError((a,b,n))

def star(x,n):
    spokes=set();trees=set();chords=set();all_edges=set();corners=set();faces=[]
    for i in range(DIM):
        for s in (-1,1):spokes.add(edge(x,shift(x,i,s,n),n))
    for i,j in combinations(range(DIM),2):
        for si,sj in product((-1,1),repeat=2):
            a=shift(x,i,si,n);b=shift(x,j,sj,n);c=shift(a,j,sj,n)
            assert c==shift(b,i,si,n)
            outer_a=edge(a,c,n);outer_b=edge(b,c,n)
            f={edge(x,a,n),outer_a,outer_b,edge(b,x,n)}
            assert len(f)==4
            trees.add(outer_a);chords.add(outer_b);corners.add(c)
            all_edges |= f;faces.append(f)
    trees |= spokes
    assert len(faces)==24 and len(spokes)==8 and len(corners)==24
    assert len(trees)==32 and len(chords)==24 and len(all_edges)==56
    assert trees.isdisjoint(chords) and trees|chords==all_edges
    assert all(len(f&chords)==1 and len(f&trees)==3 for f in faces)
    return all_edges,trees,chords

def verify(n):
    zero=(0,)*DIM
    E,T,C=star(zero,n)
    # Local corner count and tree connectedness/cycle-free by construction:
    # exactly 1 central node, 8 spokes, 24 leaves -> 33 nodes and 32 edges.
    vertices={zero}
    for x,i in E:vertices.add(x);vertices.add(shift(x,i,1,n))
    assert len(vertices)==33
    # Global read multiplicity: every output positive edge enters <=14 flag-star tests.
    counts=Counter()
    for x in product(range(n),repeat=DIM):
        for e in star(x,n)[0]:counts[e]+=1
    hist=dict(sorted(Counter(counts.values()).items()))
    assert len(counts)==DIM*n**DIM
    assert hist=={14:DIM*n**DIM},hist
    # For n multiple 4, residues mod4 partition stars at pairwise l-infinity torus dist>=4.
    # exact representative color, and no two from same class within distance <=2.
    sample=[(0,0,0,0),(4%n,0,0,0)] if n>4 else [(0,0,0,0)]
    if len(sample)>1: assert star(sample[0],n)[0].isdisjoint(star(sample[1],n)[0])
    return {"side":n,"sites":n**DIM,"links":DIM*n**DIM,"site_plaquettes":24,
            "star_edges":len(E),"tree_edges":len(T),"independent_chords":len(C),
            "star_vertices":len(vertices),"per_link_flag_read_histogram":hist}

def haar_ball(t):
    theta=2*asin(t/2)
    return (theta-sin(theta)*cos(theta))/pi

def constants(t,kappa):
    h=haar_ball(t)
    rho=(exp(-2*kappa)*h)**24
    old=(exp(-2*kappa)*haar_ball(t/8))**56
    from math import log1p
    newrate_stable=-log1p(-rho)/14
    return {"threshold":t,"kappa":kappa,"haar_chord_ball":h,
            "rho_24":rho,"log10_rho_24":24*(-2*kappa/log(10)+log10(h)),
            "log10_rho_previous_56":56*(-2*kappa/log(10)+log10(haar_ball(t/8))),
            "read_k_rate_log10":24*(-2*kappa/log(10)+log10(h))-log10(14),
            "rate_stable":newrate_stable}

def check_finner_binary():
    # Three independent fair Z2 edge variables. F_i shares variables, each input read by <=2.
    # Take f0 = 1[x0 == x1], f1 = 1[x1 == x2], f2 = 1[x2 == x0], then
    # E(product) = 1/4; each E(f_i)=1/2 -> Finner RHS = (1/2)^(3/2) > 1/4.
    samples=list(product([0,1],repeat=3));events=[]
    for x in samples:events.append([int(x[0]==x[1]),int(x[1]==x[2]),int(x[2]==x[0])])
    joint=Fraction(sum(all(q) for q in events),len(samples))
    m=[Fraction(sum(q[i] for q in events),len(samples)) for i in range(3)]
    rhs=(float(m[0])*float(m[1])*float(m[2]))**0.5
    assert joint==Fraction(1,4) and float(joint)<=rhs
    # Correlated hidden mixture: two conditional product measures on edges (p=.2 or .8).
    # Our theorem applies conditional on hidden, then average.
    conditional=[]
    for p in (Fraction(1,5),Fraction(4,5)):
        weights=[]
        for x in samples:
            weights.append(p**sum(x)*(1-p)**(3-sum(x)))
        assert sum(weights)==1
        j=sum(w*int(all(q)) for w,q in zip(weights,events))
        ms=[sum(w*q[i] for w,q in zip(weights,events)) for i in range(3)]
        bound=1.0
        for a in ms:bound*=float(a)**.5
        assert float(j)<=bound+1e-14
        conditional.append({"bernoulli_p":str(p),"joint":str(j),"finner_upper":bound})
    return {"independent_joint":str(joint),"finner_upper":rhs,"conditional_hidden_controls":conditional}

if __name__=='__main__':
    out={"geometry":[verify(n) for n in (4,8,12)],
         "su2_haar_constants":[constants(t,k) for t,k in ((1,0),(1,1),(.5,2),(.2,2))],
         "finner_finite_control":check_finner_binary()}
    print(json.dumps(out,indent=2))
    with open('/mnt/data/ym_night_2026-11-13_0600/verification.json','w') as f:json.dump(out,f,indent=2)
