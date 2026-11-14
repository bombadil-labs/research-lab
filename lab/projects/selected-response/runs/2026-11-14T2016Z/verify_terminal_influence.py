#!/usr/bin/env python3
"""Reproducible controls for one-link conditional Wilson-law influence.

Source: YM/Wilson/Law.lean, YM/Gauge/MatrixGroup.lean, YM/Lattice/Faces.lean
at upstream yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464.
No upstream Lean execution, no selected history, no spatial bound.
"""
from __future__ import annotations
from fractions import Fraction as F
from itertools import combinations, product
from math import acos, cos, exp, isclose, pi, sin
import json

Q0=(F(0),)*4
Q1=(F(1),F(0),F(0),F(0))
QM=(-F(1),F(0),F(0),F(0))

def qmul(a,b):
    x,y,z,w=a; u,v,t,s=b
    return (x*u-y*v-z*t-w*s, x*v+y*u+z*s-w*t,
            x*t-y*s+z*u+w*v, x*s+y*t-z*v+w*u)

def qinv(a):
    return (a[0],-a[1],-a[2],-a[3])

def qsign(s):
    assert s in (-1,1)
    return Q1 if s==1 else QM

def coord(n, **kw):
    x=[0]*4
    for k, v in kw.items(): x[int(k)]=v%n
    return tuple(x)

def shifted(x,axis,delta,n):
    z=list(x);z[axis]=(z[axis]+delta)%n;return tuple(z)

def env(n, flipped, probe):
    assert n>=4 and n%4==0 and flipped in (-1,1)
    E={(0,0,0,0,0):probe} # key (*site,axis)
    prescribed={
        (1,+1):+1,(2,+1):+1,(3,+1):flipped,
        (1,-1):-1,(2,-1):-1,(3,-1):-1,
    }
    for (i,shift),s in prescribed.items():
        x=shifted((0,0,0,0),i,shift,n)
        key=x+(0,)
        assert key not in E
        E[key]=qsign(s)
    assert len(E)==7
    return E, prescribed

def link(E,x,axis):
    return E.get(x+(axis,),Q1)

def face(E,x,a,b,n):
    """Positive face from x along +a,+b,-a,-b (a<b)."""
    U=link(E,x,a)
    xa=shifted(x,a,+1,n)
    U=qmul(U,link(E,xa,b))
    xb=shifted(x,b,+1,n)
    U=qmul(U,qinv(link(E,xb,a)))
    U=qmul(U,qinv(link(E,x,b)))
    return U

def energy(E,n):
    return sum((F(1)-face(E,x,a,b,n)[0]
                for x in product(range(n),repeat=4)
                for a,b in combinations(range(4),2)), F(0))

def simpson(f,a,b,k):
    assert k%2==0
    step=(b-a)/k
    v=f(a)+f(b)
    v+=4*sum(f(a+step*i) for i in range(1,k,2))
    v+=2*sum(f(a+step*i) for i in range(2,k,2))
    return v*step/3

def continuous_su2(beta,k):
    # Haar SU2 (unit quaternions S^3): dmu=2/pi sin^2(theta) dtheta,
    # x=(1/2)ReTr(U)=cos(theta). The tilt is exp(-2 beta x).
    t=2*beta
    base=lambda theta:(2/pi)*sin(theta)**2
    w=lambda theta:exp(-t*(cos(theta)+1))
    norm=simpson(lambda theta:base(theta)*w(theta),0,pi,k)
    assert norm>0
    vals=[]
    for p in [1,2]:
        vals.append(simpson(lambda th,p=p:base(th)*w(th)*cos(th)**p,0,pi,k)/norm)
    mean,second=vals
    variance=second-mean*mean
    tv=simpson(lambda th:base(th)*abs(w(th)/norm-1),0,pi,k)/2
    return {"beta":beta,"quadrature_panels":k,"shifted_normalizer":norm,
            "tv_Haar_vs_tilt":tv,"conditional_mean_x_tilt":mean,
            "conditional_variance_x_tilt":variance}

def q8_rational_control():
    # For beta=(ln 2)/2, tilted Q8 mass ∝ 2^(-x), x=±1 or 0.
    xs=[1,-1]+[0]*6
    prior=[F(1,8)]*8
    weights=[F(1,2) if x==1 else F(2) if x==-1 else F(1) for x in xs]
    z=sum((p*w for p,w in zip(prior,weights)),F(0))
    post=[p*w/z for p,w in zip(prior,weights)]
    tv=sum((abs(a-b) for a,b in zip(prior,post)),F(0))/2
    def variance(P):
        e=sum((p*x for p,x in zip(P,xs)),F(0))
        e2=sum((p*x*x for p,x in zip(P,xs)),F(0))
        return e2-e*e
    assert z==F(17,16)
    assert post==[F(1,17),F(4,17)]+[F(2,17)]*6
    assert tv==F(15,136)
    assert variance(prior)==F(1,4)
    assert variance(post)==F(76,289)
    return {"source_law":False,"discrete_Q8_surrogate":True,
            "z":str(z),"tv":str(tv),
            "Haar_variance":str(variance(prior)),
            "tilted_variance":str(variance(post))}

