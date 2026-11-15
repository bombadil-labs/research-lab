#!/usr/bin/env python3
"""Independent spectral/integral audit of F001-U2 (review only).

Reconstructs positive-face Wilson energy with 2x2 complex matrices rather
than the worker's quaternion multiplication implementation; uses the S^3
spherical-harmonic transfer spectrum, not the worker's Monte Carlo.
No Lean or physical-law rate claimed.
"""
from itertools import product, combinations
from collections import Counter
import json, math
import numpy as np
from scipy.special import ive, zeta

SIDE=4
DIM=4
sites=list(product(range(SIDE), repeat=DIM))
coords={v:i for i,v in enumerate(sites)}
def shift(site,axis):
    a=list(site);a[axis]=(a[axis]+1)%SIDE;return tuple(a)
def face_edges(x,i,j):
    return ((x,i),(shift(x,i),j),(shift(x,j),i),(x,j))
FACES=[(x,i,j) for x in sites for i,j in combinations(range(DIM),2)]
base=(0,0,0,0)
B=tuple(face_edges(base,0,1))
BSET=set(B)
CORNERS=(base,shift(base,0),shift(shift(base,0),1),shift(base,1))

# Independent use of matrix SU(2) in defining representation.
# For unit 4-vector (a,b,c,d), the trace is 2a, as in source price.
def mat(q):
    a,b,c,d=q
    return np.array([[a+1j*b,c+1j*d],[-c+1j*d,a-1j*b]],dtype=np.complex128)
I=np.eye(2,dtype=np.complex128)
def adj(M): return M.conj().T
def full_energy(links):
    result=0.
    for x,i,j in FACES:
        e0,e1,e2,e3=face_edges(x,i,j)
        P=links[e0]@links[e1]@adj(links[e2])@adj(links[e3])
        result += 1.-np.trace(P).real/2.
    return result

def independent_energy_checks():
    counts=Counter(e for x,i,j in FACES for e in face_edges(x,i,j))
    crossed=[(x,i,j) for x,i,j in FACES if 0<len(BSET.intersection(face_edges(x,i,j)))<4]
    assert len(sites)==256 and len(FACES)==1536 and len(counts)==1024
    assert set(counts.values())=={6} and len(crossed)==20
    # Matrix construction of site-frame relative gauges, not worker code.
    rng=np.random.default_rng(2026111503)
    pairs=[]
    cases=[]
    for k in range(5):
        q=rng.normal(size=(4,4));q=q/np.linalg.norm(q,axis=1)[:,None]
        frame={x:mat(v) for x,v in zip(CORNERS,q)}
        u={ (x,i): I.copy() for x in sites for i in range(DIM)}
        v={ (x,i): I.copy() for x in sites for i in range(DIM)}
        for x,i in B:
            y=shift(x,i)
            u[(x,i)]=frame[x]@adj(frame[y])
            v[(x,i)]=adj(frame[x])@frame[y]
        actual=full_energy(u)+full_energy(v)
        predicted=10.*sum(1.-float(np.dot(q[CORNERS.index(x)],q[CORNERS.index(shift(x,i))])) for x,i in B)
        assert abs(actual-predicted)<1e-9,(actual,predicted)
        cases.append({'full_pair_energy':float(actual),'corner_formula':float(predicted),'error':float(actual-predicted)})
    q=np.array([[-1.,0,0,0],[1.,0,0,0],[1.,0,0,0],[1.,0,0,0]])
    assert 10.*sum(1.-float(np.dot(q[CORNERS.index(x)],q[CORNERS.index(shift(x,i))])) for x,i in B)==40
    return {'sites':len(sites),'positive_links':len(counts),'positive_faces':len(FACES),'crossed_faces':len(crossed),'faces_incident_each_B_edge':[counts[e] for e in B],'B_sites':[list(v) for v in CORNERS],'matrix_energy_cases':cases,'center_pair_delta':40}

