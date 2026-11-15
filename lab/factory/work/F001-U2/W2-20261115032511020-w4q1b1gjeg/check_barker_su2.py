#!/usr/bin/env python3
"""F001-U2: finite 4D SU(2) Wilson Barker gauge-randomized swap diagnostic.
Source convention: YM/Wilson/Law.lean, YM/Gauge/MatrixGroup.lean, YM/Lattice/Faces.lean
Pin 3456e5e75cf8d4cd558955a5c7638fba2d68f464.
Only n=4, bare positive Wilson pair, no selected-history claims.
"""
import json
import math
import numpy as np
from scipy.special import ive

SEED = 20261115
RNG = np.random.default_rng(SEED)
N=4
D=4
sites = np.array(list(np.ndindex((N,)*D)), dtype=int)
index = {tuple(x):i for i,x in enumerate(sites)}
NUM = len(sites)
neighbor = np.empty((NUM,D),dtype=int)
for z,x in enumerate(sites):
    for i in range(D):
        y=x.copy();y[i]=(y[i]+1)%N;neighbor[z,i]=index[tuple(y)]
FACE_PAIRS=[(i,j) for i in range(D) for j in range(i+1,D)]
BASE=index[(0,0,0,0)]
I,J=0,1
B=[(BASE,I),(int(neighbor[BASE,I]),J),(int(neighbor[BASE,J]),I),(BASE,J)]
CORNERS=[BASE,int(neighbor[BASE,I]),int(neighbor[BASE,J]),int(neighbor[int(neighbor[BASE,I]),J])]


def qmul(a,b):
    a=np.asarray(a); b=np.asarray(b)
    s=a[...,0]*b[...,0]-np.sum(a[...,1:]*b[...,1:],axis=-1)
    v=a[...,0,None]*b[...,1:]+b[...,0,None]*a[...,1:]+np.cross(a[...,1:],b[...,1:])
    return np.concatenate([s[...,None],v],axis=-1)

def qinv(a):
    return np.asarray(a)*np.array([1,-1,-1,-1])

def haar(shape):
    v=RNG.standard_normal(tuple(shape)+(4,))
    return v/np.linalg.norm(v,axis=-1,keepdims=True)

def unit():
    u=np.zeros((NUM,D,4));u[...,0]=1
    return u

def gauge(u,g):
    return qmul(qmul(g[:,None,:],u),qinv(g[neighbor]))

def plaquette(u,x,i,j):
    return qmul(qmul(qmul(u[x,i],u[neighbor[x,i],j]),qinv(u[neighbor[x,j],i])),qinv(u[x,j]))

def energy(u):
    return float(sum(1-plaquette(u,x,i,j)[0] for x in range(NUM) for i,j in FACE_PAIRS))

def swaps(u,v):
    uu=u.copy();vv=v.copy()
    for x,i in B:
        uu[x,i]=v[x,i];vv[x,i]=u[x,i]
    return uu,vv

def transform(u,v,g,h):
    return tuple(gauge(w,qinv(f)) for w,f in zip(swaps(gauge(u,g),gauge(v,h)),(g,h)))

def acceptance(delta,beta):
    z=beta*delta
    return float(np.exp(-np.logaddexp(0,z)))

def assert_close(a,b,tol=1e-9):
    err=float(np.max(np.abs(np.asarray(a)-np.asarray(b))))
    if err>tol: raise AssertionError(f'error {err} > {tol}')
    return err

def local_delta_from_corner_frames(g,h):
    # Identity input: relative frames k_x=g_x^{-1}h_x at four corners.
    k=qmul(qinv(g[CORNERS]),h[CORNERS]); cs=dict(zip(CORNERS,k))
    return float(10*sum(1-np.dot(cs[x],cs[int(neighbor[x,i])]) for x,i in B))

