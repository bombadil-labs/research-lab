#!/usr/bin/env python3
"""Independent W1 matrix-SU(2) audit of F001-U3; not Lean or equilibrium sampling.
Uses direct 2x2 complex matrices, not W3's quaternion multiplication.
"""
import json, math, itertools
import numpy as np
N=4; D=4
sites=list(itertools.product(range(N), repeat=D))
orient=list(itertools.combinations(range(D),2))
faces=[(x,a,b) for x in sites for a,b in orient]
links=[(x,a) for x in sites for a in range(D)]
I=np.eye(2,dtype=complex)
rng=np.random.default_rng(20261115+1001)
def up(x,a):
    y=list(x); y[a]=(y[a]+1)%N; return tuple(y)
def su2(q):
    a,b,c,d=q/np.linalg.norm(q)
    return np.array([[a+1j*b,c+1j*d],[-c+1j*d,a-1j*b]],dtype=complex)
def rand():return su2(rng.normal(size=4))
def tr(A):return float(np.trace(A).real/2)
def inv(A):return A.conj().T
def read(p):
    x,a,b=p
    return ((x,a),(up(x,a),b),(up(x,b),a),(x,b))
def plaq(F,p):
    l1,l2,l3,l4=read(p)
    return F[l1]@F[l2]@inv(F[l3])@inv(F[l4])
def energy(F):return sum(1-tr(plaq(F,p)) for p in faces)
def field():return {edge:I.copy() for edge in links}
B=((0,0,0,0),0,1);C=((2,2,2,2),2,3)
closing=(B[0],1)
halo=[p for p in faces if closing in read(p)]
def exchange(U,V,r):
    hU,hV=plaq(U,B),plaq(V,B)
    desiredU=r@hV@inv(r); desiredV=inv(r)@hU@r
    WU=U[(B[0],0)]@U[(up(B[0],0),1)]@inv(U[(up(B[0],1),0)])
    WV=V[(B[0],0)]@V[(up(B[0],0),1)]@inv(V[(up(B[0],1),0)])
    x,y=U.copy(),V.copy()
    x[closing]=inv(desiredU)@WU; y[closing]=inv(desiredV)@WV
    return x,y
def gauge(F,g):return {(x,a):g[x]@F[x,a]@inv(g[up(x,a)]) for x,a in links}
def defect(U,V,U1,V1):
    full=energy(U1)+energy(V1)-energy(U)-energy(V)
    halo_d=sum(tr(plaq(U,p))-tr(plaq(U1,p))+tr(plaq(V,p))-tr(plaq(V1,p)) for p in halo)
    return full,halo_d
results={'sites':len(sites),'links':len(links),'faces':len(faces),'halo':len(halo),
         'other_faces':len(halo)-1,'disjoint':not set(read(B)).intersection(read(C)),
         'halo_faces':[(list(p[0]),p[1],p[2]) for p in halo]}
assert (results['sites'],results['links'],results['faces'],results['halo'],results['disjoint'])==(256,1024,1536,6,True)
errors={key:0.0 for key in ('involution','gauge','full_vs_halo','F_flip','G_fixed','balance','unitarity')}
for trial in range(5):
    U,V=field(),field()
    local=set().union(*(set(read(p)) for p in halo))|set(read(C))
    for l in local:
        U[l]=rand(); V[l]=rand()
    r=rand(); A,Bb=exchange(U,V,r); AA,BB=exchange(A,Bb,r)
    errors['involution']=max(errors['involution'],max(np.max(np.abs(AA[l]-U[l])) for l in links),max(np.max(np.abs(BB[l]-V[l])) for l in links))
    full,halo_d=defect(U,V,A,Bb)
    errors['full_vs_halo']=max(errors['full_vs_halo'],abs(full-halo_d))
    f0=tr(plaq(U,((0,0,0,0),0,1)))-tr(plaq(V,((0,0,0,0),0,1)))
    f1=tr(plaq(A,((0,0,0,0),0,1)))-tr(plaq(Bb,((0,0,0,0),0,1)))
    errors['F_flip']=max(errors['F_flip'],abs(f0+f1))
    gg0=tr(plaq(U,C))-tr(plaq(V,C)); gg1=tr(plaq(A,C))-tr(plaq(Bb,C))
    errors['G_fixed']=max(errors['G_fixed'],abs(gg0-gg1))
    gs={x:rand() for x in sites}; hs={x:rand() for x in sites}
    Ug,Vh=gauge(U,gs),gauge(V,hs)
    rp=gs[(0,0,0,0)]@r@inv(hs[(0,0,0,0)])
    lhsU,lhsV=exchange(Ug,Vh,rp); rhsU,rhsV=gauge(A,gs),gauge(Bb,hs)
    errors['gauge']=max(errors['gauge'],max(np.max(np.abs(lhsU[l]-rhsU[l])) for l in links),max(np.max(np.abs(lhsV[l]-rhsV[l])) for l in links))
    b=2.7
    x=b*full
    p=1/(1+math.exp(x)); rev=1/(1+math.exp(-x))
    errors['balance']=max(errors['balance'],abs((-b*(energy(U)+energy(V))+math.log(p))-(-b*(energy(A)+energy(Bb))+math.log(rev))))
    errors['unitarity']=max(errors['unitarity'],np.max(np.abs(r@inv(r)-I)),np.max(np.abs(A[closing]@inv(A[closing])-I)))
results['trials']=5
results['max_errors']={k:float(v) for k,v in errors.items()}
assert all(v<1e-9 for v in errors.values())
for beta in (4,16,256):
    contrast=(math.cos(.70/math.sqrt(beta))-math.cos(.31/math.sqrt(beta)))*(math.cos(.57/math.sqrt(beta))-math.cos(.16/math.sqrt(beta)))
    results[f'analytic_Q_beta_{beta}']=contrast
results['Q_asymptotic_coefficient']=((.70**2-.31**2)*(.57**2-.16**2))/4
print(json.dumps(results,indent=2,sort_keys=True))
