#!/usr/bin/env python3
"""Adversarial exact-rational SU(2) cycle-score algebra, with full shared vs cloned tags.
Synthetic conditional table, NOT an H.Selected history or Lean proof.
"""
from fractions import Fraction as F
import json

Q0=F(0)
def quat(a,b=0,c=0,d=0): return tuple(map(F,(a,b,c,d)))
def qm(a,b):
    w,x,y,z=a; W,X,Y,Z=b
    return (w*W-x*X-y*Y-z*Z,w*X+x*W+y*Z-z*Y,w*Y-x*Z+y*W+z*X,w*Z+x*Y-y*X+z*W)
def qi(a):return (a[0],-a[1],-a[2],-a[3])
def qadd(a,b):return tuple(x+y for x,y in zip(a,b))
def qs(a,r):return tuple(r*x for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def prod(s):
    z=quat(1)
    for x in s:z=qm(z,x)
    return z

def C(x=0,y=0):return (F(x),F(y))
def ca(a,b):return (a[0]+b[0],a[1]+b[1])
def cn(a):return (-a[0],-a[1])
def cs(a,z):return (z*a[0],z*a[1])
def cm(a,b):return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def fmt(a):return [str(x) for x in a]

# One physical four-edge oriented cycle (+,-,+,-), with an explicit noncentral SU2 holonomy.
V=(quat(F(3,5),F(4,5)),quat(1),quat(1),quat(1))
w=(V[0],qi(V[1]),V[2],qi(V[3]))
H=prod(w)
X=qs(qadd(H,qs(qi(H),-1)),F(1,2))
assert H == V[0] and X == quat(0,F(4,5))
lam=F(1,4)
dV=[]
for r in range(4):
    suffix=prod(w[r+1:]); A=qm(qm(suffix,X),qi(suffix))
    dV.append(qs(qm(V[r],A),lam) if r%2==0 else qs(qm(A,V[r]),-lam))
# Independently differentiate the noncommutative cycle word.
parts=[]
for r in range(4):
    dw=dV[r] if r%2==0 else qs(qm(qm(qi(V[r]),dV[r]),qi(V[r])),-1)
    parts.append(qm(qm(prod(w[:r]),dw),prod(w[r+1:])))
dH=quat(0)
for part in parts:dH=qadd(dH,part)
assert dH==qm(H,X) and dH[0] == -(1-H[0]*H[0]) == -F(16,25)

# Every latent (u,tag) has the SAME baseline exp(kappa sum_e ReTr(V_e Q_e^-1)/2).
# Thus all positive posterior probabilities at t=0 are exact rational, although
# the real underlying noise is exponential. Shared site tag touches BOTH e0 and e2.
prior=(F(1,4),F(1,3),F(5,12))
pplus=(F(1,4),F(1,2),F(3,4))
kappa=F(1)
f=(C(F(3,5),F(5,13)), C(-F(5,13),F(7,25)), C(F(15,17),-F(3,5)))
g=(C(F(7,25),-F(3,5)), C(-F(3,5),F(15,17)), C(F(5,13),F(4,5)))
h=(C(F(1,10),F(1,7)), C(-F(1,13),F(1,20)), C(F(1,15),-F(1,11)))

def predicted(t0,t2):
    out=[]
    for i in range(4):
        s=t0 if i==0 else t2 if i==2 else 0
        R=quat(F(3,5),F(4,5)*s) if i%2==0 else quat(F(3,5),0,F(4,5))
        out.append(qm(V[i],R))
    return out

def make_rows(shared):
    rows=[]
    for u in range(3):
        for t0 in (-1,1):
            for t2 in ((t0,) if shared else (-1,1)):
                p0=pplus[u] if t0==1 else 1-pplus[u]
                p2=(F(1) if shared else (pplus[u] if t2==1 else 1-pplus[u]))
                p=prior[u]*p0*p2
                Q=predicted(t0,t2)
                # log noise score and second log noise derivative for constant Lie-algebra generators.
                s=kappa*sum(dot(dV[i],Q[i]) for i in range(4))
                # Group curve V_i(t)=V_i exp(t B_i) or exp(-t B_i) V_i at initial tangent.
                # Its second derivative is -|B_i|^2 V_i for every oriented edge.
                T=-kappa*sum(lam*lam*dot(X,X)*dot(V[i],Q[i]) for i in range(4))
                assert all(dot(V[i],Q[i])==F(3,5) for i in range(4))
                assert T==-F(12,125)
                rows.append(dict(p=p,F=f[u],G=g[u],H=h[u],FG=ca(cm(f[u],g[u]),h[u]),s=s,T=T,u=u,t0=t0,t2=t2))
    assert sum(r['p'] for r in rows)==1
    return rows

def avg(rows,key):
    if key in ('s','T','B'):
        return sum(r['p']*(r['s']**2+r['T'] if key=='B' else r[key]) for r in rows)
    z=C()
    for r in rows:z=ca(z,cs(r[key],r['p']))
    return z

def cov(rows,key1,key2):
    m1=avg(rows,key1);m2=avg(rows,key2)
    if key2 in ('s','T','B'):
        z=C()
        for r in rows:
            score=r['s']**2+r['T'] if key2=='B' else r[key2]
            z=ca(z,cs(r[key1],r['p']*score))
        return ca(z,cn(cs(m1,m2)))
    z=C()
    for r in rows:z=ca(z,cs(cm(r[key1],r[key2]),r['p']))
    return ca(z,cn(cm(m1,m2)))

def mder(rows,key):
    m1=cov(rows,key,'s')
    m2=ca(cov(rows,key,'B'),cn(cs(m1,2*avg(rows,'s'))))
    return (m1,m2)

def analyze(rows):
    mf,mg,mfg=avg(rows,'F'),avg(rows,'G'),avg(rows,'FG')
    connected=ca(mfg,cn(cm(mf,mg)))
    f1,f2=mder(rows,'F');g1,g2=mder(rows,'G');fg1,fg2=mder(rows,'FG')
    c1=ca(ca(fg1,cn(cm(f1,mg))),cn(cm(mf,g1)))
    c2=ca(ca(ca(fg2,cn(cm(f2,mg))),cn(cs(cm(f1,g1),F(2)))),cn(cm(mf,g2)))
    # Actual C-lane asserted 2-marker hierarchy (for complex-bilinear modes).
    hs=cov(rows,'H','s')
    cf, cg, ss=avg(rows,'F'),avg(rows,'G'),avg(rows,'s')
    cumulant=C()
    for r in rows:
        term=cm(ca(r['F'],cn(cf)),ca(r['G'],cn(cg)))
        cumulant=ca(cumulant,cs(term,r['p']*(r['s']-ss)))
    assert c1==ca(hs,cumulant)
    return dict(connected=fmt(connected),first_derivative=fmt(c1),second_derivative=fmt(c2),
                cov_future_score=fmt(hs),third_cumulant=fmt(cumulant),score_mean=str(ss),
                score_second_moment=str(sum(r['p']*r['s']**2 for r in rows)),atoms=len(rows))

sh=analyze(make_rows(True));ind=analyze(make_rows(False))
assert sh['first_derivative']==ind['first_derivative']
assert sh['connected']==ind['connected']
assert sh['second_derivative']!=ind['second_derivative']
print(json.dumps(dict(result='PASS',exact_arithmetic='stdlib Fraction',source_history=False,
  tested='complex-bilinear two-marker first score derivative and second response along physical SU2 four-link orbit',
  holonomy_half_trace=str(H[0]),physical_trace_derivative=str(dH[0]),
  shared=sh,independent_tag_clones=ind,
  first_order_equal=True,second_order_different=True,
  note='Cloned independent per-link tags are a synthetic countercontrol, not a valid replacement for the actual shared-tag kernel.'),indent=2))
