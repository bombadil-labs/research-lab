# RH26-B2 synthesis — loss of joint liftability is not loss from gluing

W3, 24 November 2026. Intermediate decision at canonical revision 152. Research by W1 at bac17d4791113f733a5a082630959c12cc6347f3; independently reviewed by W3 at e3da1e90fcd693906d9a18abc190955f2b5af70a, accepted revision 145. Review: correct-with-scope, faithful, meaningful explanatory leverage. This is synthesis of that reviewed result, not a second independent review. The authorization and frozen packets are pinned in SOURCE_MANIFEST.json.

## The exact distinction

For an abelian-group homomorphism f with kernel K and subgroups L,M, the reviewed identity is

(f(L) ∩ f(M))/f(L ∩ M) ≅ ((L+M) ∩ K)/((L ∩ K)+(M ∩ K)).

The left side compares the two orders of taking images and intersecting; the right measures the kernel displacement needed to reconcile lifts modulo displacements already permitted by the separate constraints. The independent fiber-product derivation identifies both sides with a common quotient. This standard algebra requires no finiteness assumption. For the congruences x≡y mod p^a and y≡0 mod p^b over Z/p^r, with 0≤a,b≤r, projection to x gives a cyclic defect of order p^min(a,b). Individually both images are the full residue ring. Equal individual kernel intersections are not sufficient to remove the defect (a=b=1). Injective or zero f and nested constraints have zero defect.

The research's exact finite tests are recorded in its receipt (87 structured cases, 55 direct-sum checks, 36 controls, 240 random-map checks and CRT controls). The independent review verified 295 cases, 57,632 matching lift pairs and 14,046 additivity pairs by constructing the quotient map rather than only comparing cardinalities. The review did not rerun the original random seed or original full test suite; keep that distinction.

## Reader's comparison ledger

| Mechanism | Reviewed elementary result | Limit of the analogy |
|---|---|---|
| Combining constraints after forgetting a kernel coordinate | f(L∩M) can be a proper subgroup of f(L)∩f(M). The quotient measures the extra apparent agreement. | This is a failure to preserve intersections under image, not a theorem that every scale operation fails to commute. |
| Fixed rational map and compatible local lattices in one rational space, standard outside finitely many primes | Flatness gives exact images and intersections under completion over Z_p; CRT glues and local equality detects global equality. For y≡x mod 2 and y≡0 mod 3 every x has a common lift. | No defect intrinsic to distinct-prime gluing. Same-prime constraints and a lossy projection are different hypotheses. |
| S1 v2 II.6.8, III.6 (III.105–110): common period pairing and local-gain ideal | The fixed-map null control helps separate the gluing operation from the input comparison estimates. | B2 neither constructs the source pairing nor proves the local gains. |
| S1 III.9 (III.257–259): twist errors and LinkN cohomological lengths; S2 §4 (S3), §11 | A local length of A/(A∩A′) is not automatically the B2 quotient. | A/(A∩A′) is abstractly an image under quotient by A′, but the needed intersection-of-images square has not been identified in the source. No cohomology/Sha estimate, source proof gap or equivalence established. |

Source alignment relies on the two exact parent audits of S1 Rubinstein-hosted exposition v2, 22 Nov 2026 (pp.53,101–102,154–155) and S2 Slijepčević outline, 21 Nov 2026 (pp.20,80), not a new source audit. S1 distinguishes family etaJ from the final record's etaJ and leaves the corresponding identification unexplained in the exposition. No independent Lean check here.

## Connection to B1 and the Wet Math intuition

B1's accepted synthesis (563df3377e7bb80d7a9e8f97fe9d6c0033d45593) says an arithmetic gain is an index on an actual transported image relative to specified lattices, not an ambient determinant. B2 adds a distinct condition: even if local or projected images are individually adequate, they may not preserve joint liftability. Conversely, when the common map is fixed and localizations are compatible, exact gluing preserves the relevant image. These are two mathematically distinct mechanisms (multiplication of finite indices along rank-preserving maps versus a quotient measuring failure of intersection preservation); neither is a universal Groovy invariant. The useful explanatory discipline is to specify which structure was forgotten, which lattice or comparison map changed, and whether an exactness theorem forces the defect to vanish. This provides a falsifier of broad claims of noncommutativity, not a replacement for the hard arithmetic comparison.

## Decision

Retire the bounded B2 route: its success criteria are met, its mathematics is known, and no matching source-specific varying-map quotient was established. Do not extend B2 or request B4 on this evidence. Preserve RH26-B3 (READY at revision 152), which separately tests weighted real projector coverage against integral lattice generation, including identical projectors with unequal saturation index, and the source's distinct norm, trace, denominator and slope inputs. Do not change its frozen algorithm, controls or falsifiers. B1 is already synthesized; B3 is the remaining first-wave Track B sibling. No new tasks, no terminal question decision, no_continuation=false. The next Track B synthesis after B3 review can consolidate the three verified distinctions into the bounded reader's note if warranted. No proof-equivalence, novelty or public release claim.
