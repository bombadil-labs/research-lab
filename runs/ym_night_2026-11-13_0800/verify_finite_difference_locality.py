#!/usr/bin/env python3
"""Finite geometric and exact rational controls for the 08:00 YM locality audit.

These finite computations test source-matched read footprints and the generic
weighted-cylinder algebra; they do NOT check the selected YM history or Lean.
"""
import itertools, random, json, math
from fractions import Fraction
from pathlib import Path

random.seed(2026111308)
d=4

def sites(n):
    return list(itertools.product(range(n), repeat=d))
def shift(s,axis,k,n):
    t=list(s); t[axis]=(t[axis]+k)%n; return tuple(t)
def dist(a,b,n):
    return max(min((a[i]-b[i])%n,(b[i]-a[i])%n) for i in range(d))
def edge_ends(e,n):
    s,i=e;return s,shift(s,i,1,n)
def dist_edge_point(e,x,n):
    return min(dist(x,y,n) for y in edge_ends(e,n))
def dist_edges(e,f,n):
    return min(dist(x,y,n) for x in edge_ends(e,n) for y in edge_ends(f,n))
def face_verts(face,n):
    s,i,j=face
    return frozenset([s,shift(s,i,1,n),shift(s,j,1,n),shift(shift(s,i,1,n),j,1,n)])
def face_edges(face,n):
    s,i,j=face
    return ((s,i),(shift(s,j,1,n),i),(s,j),(shift(s,i,1,n),j))
def all_faces(n):
    return [(s,i,j) for s in sites(n) for i in range(d) for j in range(i+1,d)]
def flags_center(bad,faces,n):
    flagged=set()
    for f in faces:
        if sum(e in bad for e in face_edges(f,n))%2:
            flagged.update(face_verts(f,n))
    return flagged

def inspected(P,faces,n):
    return set(P)|set().union(*(set(face_verts(f,n)) for f in faces if P.intersection(face_verts(f,n))))

def masked_regular(P,ins,internal,bad,faces,n):
    # Source-shaped: a bounded cylinder E on induced edges, times
    # the mask that no plaquette touching P is flagged.
    if P.intersection(flags_center(bad,faces,n)):
        return Fraction(0)
    return Fraction((-1)**sum(e in bad for e in internal),7)

def delta2(fun,bad,e,f):
    def tog(S,q):
        S=S.copy()
        if q in S:S.remove(q)
        else:S.add(q)
        return S
    return fun(tog(tog(bad,e),f))-fun(tog(bad,e))-fun(tog(bad,f))+fun(bad)

results={}
for n in [4,5,7]:
    ss=sites(n);faces=all_faces(n)
    tests=0; touched_checks=0; read_zero=0; clipped_zero=0; kept_checks=0
    edges=[(s,a) for s in ss for a in range(d)]
    for _ in range(12 if n<=5 else 8):
        anchor=random.choice(ss)
        P={x for x in ss if dist(x,anchor,n)<=random.choice([0,1])}
        insp=inspected(P,faces,n)
        assert all(any(dist(y,x,n)<=1 for x in P) for y in insp), 'inspected exceeds halo1'
        touched_checks += len(insp)
        internal={e for e in edges if set(edge_ends(e,n)).issubset(P)}
        bad=set(random.sample(edges,random.randint(0,4)))
        fun=lambda S:masked_regular(P,insp,internal,S,faces,n)
        for _ in range(5):
            e,f=random.sample(edges,2)
            D=delta2(fun,bad,e,f)
            if not (set(edge_ends(e,n)).issubset(insp) and set(edge_ends(f,n)).issubset(insp)):
                assert D==0, f'regular read-locality failure n={n}: {D}'
                read_zero+=1
            if dist_edges(e,f,n)>=2:
                # A sum of source-style clipped terms reads only each face's four edges.
                assert not any(e in face_edges(face,n) and f in face_edges(face,n) for face in faces)
                clipped_zero+=1
            tests+=1
        # In center-link sector with t=1 and relaxation=1, kept(x) is
        # determined by faces rooted within ceil(log 2)+1 from x.
        H=math.ceil(math.log(2.0))
        def kept(S):
            # 2 <= exp(distance) when distance >= 1, so only roots at x matter
            return all((sum(e in S for e in face_edges(f,n))%2)==0 or dist(anchor,f[0],n)>=1 for f in faces)
        for _ in range(4):
            e=random.choice(edges)
            if dist_edge_point(e,anchor,n)>H+1:
                new=bad.symmetric_difference({e})
                assert kept(bad)==kept(new)
                kept_checks+=1
    results[f'torus_{n}']={'random_pairs':tests,'inspected_halo_points_checked':touched_checks,'regular_mixed_zero':read_zero,'distant_disjoint_faces':clipped_zero,'kept_locality_checks':kept_checks}