def main():
    probes=[(F(3,5),F(4,5),F(0),F(0)),(F(-5,13),F(12,13),F(0),F(0))]
    geometry=[]
    for n in [4,8]:
        # Count all faces, not just center plaquettes. The other faces are
        # allowed to change across exteriors; they cancel from the central conditional.
        for chosen in [1,-1]:
            A, sign=env(n,chosen,probes[0])
            B,_=env(n,chosen,probes[1])
            counts=[]
            for i in range(1,4):
                for d in [+1,-1]:
                    base=(0,0,0,0) if d==+1 else shifted((0,0,0,0),i,-1,n)
                    fa=face(A,base,0,i,n)
                    fb=face(B,base,0,i,n)
                    assert fa[0]==sign[(i,d)]*probes[0][0]
                    assert fb[0]==sign[(i,d)]*probes[1][0]
                    counts.append((i,d,sign[(i,d)]))
            m=sum(sign.values())
            assert m==(0 if chosen==1 else -2)
            eA,eB=energy(A,n),energy(B,n)
            assert eA-eB==-m*(probes[0][0]-probes[1][0])
            geometry.append({"n":n,"flipped_neighbor_sign":chosen,
                "six_full_face_count":len(counts),"sum_staple_signs":m,
                "total_faces":6*n**4,
                "energy_difference":str(eA-eB),
                "predicted_difference":str(-m*(probes[0][0]-probes[1][0])),
                "full_corner_Wilson_F1F2_same_x":True})
        A,_=env(n,+1,probes[0])
        B,_=env(n,-1,probes[0])
        changed=[(v+(axis,)) for v in product(range(n),repeat=4) for axis in range(4)
                 if link(A,v,axis)!=link(B,v,axis)]
        assert changed==[(0,0,0,1,0)]
        geometry.append({"n":n,"changed_exterior_links":len(changed),
                         "changed_exterior_link_site_axis":list(changed[0])})
    # Simpler exact check of Haar x moments from S^3 symmetry; continuous
    # weighted estimates below independently test numerical routine.
    haar_mean=simpson(lambda th:(2/pi)*sin(th)**2*cos(th),0,pi,16000)
    haar_x2=simpson(lambda th:(2/pi)*sin(th)**2*cos(th)**2,0,pi,16000)
    assert abs(haar_mean)<1e-12 and abs(haar_x2-0.25)<1e-12
    table=[]
    for beta in [0.25,0.5,1,2,5,10,25,50]:
        low=continuous_su2(beta,8000)
        high=continuous_su2(beta,16000)
        assert abs(low["tv_Haar_vs_tilt"]-high["tv_Haar_vs_tilt"])<3e-6
        assert abs(low["conditional_variance_x_tilt"]-high["conditional_variance_x_tilt"])<1e-8
        assert 0<high["tv_Haar_vs_tilt"]<1
        assert high["conditional_variance_x_tilt"]>0
        table.append({"beta":beta,"TV":round(high["tv_Haar_vs_tilt"],10),
                      "variance_two_plaquette_connected":round(high["conditional_variance_x_tilt"],10),
                      "TV_panel_difference":abs(low["tv_Haar_vs_tilt"]-high["tv_Haar_vs_tilt"])})
    assert table[-1]["TV"]>0.98,table[-1]
    assert table[-1]["variance_two_plaquette_connected"]<0.001
    out={"kind":"P1 one-link terminal falsifier",
         "status":"PASS exact 4D rational face enumeration and approximate continuous Haar SU2 quadrature",
         "source_pin":"3456e5e75cf8d4cd558955a5c7638fba2d68f464",
         "geometry":geometry,"q8":q8_rational_control(),
         "continuous_quadrature":table,
         "haar_x2":round(haar_x2,12),
         "claims":{
            "bare_UV_conditional_Haar_when_m0":True,
            "bare_UV_conditional_exp_minus_2beta_x_when_mminus2":True,
            "no_uniform_TV_upper_less_than_one_beta_unbounded":"analytic cap concentration proof, not established by finite quadrature",
            "full_selected_intermediate_Law_checked":False,
            "new_source_Lean_theorem":False,
            "physical_decay_estimate":False}}
    print(json.dumps(out,indent=2,sort_keys=True))

if __name__=='__main__': main()
