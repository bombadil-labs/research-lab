#!/usr/bin/env python3
"""F001-U3 reproducible finite SU(2) Wilson two-copy rooted-holonomy test.
No equilibrium sampler, no Lean theorem, no selected-history law.
Python3 + numpy; deterministic RNG seed 20261115.
"""
import json, math, numpy as np
from collections import Counter

N=4; D=4
X=list(np.ndindex((N,)*D))
AXES=list(range(D))
FACES=[(x,i,j) for x in X for i in AXES for j in AXES if i<j]
LKEYS=[(x,i) for x in X for i in AXES]
I=np.array([1.,0.,0.,0.]); rng=np.random.default_rng(20261115)

def add(x,i):
    z=list(x);z[i]=(z[i]+1)%N;return tuple(z)
def sub(x,i):
    z=list(x);z[i]=(z[i]-1)%N;return tuple(z)
def qm(a,b):
    # Hamilton quaternion product; q0 is half trace of SU2 matrix
    return np.array([a[0]*b[0]-np.dot(a[1:],b[1:]),
        a[0]*b[1]+b[0]*a[1]+a[2]*b[3]-a[3]*b[2],
        a[0]*b[2]+b[0]*a[2]+a[3]*b[1]-a[1]*b[3],
        a[0]*b[3]+b[0]*a[3]+a[1]*b[2]-a[2]*b[1]])
def inv(q): return np.array([q[0],-q[1],-q[2],-q[3]])
def mul(*a):
    q=I.copy()
    for x in a:q=qm(q,x)
    return q
def axis(theta, unit):
    unit=np.asarray(unit,dtype=float);unit=unit/np.linalg.norm(unit)
    return np.r_[math.cos(theta), math.sin(theta)*unit]
def haar(rng):
    q=rng.standard_normal(4);return q/np.linalg.norm(q)
def trace(q):return float(q[0])
def val(U,x,i,negative=False):
    return inv(U[(sub(x,i),i)]) if negative else U[(x,i)]
def face(U,p):
    x,i,j=p
    return mul(U[(x,i)],U[(add(x,i),j)],inv(U[(add(x,j),i)]),inv(U[(x,j)]))
def E(U):
    return sum(1.0-trace(face(U,p)) for p in FACES)
def make():return {k:I.copy() for k in LKEYS}

def stored_edges(p):
    x,i,j=p;return {(x,i),(add(x,i),j),(add(x,j),i),(x,j)}

B=((0,0,0,0),0,1)
C=((2,2,2,2),2,3)
closure=(B[0],B[2])
FREAD=stored_edges(B);GREAD=stored_edges(C)
HALO=[p for p in FACES if closure in stored_edges(p)]

def tree(U):
    x,i,j=B
    return mul(U[(x,i)],U[(add(x,i),j)],inv(U[(add(x,j),i)]))
def H(U):return face(U,B)
def rooted_exchange(U,V,r):
    Hu,Hv=H(U),H(V)
    newu=mul(r,Hv,inv(r));newv=mul(inv(r),Hu,r)
    uu=dict(U);vv=dict(V)
    # closing *oriented* d = inverse(stored closing link); H=W*d.
    # thus stored = inverse(d) = inverse(H)*W.
    uu[closure]=mul(inv(newu),tree(U))
    vv[closure]=mul(inv(newv),tree(V))
    return uu,vv

def gauge(U,gs):
    return {(x,i):mul(gs[x],U[(x,i)],inv(gs[add(x,i)])) for x,i in LKEYS}

def dE_local(U,V,uu,vv):
    return sum(trace(face(U,p))-trace(face(uu,p))+trace(face(V,p))-trace(face(vv,p)) for p in HALO)
def dE_full(U,V,uu,vv):return E(uu)+E(vv)-E(U)-E(V)
def barker(x):return 1/(1+math.exp(max(-700,min(700,x))))
def Q(U,V):return (trace(H(U))-trace(H(V)))*(trace(face(U,C))-trace(face(V,C)))

