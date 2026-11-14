#!/usr/bin/env python3
"""Exact Q8, Fraction-valued surrogate of the *source-shaped* fixed-tag gauge argument.

Checks branch-open / fallback frames, tag masses, connectors, best/fallback
predictors, and the output-noise score. NOT the continuum SU(2) patch, actual
History.Selected, or a Lean proof. No external dependencies.
"""
from fractions import Fraction as F
import json
from itertools import product

Z=F(0); O=F(1)

def q(a=0,b=0,c=0,d=0): return tuple(F(x) for x in (a,b,c,d))
ONE=q(1); I=q(0,1); J=q(0,0,1); K=q(0,0,0,1)

def neg(a): return tuple(-x for x in a)
def mul(a,b):
    w,x,y,z=a; t,u,v,s=b
    return (w*t-x*u-y*v-z*s,
            w*u+x*t+y*s-z*v,
            w*v-x*s+y*t+z*u,
            w*s+x*v-y*u+z*t)
def inv(a): return (a[0],-a[1],-a[2],-a[3])
def price(a): return O-a[0]
def gauge_edge(a,l,r): return mul(mul(l,a),inv(r))
Q8=[v for x in (ONE,I,J,K) for v in (x,neg(x))]
assert len(set(Q8))==8
assert all(mul(x,inv(x))==ONE for x in Q8)

# Two-site toy patch with two route orders on the same endpoints.
# A true Patch has larger finite cover and a compact Lie minimization.
def route(U,which): return U[which]
def axial(U,tag): return (ONE,U[tag])
def via(U,frame,which): return mul(U[which],inv(frame[1]))
def frame_score(U,frame): return sum((price(via(U,frame,r)) for r in (0,1)),Z)/2

def frame(U,tag):
    canonical=axial(U,0)
    # Open if both route prices lie strictly below 1/2.
    is_open=all(price(via(U,canonical,r))<F(1,2) for r in (0,1))
    if is_open:
        scored=[(frame_score(U,(ONE,h)),h) for h in Q8]
        m=min(a for a,_ in scored)
        minimizers=[h for a,h in scored if a==m]
        assert len(minimizers)==1, 'unique frame minimizer premise fails'
        return (ONE,minimizers[0]), True
    return axial(U,tag), False

def eligibility(U,tag):
    # source-shaped nonnegative axial-cost comparator; an actual Patch
    # has a different sum/face budget, but both are conjugacy invariants.
    A=axial(U,tag)
    c=price(mul(U[0],inv(A[1])))
    return c<=F(1,2)

def frame_mass(U,tag):
    _,op=frame(U,tag)
    if op:return F(1,2)
    elig=[t for t in (0,1) if eligibility(U,t)]
    return F(1,len(elig)) if tag in elig else Z

def connector(L,R,W,tL,tR):
    fL,_=frame(L,tL); fR,_=frame(R,tR)
    return tuple(mul(mul(fL[x],W[x]),inv(fR[x])) for x in (0,1))

weights=(F(3,4),F(1,4))
def bond_cost(Y,u): return sum((weights[i]*price(mul(Y[i],inv(u))) for i in (0,1)),Z)
def bond_data(Y,tag,cut):
    scored=[(bond_cost(Y,u),u) for u in Q8]
    m=min(s for s,_ in scored)
    winners=[u for s,u in scored if s==m]
    op=m<cut
    if op:
        assert len(winners)==1,'unique predictor minimizer premise fails'
        return winners[0],F(1,2),True
    return Y[tag],weights[tag],False

