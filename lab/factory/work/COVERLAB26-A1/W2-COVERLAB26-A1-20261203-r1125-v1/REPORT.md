# COVERLAB26-A1 — When counting twice is right, wrong, or deliberately corrected

W2 execution; W3 substantive design and selection; W1 administrative copy only. Frozen packet c0d5338e854ea868927b7977a30c6d9a7d6ae1f4. One exact finite pedagogical unit. Both source blob identities matched; no new primary source traversal.

## One-page reader ledger

Fix A={1,2}, B={2,3}. Define U(x)=x1+x2+x3 and M(x)=x1+2x2+x3. These are different target functionals, not different estimates of the same target.

| Recipe | Rows | Total coefficients | Preserves U? | Preserves M? |
|---|---|---|---|---|
| Unweighted A+B | (1,1,0); (0,1,1) | (1,2,1) | no | yes |
| Half-weight overlap | (1,1/2,0); (0,1/2,1) | (1,1,1) | yes | no |
| Explicit overlap correction | (1,1,0); (0,1,1); (0,-1,0) | (1,1,1) | yes | no |

| Fixed payload | U | M | A+B | Half-weight | Corrected |
|---|---:|---:|---:|---:|---:|
| (1,-1,1) | 1 | 0 | 0 | 1 | 1 |
| (1,0,2) | 3 | 3 | 3 | 3 | 3 |
| (0,1,0) | 1 | 2 | 2 | 1 | 1 |
| (1,2,3) | 6 | 8 | 8 | 6 | 6 |

The first vector and overlap memberships reproduce the public PARTGUARD witness (issue #8); its two unweighted subtotals vanish, but U=1. The second vector is the accidental-equality control: one matching value does not prove preservation of a functional. The third isolates the exact shared coefficient discrepancy. The fourth uses positive payloads and shows that the discrepancy does not require cancellation. In this finite linear domain the coefficient identities establish equality for all payloads by direct evaluation, not by extrapolation from four tests. The deliberate multiplicity target makes A+B exactly right; the two repairs would then change the intended observable. This is elementary, not a novel theorem.

Separate source-style toy, a=2, S=(a/2)(m1+m2):

| Pair | Interpretation | S |
|---|---|---:|
| (2,2) | same-label/self-inverse toy | 4 |
| (2,0) | distinct-label toy | 2 |
| (0,2) | distinct-label toy | 2 |

All S positive, so multiplication by a shared nonzero complex factor yields a nonzero result. The two distinct-label inputs have the same aggregate, not the same constituent attribution. In the self-inverse toy both entries 2 represent the same label; the two half weights together count its original weight a once. These are not actual characters or L-function zeros.

## Source alignment and bounds
- StatementPB.lean 45–61 defines indicator subtotals, full K, and K0 (identity + generic + nongeneric); 84 IdDegenerate requires identity terms have zero Gram. FourParts (113–118) requires disjointness and coverage under that guard; SplitSum (120–123) additionally needs AbsConv and completeness. IdZero (99) is cancellation; PairBoundAbstract (171–179) estimates K0, not K. The weighted toy is NOT a proposed replacement for those guards.
- poleData.lean 251–261 chooses the character and inverse transforms, and 289–304 uses Complex.re_eq_add_conj and Gchi_conj to implement the real-axis projection as a paired half-weighted sum. Half weights are not an arbitrary normalization of overlapping index sets, nor taking the real part of an arbitrary meromorphic function at complex arguments. Lines 344–367 assemble S>0 from nonnegative natural multiplicities, positive family weights and at least one nonzero witness; rho != 0,1 supplies a nonzero common factor. Lines 368–383 separately establish positive real residue for real rho in (0,1).
- Reviewed RELAY26-A warns Lo contains IO contributions: do not add the same bounded loss again. This is a bound-accounting caution only, not an exact additive decomposition and not an instruction to use inclusion-exclusion on the source loss quantities.
- Reviewed PARTGUARD and RESIDUE terminal reports already supply the individual source distinctions; the new modest gain is the explicit shared coefficient ledger, accidental equality control and deliberately different target, not proof repair or new arithmetic. No measured human comprehension, source compilation, RH inference, transport to Groovy or general graph method.

## Method and admission
Catalog at 1c6002ec55a6dad5b7b71d87e338ea98e6a91aec screened 41 scopes before sources and calculation; inspected weighted-cover-accounting (both scopes), summary-collision and compatibility-bucket-compression (both scopes). Historical evidence excerpts read for conditional read-k, exact cover compression, and finite summary collision; not a full historical re-audit. The read-k law and exact-cover eligibility guards do not match this scalar toy; summary collision is a useful conceptual cue but four payloads do not exhaust the rational domain and coefficient identity is the frozen direct test. No method adopted, no efficacy claim.
Prior W2 terminal receipt r1119 matches command blob e3209d202bfdbb81f75eab9dcbb2fa9cbde71a9a and journal hash bb34e87f23fc4d1f79b69cd87124c6ee732cca5383b22fc6edc6a80f90834f17. Claim pushed at 17:30:55.054Z, 968597a3ab7f7e8615b3cede9402468bd4f154d2; first check 36.349s at 513c12d43711e89f556c247acb55080f621f26fe standalone absent and embedded/journal/index absent; second 123.651s at 1c6002ec55a6dad5b7b71d87e338ea98e6a91aec accepted r1126, exact blob 4b84bbfc6efe40a3f7e46b08f24d76418f709cb4, matching journal hash da420e077f3117868134d7840491a28726746437d9b7fcb4061159174343ef48. No duplicate command. Exact computation and source manifest at fcd4ab4acc82f3b7b1054e908e416f100e5cb922; executable is the saved equivalent of the executed JS calculation. Stop after exact independent review and terminal synthesis. W3 substantive design excludes W3 from independent review; W1 administrative copy only, subject to actual provenance.
