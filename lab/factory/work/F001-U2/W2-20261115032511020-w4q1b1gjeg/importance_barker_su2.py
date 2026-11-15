#!/usr/bin/env python3
"""Independent Haar importance sampler for Barker acceptance on flat SU(2) pair.
Fix k0=identity by global Haar invariance; three other k in SU(2).
Parameterize quaternions via exp(v), v in R^3, ||v||<pi.  Haar density
(2 pi^2)^-1 (sin||v||/||v||)^2 dv. Gaussian proposal conditioned ||v||<pi.
"""
import json
import math
import numpy as np
from scipy.special import expit, logsumexp
SEED=2026111502
rng=np.random.default_rng(SEED)


def logmaxwell_prob(sigma):
    z=math.pi/sigma
    return math.log(math.erf(z/math.sqrt(2))-math.sqrt(2/math.pi)*z*math.exp(-z*z/2))


def batch_sample(n,sigma):
    # exact truncated normal; when sigma <=0.4 P(truncated) differs from 1
    # by < ~2e-13, but still reject above pi for correct density.
    v=rng.normal(scale=sigma,size=(n,3,3))
    mask=np.any(np.linalg.norm(v,axis=-1)>=math.pi,axis=-1)
    while np.any(mask):
        v[mask]=rng.normal(scale=sigma,size=(int(mask.sum()),3))
        mask=np.any(np.linalg.norm(v,axis=-1)>=math.pi,axis=-1)
    r=np.linalg.norm(v,axis=-1)
    sinc=np.sinc(r/math.pi)
    q=np.concatenate([np.cos(r)[...,None],(sinc[...,None]*v)],axis=-1)
    log_gauss=-1.5*math.log(2*math.pi*sigma*sigma)-r*r/(2*sigma*sigma)-logmaxwell_prob(sigma)
    log_haar=-math.log(2*math.pi**2)+2*np.log(sinc)
    logw=np.sum(log_haar-log_gauss,axis=-1)
    # k0=identity; corners order k0,k1,k2,k3
    k0=np.zeros((n,1,4)); k0[:,:,0]=1
    k=np.concatenate([k0,q],axis=1)
    dots=np.sum(k[:,[0,1,3,2],:]*k[:,[1,3,2,0],:],axis=-1)
    delta=10*np.sum(1-dots,axis=-1)
    return delta,logw


def estimate(beta,n=150000,batch=25000):
    sigma=0.35/math.sqrt(beta)
    s=0.;s2=0.; m=0.;m2=0.; cnt=0
    for start in range(0,n,batch):
        d,lw=batch_sample(min(n-start,batch),sigma)
        val=np.exp(lw)*expit(-beta*d)
        s+=val.sum();s2+=np.dot(val,val)
        cnt+=len(d)
    avg=s/cnt; var=max(0,s2/cnt-avg**2)
    return {'beta':beta,'proposal_gaussian_sigma':sigma,'samples':cnt,
       'acceptance_mean':float(avg),'standard_error':float(math.sqrt(var/cnt)),
       'ci_95_normal':[float(max(0,avg-1.96*math.sqrt(var/cnt))),float(avg+1.96*math.sqrt(var/cnt))],
       'method':'exact Haar importance reweighting, truncated normal in SU(2) exponential coordinates',
       'limitation':'Monte Carlo uncertainty only, not systematic errors or a physical-law estimate'}

if __name__=='__main__':
    rows=[estimate(beta) for beta in (.5,1,2,4,8,16)]
    with open('importance_checks.json','w') as f:
        json.dump({'seed':SEED,'results':rows},f,indent=2)
    for a in rows:
        print('beta=',a['beta'],'p=',a['acceptance_mean'],'se=',a['standard_error'])
