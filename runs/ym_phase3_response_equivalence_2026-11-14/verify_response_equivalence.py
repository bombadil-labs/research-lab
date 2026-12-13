#!/usr/bin/env python3
"""Exact diagnostics for response-equivalence in the source-normalized SU(2) Wilson law.

Standard library only. Fractions certify geometry and finite polynomial Haar moments;
positive-series intervals certify the displayed continuous Bessel ratios. This does
not construct a selected RG history, prove clustering, or compile Lean.
"""
from __future__ import annotations
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, factorial
from pathlib import Path
import hashlib
import json
import random
import sys
import time

Q = tuple[F, F, F, F]
ONE: Q = (F(1), F(0), F(0), F(0))

def dot(a, b):
    return sum((x*y for x, y in zip(a,b)), F(0))

def mul(a: Q, b: Q) -> Q:
    a0,a1,a2,a3=a; b0,b1,b2,b3=b
    return (a0*b0-a1*b1-a2*b2-a3*b3,
            a0*b1+a1*b0+a2*b3-a3*b2,
            a0*b2-a1*b3+a2*b0+a3*b1,
            a0*b3+a1*b2-a2*b1+a3*b0)

def inv(a: Q) -> Q:
    return (a[0],-a[1],-a[2],-a[3])

def stereo(a,b,c) -> Q:
    r=F(a*a+b*b+c*c); d=1+r
    return ((1-r)/d, 2*F(a)/d,2*F(b)/d,2*F(c)/d)

