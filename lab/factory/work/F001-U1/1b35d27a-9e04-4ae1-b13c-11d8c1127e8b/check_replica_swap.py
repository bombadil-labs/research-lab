#!/usr/bin/env python3
"""Exact SU(2) center-subgroup diagnostic for the actual four-dimensional periodic Wilson face energy.
Not a stochastic simulation, not a proof of continuum SU(2) mixing.
"""
import json
from itertools import product, combinations

N = 4
ORIGIN = (0,0,0,0)
FAR = (2,2,0,0)
D = range(4)


def add(x, axis, step=1):
    v=list(x); v[axis]=(v[axis]+step)%N; return tuple(v)


def edge(x, axis):
    return (x, axis)


def face_edges(x, a, b):
    assert a < b
    return (edge(x,a), edge(add(x,a),b), edge(add(x,b),a), edge(x,b))


def all_faces():
    for x in product(range(N),repeat=4):
        for a,b in combinations(D,2):
            yield (x,a,b)


FACES=list(all_faces())
ALL_EDGES=[edge(x,a) for x in product(range(N),repeat=4) for a in D]
B=set(face_edges(ORIGIN,0,1))
Q=set(face_edges(FAR,0,1))
assert len(FACES)==6*N**4 and len(B)==4 and len(Q)==4 and not (B & Q)


def config(negatives=()):
    return {e: -1 if e in negatives else 1 for e in ALL_EDGES}


def sign_of_face(U, p):
    return __import__('math').prod(U[e] for e in face_edges(*p))


def energy(U):
    return sum(1-sign_of_face(U,p) for p in FACES)


def plaquette(U,x,a,b):
    return sign_of_face(U,(x,a,b))


def swap(U,V,bonds=B):
    A=dict(U); C=dict(V)
    for e in bonds:
        A[e],C[e]=V[e],U[e]
    return A,C


def gauge(U, values):
    return {e: values[e[0]]*U[e]*values[add(e[0],e[1])] for e in ALL_EDGES}


def crossing_faces():
    return [p for p in FACES if (set(face_edges(*p)) & B) and (set(face_edges(*p)) - B)]


# Two differing copies. A source-compatible SU(2) center assignment: -I has price 2.
neighbor=edge(add(ORIGIN,2),0)
far_edge=edge(FAR,0)
assert neighbor not in B and far_edge not in B
U=config()
V=config({edge(ORIGIN,0),neighbor,far_edge})
Up,Vp=swap(U,V)
wholeV,wholeU=V,U
left=(plaquette(U,ORIGIN,0,1)-plaquette(V,ORIGIN,0,1))
right=(plaquette(U,FAR,0,1)-plaquette(V,FAR,0,1))
left_swapped=(plaquette(Up,ORIGIN,0,1)-plaquette(Vp,ORIGIN,0,1))
right_swapped=(plaquette(Up,FAR,0,1)-plaquette(Vp,FAR,0,1))
Q0=left*right
Q1=left_swapped*right_swapped
Qwhole=(plaquette(wholeV,ORIGIN,0,1)-plaquette(wholeU,ORIGIN,0,1))*(plaquette(wholeV,FAR,0,1)-plaquette(wholeU,FAR,0,1))
E0=energy(U)+energy(V)
E1=energy(Up)+energy(Vp)
cross=crossing_faces()
noncross=[p for p in FACES if p not in cross]
assert Q0 == 4 and Q1 == -4 and Qwhole == 4
assert E1-E0==4
assert all((1-sign_of_face(Up,p))+(1-sign_of_face(Vp,p))==(1-sign_of_face(U,p))+(1-sign_of_face(V,p)) for p in noncross)
assert sum(((1-sign_of_face(Up,p))+(1-sign_of_face(Vp,p)))-((1-sign_of_face(U,p))+(1-sign_of_face(V,p))) for p in cross)==4

# Independent copy-gauge transformations are NOT generally compatible with partial exchanges.
g={x:(-1 if x==ORIGIN else 1) for x in product(range(N),repeat=4)}
one={x:1 for x in product(range(N),repeat=4)}
Ug=gauge(config(),g)
Vg=gauge(config(),one)
Ug_sw,Vg_sw=swap(Ug,Vg)
Eg0=energy(Ug)+energy(Vg)
Eg1=energy(Ug_sw)+energy(Vg_sw)
assert Eg0==0 and Eg1>0

# Common gauge on both copies DOES commute with swapping bonds.
Ugc=gauge(U,g); Vgc=gauge(V,g)
Ugc_s,Vgc_s=swap(Ugc,Vgc)
upg,vpg=gauge(Up,g),gauge(Vp,g)
assert Ugc_s==upg and Vgc_s==vpg
assert energy(Ugc_s)+energy(Vgc_s)==E1

# Check nontrivial defect is only across the boundary, even though the far probe changes.
changed=[p for p in FACES if ((1-sign_of_face(Up,p))+(1-sign_of_face(Vp,p)))-((1-sign_of_face(U,p))+(1-sign_of_face(V,p))) != 0]
assert all(p in cross for p in changed)

out={
    "model":"actual 4D periodic SU(2) Wilson face energy, evaluated on embedded center elements ±I; no integration",
    "n":N,
    "faces":len(FACES),
    "edges":len(ALL_EDGES),
    "interior_links":len(B),
    "crossing_plaquettes":len(cross),
    "changed_plaquettes":len(changed),
    "changed_face_identities":[[list(x),a,b] for x,a,b in changed],
    "F_and_G_full_edge_supports_disjoint":len(B & Q)==0,
    "local_contrast_before_after":[left,left_swapped],
    "exterior_contrast_before_after":[right,right_swapped],
    "product_before_partial_after_whole_after":[Q0,Q1,Qwhole],
    "pair_energy_before_after_delta":[E0,E1,E1-E0],
    "weight_ratio_exact":"exp(-4*beta)",
    "common_copy_gauge_commutes_with_partial_swap":True,
    "independent_gauge_pure_gauge_pair_energy_before_after":[Eg0,Eg1],
    "independent_gauge_breaks_partial_swap_covariance":Eg1>0,
    "limitations":"Finite center-valued witness, not SU2 Haar sampling. Demonstrates nonzero crossed-plaquette defect and gauge-alignment obstruction, not distant covariance or mass gap."
}
print(json.dumps(out,indent=2,sort_keys=True))
