#!/usr/bin/env python3
"""Exact rational SU(2) quaternion test of equivariant 4-edge cycle orbit score.
Not a sampled or Selected Yang–Mills probability law. No Lean compilation.
"""
from fractions import Fraction as F
import json

def q(a,b=0,c=0,d=0): return tuple(map(F,(a,b,c,d)))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def sub(a,b): return add(a,neg(b))
def scale(t,a): return tuple(t*x for x in a)
def inv(a): return (a[0],-a[1],-a[2],-a[3])
def mul(a,b):
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3,
            a0*b1+a1*b0+a2*b3-a3*b2,
            a0*b2-a1*b3+a2*b0+a3*b1,
            a0*b3+a1*b2-a2*b1+a3*b0)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def prod(items):
    r=q(1)
    for x in items: r=mul(r,x)
    return r

def H_of(v): return prod([v[0],inv(v[1]),v[2],inv(v[3])])
def X_of(H): return scale(F(1,2),sub(H,inv(H)))

def orbit(v):
    w=(v[0],inv(v[1]),v[2],inv(v[3]))
    h=prod(w); x=X_of(h); sign=(1,-1,1,-1)
    dv=[]; dw=[]; parts=[]
    for r in range(4):
        suffix=prod(w[r+1:]); A=mul(mul(suffix,x),inv(suffix)); lam=F(1,4)
        tangent=scale(lam,mul(v[r],A)) if sign[r]==1 else scale(-lam,mul(A,v[r]))
        dv.append(tangent)
        dw.append(tangent if sign[r]==1 else neg(mul(mul(inv(v[r]),tangent),inv(v[r]))))
        parts.append(mul(mul(prod(w[:r]),dw[r]),prod(w[r+1:])))
    return h,x,tuple(dv),add(add(parts[0],parts[1]),add(parts[2],parts[3]))

def gauge(v,g):
    # stored directed edges: 0->1, 2->1, 2->3, 0->3; loop signs + - + -
    pairs=((0,1),(2,1),(2,3),(0,3))
    return tuple(mul(mul(g[a],v[r]),inv(g[b])) for r,(a,b) in enumerate(pairs))

def transform_deriv(dv,g): return gauge(dv,g)
def fmt(v): return [str(z) for z in v]

U=(q(F(3,5),F(4,5)),q(F(5,13),0,F(12,13)),q(F(15,17),0,0,F(8,17)),q(F(7,25),F(24,25)))
G=(q(F(3,5),F(4,5)),q(F(5,13),0,F(12,13)),q(F(15,17),0,0,F(8,17)),q(F(7,25),F(24,25)))
Q=(q(F(15,17),0,0,F(8,17)),q(F(3,5),F(4,5)),q(F(7,25),F(24,25)),q(F(5,13),0,F(12,13)))
results=[]
for t in range(8):
    v=tuple(mul(U[(i+t)%4],(q(1) if (i+t)%2 else inv(U[(i+1)%4]))) for i in range(4))
    g=tuple(G[(i+t)%4] for i in range(4))
    h,x,dv,dh=orbit(v)
    assert all(dot(z,z)==1 for z in v)
    assert dh==mul(h,x), ('holonomy derivative',t)
    # for SU2, ReTr/2 = quaternion scalar h[0]
    assert dh[0] == -(1-h[0]*h[0]), ('physical Wilson derivative',t)
    v_g=gauge(v,g); h_g,x_g,dv_g,dh_g=orbit(v_g)
    assert h_g==mul(mul(g[0],h),inv(g[0])), ('gauge H',t)
    assert x_g==mul(mul(g[0],x),inv(g[0])), ('gauge X',t)
    assert dv_g==transform_deriv(dv,g), ('gauge tangent',t)
    assert dh_g==mul(mul(g[0],dh),inv(g[0])), ('gauge dH',t)
    # The log-score in source Block.noise for 4 SU2 links is
    # beta*penalty * sum_e (ReTr[dV_e * Q_e^-1]/2) = kappa*sum dot(dV_e,Q_e).
    score=sum(dot(dv[i],Q[i]) for i in range(4))
    q_g=gauge(Q,g)
    score_g=sum(dot(dv_g[i],q_g[i]) for i in range(4))
    assert score==score_g, ('gauge score',t)
    assert dot(x,x) == 1-h[0]*h[0],('orbit speed',t)
    # exact Cauchy: total 1-norm link speed = |X|, verify squares per link
    assert all(dot(dv[r],dv[r]) == dot(x,x)/16 for r in range(4))
    assert score*score <= dot(x,x), ('score envelope for kappa=1',t)
    results.append({'case':t,'holonomy_trace_half':str(h[0]),'trace_derivative':str(dh[0]),
        'X_norm_squared':str(dot(x,x)),'score_over_kappa':str(score),'gauge_score_equal':True})
assert any(F(t['X_norm_squared'])>0 for t in results)
# Only a loop-holonomy-dependent equivariant adjoint generator at +/-I is zero.
assert X_of(q(1))==q(0) and X_of(q(-1))==q(0)
print(json.dumps({'status':'PASS','exact_arithmetic':'fractions.Fraction',
 'cases':len(results),'signed_orientations':'+-+-',
 'checked':['holonomy chain rule','trace derivative -(1-chi^2)',
            'gauge equivariance of link tangent','gauge invariance of SU2 noise score',
            'unit-speed per-link/tangent envelope','adjoint generator vanishes at center'],
 'results':results,'selected_history':False,'lean_compiled':False},indent=2))