def control():
    errors={}; ids=unit(); g=haar((NUM,));h=haar((NUM,))
    uu,vv=transform(ids,ids,g,h)
    E=energy(uu)+energy(vv)
    derived=local_delta_from_corner_frames(g,h)
    errors['pure_gauge_delta_formula']=assert_close(E,derived)
    errors['pure_gauge_internal_face']=assert_close(plaquette(uu,BASE,I,J)[0],1)
    errors['full_gauge_energy_invariance']=assert_close(energy(gauge(uu,g)),energy(uu))
    # Check actual source 4D link / positive face counts, not only the 20-face shell.
    assert NUM*D==1024 and NUM*len(FACE_PAIRS)==1536
    crossing=0
    for x in range(NUM):
        for i,j in FACE_PAIRS:
            read={(x,i),(int(neighbor[x,i]),j),(int(neighbor[x,j]),i),(x,j)}
            crossing+= bool(read.intersection(B)) and not read.issubset(B)
    assert crossing==20, crossing
    # For general random link configurations, test involution, Barker DB and
    # pair-invariance under independently changed gauge frames in distribution.
    x=haar((NUM,D));y=haar((NUM,D))
    t1,t2=transform(x,y,g,h)
    x2,y2=transform(t1,t2,g,h)
    errors['involution_u']=assert_close(x,x2)
    errors['involution_v']=assert_close(y,y2)
    delta=energy(t1)+energy(t2)-energy(x)-energy(y)
    beta=1.3;p=acceptance(delta,beta);pback=acceptance(-delta,beta)
    errors['accept_reject_symmetry']=assert_close(p+pback,1)
    errors['detailed_balance']=assert_close(math.exp(-beta*(energy(x)+energy(y)))*p,
       math.exp(-beta*(energy(t1)+energy(t2)))*pback,1e-12)
    # Independent gauge transform H maps Γ -> Γ H^{-1}; covariance is exact
    # after matching the Haar-random variables by right translation.
    a=haar((NUM,));b=haar((NUM,))
    z1,z2=transform(gauge(x,a),gauge(y,b),qmul(g,qinv(a)),qmul(h,qinv(b)))
    errors['equivariant_u']=assert_close(z1,gauge(t1,a),2e-9)
    errors['equivariant_v']=assert_close(z2,gauge(t2,b),2e-9)
    # F interior and G outside must be disjoint full four-edge reads.
    ext=index[(2,2,2,2)]
    fread={(BASE,I),(int(neighbor[BASE,I]),J),(int(neighbor[BASE,J]),I),(BASE,J)}
    gread={(ext,2),(int(neighbor[ext,2]),3),(int(neighbor[ext,3]),2),(ext,3)}
    assert not fread.intersection(gread)
    f0=plaquette(x,BASE,I,J)[0]-plaquette(y,BASE,I,J)[0]
    f1=plaquette(t1,BASE,I,J)[0]-plaquette(t2,BASE,I,J)[0]
    g0=plaquette(x,ext,2,3)[0]-plaquette(y,ext,2,3)[0]
    g1=plaquette(t1,ext,2,3)[0]-plaquette(t2,ext,2,3)[0]
    errors['contrast_f_flip']=assert_close(f1,-f0)
    errors['contrast_g_fixed']=assert_close(g1,g0)
    # Center control: relative k_x = -1 at one of four face corners,
    # +1 at other three; two incident edges price=2, ΔE=40.
    cg=np.zeros((NUM,4)); cg[:,0]=1;ch=cg.copy();ch[BASE,0]=-1
    center_u,center_v=transform(ids,ids,cg,ch)
    errors['center_delta_40']=assert_close(energy(center_u)+energy(center_v),40)
    # For Haar frames sample an identical physical pair but independent gauge
    # frames, a deliberate mismatch of coordinate frames, not two varied laws.
    return {'errors':errors,'crossing_positive_faces':crossing,'sites':NUM,
            'links':NUM*D,'positive_faces':NUM*len(FACE_PAIRS),
            'example_delta':E,'example_formula_delta':derived,
            'center_delta_energy':40,'tested_beta':beta,
            'interior_F_face':{'base':sites[BASE].tolist(),'axes':[0,1]},
            'exterior_G_face':{'base':sites[ext].tolist(),'axes':[2,3]},
            'F_G_full_edge_reads_disjoint':True,
            'nonflat_delta':delta,'nonflat_forward_accept':p}

def simulated(nsamples=200000,batch=20000):
    betas=[0,0.5,1,2,4,8,16]
    counts=np.zeros(len(betas)); sums=np.zeros(len(betas)); sums2=np.zeros(len(betas));
    delta_total=0.; delta2_total=0.; deltas_min=1e100
    # In a pure-gauge flat pair, independent Haar k at only four corner sites
    # suffice, by exact algebra; loop formula was independently tested above
    # against full 1536-positive-face Wilson energy.
    for start in range(0,nsamples,batch):
        size=min(batch,nsamples-start)
        k=haar((size,4)); # corner order BASE, +i, +j, +i+j
        dots=np.sum(k[:,[0,1,3,2],:]*k[:,[1,3,2,0],:],axis=-1)
        delta=10*np.sum(1-dots,axis=1)
        delta_total+=delta.sum();delta2_total+=np.dot(delta,delta)
        deltas_min=min(deltas_min,float(delta.min()))
        z=np.asarray(betas)[:,None]*delta[None,:]
        acc=np.exp(-np.logaddexp(0,z))
        sums+=np.sum(acc,axis=1);sums2+=np.sum(acc**2,axis=1);counts+=size
    avg=sums/counts;var=(sums2/counts-avg**2);se=np.sqrt(np.maximum(var,0)/counts)
    # Tree bound: three relative increments on a spanning tree are iid Haar.
    # K(t)=int exp(-t(1-q0)) dq=2 exp(-t) I1(t)/t; numerically use ive.
    # (beta 0 -> K=1); actual Barker acceptance <= exp(-beta ΔE).
    k_bound=[1.0 if beta==0 else (2*ive(1,10*beta)/(10*beta)) for beta in betas]
    bound=[float(v**3) for v in k_bound]
    return {'seed':SEED,'n':N,'sampling':'iid Haar SU(2) site-gauge frames, 4 relative corner values',
       'samples':nsamples,'delta_mean':float(delta_total/nsamples),
       'delta_sd':float(np.sqrt(delta2_total/nsamples-(delta_total/nsamples)**2)),
       'minimum_delta_seen':deltas_min,
       'beta_table':[{'beta':beta,'acceptance_mean':float(m),'standard_error':float(e),
         'ci_95_normal':[float(max(0,m-1.96*e)),float(min(1,m+1.96*e))],
         'rigorous_upper_bound_3tree':float(b)} for beta,m,e,b in zip(betas,avg,se,bound)]}

if __name__=='__main__':
    result={'source_pin':'yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464',
      'target':'bare Wilson, finite 4D n=4, SU(2) repDim=2, price=1-Re quaternion scalar',
      'control':control(),'simulation':simulated()}
    with open('checks.json','w') as f: json.dump(result,f,indent=2)
    for row in result['simulation']['beta_table']:
        print('beta=%4.1f p=% .9g ± %.2g bound=% .9g'% (row['beta'],row['acceptance_mean'],row['standard_error'],row['rigorous_upper_bound_3tree']))
    print('full_energy_controls_passed',len(result['control']['errors']),'edges',result['control']['links'],'faces',result['control']['positive_faces'])
    print('delta_mean',result['simulation']['delta_mean'],'delta_sd',result['simulation']['delta_sd'])
