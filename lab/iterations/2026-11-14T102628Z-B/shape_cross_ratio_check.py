#!/usr/bin/env python3
"""Tiny exact-rational checks for the *coefficient algebra* of WardBin.Gas.fest.
No Yang--Mills history or Haar measure is simulated. Purely a falsifier for
an unjustified positive interpolation of signed compressed buckets.
"""
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations
import json

@dataclass(frozen=True)
class Shape:
    name: str
    wall: frozenset
    inv: frozenset
    def __post_init__(self):
        assert self.inv and self.inv.issubset(self.wall)

def all_subsets(things):
    things = list(things)
    for k in range(len(things)+1):
        yield from combinations(things,k)

def fest(mask, bucket):
    total=Q(0)
    for selected in all_subsets(bucket):
        walls=set(); inventories=set(); product=Q(1); feasible=True
        for s in selected:
            if walls.intersection(s.wall): feasible=False; break
            walls.update(s.wall); inventories.update(s.inv)
            product*=bucket[s]
        if feasible and inventories==set(mask): total+=product
    return total

def cofactor(mask,bucket,pivot):
    if (pivot.wall & mask)!=pivot.inv:
        return Q(0)
    reduced={s:b for s,b in bucket.items() if s!=pivot and s.wall.isdisjoint(pivot.wall)}
    return fest(mask-pivot.inv,reduced)

def rat(v): return str(v)

x=Shape('x',frozenset(['x']),frozenset(['x']))
y=Shape('y',frozenset(['y']),frozenset(['y']))
xy=Shape('xy',frozenset(['x','y']),frozenset(['x','y']))
mask=frozenset(['x','y'])
e=Q(1,1000)
left={x:e,y:e,xy:-e*e/2}
right={x:-e,y:-e,xy:-e*e/2}
mid={s:(left[s]+right[s])/2 for s in left}
assert fest(mask,left)==e*e/2
assert fest(mask,right)==e*e/2
assert fest(mask,mid)==-e*e/2
for bucket in [left,right,mid]:
    for s in bucket:
        assert fest(mask,{**bucket,s:bucket[s]+Q(1,10**8)})-fest(mask,bucket)==Q(1,10**8)*cofactor(mask,bucket,s)

# Separated shape components: signed partition polynomials factor algebraically.
z=Shape('z',frozenset(['z']),frozenset(['z']))
zw=Shape('zw',frozenset(['z','w']),frozenset(['z','w']))
w=Shape('w',frozenset(['w']),frozenset(['w']))
A={x:Q(1,7), y:Q(1,3), xy:Q(-1,50)}
B={z:Q(-1,11),w:Q(2,13),zw:Q(1,77)}
assert fest(frozenset(['x','y','z','w']),{**A,**B})==fest(mask,A)*fest(frozenset(['z','w']),B)

# Same-shape multi-label sum before absolute values. Labels x_1, x_2 compete:
# in any cover they cannot both appear, so their coefficient sum is exact.
alpha,beta=Q(3,25),Q(-11,100)
raw=sum((a*Q(2,7) for a in (alpha,beta)),Q(0))+Q(-1,91)
compressed=fest(mask,{x:alpha+beta,y:Q(2,7),xy:Q(-1,91)})
assert raw==compressed

receipt={
    'scope':'exact rational finite algebra only: NOT a selected YM history or Haar calculation',
    'mask':sorted(mask),
    'all_tested_shapes':[{ 'name':s.name,'wall':sorted(s.wall),'inventory':sorted(s.inv)} for s in [x,y,xy,z,w,zw]],
    'epsilon':rat(e),
    'endpoint_positive':[rat(fest(mask,left)),rat(fest(mask,right))],
    'midpoint_negative':rat(fest(mask,mid)),
    'minimum_coefficient_bound_max':rat(max(abs(v) for state in [left,right] for v in state.values())),
    'cofactor_affinity':'verified for all 3 pivot shapes at endpoints and midpoint (9 exact identities)',
    'disconnected_factorization':[rat(fest(mask,A)),rat(fest(frozenset(['z','w']),B)),rat(fest(frozenset(['x','y','z','w']),{**A,**B}))],
    'same_shape_signed_compression':[rat(raw),rat(compressed)],
    'interpolation_claim_falsified':'positive endpoints of fest do not ensure positivity at artificial linear interpolation of buckets'
}
print(json.dumps(receipt,indent=2,sort_keys=True))
