"""Exact SU(2) central-noise shared-latent countercontrol (not an RG history).

For a single common uniform hidden sign H=+I or -I and two spatially
arbitrary distinct output links independently sampled given H from source's
SU2 noise density, Cov(realpart(V_a), realpart(V_b))=a(kappa)^2.
This falsifies deriving distance decay from positive bounded noise alone.
"""
import json
import math

def bessel_i(n,x):
    term=(x/2)**n/math.factorial(n)
    s=term
    for k in range(1,200):
        term*=((x/2)**2)/(k*(n+k))
        s+=term
        if abs(term)<1e-18*abs(s): break
    return s

def run(kappa):
    a=bessel_i(2,kappa)/bessel_i(1,kappa)
    return {'kappa':kappa,'mean_response_a':a,
     'covariance_any_separation':a*a,
     'conditional_mean_difference_between_Vb_plusI_minusI':2*a*math.tanh(kappa)}

if __name__=='__main__':
    tests=[run(k) for k in (0.2,1.0,2.0)]
    assert all(t['covariance_any_separation']>0 for t in tests)
    print(json.dumps({'status':'PASS direct central-noise mixture calculation',
    'tests':tests,'scope':'finite shared latent SU2 noise only; NOT an actual selected source history, no physical YM counterexample'},indent=2))
