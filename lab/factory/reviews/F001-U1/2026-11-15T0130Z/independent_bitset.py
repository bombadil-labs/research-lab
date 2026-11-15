#!/usr/bin/env python3
"""Independent mod-2 cochain reconstruction of F001 center-valued Wilson swap.

A center-valued SU(2) edge assignment is encoded as an integer bitset.
Plaquette curvature is the mod-2 boundary incidence, not simulated
via worker's dictionary multiplication. Exact finite check, no Haar average.
"""
import json
from itertools import product, combinations
from hashlib import sha256

L=4
sites=list(product(range(L),repeat=4))
links=[(s,a) for s in sites for a in range(4)]
link_id={e:i for i,e in enumerate(links)}

def moved(s,a):
  t=list(s); t[a]=(t[a]+1)%L; return tuple(t)

def plaquette_mask(s,a,b):
  # Z_2 incidence for positively oriented square. Orientation irrelevant mod 2.
  es=((s,a),(moved(s,a),b),(moved(s,b),a),(s,b))
  m=0
  for e in es: m ^= 1 << link_id[e]
  assert m.bit_count()==4
  return m

faces={(s,a,b):plaquette_mask(s,a,b) for s in sites for a,b in combinations(range(4),2)}
origin=(0,0,0,0); distant=(2,2,0,0)
local=faces[(origin,0,1)]; remote=faces[(distant,0,1)]; B=local
assert not B&remote

def E(bits):
  return 2*sum((bits & f).bit_count()%2 for f in faces.values())

def tr(bits,f):
  return 1-2*((bits & f).bit_count()%2)

def swap(a,b):
  # Boolean switching on exactly the four local link coordinates.
  return ((a & ~B)|(b & B), (b & ~B)|(a & B))

u=0
v=(1 << link_id[(origin,0)]) | (1 << link_id[(moved(origin,2),0)]) | (1 << link_id[(distant,0)])
u1,v1=swap(u,v)
Q=lambda a,b:(tr(a,local)-tr(b,local))*(tr(a,remote)-tr(b,remote))
assert (Q(u,v),Q(u1,v1),Q(v,u))==(4,-4,4)
assert (E(u)+E(v),E(u1)+E(v1))==(32,36)

cross=[p for p,f in faces.items() if f&B and f&~B]
changed=[p for p,f in faces.items() if 2*((u1&f).bit_count()%2+(v1&f).bit_count()%2)-2*((u&f).bit_count()%2+(v&f).bit_count()%2)]
assert len(cross)==20 and changed==[(origin,0,2)]

# Pure gauge: the vertex-0 coboundary flips all edges incident at origin.
star=0
for (s,a),eid in link_id.items():
  if (s==origin) != (moved(s,a)==origin): star |=1<<eid
assert star.bit_count()==8
z,w=swap(star,0)
assert E(star)+E(0)==0
assert E(z)+E(w)==40

# All crossing energy defects arise from mixed plaquettes. Check 101
# pseudo-random center configurations by independent bitset method.
import random
rand=random.Random(20261114)
for _ in range(101):
  aa=sum(1<<i for i in range(len(links)) if rand.getrandbits(1))
  bb=sum(1<<i for i in range(len(links)) if rand.getrandbits(1))
  ap,bp=swap(aa,bb)
  defect=E(ap)+E(bp)-E(aa)-E(bb)
  shell=sum(2*((ap&f).bit_count()%2+(bp&f).bit_count()%2-(aa&f).bit_count()%2-(bb&f).bit_count()%2) for p,f in faces.items() if p in cross)
  assert defect==shell

out={
  'method':'Independent integer bitset Z2 cochain, not worker dictionary/multiplicative path',
  'source_scope':'4D SU2 Wilson action evaluated at embedded center ±I; finite counterexample only',
  'links':len(links),'plaquettes':len(faces),'local_edges':B.bit_count(),
  'remote_disjoint':bool(not B&remote),'crossing':len(cross),
  'changed_faces':[[list(p[0]),p[1],p[2]] for p in changed],
  'local_distant_product_before_partial_whole':[Q(u,v),Q(u1,v1),Q(v,u)],
  'pair_energy_before_after':[E(u)+E(v),E(u1)+E(v1)],
  'pair_energy_defect':E(u1)+E(v1)-E(u)-E(v),
  'independent_gauge_coboundary_star_edges':star.bit_count(),
  'gauge_equivalent_initial_energy':E(star)+E(0),
  'gauge_equivalent_pair_after_exchange_energy':E(z)+E(w),
  'random_center_configs_shell_identity_checks':101,
  'assertions':'pass',
  'caveat':'No continuous SU2 Haar integration, no noncenter test, no generated selected law, no physical-distance decay'
}
print(json.dumps(out,indent=2,sort_keys=True))