def fixtures(c: F, s: F):
    assert c*c+s*s == 1 and 0<c<1
    va=[(1,0,0),(-1,0,0),(F(3,5),F(4,5),0),(-F(3,5),-F(4,5),0),(0,0,1),(0,0,-1)]
    vb=[(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]
    make=lambda vs:[(c,*(s*F(x) for x in v)) for v in vs]
    vc=[(1,0,0),(-1,0,0),(-F(3,5),F(4,5),0),(F(3,5),-F(4,5),0),(0,0,1),(0,0,-1)]
    return make(va),make(vb),make(vc)

def gram(q):
    return [[dot(a,b) for b in q] for a in q]

def poly_mul(p,q):
    out={}
    for a,v in p.items():
        for b,w in q.items():
            t=tuple(x+y for x,y in zip(a,b))
            out[t]=out.get(t,F(0))+v*w
    return {a:v for a,v in out.items() if v}

def linear(q):
    out={}
    for i,v in enumerate(q):
        if v:
            e=[0]*4; e[i]=1; out[tuple(e)]=v
    return out

def powers(q,n):
    out=[{(0,0,0,0):F(1)}]
    lin=linear(q)
    for _ in range(n): out.append(poly_mul(out[-1],lin))
    return out

def haar_monomial(e):
    """Uniform S^3 monomial integral, exact."""
    if any(x%2 for x in e): return F(0)
    m=sum(e)//2; numerator=1; denominator=1
    for x in e:
        for k in range(1,x,2): numerator*=k
    for k in range(m): denominator*=4+2*k
    return F(numerator,denominator)

def haar_poly(p, shift=(0,0,0,0)):
    return sum((v*haar_monomial(tuple(a+b for a,b in zip(e,shift))) for e,v in p.items()),F(0))

def series_interval(t: F, nu: int, n=140):
    """Bounds on sum_k t^k/(k! (k+nu)!)."""
    term=F(1,factorial(nu)); partial=term
    for k in range(1,n+1):
        term *= t/F(k*(k+nu)); partial+=term
    first=term*t/F((n+1)*(n+1+nu))
    ratio=t/F((n+2)*(n+2+nu))
    if ratio>=1: raise ValueError('Increase series truncation for this argument')
    return partial, partial+first/(1-ratio)

def transverse_interval(r:F):
    """Bounds on I_2(r)/(r I_1(r)), including r=0."""
    if r==0: return F(1,4),F(1,4)
    a0,a1=series_interval(r*r/4,1); b0,b1=series_interval(r*r/4,2)
    return b0/(2*a1),b1/(2*a0)

def shifted(x,mu,delta,n):
    y=list(x); y[mu]=(y[mu]+delta)%n; return tuple(y)

def face_word(x,i,j,n):
    return [((x,i),1),((shifted(x,i,1,n),j),1),((shifted(x,j,1,n),i),-1),((x,j),-1)]

def staples(n,mu):
    origin=(0,0,0,0); e=(origin,mu); out=[]
    for nu in range(4):
        if mu==nu: continue
        i,j=sorted((mu,nu))
        for x in (origin,shifted(origin,nu,-1,n)):
            w=face_word(x,i,j,n)
            assert sum(edge==e for edge,sign in w)==1
            if next(sign for edge,sign in w if edge==e)==-1:
                w=[(edge,-sign) for edge,sign in reversed(w)]
            pos=next(k for k,(edge,sign) in enumerate(w) if edge==e)
            w=w[pos:]+w[:pos]
            assert w[0]==(e,1)
            out.append(w[1:])
    all_edges=[edge for w in out for edge,_ in w]
    assert len(out)==6 and len(all_edges)==18 and len(set(all_edges))==18
    return e,out

def value(w,U):
    v=ONE
    for e,sign in w:
        a=U.get(e,ONE)
        v=mul(v,a if sign==1 else inv(a))
    return v

def realize(q,n,mu):
    e,ss=staples(n,mu); U={}
    for target,w in zip(q,ss):
        edge,sgn=w[0]
        U[edge]=inv(target) if sgn==1 else target
    for target,w in zip(q,ss): assert value(w,U)==inv(target)
    return e,ss,U

def energy(U,n):
    ans=F(0)
    for x in product(range(n),repeat=4):
        for i,j in combinations(range(4),2):
            w=face_word(x,i,j,n)
            if any(e in U for e,_ in w): ans+=1-value(w,U)[0]
    return ans

def main():
    start=time.monotonic(); counts={}
    parameters=[(F(4,5),F(3,5)),(F(12,13),F(5,13))]
    marginal_checks=0; bessel_rows=[]; geometry=0; word_checks=0; energy_checks=0
    for c,s in parameters:
        qa,qb,qc=fixtures(c,s); ga,gb,gc=gram(qa),gram(qb),gram(qc)
        for q in (qa,qb,qc):
            assert all(dot(x,x)==1 for x in q)
            assert [sum(x[k] for x in q) for k in range(4)]==[6*c,0,0,0]
            # All hull points have coordinate c; opposite pairs attain (c,0,0,0).
            assert tuple((q[0][i]+q[1][i])/2 for i in range(4))==(c,F(0),F(0),F(0))
        assert ga[0][2]-gb[0][2]==s*s*F(3,5)
        assert ga[0][2]-gc[0][2]==s*s*F(6,5)
        assert all(sum(row)==6*c*c for row in ga+gb+gc)
        # Finite coefficient checks of the exact full marginal equality.
        # Analytic all-orders proof uses rotational invariance, not truncation.
        for a in range(6):
            pa,pb,pc=powers(qa[a],8),powers(qb[a],8),powers(qc[a],8)
            for d in range(9):
                for k in range(9):
                    assert haar_poly(pa[d],(k,0,0,0))==haar_poly(pb[d],(k,0,0,0))==haar_poly(pc[d],(k,0,0,0))
                    marginal_checks+=2
        # Coefficientwise covariance difference under e^(r u_0).
        paira=poly_mul(linear(qa[0]),linear(qa[2])); pairb=poly_mul(linear(qb[0]),linear(qb[2]))
        for k in range(13):
            diff=haar_poly(paira,(k,0,0,0))-haar_poly(pairb,(k,0,0,0))
            expect=s*s*F(3,5)*haar_monomial((k,2,0,0))
            assert diff==expect
        for beta in [F(0),F(1,4),F(1),F(2),F(10)]:
            r=6*c*beta; lo,hi=transverse_interval(r)
            if r: assert hi-lo<F(1,10**45)
            gaplo=s*s*F(3,5)*lo; gaphi=s*s*F(3,5)*hi
            assert gaplo>0
            mid=(lo+hi)/2; a=r*mid; avar=1-3*mid-a*a
            if r==0: avar=F(1,4)
            va=c*c*avar+s*s*mid
            ca=c*c*avar+s*s*F(3,5)*mid
            cb=c*c*avar
            cc=c*c*avar-s*s*F(3,5)*mid
            covfun=lambda w,alpha:c*c*(1-3*w-r*r*w*w)+s*s*alpha*w
            # This derivative is negative on the selected parameter range.
            assert -3*c*c+s*s*F(3,5)<0
            A_lower=covfun(hi,F(3,5)); C_upper=covfun(lo,-F(3,5))
            if c==F(4,5) and beta in (F(2),F(10)):
                assert A_lower>0 and C_upper<0
            bessel_rows.append(dict(c=str(c),s=str(s),beta=str(beta),r=str(r),
                common_mean=float(c*a),common_variance=float(va),
                covariance_A=float(ca),covariance_B=float(cb),covariance_C=float(cc),
                A_positive_lower_exact=str(A_lower),C_upper_exact=str(C_upper),
                positive_gap=float((gaplo+gaphi)/2),
                gap_lower_exact=str(gaplo),gap_upper_exact=str(gaphi),
                correlation_A=float(ca/va),correlation_B=float(cb/va),correlation_C=float(cc/va)))
        for n in (3,4,5,7):
            for mu in range(4):
                for qs in (qa,qb,qc):
                    e,ss,U=realize(qs,n,mu); geometry+=1
                    for triple in ((0,0,0),(1,0,0),(1,2,1),(2,-1,3)):
                        u=stereo(*triple); U[e]=u
                        for q,w in zip(qs,ss):
                            assert value([(e,1)]+w,U)[0]==dot(u,q);word_checks+=1
                    if n==3 and mu==0:
                        U0=dict(U);U1=dict(U);U0[e]=ONE;U1[e]=stereo(1,2,1)
                        expected=-dot(tuple(U1[e][k]-U0[e][k] for k in range(4)),tuple(sum(q[k] for q in qs) for k in range(4)))
                        assert energy(U1,n)-energy(U0,n)==expected;energy_checks+=1
    counts.update(marginal_polynomial_equalities=marginal_checks,
        covariance_coefficient_equalities=2*13,
        continuous_positive_gap_intervals=len(bessel_rows),
        four_dimensional_staple_realizations=geometry,
        exact_plaquette_trace_dictionary_checks=word_checks,
        full_torus_Wilson_energy_difference_checks=energy_checks)
    # Independent direct Haar-moment verification of the degree-two noise tensor.
    rng=random.Random(20261114); tensor_checks=0; gauge_checks=0
    for _ in range(12):
        q=stereo(*(rng.randint(-3,3) for _ in range(3)))
        ps=powers(q,8)
        for k in range(5):
            mu=haar_monomial((2*k,0,0,0))
            for i in range(4):
                for j in range(4):
                    e=[0]*4;e[i]+=1;e[j]+=1
                    expected=mu/F(4+2*k)*(F(i==j)+2*k*q[i]*q[j])
                    assert haar_poly(ps[2*k],tuple(e))==expected;tensor_checks+=1
        l=stereo(*(rng.randint(-3,3) for _ in range(3)))
        r=stereo(*(rng.randint(-3,3) for _ in range(3)))
        trans=lambda x:mul(mul(l,x),inv(r))
        qa,qb,qc=fixtures(F(4,5),F(3,5))
        for qs in (qa,qb,qc):
            assert gram(qs)==gram([trans(x) for x in qs]);gauge_checks+=1
            assert all(dot(q,x)==dot(trans(q),trans(x)) for x in qs)
    counts.update(degree_two_noise_Haar_coefficients=tensor_checks,gauge_Gram_isometries=gauge_checks)
    # Scope control: Gram is sufficient for the incident trace law, NOT all loop words.
    qa,_,_=fixtures(F(4,5),F(3,5)); reflected=[inv(q) for q in qa]
    assert gram(qa)==gram(reflected)
    word=lambda q:mul(mul(mul(q[0],inv(q[1])),q[2]),inv(q[4]))[0]
    assert word(qa)!=word(reflected)
    scope={'word':'Re(q1 q2^-1 q3 q5^-1)', 'before':str(word(qa)), 'after':str(word(reflected)),
           'same_Gram':True, 'interpretation':'Gram does not encode every oriented boundary loop word'}
    # Mean-only matching in a positive distribution can omit quadrupole data.
    # rho_+/- = 1 +/- epsilon (q0^2-q1^2) against continuous S^3 Haar.
    eps=F(1,2)
    p={(2,0,0,0):F(1),(0,2,0,0):F(-1)}
    assert haar_poly(p)==0
    for i in range(4):
        e=[0]*4;e[i]=1; assert haar_poly(p,tuple(e))==0
    dM00=2*eps*haar_poly(p,(2,0,0,0));assert dM00==eps/F(6)
    # This is a coordinate moment control only, not a full gauge-invariant selected prediction law.
    counts['quadrupole_control_exact_difference']=str(dM00)
    result={'status':'passed','method':'exact Fraction arithmetic; analytic formulas tested, not Lean',
        'counts':counts,'covariance_table':bessel_rows,'scope_control':scope,
        'limitations':['No selected RG history constructed','No physical separation rate proved',
            'Balanced boundary witnesses are pointwise canonical conditionals, not claimed typical events',
            'Haar/Bessel formulas are standard; novelty of the witness was not established',
            'Counterexample is local and shares one link; not separated-observable correlation'],
        'elapsed_seconds':time.monotonic()-start, 'python':sys.version,
        'script_sha256':hashlib.sha256(Path(__file__).read_bytes()).hexdigest()}
    dest=Path(__file__).with_name('verification.json');dest.write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps({'status':result['status'],'counts':counts,'seconds':result['elapsed_seconds'],
        'beta2_table':[{k:v for k,v in row.items() if not k.endswith('_exact')} for row in bessel_rows if row['beta']=='2']},indent=2))

if __name__=='__main__': main()
