#!/usr/bin/env python3
"""Falsification-oriented finite controls for the actual SU(2) output-noise shape.

Proofs are written in RESEARCH.md. This checks torus incidence and finite
SU(2) quaternion mixtures; it is NOT a Lean proof or selected-history construction.
"""
import json, math, random
from itertools import combinations, product
from pathlib import Path

D=4

def add(x,i,h=1,n=8):
    v=list(x);v[i]=(v[i]+h)%n;return tuple(v)

def flag_count_one_link(n):
    marked=((0,)*D,0)
    bad_faces=[];flagset=set()
    for x in product(range(n),repeat=D):
        for i,j in combinations(range(D),2):
            edges=((x,i),(add(x,i,n=n),j),(add(x,j,n=n),i),(x,j))
            if marked in edges:
                bad_faces.append((x,i,j))
                flagset.update((x,add(x,i,n=n),add(x,j,n=n),add(add(x,i,n=n),j,n=n)))
    return len(bad_faces),len(flagset)

for n in (4,5,8):
    assert flag_count_one_link(n)==(6,14)

# SU2 is S^3 of unit quaternions, with price(q r^-1)=1-dot(q,r),
# chord(q r^-1)=sqrt(2-2 dot(q,r)); Haar noise=exp[-kappa price].
def dot(q,r):return sum(a*b for a,b in zip(q,r))
def norm(q):return math.sqrt(dot(q,q))
def unit(q):return tuple(a/norm(q) for a in q)
def mul(a,b):
    w,x,y,z=a;W,X,Y,Z=b
    return (w*W-x*X-y*Y-z*Z,w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W)
def move(v,a,t):
    r=norm(a)
    if r==0:return v
    rot=(math.cos(r*t),)*(1)+(tuple(math.sin(r*t)*x/r for x in a))
    return mul(rot,v)
def penalty(q,r):return 1-dot(q,r)
def chord(q,r):return math.sqrt(max(0.,2-2*dot(q,r)))
def logsumexp(x):
    m=max(x);return m+math.log(sum(math.exp(v-m) for v in x))

def logpush(v,hidden,kappa):
    # hidden = list (prior, vector of predicted SU2 link quaternions)
    return logsumexp([math.log(p)+kappa*sum(dot(x,q) for x,q in zip(v,Q)) for p,Q in hidden])

def analytic_hessian(v,hidden,kappa,a):
    out=[]
    for p,Q in hidden:
        logwt=math.log(p)+kappa*sum(dot(x,q) for x,q in zip(v,Q))
        sp=kappa*sum(dot(mul((0.,*u),x),q) for x,q,u in zip(v,Q,a))
        spp=-kappa*sum(dot(u,u)*dot(x,q) for x,q,u in zip(v,Q,a))
        out.append((logwt,sp,spp))
    z=logsumexp([r[0] for r in out]); probs=[math.exp(row[0]-z) for row in out]
    sp=sum(p*row[1] for p,row in zip(probs,out))
    out2=sum(p*(row[2]+row[1]**2) for p,row in zip(probs,out))-sp**2
    return out2, sum(dot(u,u) for u in a)

rng=random.Random(20261113)
tests=0
worst_lower_margin=1e100
worst_lip_slack=1e100
for it in range(300):
    kappa=rng.uniform(.01,8.)
    H=3;L=2
    hidden=[]
    rawweights=[rng.random()+.05 for _ in range(H)]; total=sum(rawweights)
    for raw in rawweights:
        hidden.append((raw/total,[unit(tuple(rng.gauss(0,1) for _ in range(4))) for _ in range(L)]))
    v=[unit(tuple(rng.gauss(0,1) for _ in range(4))) for _ in range(L)]
    a=[tuple(rng.gauss(0,1)*.3 for _ in range(3)) for _ in range(L)]
    hess,energy=analytic_hessian(v,hidden,kappa,a)
    assert hess >= -kappa*energy-1e-10,(hess,kappa*energy)
    worst_lower_margin=min(worst_lower_margin,hess+kappa*energy)
    h=0.00075
    log0=logpush(v,hidden,kappa)
    logplus=logpush([move(x,u,h) for x,u in zip(v,a)],hidden,kappa)
    logminus=logpush([move(x,u,-h) for x,u in zip(v,a)],hidden,kappa)
    fd=(logplus-2*log0+logminus)/h**2
    assert abs(fd-hess)<.0007,(fd,hess)
    # pointwise sharp SU2 Cauchy/chord bound, hence also integrated mixture bound
    vnew=[move(v[0],a[0],rng.uniform(-1,1)),v[1]]
    dx=chord(vnew[0],v[0])
    delta=abs(logpush(vnew,hidden,kappa)-log0)
    assert delta<=kappa*dx+1e-10,(delta,kappa*dx)
    worst_lip_slack=min(worst_lip_slack,kappa*dx-delta)
    tests+=1

