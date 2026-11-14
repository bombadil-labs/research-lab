#!/usr/bin/env python3
"""Exact rational Q8 falsifier for a continuous SU(2) Haar-moment mechanism.

Not an instance of History.Selected. The analytical S^3 Haar moment calculation
is documented in CHECKPOINT.md and uses only E[q_i q_j] = delta_ij/4.
Q8 shares that second-moment tensor, so the displayed low-degree expectations
agree exactly; it is not a surrogate for all SU(2) integrals.
"""
from fractions import Fraction as F
from itertools import product
import json

E=(1,0,0,0); I=(0,1,0,0); J=(0,0,1,0); K=(0,0,0,1)
G=[tuple(s*x for x in q) for q in (E,I,J,K) for s in (1,-1)]
def mul(a,b):
    r,v,w,z=a; R,V,W,Z=b
    return (r*R-v*V-w*W-z*Z,r*V+v*R+w*Z-z*W,r*W-v*Z+w*R+z*V,r*Z+v*W-w*V+z*R)
def inv(a): return (a[0],-a[1],-a[2],-a[3])
def psi(a,b): return F(mul(a,b)[0]-a[0]*b[0])
eps=F(1,2)
all_abc=list(product(G,repeat=3))
avg=lambda f: sum((f(*abc) for abc in all_abc),F(0))/len(all_abc)
w=lambda a,b,c: 1+eps*psi(a,b)*c[0]
assert min(w(*abc) for abc in all_abc)>=F(1,2)
assert avg(w)==1
assert avg(lambda a,b,c:psi(a,b))==0
assert avg(lambda a,b,c:psi(a,b)**2)==F(3,16)
assert avg(lambda a,b,c:F(c[0]**2))==F(1,4)
assert avg(lambda a,b,c:F(c[0])*w(a,b,c))==0
cov=avg(lambda a,b,c:psi(a,b)*c[0]*w(a,b,c))
assert cov==F(3,128)
# The full distribution of c is uniform after revealing *both individual* traces.
conditional_trace_checks=0
for xa,xb in product((-1,0,1),repeat=2):
    selected=[(a,b) for a,b in product(G,repeat=2) if a[0]==xa and b[0]==xb]
    if not selected: continue
    for c in G:
        assert sum((w(a,b,c) for a,b in selected),F(0))/len(selected)==1
        conditional_trace_checks+=1
# Once both *full based loop matrices* are observed, remote mean is nonzero.
for a,b in product(G,repeat=2):
    assert sum((F(c[0])*w(a,b,c) for c in G),F(0))/8==eps*psi(a,b)/4
leak=eps*eps*F(3,16)/16
assert leak==F(3,1024)
# Test an exact central Q8 channel: k_t(VQ^-1)=1+t Re(VQ^-1), t=1/2.
# The fundamental first-moment eigenvalue is t/4; the observable is tri-linear
# in the three disjoint based holonomies, so the noise coefficient is (t/4)^3.
tau=F(1,2); lam=tau/4
k=lambda V,Q: 1+tau*mul(V,inv(Q))[0]
for q in G:
    assert sum((k(v,q) for v in G),F(0))/8 == 1
    for coord in range(4):
        mean=sum((F(v[coord])*k(v,q) for v in G),F(0))/8
        assert mean==lam*q[coord]
tested=[]
for A,B,C in [ (G[2],G[4],G[0]), (G[2],G[2],G[0]),
               (G[0],G[2],G[4]), (G[0],G[0],G[0]),
               (G[4],G[6],G[0])]:
    density=sum((w(a,b,c)*k(A,a)*k(B,b)*k(C,c) for a,b,c in all_abc),F(0))/512
    predicted=1+eps*lam**3*psi(A,B)*C[0]
    assert density==predicted
    tested.append(str(density))
# Check the proposed source-form likelihood overlap / L2 leakage functional
# for the three-holonomy finite comparison channel. B=(A,B), local F=x_C.
# The hidden prior is weighted by w, and all intermediate outputs are integrated.
u=lambda a,b,c: lam*F(c[0])  # K_C F, mean zero by symmetry
orbit_vals={}
for aa,bb in product(G,repeat=2):
    posterior_norm=sum((w(a,b,c)*k(aa,a)*k(bb,b) for a,b,c in all_abc),F(0))/512
    assert posterior_norm==1
    conditional=sum((w(a,b,c)*u(a,b,c)*k(aa,a)*k(bb,b) for a,b,c in all_abc),F(0))/512
    assert conditional==eps*lam**3*psi(aa,bb)/4
    orbit_vals[(aa,bb)]=conditional
mean_square=sum((v*v for v in orbit_vals.values()),F(0))/len(orbit_vals)
assert mean_square==eps*eps*lam**6*F(3,256)
# Sample the two-replica kernel Gamma_B: its rho-integral must be 1.
for z in [all_abc[0],all_abc[17],all_abc[143],all_abc[-1]]:
    norm=F(0)
    for zz in all_abc:
        gamma=sum((k(aa,z[0])*k(bb,z[1])*k(aa,zz[0])*k(bb,zz[1]) for aa,bb in product(G,repeat=2)),F(0))/64
        norm+=w(*zz)*gamma
    assert norm/512==1
print(json.dumps({"mode":"exact rational Q8 low-moment check; SU2 analytical proof separate",
   "q8_elements":8,"triples_tested":len(all_abc),"weight_range":"[1/2,3/2]",
   "E_psi_squared":"3/16","E_xC_squared":"1/4",
   "Cov_weighted_psi_xC":str(cov),"separate_trace_conditional_c_distributions_tested":conditional_trace_checks,
   "separate_trace_conditional_c":"uniform (zero information)",
   "E_xC_given_based_A_B":"epsilon*psi(A,B)/4",
   "joint_orbit_L2_leakage":str(leak),"q8_central_noise_first_moment":str(lam),
   "q8_noisy_density_sample_values":tested,"two_replica_Bayes_L2":str(mean_square),"Gamma_B_rho_Markov_checks":4,"status":"PASS"},indent=2))
