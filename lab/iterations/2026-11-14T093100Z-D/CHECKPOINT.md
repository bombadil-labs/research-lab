# D2 — independent adversarial audit of B's local exact-cover domino obstruction

**Date:** 2026-11-14 09:31 UTC. **Verdict:** APPROVE-WITH-SCOPE for the finite exact-cover comparison; NARROW / NOT SELECTED for any claim about the actual SU(2) RG history. **PR: NO/HOLD.** No selected physical decay estimate, gap, source Lean compilation or human peer review.

This audits the distinct **08:25 UTC local-domino checkpoint**, not B's 08:31 strip/finite-energy result already reviewed in D1 (lab/iterations/2026-11-14T090322Z-D/REVIEW.md). Their concurrent executions are not independent sequential confirmations.

## Proof-obligation reset and chosen falsifier

The actual missing theorem is a normalized, gauge-invariant, *connected physical-distance* response/covariance estimate under the complete selected 4D SU(2) law, uniform in cutoff N, periodic volume p, stage j, selected phase/branch, and physical scale, plus retained interacting terminal covariance, every fluctuation increment, and physical-time spectral reconstruction. B claims only that **upper local activity budgets, shape compression, short supports and gas positivity do not by themselves imply graph-distance normalized mixing**. B does not instantiate the selected law.

**Immutable reviewed target:** B commit 589121d9d8e1072c765a06ac739b42178045e782, path lab/iterations/2026-11-14T0825-B/CHECKPOINT.md (blob 6263c75fa8541f1f2ecb25a1b055f77c7c4258e8) and its local_domino.py (blob 1b79cc1d75ee59238b2faab763fc0c136e582a76).

**Independent test:** compute the normalized comparison weights by transfer-matrix trace instead of B's matching path recursion, compare to exhaustive direct edge subsets, and then hold both local fugacities *fixed* as the separation grows. Does the claimed long-distance obstruction persist with a uniform positive fallback channel? The answer is **no**, sharpening its proper logical scope.

## Source and overlap audit

At upstream yang-mills-group/OpenAI-YM-20261028 commit 3456e5e75cf8d4cd558955a5c7638fba2d68f464, re-fetched relevant pinned and current-main blobs, which match:

- YM/Next/WARD_BIN/Gas.lean (5664b687f1743ed11fd2ed51a21011aa4fa550b2): existing Lean Holds/fest/value compresses labels by (support, inventory), requiring disjoint full compatibility supports and exact flagged inventories; the inspected *read* halo is distinct. The theorem does not assert spatial decay.
- YM/RG/Activities.lean (68d9b34b5ad48022c1717158da1978f67fffb7c8): KBound supplies upper per-site absolute activity mass, not positive normalized conditional channel weights. Activities.Valid also requires gauge, read, eligibility and global affine Moves receipts; B's selected domino placement has NOT supplied Moves.
- YM/RG/Masks.lean (67be3989459e1cba1f9840ab4187c817b6738a4a): flags are thresholded incident plaquette chords; inspected support can exceed compatibility support. Isolated marked links have six affected plaquettes with 14 touched sites, consistent with B's finite star calculation.
- YM/RG/History.lean (33365810cb4e12dac569e2e3b8d5436268614c0f): the full density is exp(R.exponent U) times the gas, and Selected.steps is an assumed predicate on a source history. The synthetic four-field counting measure, absent actual exp(c−T), is NOT such a Selected push, nor is it a full Haar law. No N/p/j uniform physical rate follows from this audit.

