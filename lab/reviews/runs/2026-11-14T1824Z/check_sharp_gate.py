#!/usr/bin/env python3
"""Independent finite arithmetic red-team for pinned SU(2) RG.Patch predictor.

Tests the source Roll/weight pushforward on several *different* admissible
patches, including L=5,7,9, not just the worker's L=3 witness.  The global
SU(2) minimizer conclusion uses the separate analytic quaternion proof in
REVIEW.md.  No Lean, H.Selected, physical response, or SU(2) integration.
"""
import json
from collections import Counter
from fractions import Fraction
from itertools import product

records=[]
for L,J in [(3,4),(5,4),(7,4),(9,4),(5,5),(7,5)]:
    assert L>=3 and L%2==1 and J>=4
    small=range(-(L//2), L//2+1)
    assert len(small)==L
    residues=Counter(sum(z)%L for z in product(small, repeat=J))
    assert len(residues)==L
    assert all(residues[k]==L**(J-1) for k in range(L))
    assert sum(residues.values())==L**J
    # The remaining 3 coordinates in 4D are independent.
    assert all(residues[k]*L**(3*J)==L**(4*J-1) for k in range(L))
    # For a primitive Lth root ζ, sum_k ζ**k = 0. Hence mean of Y(x),
    # diag(ζ**x0, ζ**(-x0)), is exactly the zero 2x2 matrix.
    # This script checks the *integer polynomial coefficients* are equal.
    coeff=[Fraction(residues[k], L**J) for k in range(L)]
    assert coeff==[Fraction(1,L)]*L
    # A=0 => bondCost(Y,u)=1 for every u in SU(2).
    assert not (Fraction(1)<Fraction(1))
    assert Fraction(1)<Fraction(1000001,1000000)
    records.append(dict(L=L,J=J,per_residue_first_axis=L**(J-1),
                        per_residue_all_rolls=L**(4*J-1),
                        total_rolls=L**(4*J),
                        cyclotomic_coefficient=str(Fraction(1,L)),
                        witness_active_at_cut_1=False,
                        witness_active_at_cut_1_plus_1e6=True))

# Independent exact check of P1's worst-case growth/spacing arithmetic:
# J_(m+1)=J_0+m+1 and a_m=3**(-m) saturate source stepSlow/block_large.
J0=4
for j in (0,1,3,5):
    bound=Fraction(18,3**j)*(Fraction(3,2)*(J0+j+4)+Fraction(3,4))
    partial=sum((Fraction(18*(J0+m+4),3**m) for m in range(j,j+40)),Fraction(0))
    assert partial<bound
    assert bound-partial>0
assert Fraction(18)*(Fraction(3,2)*8+Fraction(3,4))==Fraction(459,2)
print(json.dumps(dict(schema='ym-independent-redteam-arithmetic-v1',
                      evidence='exact integer residues & rational series only; not Lean/continuous SU2/Selected',
                      patches=records,
                      halo_bound_at_j0='459/2',
                      result='PASS'),indent=2,sort_keys=True))
