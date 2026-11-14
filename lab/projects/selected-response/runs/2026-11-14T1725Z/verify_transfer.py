#!/usr/bin/env python3
"""Finite exact controls for source-pinned P1 one-step joint Wilson covariance transfer.

Only Q8 conditional-output noise surrogate and a finite source shadow geometry are
executed. This does not simulate SU(2) Haar, Patch.Branches, H.Selected, Rep.eval,
or an actual physical correlation or decay rate.
"""
from fractions import Fraction as F
from itertools import product
import json

E=(1,0,0,0); NE=(-1,0,0,0)
I=(0,1,0,0); NI=(0,-1,0,0)
J=(0,0,1,0); NJ=(0,0,-1,0)
K=(0,0,0,1); NK=(0,0,0,-1)
GROUP=(E,NE,I,NI,J,NJ,K,NK)

def mul(a,b):
    w,x,y,z=a; W,X,Y,Z=b
    return (w*W-x*X-y*Y-z*Z,
            w*X+x*W+y*Z-z*Y,
            w*Y-x*Z+y*W+z*X,
            w*Z+x*Y-y*X+z*W)

def product_q(v):
    o=E
    for x in v:o=mul(o,x)
    return o

def trhalf(v):
    return F(product_q(v)[0])

# Central, positive Q8 surrogate for the source SU2 central Haar output noise.
noise={g: (F(1,2) if g==E else F(1,4) if g==NE else F(1,24)) for g in GROUP}
assert sum(noise.values())==1
c=sum(w*g[0] for g,w in noise.items())
assert c==F(1,4)
for idx in range(1,4):
    assert sum(w*g[idx] for g,w in noise.items())==0

A={0:(I,I,NI,NI), 1:(I,J,NI,NJ)}
B={0:(J,J,NJ,NJ), 1:(J,K,NJ,NK)}
for T in [A,B]:
    assert trhalf(T[0])==1
    assert trhalf(T[1])==-1

# 8^4 exact conditional outputs per loop; independent even when latent t shared.
def conditional_loop(W):
    ans=F(0)
    for zz in product(GROUP, repeat=4):
        weight=F(1)
        for z in zz:weight*=noise[z]
        vv=[mul(z,w) for z,w in zip(zz,W)]
        ans+=weight*trhalf(vv)
    return ans

conditional={str(t):{'A':str(conditional_loop(A[t])),'B':str(conditional_loop(B[t]))} for t in [0,1]}
for t in [0,1]:
    assert conditional_loop(A[t])==c**4*trhalf(A[t])
    assert conditional_loop(B[t])==c**4*trhalf(B[t])

P={0:F(3,5),1:F(2,5)}
mean_a=sum(P[t]*conditional_loop(A[t]) for t in [0,1])
mean_b=sum(P[t]*conditional_loop(B[t]) for t in [0,1])
mean_ab=sum(P[t]*conditional_loop(A[t])*conditional_loop(B[t]) for t in [0,1])
cov=mean_ab-mean_a*mean_b
latent_cov=(sum(P[t]*trhalf(A[t])*trhalf(B[t]) for t in [0,1])-
            sum(P[t]*trhalf(A[t]) for t in [0,1])*sum(P[t]*trhalf(B[t]) for t in [0,1]))
assert latent_cov==F(24,25)
assert cov==c**8*latent_cov==F(3,204800)

# Exact support shadow on a four-dimensional torus with one x0 separation.
# j=0, coarse side 2048, L=3, J=4, fine side 6144, patch radius 21,
# source theorem's box shadow radius 9*21 =189 fine sites.
L=3; patch_J=4; coarse_side=2048; fine_side=L*coarse_side
radius=(patch_J+3)*L
halo=9*radius
anchors=(0,400)
# 0-1 plaquettes: site coordinate x0 lies in {anchor,anchor+1}; remaining
# x1 footprint is {0,1} for both; x2,x3 are zero for both.
def shadow_coordinate(anchor):
    return {(L*(anchor+s)+z)%fine_side for s in (0,1) for z in range(-halo,halo+1)}
X=shadow_coordinate(anchors[0]); Y=shadow_coordinate(anchors[1])
def torus_dist(a,b,n):
    d=abs(a-b);return min(d,n-d)
min_fine=min(torus_dist(x,y,fine_side) for x in X for y in Y)
source_sep_coarse=min(torus_dist(x,y,coarse_side) for x in (0,1) for y in (400,401))
assert source_sep_coarse==399
assert min_fine==819
assert F(min_fine,L)==F(source_sep_coarse-2*halo//L)==F(273)
assert X.isdisjoint(Y)

# Source Fits.stepSlow gives J_{m+1} <= J_0+m+1. Schedule.block>=3
# implies a_m <= 3^-m. Hence all-scale two-sided shadow expansion
# from j onward is bounded by 18*3^-j*(3/2*(J_0+j+4)+3/4).
J0=4
def total_double_halo_bound(j):
    return F(18,3**j)*(F(3,2)*(J0+j+4)+F(3,4))
assert total_double_halo_bound(0)==F(459,2)
assert F(source_sep_coarse)-total_double_halo_bound(0)==F(339,2)
for start in (0,1,2,5):
    partial=sum((F(18*(J0+m+4),3**m) for m in range(start,33)), F(0))
    assert partial <= total_double_halo_bound(start)

receipt={
 'schema':'ym-p1-transfer-control-v1',
 'evidence':'exact finite Q8 algebra and four-dimensional shadow bounding-coordinate arithmetic; not continuous SU2 or Selected',
 'noise_distribution':{'identity':'1/2','minus_identity':'1/4','six_others_each':'1/24'},
 'q8_noise_character_coefficient':str(c),
 'conditional_loop_means':conditional,
 'synthetic_latent_joint_covariance':str(latent_cov),
 'synthetic_output_joint_covariance':str(cov),
 'normalized_covariance_transfer_exact':cov==c**8*latent_cov,
 'geometry':{'dimension':4,'coarse_side':coarse_side,'fine_side':fine_side,'L':L,'J':patch_J,
             'patch_radius_fine':radius,'shadow_radius_fine':halo,
             'coarse_plaquette_anchors':anchors,
             'source_site_distance_coarse':source_sep_coarse,
             'one_step_lower_bound_physical':str(F(source_sep_coarse-2*halo//L)),
             'all_stage_double_halo_bound_j0':str(total_double_halo_bound(0)),
             'all_stage_ultimate_lower_bound_physical':str(F(source_sep_coarse)-total_double_halo_bound(0)),
             'actual_shadow_distance_fine':min_fine,
             'actual_shadow_distance_physical':str(F(min_fine,L)),
             'shadow_x0_disjoint':X.isdisjoint(Y)},
 'assertions_passed':True
}
print(json.dumps(receipt,sort_keys=True,indent=2))