def nearflat(beta):
    U,V=make(),make();t=1/math.sqrt(beta)
    # Noncommuting root-tree, second neighboring halo and distant plaquette.
    U[((0,0,0,0),0)]=axis(.27*t,[0,1,0]);V[((0,0,0,0),0)]=axis(-.23*t,[0,0,1])
    U[((0,1,0,0),2)]=axis(.34*t,[1,0,0]);V[((0,1,0,0),2)]=axis(-.29*t,[0,1,0])
    U[((1,0,0,0),2)]=axis(.16*t,[0,0,1]);V[((1,0,0,0),2)]=axis(-.19*t,[1,0,0])
    hu=axis(.70*t,[1,0,0]);hv=axis(.31*t,[0,0,1])
    U[closure]=mul(inv(hu),tree(U));V[closure]=mul(inv(hv),tree(V))
    U[(C[0],2)]=axis(.57*t,[1,1,0]);V[(C[0],2)]=axis(.16*t,[0,1,1])
    return U,V

def generic():
    U,V=make(),make()
    for U1 in (U,V):
        for k in set().union(*(stored_edges(p) for p in HALO))|FREAD|GREAD:
            U1[k]=haar(rng)
    return U,V

def close(a,b,tol=1e-9):return float(np.max(np.abs(a-b)))<tol

def sample(U,V,beta,draws=1200):
    prior=Q(U,V);accept=[];defects=[];miss=[];n_flips=0
    for k in range(draws):
        r=haar(rng); uu,vv=rooted_exchange(U,V,r)
        defect=dE_local(U,V,uu,vv)
        if k%300==0:
            miss.append(abs(defect-dE_full(U,V,uu,vv)))
        if abs(Q(uu,vv)+prior)<5e-9:n_flips+=1
        accept.append(barker(beta*defect));defects.append(defect)
    a=np.asarray(accept);d=np.asarray(defects)
    return {"beta":beta,"Q_initial":prior,"Q_after_exact_flip_fraction":n_flips/draws,
      "mean_acceptance":float(a.mean()),"acceptance_mc_se":float(a.std(ddof=1)/np.sqrt(draws)),
      "mean_beta_dE":float((beta*d).mean()),"max_energy_local_vs_full_residual":max(miss),
      "mean_accepted_Q":float((-prior)*a.mean()),"mean_accepted_Q_se":float(abs(prior)*a.std(ddof=1)/np.sqrt(draws)),
      "draws":draws}