def ring_laplace(t, cutoff_factor=14):
    """E_{q0..q3~Haar S^3} exp(-t sum_cycle(1-q_i dot q_j)).
    Eigenvalues of normalized S3 zonal integral: 2 e^-t I_{l+1}(t)/t;
    multiplicity (l+1)^2. 4-cycle = trace of fourth power.
    """
    if t==0: return 1.
    n=max(40,int(cutoff_factor*math.sqrt(t)+30))
    L=np.arange(1,n+1,dtype=np.float64)
    eig=2*ive(L,t)/t
    return float(np.sum(L**2*eig**4))

def transfer_barker(beta,alternating_terms=64):
    t=10*beta
    seq=[ring_laplace(t*m) for m in range(1,alternating_terms+2)]
    lower=sum((1 if m%2 else -1)*seq[m-1] for m in range(1,alternating_terms+1))
    upper=lower+seq[alternating_terms]
    return {'beta':beta,'alternating_even_lower':float(lower),'alternating_odd_upper':float(upper),'numerical_bracket_width':float(seq[alternating_terms]),'exponential_integral':float(seq[0]),'three_tree_upper':float((2*ive(1,t)/t)**3)}

def run():
    physical=independent_energy_checks()
    beta=[.5,1,2,4,8,16]
    estimates=[transfer_barker(b) for b in beta]
    # Compact independence test: 14 vs 10 sqrt(t) cutoffs at t = 5, 160, 1000.
    cut=[{'t':t,'abs_difference':abs(ring_laplace(t)-ring_laplace(t,10))} for t in (5,160,1000)]
    eta=(1-2**(1-4.5))*float(zeta(4.5,1))
    C_exp=1/(64*math.pi**1.5*5**4.5)
    C_barker=C_exp*eta
    for e in estimates:
        e['asymptotic_C_beta_9_over_2']=float(C_barker/(e['beta']**4.5))
        e['ratio_to_asymptotic']=float(((e['alternating_even_lower']+e['alternating_odd_upper'])/2)*e['beta']**4.5/C_barker)
    return {
       'method':'4D full Wilson matrix-energy reconstruction plus S3 transfer-operator spectral sum; no worker Monte Carlo reused',
       'source_pin':'yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464',
       'matrix_geometry':physical,
       'integral_identity':'Z_cycle(t)=sum_{l>=0}(l+1)^2 (2 e^{-t} I_{l+1}(t)/t)^4',
       'barker_series':'A(beta)=sum_{m>=1}(-1)^(m+1) Z_cycle(10*m*beta)',
       'alternating_bounds':'Even partial sum <= exact A <= next odd partial sum (excluding numerical Bessel/cutoff errors)',
       'estimates':estimates,
       'bessel_cutoff_control':cut,
       'asymptotic':{'power':-4.5,'reduced_cycle_laplacian_det':4,'eta_9_over_2':eta,'exp_constant':C_exp,'barker_constant':C_barker,'derivation':'Fix one spin by global Haar, Laplace asymptotic of 9 quadratic directions; Cexp=1/(64*pi^(3/2)*5^(9/2)), CBarker=Cexp*Dirichlet_eta(9/2).'},
       'limitations':['Written harmonic/Laplace derivation, not Lean','Finite bare Wilson flat orbit only','SciPy Bessel and finite series approximations not interval-certified','No physical-distance correlation decay or typical equilibrium acceptance']
    }

if __name__=='__main__':
    out=run()
    with open('independent_checks.json','w') as f: json.dump(out,f,indent=2,sort_keys=True)
    print('positive_faces',out['matrix_geometry']['positive_faces'],'crossed',out['matrix_geometry']['crossed_faces'])
    for r in out['estimates']:
        print(f"beta {r['beta']:4.1f}: A≈{r['alternating_even_lower']:.12g}, alt_width {r['numerical_bracket_width']:.3g}, tree_upper {r['three_tree_upper']:.6g}")
    print('asymptotic C',out['asymptotic']['barker_constant'])
