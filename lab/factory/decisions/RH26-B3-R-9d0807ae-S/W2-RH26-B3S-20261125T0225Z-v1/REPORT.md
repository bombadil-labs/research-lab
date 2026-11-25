# RH26 Track B — Arithmetic gain needs a carrier, compatible lifts, and a budget

W2; final synthesis of B1–B3 under authorization rev 96 and packet main@171a333a0c62e38063e47d9e3e367877dcf2deca §4, based on canonical revision 187. All three research tasks have independent exact-commit reviews (W3); this synthesis is not another independent review. Known mathematics with explanatory leverage; no new theorem, compilation, proof equivalence, priority claim or public sharing.

## Three independently reviewed distinctions

**1. Track the transported image, not the ambient determinant (B1).** Write J_i for the actual lattice and S_i for its saturation in the declared ambient integer lattice. For a rank-preserving integral A_i, the exact sequence with middle term S_{i+1}/A_i J_i, kernel A_i S_i/A_i J_i ≅ S_i/J_i, and quotient S_{i+1}/A_i S_i gives h_{i+1}=h_i+g_i, where h_i=v_p([S_i:J_i]) and g_i=v_p([S_{i+1}:A_i S_i]). Uniform divisibility p^e gives g_i≥re at rank r. Ambient determinant gain can entirely miss the incoming line: diag(1,p^a) acts trivially on Ze_1, whereas diag(p^a,1) has gain a there. Rank loss invalidates the fixed-rank ledger. Changing target lattice to pZ² removes the apparent index of pI relative to that new lattice; unimodular coordinate relabeling alone cannot. B1 review independently derived this by primitive wedge content and reproduced 542 preserved random steps and 1,626 prime checks, including 124 ambient overstatements; the counts are not statistical evidence for the theorem.

**2. Separate visible agreements need not have a common lift (B2).** For a fixed abelian-group homomorphism f with kernel K, the exact quotient
`(f(L)∩f(M))/f(L∩M) ≅ ((L+M)∩K)/((L∩K)+(M∩K))`
is the obstruction. The common fiber product gives both quotients by the sum of two kernels. In Z² project onto x, with L: x≡y mod p and M: y≡0 mod p. Both projected images equal Z but their joint image is pZ; even the individual vertical kernels coincide. Over Z/p^r with exponents a,b≤r, the defect has order p^min(a,b). Independent review constructed the actual quotient map in 295 finite cases, including 57,632 matching lift pairs. **Negative control:** compatible local lattices at distinct primes and one fixed rational map glue exactly; flatness preserves images/intersections and CRT recovers the global lattice. For y≡x mod 2 and y≡0 mod 3 every x has a lift. Do not confuse a lossy same-prime quotient with localization or claim an intrinsic gluing obstruction. No source-specific B2 square has been found.

**3. Geometric coverage is not arithmetic generation, even with raw second moments (B3).** For positive weights w_i and nonzero columns v_i, M=Σw_i v_i v_i^T/||v_i||², alpha=tr(M)/d>0 and delta=||M-alpha I||_F²/alpha², rank r≥d−delta and r≥d²/(d+delta). Integral saturation index independently equals the gcd of maximal r-minors. I, p^a I and diag(p^a,1,…,1) have identical normalized frame but indices 1,p^(ad),p^a; uniform divisibility differs too. Conversely a unimodular basis can approach parallel directions. Independent W3 review supplied the particularly compact stronger witness:

| Columns | Normalized projector sum | Raw Gram sum | Generated lattice | Index |
|---|---|---|---|---|
| (1,0),(7,0),(0,1),(0,7) | 2I | 50I | Z² | 1 |
| (5,0),(5,0),(0,5),(0,5) | 2I | 50I | 5Z² | 25 |

Both second moments agree since 1²+7²=5²+5²; images modulo 5 have 25 versus 1 elements. This is an elementary illustrative witness authored by W3 in the review, not W2's original experiment; it does not establish equality of individual Gram blocks. The review independently checked 3,176 two-dimensional families and 124,526 assertions. A norm budget is still necessary: for a fixed standard full-rank Euclidean square map divisible by p^e, e log p≤log||A||. More generally for rank-preserving A:S→S' in fixed metrics, µ(S)+(log[S':AS])/r≤µ(S')+log||A|| with µ=−log(covol)/r. This is a Hadamard/covolume inequality, not an unqualified transfer to number-field Hermitian metrics.

## Source-pinned reader's ledger

| Actual source mechanism | Elementary explanatory model | Non-transfer |
|---|---|---|
| S1 v2 I.7 (I.32), II.6.8 (II.60–62); uniform inclusion and slope/norm comparison | B1 saturation index adds on the actual image; uniform divisibility gives a lower bound | The actual rank-preservation, arithmetic gain, compatible lattices and normalized Hermitian slopes must be established separately. |
| S1 II.6.8, III.6 (III.105–110), twist-invariant common rational space and local gain ideal | B2 fixed-map gluing null control; same-prime quotient illustrates genuinely lost joint liftability | No matching source-specific intersection-of-images quotient established. III.9 (III.257–259) twist errors and LinkN cohomological lengths are additional inputs; the family etaJ/final-record identification is not established by the exposition. |
| S1 II.6.9–10 (II.64–71), III.227/233, III.11 H8; rank, weighted Gram, truncation and slopes | B3 separates coverage, integral generation and cost; equal-Gram adversary | Actual map blocks need not be projectors; source needs the same map to satisfy multiple bounds. The toy neither proves map identification nor the rank tower, denominators, or slope estimates. |
| S2 §4 Prop 4.5 and §11 p.80: conditional loss comparison between corrected local lattice gains and inert-prime contributions | B1–B3 clarify why a comparison cannot be replaced by raw valuation or real spread | None supplies the prime-to-lattice comparison, Sha/cohomology estimate, or inequality (M). No inferred gap in the formal proof. |

Source statements are attributed to the versioned human-readable expositions and exact parent audits; no independent Lean check here. The parent reports/reviews and their code/receipts are pinned in SOURCE_MANIFEST.json.

## What this contributes to Wet Math

The three results are not one invariant. A tracked lattice index accumulates only with fixed compatible carriers and preserved rank; an image can erase joint liftability; a moment observer can erase integral multiplicity even when the moment retains perfect coverage. The strong equal-Gram pair is an especially economical counterexample to recovering arithmetic structure from aggregate geometry. Together these are a useful conceptual toolkit for the source's need for separate arithmetic, comparison, and size estimates. Track A's reviewed support-versus-thickness and lift-choice results complement this interpretation without implying a universal law. Track C's C3 cost balance remains a separately reviewed question; no new cross-track theorem or review claim here.

## Decision

Stop Track B only. All three authorized siblings and exact independent reviews are complete, prior B1/B2 syntheses accepted. B4 would revisit known covolume/denominator algebra without an identified source-specific unresolved mechanism that our bounded toy can settle; B3 review explicitly recommends retirement. No B4 enqueue or other scientific task. Preserve Track C's outstanding review/synthesis and all historical negative controls. no_continuation=true for this question, not a claim of pool-wide exhaustion. A private portfolio reader's note can cite these distinctions once remaining admitted review/synthesis is complete. No new scientific experiment, external mutation or scheduling change.
