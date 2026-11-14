#!/usr/bin/env python3
"""Independent finite adversarial controls for a WRITTEN source-locality candidate.

Tests exact combinatorics of four-dimensional torus, represented signed paths,
site flag halo, `kept` far-field tests under the universal SU(2) chord bound,
and numerical comparison with the stated volume-independent shell majorant.
No claim of a complete SU(2) action computation or Lean proof.
"""
from itertools import product
from random import Random
from math import exp, log, ceil
import json
from pathlib import Path

rng=Random(0x20261113)
dim=4

def shift(s,axis,delta,n):
    a=list(s);a[axis]=(a[axis]+delta)%n;return tuple(a)

def distance(a,b,n):
    return max(min((x-y)%n,(y-x)%n) for x,y in zip(a,b))

def ends(e,n):
    s,i=e;return (s,shift(s,i,1,n))

def edist(e,f,n):
    return min(distance(x,y,n) for x in ends(e,n) for y in ends(f,n))

def xdist(x,e,n):
    return min(distance(x,y,n) for y in ends(e,n))

def verts_of_face(p,n):
    s,i,j=p;return {s,shift(s,i,1,n),shift(s,j,1,n),shift(shift(s,i,1,n),j,1,n)}

def edges_of_face(p,n):
    s,i,j=p;return {(s,i),(shift(s,j,1,n),i),(s,j),(shift(s,i,1,n),j)}

def center_face_chord(p,bad,n):
    # Center +/-1 in SU(2): plaquette chord is exactly 0 or 2.
    return 2 if sum(int(e in bad) for e in edges_of_face(p,n))%2 else 0

def kept(x,bad,faces,n,threshold,relaxation):
    return all(center_face_chord(p,bad,n)<=threshold*exp(distance(x,p[0],n)/relaxation)
               for p in faces)

def inspected(P,faces,n):
    out=set(P)
    for face in faces:
        four=verts_of_face(face,n)
        if P&four:out.update(four)
    return out

def slot_vertices(path,plaq,n):
    # Source: Slot.stencil = visits(0, walk) U visits(offset, square(plaq));
    # path is signed-coordinate steps on the universal cover.
    z=(0,)*4
    points=[z]
    traversed=[]
    for ax,delta in path:
        zz=list(z);zz[ax]+=delta;new=tuple(zz)
        traversed.append((z,new));points.append(new);z=new
    i,j=plaq
    facepts=[z,tuple(z[k]+(k==i) for k in range(4)),
        tuple(z[k]+(k==i)+(k==j) for k in range(4)),
        tuple(z[k]+(k==j) for k in range(4))]
    points.extend(facepts)
    sqsteps=[(facepts[k],facepts[(k+1)%4]) for k in range(4)]
    cover={tuple(t%n for t in p) for p in points}
    for u,v in traversed+sqsteps:
        assert tuple(t%n for t in u) in cover and tuple(t%n for t in v) in cover
    length=len(path)+4
    assert all(distance((0,)*4,p,n)<=length for p in cover)
    return cover, length

def shell(a):
    return 2*sum((2*r+1)**4*exp(-a*r) for r in range(700))

