#!/usr/bin/env python3
"""Exact rational countermodels for multiscale RG covariance-transport inferences.
All models are 2-spin/BSC toys, NOT Yang-Mills or a Selected history.
"""
from fractions import Fraction as Q
from itertools import product
import json, hashlib

SPINS=(-1,1)

def prob_pair(a,b,c):
    return (1+c*a*b)/4

def bsc(out, inp, q):
    return (1+q*out*inp)/2

def step_pair(law,q):
    return {(x,y): sum((law[a,b]*bsc(x,a,q)*bsc(y,b,q) for a,b in product(SPINS, repeat=2)), Q(0)) for x,y in product(SPINS, repeat=2)}

def pair_cov(law):
    ea=sum((Q(a)*p for (a,b),p in law.items()),Q(0))
    eb=sum((Q(b)*p for (a,b),p in law.items()),Q(0))
    return sum((a*b*p for (a,b),p in law.items()),Q(0))-ea*eb

def posterior_mean_a(x,y,c,q):
    z=sum((prob_pair(a,b,c)*bsc(x,a,q)*bsc(y,b,q) for a,b in product(SPINS,repeat=2)),Q(0))
    num=sum((a*prob_pair(a,b,c)*bsc(x,a,q)*bsc(y,b,q) for a,b in product(SPINS,repeat=2)),Q(0))
    assert z>0
    direct=num/z
    formula=q*(x+c*y)/(1+c*q*q*x*y)
    assert direct==formula
    return direct

def strq(x): return f'{x.numerator}/{x.denominator}'

def run():
    c=Q(1,2)
    law={(a,b):prob_pair(a,b,c) for a,b in product(SPINS,repeat=2)}
    assert sum(law.values(),Q(0))==1
    product_q=Q(1)
    out=[]
    for j in range(64):
        q=1-Q(1,2**(j+2))
        assert 0<q<1
        law=step_pair(law,q)
        product_q*=q
        assert sum(law.values(),Q(0))==1
        assert pair_cov(law)==c*product_q**2
        assert all(law[x,y]==prob_pair(x,y,c*product_q**2) for x,y in product(SPINS,repeat=2))
        # elementary product bound: Prod(1-eps) >= 1-Sum eps >= 1/2
        assert product_q>=Q(1,2)
        if j+1 in [1,2,4,8,16,32,64]:
            out.append({'levels':j+1,'cov_exact':strq(pair_cov(law)) if j+1<=8 else None,
                        'cov_decimal':round(float(pair_cov(law)),12),
                        'product_q_decimal':round(float(product_q),12)})
    assert all(e['cov_decimal']>=0.125 for e in out)
    q=Q(3,4)
    values={y:posterior_mean_a(1,y,c,q) for y in SPINS}
    remote=values[1]-values[-1]
    expected=2*c*q*(1-q*q)/(1-c*c*q**4)
    assert remote==expected and remote>0
    # Variations in the remote label's spatial coordinate do not enter the model.
    remote_by_dist={str(R):strq(remote) for R in [2,17,101,10001]}
    # Every lattice-scale exponential has positive exponent lambda_j>0,
    # but lambda_j/a_j -> 0, and at fixed physical r it approaches one.
    spatial=[]
    for j in range(1,7):
        a=Q(1,3**j)
        n=2*3**j
        lambda_j=a*a
        response=(1-lambda_j)**n
        assert response>=1-n*lambda_j # Bernoulli inequality
        spatial.append({'stage':j,'a':strq(a),'lattice_decay':strq(lambda_j),
                        'spatial_response_R2':round(float(response),12),
                        'bernoulli_lower':round(float(1-2*a),12),
                        'positive_lattice_rate':True})
    # Geometry-only numerical replay of the source's shrinking-a*J comparison.
    # This tests a scalar consequence of `Fits.stepSlow` and `block_large`,
    # not the full Lean source proof of `UVStress.avoids_edges`.
    cone=[]
    r=4; J0=4
    for j in range(16):
        rho=Q(r+24*(J0+j+4),3**j)
        rho_initial=Q(r+24*(J0+4))
        assert rho <= rho_initial/Q(2**j)
        cone.append({'stage':j,'physical_radius':strq(rho),
                     'bound_half_power':strq(rho_initial/Q(2**j))})
    result={'model':'Two-site positive correlated prior plus independent sitewise BSC at each stage; toy, NOT SU(2) YM',
            'initial_c':strq(c),'n_levels_tested':64,
            'uniform_lower_bound':strq(c/4),'correlation_table':out,
            'reverse_posterior':{'c':strq(c),'q':strq(q),'E_Ua_given_x1_yplus':strq(values[1]),
                'E_Ua_given_x1_yminus':strq(values[-1]),'remote_flip_influence':strq(remote),
                'remote_flip_formula':strq(expected),'independent_of_distance':remote_by_dist},
            'forward_cone_scalar_replay':{'J0':J0,'r':r,'block_length':3,'stages':cone,
                'qualification':'Source already proves stronger geometric shrinking cone; this is only a scalar arithmetic replay'},
            'scale_rate_counterexample':{'physical_R':2,'stages':spatial,
                'claim':'At stage j a_j=3^-j and lattice exponent a_j^2>0, but physical exponent -log(1-a_j^2)/a_j tends zero; response at fixed R tends one.'},
            'checks':'All exact Fraction assertions passed'}
    return result

if __name__=='__main__':
    print(json.dumps(run(),indent=2))
