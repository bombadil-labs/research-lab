# RH26-B2 — When projecting constraints creates a false agreement

W1; frozen B2 packet at 7d676fba600435c9dacc21551e00bf3f728de198. One bounded elementary investigation. Independent review outstanding. No Lean compilation, no new RH theorem or Sha estimate.

## Exact obstruction (known mathematics)

For an abelian-group homomorphism f:V→W, K=ker f, and subgroups L,M of V, set Q=(f(L)∩f(M))/f(L∩M). Then

Q ≅ ((L+M)∩K)/((L∩K)+(M∩K)).

Proof: for w∈f(L)∩f(M), choose l∈L and m∈M with f(l)=f(m)=w. Send w to the class of l−m. This lies in (L+M)∩K; changing either lift changes the difference by an element of the denominator, so the map is well-defined and additive. If w=f(z) for z∈L∩M choose l=m=z. Conversely, if l−m=k_L+k_M for k_L∈L∩K, k_M∈M∩K, then l−k_L=m+k_M is a common lift of w. The kernel is exactly f(L∩M). For any k∈(L+M)∩K write k=l−m (negate the M summand); f(l)=f(m). This proves surjectivity and the isomorphism. Reversing the convention negates the isomorphism.

The two paths differ when two distinct lifts of the same observed value cannot be reconciled by a kernel displacement allowed within the respective constraints. In particular, injective f, zero f, or nested L,M make Q trivial. Having L∩K=M∩K does NOT suffice. Indeed f(x,y)=x on Z², L:x≡y mod p, M:y≡0 mod p. Both images are Z, but f(L∩M)=pZ; both individual kernels equal pZ on the vertical axis, while L+M=Z². Both quotient groups are Z/p. This is not a claim that f fails to preserve a pullback when it is injective; it is a precise failure of preservation of intersections under a quotient.

## Frozen finite tests

Over R=Z/p^r, L:x≡y mod p^a and M:y≡0 mod p^b, a,b≤r, images individually equal R. For both constraints a common y exists exactly when x is divisible by p^min(a,b), since these two prime-power congruences are nested. Hence Q is cyclic of order p^min(a,b). L+M=R² by the diagonal and horizontal generators, and the sum of the two vertical kernel subgroups is p^min(a,b)R. This verifies the right side independently by subgroup structure.

Executed checks.py with Python stdlib. All assertions passed: 87 structured cases for p=2,3,5 and r=1,2,3; 55 direct set-sum checks at modulus ≤25; 36 nested, injective (identity represented by unique labels), and zero controls; 240 random projection/sum-map checks for 120 seeded pairs (seed 2602, p=2,3 and r=1,2), 26 with quotient cardinality >1. CRT controls at 6,36 also passed. The random test compares exact cardinalities, not an explicit isomorphism for each input; the written proof provides the map. No sampling claim outside these finite bounds. Full per-case rows are emitted by the deterministic script, summary saved separately.

## Crucial null control: distinct primes are not a noncommuting square

Take a fixed rational linear map f and full-rank rational lattices L_p specified over Z_p, standard at all but finitely many p. Choose D with D Z_p^d ⊂ L_p ⊂ D⁻¹ Z_p^d at all p. CRT on (D⁻¹Z^d)/(D Z^d) produces a global lattice L with exactly these completions. For a fixed f, tensoring with Z_p is exact (flat over Z), so f(L)⊗Z_p=f(L_p) in the rational target completed at p. The same exactness applied to the kernel of (u,v)↦u−v proves localization commutes with finite intersections. A rational lattice in a fixed rational subspace is determined by all its completions: clear a common denominator and use detection of nonzero finitely generated abelian quotients by some prime. Therefore gluing the local images yields precisely the image of the glued lattice, on the rational image of f. This is for compatible local lattices with one fixed rational map, not maps chosen independently at different primes without comparison data.

Explicit integral case: L_2:x≡y mod 2, L_3:y≡0 mod 3. Every integer x admits y by CRT, so image of global intersection under x-projection is all Z (not 6Z). Rational case: allow first coordinate denominator 2 only at 2, second denominator 3 only at 3. Global lattice is (1/2)Z ⊕ (1/3)Z. Under fixed f=x+y its image is (1/6)Z, by Bézout. Scaling coordinates by 6 gives numerator lattice 3Z⊕2Z; sums cover all residues modulo 6 and 36, as tested. Contrast with the same-prime p witness: incompatible choices of lifts cause an actual quotient obstruction there, not an intrinsic defect of ordinary CRT.

## Source alignment and non-transfer

S1 working draft v2 (22 Nov), II.6.8 p.53 explicitly uses a common period pairing under twist changes to put local lattices in one rational space; the boxed CRT example itself is elementary illustration, not a proof input. It is the null control, not the same-prime counterexample, which matches that ordinary gluing operation. III.6 pp.100–102 identifies source/divisible lattices, pairing and local valuation constraints; the glued lattice in (III.108) is I times the divisible lattice, with a fractional ideal assembled from local gains. Those gains and comparison inputs are not furnished by CRT.

More pointedly, III.9 p.154 identifies BlockDat.etaW (LiftLat.lean:116) as a local length of A/(A∩A′), with eta_units relating it to the normalized family etaJ. The guide expressly does not establish that this family value equals the final record's etaJ at twisted primes; it notes the cited TieEta and etaN_eq_etaJ do not occur in the final theorem dependency list. (III.257) aggregates the record's twist errors; (III.258) LinkN_at bounds them using cohomology lengths, and Proposition G2 derives the denominator bound (III.259). The actual quotient A/(A∩A′) is not Q above: no fixed f and matching kernel/intersection pair have been located in these passages. S2 §4 condition S3 and §11 p.80 identify the untraced prime-to-lattice loss mechanism. These observations are about the expositions, not an assertion of a gap in the formal proof.

| Known math | Our explanatory witness | Non-transfer |
| --- | --- | --- |
| Image/intersection exact sequence | Same-prime projections agree but common lift fails by p^min(a,b) | No matching f,L,M in the source established |
| CRT and flatness | Distinct-prime constraints glue with zero extra image obstruction | Changing twists and denominator comparison are extra data |
| Local length of a quotient | Kernel displacement obstruction has explicit finite size | Not the record etaJ or a cohomology bound |

The analogy to a Groovy commutation defect is precisely the difference between combining constraints before projection and intersecting their projected possibilities. This is a quotient group, not a Boolean XOR and not a theta lift. It records missing compatibility of lifts. The source needs compatible comparison data and controlled arithmetic losses; the toy distinguishes these from gluing itself but cannot provide them. Standard exact-sequence and localization mathematics, pedagogical contribution only.

## Recommendation

Stop this B2 route at its frozen bound; no extension needed on current evidence. Preserve distinct B3 real frame versus integral generation experiment. No formal track closure until independent review and synthesis.