# Explicit two-state hidden Q with long-range correlated predictions:
# log density at V1=V2=I has distinct-link mixed score Hessian = kappa^2 sin(a)^2,
# irrespective of distance between link labels.
angle=.57;kappa=2.4
v0=[(1.,0.,0.,0.)]*2
Qp=(math.cos(angle),math.sin(angle),0.,0.)
Qm=(math.cos(angle),-math.sin(angle),0.,0.)
hidden=[(.5,[Qp,Qp]),(.5,[Qm,Qm])]
u=(1.,0.,0.)
def corrlog(s,t):return logpush([move(v0[0],u,s),move(v0[1],u,t)],hidden,kappa)
h=0.0001
crossfd=(corrlog(h,h)-corrlog(h,-h)-corrlog(-h,h)+corrlog(-h,-h))/(4*h*h)
cross=kappa**2*math.sin(angle)**2
assert abs(crossfd-cross)<1e-6,(crossfd,cross)

# Interface identity control: forcing G<=w(1+w)^13 while v=e^{-T}G stays
# continuous across an all-good to 14-flags jump implies T_good-T_bad>=-log B.
ww=.01;B=ww*(1+ww)**13;J_min=-math.log(B)
sigma=.4;w_tilde=ww*math.exp(-sigma);B_tilde=w_tilde*(1+w_tilde)**13
J_min_tilde=-math.log(B_tilde)
assert J_min_tilde>J_min
J_ok=J_min+.4
G_bad=math.exp(-J_ok)
assert G_bad < B and abs(math.exp(J_ok)*G_bad-1)<1e-14
J_not_enough=J_min-.4
assert math.exp(-J_not_enough)>B

# An exact-cover gas with 14 compulsory singleton inventories and continuous
# K_i at the threshold must go to zero from above, unlike the positive
# normalized noise output. The example is algebraic, not source-selected.
small_eps=[.1,.01,.001]
continuous_gas=[(e**14) for e in small_eps]
assert continuous_gas[0]>continuous_gas[1]>continuous_gas[2]>0
# One discontinuous full-cluster K with K(t)=0, K(t+)=e^{-J} can match the
# zeroth-order interface requirement. This is a demonstrator, NOT a Valid K.
matching_jump_gas=math.exp(-J_ok)
assert matching_jump_gas>0 and matching_jump_gas<=B

out={
  "continuous_singleton_exact_cover_gas": continuous_gas,
  "discontinuous_cluster_matching_gas":matching_jump_gas,
  "source_pin":"3456e5e75cf8d4cd558955a5c7638fba2d68f464",
  "scope":"Exact 4D incidence plus toy finite SU2 mixture controls, NOT Selected or Lean",
  "one_link_defect_flags":{str(n):{"bad_plaquettes":flag_count_one_link(n)[0],"flag_sites":flag_count_one_link(n)[1]} for n in (4,5,8)},
  "quaternion_mixture_tests":tests,
  "smallest_semiconvexity_slack":worst_lower_margin,
  "smallest_log_chord_lipschitz_slack":worst_lip_slack,
  "two_link_latent_mixed_hessian":cross,
  "two_link_mixed_hessian_finite_difference":crossfd,
  "illustrative_w":ww,
  "illustrative_exact_cover_ceiling_14":B,
  "minimum_action_jump":J_min,
  "illustrative_support_exponent":sigma,
  "support_priced_gas_ceiling_14":B_tilde,
  "support_priced_minimum_action_jump":J_min_tilde,
  "all_checks_passed":True,
}
path=Path(__file__).with_name('verification.json');path.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