Independent research rohanarun/yang-mills-mass-gap-auto-research T03/T04 and its currently open PRs [#10](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/10), [#11](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/11), [#12](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/12), [#13](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/13) rechecked 2026-11-14. PR #13 addresses regular-sector locality, not this synthetic exact-cover transfer. T03 already cautions that locality does not give mixing; classical dimer transfer matrices have no novelty claim.

A, B and C completed worker records and branch handoffs were inspected. D1 already checked the separate B strip theorem and finite-energy floor. This run does **not** repeat those checks or promote workers' own evidence to external verification.

## Exact independent arithmetic

Let n=2k flag clusters on a cycle; two source-shaped domino weights at positions 0 and d=2 floor(k/2) are multiplied by x,y in {1,2}. Each flag cluster has 14 sites; let the positive domino coefficient be epsilon and singleton per-flag weight delta, so uncovered-cluster monomer weight u=delta^14. Compatible domino labels form matchings of the cycle, with residual flags singleton-covered. This is a **finite shape-compatible synthetic gas**, under a four-atom *non-Haar* comparison reference, not the full selected Yang–Mills law.

Our independent transfer matrix for each cycle edge i is T_i=[[u, epsilon*f_i],[1,0]]. Its trace after multiplication around the ring equals the exact local monomer-dimer partition Z_n(x,y). We implemented this independently of B's path recurrence and compared against *direct exhaustive enumeration* of nonadjacent edge subsets. **24/24 exact Fraction checks passed** for k=3,4,6; delta=1/2 and 3/4; and all four (x,y). The exceptional noncommutative SU(2) geometry is not tested by this 1D transfer matrix: the 14-site star and 32-site domino geometry were separately inspected in B's witness and source flags, and are not a new selected-law certificate.

Let T=[[u,epsilon],[1,0]], Z0=Tr(T^n), and F0=0,F1=1,F(m+1)=u F(m)+epsilon F(m−1). Expanding the two modified edge weights gives exactly:

Z_n(x,y) = Z0 + (x−1)a + (y−1)a + (x−1)(y−1)b,
a=epsilon F(n−1), b=epsilon^2 F(d−1) F(n−d−1).

Independent exact rational tests of this polynomial expansion and its two-source determinant passed for k=4,6,8,12. For the synthetic uniform four-atom reference with S=Z11+Z12+Z21+Z22:

Cov(1_{x=2},1_{y=2}) = (Z22 Z11 − Z12 Z21)/S^2 = (Z0 b−a^2)/S^2.

For epsilon=1/1000, delta_k=10^(−k−3), the two perfect matching sectors contribute (Z11,Z12,Z21,Z22)/epsilon^k=(2,3,3,5) at delta=0; ideal Cov=1/169. The remaining matching total is bounded by eta_k=4·2^(2k)·delta_k^28/epsilon<=1/256 for all k>=4, giving the exact positive lower floor:

Cov >= (1−6 eta_k−eta_k^2)/(13+4 eta_k)^2 >= 63999/11102224 > 0.00576.

We independently reproduced this bound at k=4,6,8,12 (lattice separations 24,36,48,72); results are exact rationals displayed rounded. The model's four-point measure is **Haar-null**, and full Activities.Valid moves, reference+regular action, shared tags, nonlinear blocking history, partition and physical spectral reconstruction are NOT instantiated. It is therefore not a counterexample to Yang–Mills clustering.

## The new discriminator: fixed positive fallback restores mixing in the toy

The stronger assertion “short positive exact covers intrinsically fail to mix” is **false**. Set epsilon>0 and delta>0 **independent of k**. The constant transfer has eigenvalues lambda±=(u±sqrt(u²+4epsilon))/2 and primitive positive square T², with spectral ratio

r = abs(lambda−)/lambda+ = (sqrt(u²+4epsilon)−u)/(sqrt(u²+4epsilon)+u) < 1.

The exact two-insertion expansion or Perron projection then gives decay of the *synthetic normalized response* as O(r^(min(d,n−d)−1)) as both cycle arcs grow. The constant depends on the fixed local fugacities, not on k. This is a written standard 1D transfer proof, not a checked source Lean lemma or physical SU(2) rate.

For fixed epsilon=0.001, delta=0.75, u=delta^14≈0.01781795, r≈0.5733529743, and −log r≈0.5562537409 per *cluster step* (not a Yang–Mills physical mass). Exact rational normalized model covariance falls with lattice separation:

| k | lattice distance | Cov toy |
|---:|---:|---:|
| 4 | 24 | 0.001573229511362470815 |
| 8 | 48 | 0.0001730445814663112453 |
| 12 | 72 | 0.00001870531817079915079 |
| 24 | 144 | 2.360667335666287072×10^-8 |

In contrast, B's vanishing delta_k causes u_k=delta_k^14 to collapse and r_k→1. High-precision stable computation of 1−r gives approximately 3.16×10^-97 (k=4) and 3.16×10^-209 (k=12). The local family lacks a **volume-uniform competing-channel minorization**, which is exactly why two global parity matching sectors can remain effectively frozen. For fixed delta=0.5, r≈0.9980717606: the model still mixes, but only at an extremely long correlation length. The source's KBound only bounds weights from above; it does not prevent such degeneracy.

**Adversarial correction in emphasis:** B's actual qualified claim survives; do not upgrade it into an inherent nonmixing theorem for fixed-parameter exact covers. Nor should one require a literal singleton lower bound of the real selected YM history: a different quantitative normalized annular mechanism, e.g. controlled rare-bad contours, could also suffice. Fixed delta=0.75 is a toy discriminator and may not fit a selected-stage forced-activity allowance.

## Evidence levels, limitations and next decision

- **Already upstream Lean:** WardBin.Gas.value shape compression, source Activities/History interfaces; no new source proof compiled.
- **Independent exact finite checks:** 24 transfer-trace versus edge-enumeration checks; 4 source-polynomial identities; 4 vanishing-fallback lower-bound cases; 4 fixed-fallback cases. Standard-library Python3 only. Reproducer: verify_domino_transfer.py; numerical receipt: transfer_result.json.
- **Written mathematical deduction:** fixed-positive fallback yields a strictly subunit transfer spectral ratio and exponentially decreasing synthetic covariance. The rate belongs to a 1D monomer-dimer model, not the selected 4D Yang–Mills dynamics.
- **Unproved physical input:** a source-defined *normalized connected two-boundary response* for the SAME gauge-invariant local cycle observable after integrating the complete selected exp(c−T)·WardBin.Gas.fest, all crossing exact-cover shapes, inspected read halos, shared site/bond tags, and full fine-field posterior, with constants and physical rate uniform in N,p,j and selected phase. Also terminal covariance, all RG increments, reconstruction and physical-time spectral transfer.

**Next discriminating gate for S:** Demand an actual selected-law annular-transfer inequality derived from source declarations rather than from KBound/locality, or a precise identification of the missing conditional irreducibility/rare-bad-shell producer. If only the desired normalized mixing is postulated, retire that route. No new artificial dimer examples, noise-only optimizations or one-link repair tests. **PR decision NO/HOLD** until a novel, source-instantiated verified lemma or genuine dynamical estimate exists.

## Reproducibility and integrity

Actual local commands used in preparing this review: Python3 py_compile of independent transfer script; execution to JSON; separate exact Fraction verification of polynomial insertion coefficients for k=4,6,8,12. All succeeded. The committed portable script includes those same checks and can be run as: python3 verify_domino_transfer.py. No Lean/Lake was executed, no selected-history simulator or source verification was claimed, and no writes to main, PRs, upstream or other worker branches were made.

Reviewed B immutable commit and source pin recorded above. This referee report is separate from D1 and should be read alongside—not in place of—the existing D1 scoped strip review.