# Exact finite-cylinder controls: if only one changed link lies within a term's
# read set, the mixed finite difference is exactly zero, independent of masks.
# A term can have arbitrary discontinuous Boolean mask and sign, so use fractions.
n=7;ss=sites(n);edges=[(s,a) for s in ss for a in range(4)]
zero=nonzero=0
for trial in range(160):
    anchor=random.choice(ss);length=random.choice([0,1,2]);h=1
    pool=[e for e in edges if dist_edge_point(e,anchor,n)<=length+h]
    sample=set(random.sample(pool,min(len(pool),random.randint(1,8))))
    maskset=set(random.sample(pool,min(len(pool),random.randint(1,8))))
    b=Fraction(random.choice([-3,-2,1,2,3]),11)
    fun=lambda S:b* ((-1)**sum(e in S for e in sample)) * int(sum(e in S for e in maskset)%3!=1)
    reads=sample|maskset
    e,f=(random.sample(sorted(reads),2) if trial%2==0 and len(reads)>=2 else random.sample(edges,2))
    bad=set(random.sample(edges,7));val=delta2(fun,bad,e,f)
    if e not in sample|maskset or f not in sample|maskset:
        assert val==0
        zero+=1
    else:nonzero+=1
results['exact_cylinder']={'trials':160,'forced_zero':zero,'both_in_read_set':nonzero}

# Universal volume-independent lattice shell majorant: 
# sum_x exp(-a d(x,edge)) <= 2 sum_{r>=0}(2r+1)^4 exp(-a r).
def C4(a):
    return 2*sum((2*r+1)**4*math.exp(-a*r) for r in range(800))
a=0.85
for n in [4,7,11]:
    e=(tuple([0]*4),0)
    lhs=sum(math.exp(-a*dist_edge_point(e,x,n)) for x in sites(n))
    assert lhs<=C4(a)*(1+1e-13)
    results[f'shell_{n}']={'actual':lhs,'universal_bound':C4(a)}

# Demonstrate why a local T does not force log v locality. Two distant
# independent observed Ising signs share one unobserved common sign.
# Simple positive channel P(V=x|H=h)=(1+r x h)/2 at both sites.
r=Fraction(3,5)
def p(x,y):
    return sum((Fraction(1)+r*x*h)*(Fraction(1)+r*y*h) for h in [-1,1])/8
ratio=(p(1,1)*p(-1,-1))/(p(1,-1)*p(-1,1))
assert ratio==Fraction(289,64)
# Exact likelihood-ratio posterior covariance identity at the ++ baseline.
z=sum((Fraction(1)+r*h)**2 for h in [-1,1])
posterior={h:((Fraction(1)+r*h)**2)/z for h in [-1,1]}
LR={h:(Fraction(1)-r*h)/(Fraction(1)+r*h) for h in [-1,1]}
mean=sum(posterior[h]*LR[h] for h in [-1,1])
mean12=sum(posterior[h]*LR[h]**2 for h in [-1,1])
assert ratio==mean12/(mean**2)
assert ratio==1+(mean12-mean**2)/mean**2
results['latent_countercontrol']={'log_cross_ratio':math.log(float(ratio)),'ratio_exact':str(ratio),'posterior_ratio_exact':str(mean12/(mean**2)),'covariance_exact':str(mean12-mean**2),'scope':'toy positive mixture; not a selected YM configuration'}

out=Path(__file__).with_name('verification.json');out.write_text(json.dumps(results,indent=2,sort_keys=True))
print(json.dumps(results,indent=2,sort_keys=True))