results={}
for n in [3,4,5,7]:
    ss=list(product(range(n), repeat=dim))
    edges=[(x,i) for x in ss for i in range(dim)]
    faces=[(x,i,j) for x in ss for i in range(dim) for j in range(i+1,dim)]
    face_checks=read_checks=regular_checks=kept_checks=0
    for _ in range(80):
        x=rng.choice(ss);e,f=rng.sample(edges,2)
        R=edist(e,f,n)
        # Face terms cannot read both links when endpoint-edge separation >=2.
        if R>=2:
            assert not any(e in edges_of_face(p,n) and f in edges_of_face(p,n) for p in faces)
            face_checks+=1
        # Site support and inspected flag halo always differ by at most one lattice step.
        P={x}
        for _ in range(rng.randrange(0,9)):
            P.add(rng.choice(ss))
        I=inspected(P,faces,n)
        assert all(any(distance(z,y,n)<=1 for y in P) for z in I)
        regular_checks+=1
        if all(y in I for y in ends(e,n)) and all(y in I for y in ends(f,n)):
            diam=max(distance(z,y,n) for z in P for y in P)
            assert R<=diam+2
            assert xdist(x,e,n)<=diam+1 if x in P else True
        # A signed walk and four-corner square are always in its stated stencil.
        path=[(rng.randrange(4),rng.choice((-1,1))) for _ in range(rng.randrange(0,11))]
        plaq=tuple(sorted(rng.sample(range(dim),2)))
        v,L=slot_vertices(path,plaq,n)
        assert all(distance((0,)*4,p,n)<=L for p in v)
        read_checks+=1
        # Exactly source-shaped kept universal threshold certificate.
        t=rng.choice((1.,.65,.2,.01)); rc=rng.choice((.5,1.,2.))
        H=ceil(rc*log(2/t))
        assert all(t*exp(distance(x,p[0],n)/rc)>=2-1e-12
                   for p in faces if distance(x,p[0],n)>=H)
        bad=set(rng.sample(edges,rng.randrange(0,5)))
        if xdist(x,e,n)>H+1:
            b2=bad.symmetric_difference({e})
            assert kept(x,bad,faces,n,t,rc)==kept(x,b2,faces,n,t,rc)
            kept_checks+=1
    # Deliberately force nonvacuous far-link checks on the larger torus:
    # for t=1 and relaxation=1/2, H=1, so links at x-distance>2 cannot
    # affect kept(x). The smaller tori need not contain such a link.
    targeted_far=0
    if n>=7:
        x=(0,)*dim; t=1.0; rc=.5; H=ceil(rc*log(2/t))
        distant=[e for e in edges if xdist(x,e,n)>H+1]
        assert distant
        for _ in range(75):
            e=rng.choice(distant)
            bad=set(rng.sample(edges,rng.randrange(0,6)))
            assert kept(x,bad,faces,n,t,rc)==kept(x,bad.symmetric_difference({e}),faces,n,t,rc)
            targeted_far+=1
        kept_checks+=targeted_far
    # Cylinder inequality: for any x,e,f with both links within L+h,
    # L>=R/4 + d(x,e)/2 - h, including wraparound.
    radius_ineq=0
    for _ in range(3500):
        x=rng.choice(ss);e,f=rng.sample(edges,2)
        de,df=xdist(x,e,n),xdist(x,f,n)
        R=edist(e,f,n)
        L=max(de,df);h=rng.randrange(0,5)
        assert L>=R/4+de/2-1e-12
        assert L>=R/4+de/2-h-1e-12
        radius_ineq+=1
    shell_checks={}
    origin=(0,)*dim;e=(origin,0)
    for a in (.2,.8,1.5):
        actual=sum(exp(-a*xdist(x,e,n)) for x in ss)
        bound=shell(a)
        assert actual<=bound+1e-9
        shell_checks[str(a)]={'actual':actual,'S4':bound}
    results[f'side_{n}']={'sampled_clipped_distant':face_checks,
     'slot_stencil_checks':read_checks,'inspected_halo_checks':regular_checks,
     'kept_far_link_flip_checks':kept_checks,'edge_radius_inequalities':radius_ineq,
     'shells':shell_checks}

# Exact arithmetic four-corner zero for discontinuous, potentially signed cylinder term.
from fractions import Fraction

def delta2(fn,S,e,f):
    fS=S ^ {e};fT=S ^ {f};fST=S ^ {e,f}
    return fn(fST)-fn(fS)-fn(fT)+fn(S)

zero=nonzero=0
for _ in range(500):
    deps=set(rng.sample(range(24),rng.randrange(1,9)))
    maskdeps=set(rng.sample(range(24),rng.randrange(1,6)))
    signedcoeff=Fraction(rng.choice((-3,-2,-1,1,2,3)),11)
    def fn(S):
        return signedcoeff*(1 if sum(x in S for x in deps)%2==0 else -1)*int(sum(x in S for x in maskdeps)%3!=1)
    e,f=rng.sample(range(24),2)
    v=delta2(fn,set(rng.sample(range(24),rng.randrange(0,5))),e,f)
    if e not in deps|maskdeps or f not in deps|maskdeps:
        assert v==0;zero+=1
    else:
        assert abs(v)<=4*abs(signedcoeff);nonzero+=1
results['discontinuous_finite_cylinders']={'trials':500,'zero_cases':zero,'both_read_cases':nonzero}
results['stage_radius_examples']=[{'t':t,'relaxation':1.0,'H_plus_2':ceil(log(2/t))+2,
    'prefactor_growth_exp_H_plus_2':exp(ceil(log(2/t))+2)} for t in (1.0, 1e-2, 1e-6)]
result_path=Path(__file__).with_name('verification.json')
result_path.write_text(json.dumps(results,sort_keys=True,indent=2)+'\n')
print(json.dumps({'status':'passed','output':str(result_path),
    'geometry_sides':[3,4,5,7],'cylinder_trials':500,
    'bounded_stage_examples':results['stage_radius_examples']},indent=2))
