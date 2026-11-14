#!/usr/bin/env python3
"""Independent local-domino comparison audit. NOT a selected YM simulation."""
import json, math
from fractions import Fraction as Q
from decimal import Decimal, localcontext

def mm(A,B):
    return [[sum(A[i][l]*B[l][j] for l in (0,1)) for j in (0,1)] for i in (0,1)]

def transfer(k,x,y,eps,delta):
    n=2*k; j=2*(k//2); u=delta**14
    P=[[Q(1),Q(0)],[Q(0),Q(1)]]
    for i in range(n):
        w=eps * (x if i==0 else y if i==j else 1)
        P=mm(P,[[u,w],[Q(1),Q(0)]])
    return P[0][0]+P[1][1]

def enumerate_matchings(k,x,y,eps,delta):
    n=2*k; j=2*(k//2); u=delta**14; ans=Q(0)
    for mask in range(1<<n):
        if mask & (((mask<<1)|(mask>>(n-1))) & ((1<<n)-1)):
            continue
        count=mask.bit_count()
        z=u**(n-2*count)
        for i in range(n):
            if (mask>>i)&1: z*=eps*(x if i==0 else y if i==j else 1)
        ans+=z
    return ans

def covariance(k,eps,delta):
    z11=transfer(k,1,1,eps,delta)
    z12=transfer(k,1,2,eps,delta)
    z21=transfer(k,2,1,eps,delta)
    z22=transfer(k,2,2,eps,delta)
    S=z11+z12+z21+z22
    return (z22*z11-z21*z12)/(S*S),[z11,z12,z21,z22]

def fmt(q):
    with localcontext() as ctx:
        ctx.prec=19
        return str(Decimal(q.numerator)/Decimal(q.denominator))

def rate(eps,delta):
    u=float(delta**14); d=math.sqrt(u*u+4*float(eps)); r=(d-u)/(d+u)
    with localcontext() as ctx:
        ctx.prec=250
        ud=(Decimal(delta.numerator)/Decimal(delta.denominator))**14
        ed=Decimal(eps.numerator)/Decimal(eps.denominator)
        D=(ud*ud+4*ed).sqrt()
        gap=2*ud/(D+ud)
    return {'u':u,'ratio_float':r,'one_minus_ratio_decimal':format(gap,'.8E'),
            'negative_log_ratio_float':-math.log(r) if r<1 else 0.0}

def run():
    eps=Q(1,1000); checks=0
    for k in (3,4,6):
        for delta in (Q(1,2),Q(3,4)):
            for x,y in ((1,1),(1,2),(2,1),(2,2)):
                assert transfer(k,x,y,eps,delta)==enumerate_matchings(k,x,y,eps,delta)
                checks+=1
    rows=[]
    for regime in ('vanishing_singleton','fixed_singleton'):
        ks=(4,6,8,12) if regime=='vanishing_singleton' else (4,8,12,24)
        for k in ks:
            delta=Q(1,10**(k+3)) if regime=='vanishing_singleton' else Q(3,4)
            cov,z=covariance(k,eps,delta)
            row={'regime':regime,'k':k,'delta':str(delta),
                 'separation_lattice':6*(2*(k//2)),'covariance':fmt(cov),
                 'one_minus_spectral_ratio':rate(eps,delta)['one_minus_ratio_decimal']}
            if regime=='vanishing_singleton':
                eta=4*2**(2*k)*(delta**28/eps)
                assert eta<=Q(1,256) and cov>=Q(63999,11102224)
                ideal=(Q(2),Q(3),Q(3),Q(5))
                assert all(Q(0)<=v/(eps**k)-n<=eta for v,n in zip(z,ideal))
                row['uniform_analytic_floor']=str(Q(63999,11102224))
                row['eta_bound_verified']=True
            else: assert cov>0
            rows.append(row)
    for k in (4,6,8,12):
        e=eps; delta=Q(3,4); u=delta**14; n=2*k; d=2*(k//2)
        F=[Q(0),Q(1)]
        for i in range(2,n): F.append(u*F[-1]+e*F[-2])
        z0=transfer(k,1,1,e,delta); a=e*F[n-1]; b=e*e*F[d-1]*F[n-d-1]
        zs=[transfer(k,x,y,e,delta) for x,y in ((1,1),(1,2),(2,1),(2,2))]
        assert zs==[z0,z0+a,z0+a,z0+2*a+b]
        assert zs[0]*zs[3]-zs[1]*zs[2]==z0*b-a*a
    return {'status':'PASS','interpretation':'finite synthetic exact covers only, no Selected or Valid.moves',
            'exact_independent_transfer_vs_edge_enumeration':checks,
            'exact_source_polynomial_cases':4,
            'fixed_delta_0_75_spectral_ratio':rate(eps,Q(3,4)),
            'fixed_delta_0_5_spectral_ratio':rate(eps,Q(1,2)),
            'model_covariances':rows,
            'source_claim_scope':'upper KBound, local shapes, gas positivity alone do not force mixing; full YM hypotheses uninstantiated'}

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