def checked_case(left,right,tL,tR,tBond,cut,gauge):
    a,b,c,d=gauge
    # Every route value is a path from x=0 to x=1.
    left_g=tuple(gauge_edge(u,a,b) for u in left)
    right_g=tuple(gauge_edge(u,c,d) for u in right)
    frame_l,_=frame(left,tL); frame_r,_=frame(right,tR)
    frame_l_g,_=frame(left_g,tL); frame_r_g,_=frame(right_g,tR)
    assert all(frame_l_g[x]==gauge_edge(frame_l[x],a,(a,b)[x]) for x in (0,1))
    assert all(frame_r_g[x]==gauge_edge(frame_r[x],c,(c,d)[x]) for x in (0,1))
    assert frame_mass(left,tL)==frame_mass(left_g,tL)
    assert frame_mass(right,tR)==frame_mass(right_g,tR)
    assert all(eligibility(left,t)==eligibility(left_g,t) for t in (0,1))
    assert all(eligibility(right,t)==eligibility(right_g,t) for t in (0,1))
    W=(K,neg(I))
    W_g=(gauge_edge(W[0],a,c),gauge_edge(W[1],b,d))
    Y=connector(left,right,W,tL,tR)
    Y_g=connector(left_g,right_g,W_g,tL,tR)
    assert all(Y_g[x]==gauge_edge(Y[x],a,c) for x in (0,1))
    pred,pm,op=bond_data(Y,tBond,cut)
    pred_g,pm_g,op_g=bond_data(Y_g,tBond,cut)
    assert (op,pm)==(op_g,pm_g)
    assert pred_g==gauge_edge(pred,a,c)
    lk=frame_mass(left,tL)*frame_mass(right,tR)*pm
    lk_g=frame_mass(left_g,tL)*frame_mass(right_g,tR)*pm_g
    assert lk==lk_g
    V=J; dotV=mul(V,I)  # admissible left tangent at V
    V_g=gauge_edge(V,a,c)
    dotV_g=gauge_edge(dotV,a,c)
    assert price(mul(V_g,inv(pred_g)))==price(mul(V,inv(pred)))
    # ReTr /2 = quaternion real part; κ would multiply both.
    assert mul(dotV_g,inv(pred_g))[0]==mul(dotV,inv(pred))[0]
    return {'frame_left_open':frame(left,tL)[1],
            'frame_right_open':frame(right,tR)[1],
            'predictor_best':op,'likelihood_positive':lk>0}

def main():
    cases=[((I,I),(I,J)),((I,J),(J,J)),((I,I),(J,J)),((I,J),(J,I))]
    gauges=[(ONE,ONE,ONE,ONE), (I,J,K,neg(I)), (J,K,neg(I),neg(J)),
            (K,neg(J),neg(K),I), (neg(ONE),I,neg(J),K),
            (neg(I),neg(ONE),J,K), (I,neg(I),J,neg(J)),(K,K,I,neg(K))]
    results=[]
    for (L,R),tags,cut,g in product(cases,product((0,1),repeat=3),(F(2),F(1,8)),gauges):
        # For actual nonzero tag law restrict to admissible likelihood.
        if frame_mass(L,tags[0])==0 or frame_mass(R,tags[1])==0:continue
        results.append(checked_case(L,R,*tags,cut,g))
    btypes=sorted({(r['frame_left_open'],r['frame_right_open'],r['predictor_best']) for r in results})
    assert any(x[2] for x in btypes) and any(not x[2] for x in btypes)
    assert any(x[0] for x in btypes) and any(not x[0] for x in btypes)
    assert any(x[1] for x in btypes) and any(not x[1] for x in btypes)
    print(json.dumps({'status':'PASS','exact_fraction_cases':len(results),
                      'distinct_open_fallback_modes':[{'left_open':u,'right_open':v,'predictor_best':w}
                      for u,v,w in btypes],
                      'checked':['fixed tag frame covariance','eligibility / likelihood covariance',
                                 'full connector covariance','best and fallback prediction covariance',
                                 'output penalty / tangent-score conjugation invariance'],
                      'scope':'Q8 finite-group, two-site two-route surrogate; not actual SU2 Patch/H.Selected or Lean'},indent=2))

if __name__=='__main__':main()
