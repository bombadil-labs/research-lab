#!/usr/bin/env python3
"""Exact rational controls for SU(2) Patch.predictorMass and first-moment factorization.

This is a connector-space + synthetic independent bond-tag check. It neither
constructs a fine-field RG connector nor samples a selected YM history.
"""
from collections import Counter
from fractions import Fraction as F
from itertools import product
import json

# J=4, odd L=3, in one coordinate four independent draws from {-1,0,1}.
dist=Counter({0:1})
for _ in range(4):
    nxt=Counter()
    for s,n in dist.items():
        for a in (-1,0,1):
            nxt[s+a]+=n
    dist=nxt
assert sum(dist.values())==3**4==81
assert dist[0]==19
q0=F(dist[0],81)
qp=F(sum(v for k,v in dist.items() if k>0),81)
qm=F(sum(v for k,v in dist.items() if k<0),81)
assert (q0,qp,qm)==(F(19,81),F(31,81),F(31,81))

def quat(a,b=0,c=0,d=0): return tuple(F(x) for x in (a,b,c,d))
def plus(q,r): return tuple(x+y for x,y in zip(q,r))
def scale(t,q): return tuple(t*x for x in q)
def conj(q): return (q[0],-q[1],-q[2],-q[3])
def mul(q,r):
    a,b,c,d=q; e,f,g,h=r
    return (a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e)
def mean(terms):
    s=quat(0)
    for weight,q in terms: s=plus(s,scale(weight,q))
    return s
I=quat(1)

# The source P.weight over the four coordinates factorizes, so Y depending
# only on sign(x_0) is exactly distributed with weights qp, q0, qm.
def connector(cos,sin):
    ys=[(qp,quat(cos,0,0,sin)),(q0,I),(qm,quat(cos,0,0,-sin))]
    m=mean(ys)
    assert m[1:]==quat(0)[1:]
    return m

# At a rational SU2 element (3/5,0,0,4/5), exact switch cost = 124/405.
threshold_A=connector(F(3,5),F(4,5))
assert threshold_A == quat(F(281,405))
cutoff=F(124,405)
assert 1-threshold_A[0]==cutoff
# Strict '<' in Patch.usesBest: exactly at threshold -> fallback weighted A.
M_at=threshold_A
# For (4/5,0,0,3/5), cost less than cutoff, best unique at I -> mean I.
M_inside=I
A_inside=connector(F(4,5),F(3,5))
assert A_inside==quat(F(343,405)) and 1-A_inside[0]<cutoff
# For (0,0,0,1), fallback weighted sum = 19/81 I.
A_outside=connector(F(0),F(1))
assert A_outside==quat(F(19,81)) and 1-A_outside[0]>cutoff
# The analytic A(theta)=19/81+(62/81)cos(theta) crosses A*=1-cutoff.
# Hence M(theta) approaches I from inside, but at the boundary is A*I.
jump=F(1)-M_at[0]
assert jump==cutoff

# Multilinearity: four distinct coarse links have independent bond tags
# CONDITIONALLY on shared site tags. Noncommuting quaternion matrices matter.
qs=[quat(F(3,5),F(4,5)),quat(F(5,13),0,F(12,13)),quat(F(8,17),0,0,F(15,17)),quat(F(15,17),F(8,17))]
ms=[[ (F(1,3),I),(F(2,3),q) ] for q in qs]
modes=[1,1,-1,-1]
mu=[mean([(w, q if s==1 else conj(q)) for w,q in options]) for options,s in zip(ms,modes)]
product_of_means=I
for q in mu: product_of_means=mul(product_of_means,q)
enumerated=F(0)
for choices in product(*ms):
    weight=F(1)
    v=I
    for (w,q),s in zip(choices,modes):
        weight*=w
        v=mul(v,q if s==1 else conj(q))
    enumerated+=weight*v[0]  # normalized SU(2) ReTr = scalar quaternion part
assert enumerated==product_of_means[0]

result={
  "model":"source patch L=3,J=4 exact weights; connector-space not guaranteed realized by fine U",
  "one_dimensional_J4_counts":{str(k):v for k,v in sorted(dist.items())},
  "weight_signs":{"negative":str(qm),"zero":str(q0),"positive":str(qp)},
  "kernel_predictor_cut":str(cutoff),
  "switch_at_cos":"3/5",
  "weighted_mean_at_switch":str(threshold_A[0]),
  "source_usesBest_strict_at_switch":False,
  "mean_predictor_at_switch":str(M_at[0]),
  "mean_predictor_limit_from_best_side":"1",
  "first_moment_jump":str(jump),
  "nearby_inside_weighted_mean":str(A_inside[0]),
  "nearby_inside_best_predictor":"1",
  "nearby_outside_fallback_mean":str(A_outside[0]),
  "noncommuting_four_link_trace_enumeration":str(enumerated),
  "noncommuting_four_link_trace_matrix_means":str(product_of_means[0]),
  "cases_verified":4,
  "scope":"exact rational quaternion / source kernel algebra; not the selected-law physical covariance nor a Lean compilation"
}
print(json.dumps(result,indent=2,sort_keys=True))