def main():
    result={"seed":20261115,"lattice":{"sites":len(X),"links":len(LKEYS),"positive_faces":len(FACES)},
        "B":str(B),"C":str(C),"F_reads":[str(k) for k in sorted(FREAD)],"G_reads":[str(k) for k in sorted(GREAD)],
        "halo_count":len(HALO),"halo_faces":[str(p) for p in HALO],"B_in_halo":B in HALO,
        "disjoint_F_G":not(FREAD & GREAD),"notes":[]}
    assert len(X)==256 and len(LKEYS)==1024 and len(FACES)==1536 and len(HALO)==6
    assert not (FREAD & GREAD)
    # Confirm multi-component SU2 quaternion implementation: norm, inverse, associative,
    # and face H equals transport W*closing oriented d.
    U,V=generic()
    assert abs(E(U)-sum(1-trace(face(U,p)) for p in FACES))<1e-9
    checks={"involution":0,"quaternion_norm":0,"full_energy":0,"F_sign":0,"G_preserved":0,"gauge_covariance":0,"energy_gauge":0,"barker_balance":0}
    errors={k:0.0 for k in checks}
    def err(k,v):
        errors[k]=max(errors[k],abs(float(v)))
        if abs(v)<1e-8:checks[k]+=1
    for t in range(24):
        r=haar(rng);uu,vv=rooted_exchange(U,V,r)
        uuu,vvv=rooted_exchange(uu,vv,r)
        err("involution",max(abs(float(uuu[k][i]-U[k][i])) for k in LKEYS for i in range(4)))
        err("quaternion_norm",max(abs(np.linalg.norm(q)-1) for q in (H(uu),H(vv),r)))
        err("full_energy",dE_local(U,V,uu,vv)-dE_full(U,V,uu,vv))
        err("F_sign",(trace(H(uu))-trace(H(vv)))+(trace(H(U))-trace(H(V))))
        err("G_preserved",(trace(face(uu,C))-trace(face(vv,C)))-(trace(face(U,C))-trace(face(V,C))))
        g={x:haar(rng) for x in X};h={x:haar(rng) for x in X}
        u_g,v_h=gauge(U,g),gauge(V,h)
        rp=mul(g[B[0]],r,inv(h[B[0]]))
        lhsU,lhsV=rooted_exchange(u_g,v_h,rp)
        rhsU,rhsV=gauge(uu,g),gauge(vv,h)
        err("gauge_covariance",max(abs(float(lhsU[k][i]-rhsU[k][i])) for k in LKEYS for i in range(4)))
        err("energy_gauge",max(abs(E(u_g)-E(U)),abs(E(v_h)-E(V))))
        beta=2.7;de=dE_local(U,V,uu,vv);p=barker(beta*de)
        # compare using logs to avoid underflow
        err("barker_balance",-beta*(E(U)+E(V))+math.log(p)-(-beta*(E(uu)+E(vv))+math.log(barker(-beta*de))))
    result["checks"]=checks;result["max_errors"]=errors
    assert all(v==24 for v in checks.values()),(checks,errors)
    # pure-gauge flat controls, independent arbitrary site gauges.
    g={x:haar(rng) for x in X};h={x:haar(rng) for x in X}
    UF,VF=gauge(make(),g),gauge(make(),h)
    pf=[]
    for _ in range(40):
        u2,v2=rooted_exchange(UF,VF,haar(rng))
        pf.append([dE_full(UF,VF,u2,v2),barker(40*dE_local(UF,VF,u2,v2))])
    result["flat_gauge_control"]={"Q":Q(UF,VF),"max_abs_dE":max(abs(x[0]) for x in pf),"mean_p_beta40":float(np.mean([x[1] for x in pf]))}
    # A deterministic NONZERO signal and exactly 1/2 acceptance, but vacuous identical surroundings.
    UI,VI=make(),make()
    UI[closure]=inv(axis(.42,[1,0,0])); VI[closure]=inv(axis(.18,[0,1,0]))
    UI[(C[0],2)]=axis(.47,[0,0,1]); VI[(C[0],2)]=axis(.20,[1,1,1])
    exact=[dE_full(UI,VI,*rooted_exchange(UI,VI,haar(rng))) for _ in range(30)]
    result["nonzero_trivial_background"]={"F_U":trace(H(UI)),"F_V":trace(H(VI)),"G_U":trace(face(UI,C)),"G_V":trace(face(VI,C)),"Q":Q(UI,VI),"max_abs_dE":max(map(abs,exact)),"note":"Nonzero Q, but exchange just relabels one-link defects between identical neighborhoods. p=1/2 is elementary, not an actual connected-response estimate."}
    # one nearflat beta-scaled NONCOMMUTING halo with real exterior signal
    result["nearflat"]=[sample(*nearflat(b),b,1200) for b in [1,2,4,8,16,64,256]]
    GU,GV=generic();result["generic"]=[sample(GU,GV,b,1200) for b in [1,2,4,8,16]]
    result["limitations"]=["Deterministic configurations, not Wilson equilibrium samples", "Monte Carlo only over one relative Haar root frame", "No source Selected history, signed gas, block normalization, physical distance, or Lean compile", "Tree algebra and Barker correction are prior art; diagnostics do not establish new YM decay"]
    print(json.dumps(result,indent=2,sort_keys=True))
if __name__=="__main__":main()
