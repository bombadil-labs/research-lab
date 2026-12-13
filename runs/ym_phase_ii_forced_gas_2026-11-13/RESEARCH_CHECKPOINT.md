# Phase II Yang–Mills-first forced-gas normalization: one-time adversarial checkpoint

**Research date:** Friday, 2026-11-13 (Eastern US). **Status:** source-matched algebraic reduction and a precisely delimited negative example; no physical correlation estimate, selected-history theorem, or mass-gap result. **Remote repositories:** read-only; no writes.

## 0. Explicit research reset and scope

**Missing obligation.** The actual selected SU(2) RG representation has positive full pushed vacuum density
\(v_m(U)=\exp(c_m-T_m(U))G_m(U)\), where \(T_m\) is reference-plus-regular action and \(G_m\) is the signed *exact-cover* forced gas. The missing theorem is a **relative/normalized bad-field response estimate**, ideally for gauge-invariant physical observables, uniform in volume, cutoff, flag configurations as appropriate, and quantitatively compatible with the RG scale and physical distance. \(KBound\) only bounds **absolute** coefficient sums.

**Source-matched versus analogy.** Exact identities involving `Activities.gas`, `outsideGas`, `KBound`, and the selected density are source-facing algebra, conditional on their stated hypotheses. A finite signed exact-cover countermodel using flags of actual SU(2) center-link configurations is not a complete `Activities.Valid` instance or a `History.Selected` SU(2) history. Probability calculations using an abstract binary occupancy law are toy evidence only. No CA/Groovy investigation was needed (>95% effort on YM definitions and their combinatorics).

**Prevent duplicate work.** Read the overnight 05:07–08:00 ledgers, Phase-II kickoff, and research repo's `2026-11-11-T03-conditional-normalization` and `T03-connected-source-bridge` audits. Existing research already flags absolute-to-relative normalization as invalid and terminal covariance as missing. Current open research PRs #10–#13 pursue curvature and regular-sector spatial tails, not the signed exact-cover cavity normalization targeted here.

**Bounded tests:** (1) check whether unforced deletion theorems apply to the forced exact-cover gas; (2) derive an exact *marked* cavity deletion identity using the actual `outsideGas` interface; (3) test signed and nonnegative exact-cover weights against actual four-dimensional SU(2) center-link flags over growing separation, and (4) check normalized *annealed* cancellation on a deliberately labeled toy binary occupancy law.

## 1. Pinned source definitions and dependencies

Pin: [`yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464`](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464). The current default-branch **blob hashes** were compared for `Activities`, `Gas`, `LogAction`, `Collar`, and `History` and matched their pinned blobs. This is *not* a claim of whole-repository HEAD equality.

| Source | Pin blob SHA | Source obligation |
| --- | --- | --- |
| [`YM/RG/Activities.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean) | `68d9b34b5ad48022c1717158da1978f67fffb7c8` | `ForcedAddress.eligible`, `ForcedFamily.permit`, `KBound`, `admissible`, `gas`; disjoint **supports** and exact inventory coverage |
| [`YM/RG/ActivityBounds.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/ActivityBounds.lean) | `5ae8ed3e4305e728a92c7868354af82e6ef37ce5` | `K_total` gives summable `b_i` and `gasSeries` gives absolute countable-family convergence |
| [`YM/RG/Masks.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Masks.lean) | `67be3989459e1cba1f9840ab4187c817b6738a4a` | Strict plaquette-chord flags; `inspected` halo for full flag reads |
| [`YM/RG/History.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean) | `33365810cb4e12dac569e2e3b8d5436268614c0f` | `Rep.eval=exp(Rep.exponent)*Activities.gas`; `Selected` transfer and lawful budget only |
| [`YM/Planned/ATOM_FORCED_ESTIMATE/Outside.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Planned/ATOM_FORCED_ESTIMATE/Outside.lean) | `aa355a76fb6e2ad1022858fc6a8e9d641b216c3e` | `ExteriorOK`, `outsideTerm`, `outsideGas` retain exact cover of flags outside excluded support |
| [`YM/Planned/ATOM_FORCED_ESTIMATE/Vacuum.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Planned/ATOM_FORCED_ESTIMATE/Vacuum.lean) | `07eb50113576f85d33319a177b01171d08e8f7e8` | `Book.Cavity(R)` explicitly **additional** unmarked source-compatibility hypothesis, not implied by `History.Selected` |
| [`YM/SectorNext/VACUUM_NORMALIZATION/Gas.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/VACUUM_NORMALIZATION/Gas.lean) | `d4a8afb2d009284d81eb9fa0b91e69fce0c9da6e` | `stock_deletion`, `shelf`, `catalog`, `omitted` concern **unforced** optional family/empty term and a nonnegative majorant |
| [`YM/SectorNext/VACUUM_NORMALIZATION/Deletion.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/VACUUM_NORMALIZATION/Deletion.lean) | `a21a4d075f2bd6fbe307ef3e6fc0ecaa472e8ea0` | Additional `Receipt`/`Deletion` assumptions imply a genuine real log for that ordinary gas |
| [`YM/AnalyticNext/CONNECTED_LOG_IDENTITY/LogAction.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/AnalyticNext/CONNECTED_LOG_IDENTITY/LogAction.lean) | `e353ca4d2cd5283501b593d0457dd3f46c579d96` | `output_eq` corrects omitted unforced log terms in the **full density**; not a spatial mixing theorem |
| [`YM/SectorNext/LARGE_FIELD_REMAINDERS/Collar.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/LARGE_FIELD_REMAINDERS/Collar.lean) | `6a0880bed8fdf700f4c4c765c19e4b039e7f7760` | Annular/local chart estimates with explicitly conditioned hypotheses, not a normalized forced-gas cavity lower bound |
| [`YM/SectorNext/VACUUM_NORMALIZATION/Relative.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/VACUUM_NORMALIZATION/Relative.lean) | `bdcb7c5d7a71e56fbe8536b416bb14bbb0c9748f` | Explicit warning: cannot transport integrated bound through configuration-dependent denominator without proof |
| [`YM/SectorNext/VACUUM_NORMALIZATION/Composition.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/VACUUM_NORMALIZATION/Composition.lean) | `83b8bf92e49286eb706a78fba6804bf16cf75ef3` | Scalar normalization is a telescoping *full interacting integral*, not free to tune |

The original requested `YM/Extra/VACUUM_NORMALIZATION/Gas.lean`, `YM/Extra/CONNECTED_LOG_IDENTITY/LogAction.lean`, `YM/Extra/LARGE_FIELD_REMAINDERS/Collar.lean` returned 404; the source-index lookup above located their real paths. This was material: matching names from other proof systems does not establish hypotheses for `RG.Activities.gas`.

## 2. A source-matched exact **marked** deletion identity

Fix finite side \(n\), arbitrary gauge \(G\), `Activities A`, a budget point \(p\), and configuration \(U\). Let \(F=\mathrm{flags}_{p.threshold}(U)\). Each forced label \(i\) has *fixed* support \(S_i\) and nonempty inventory \(I_i\subseteq S_i\). Let

\[
O_i(U):=\operatorname{outsideGas}(A,p,S_i,U).
\]

This is exactly the source's external gas that sums families with supports disjoint from \(S_i\) and inventories covering \(F\setminus S_i\). Subject to `ForcedFamily.permit` and `KBound`, the proposed identity is

\[
\boxed{\quad\sum_{i:\,x\in I_i}K_i(U)\,O_i(U)
=\mathbf1_{\{x\in F\}}\,G(U).\quad}\tag{MD}
\]

**Proof sketch, not a Lean check:** When \(x\notin F\), any \(i\) with \(x\in I_i\) and nonzero \(K_i\) would violate `eligible`, so every summand vanishes. When \(x\in F\), any nonzero exact-cover term has *exactly one* selected label whose inventory contains \(x\), since inventories cover \(F\) and supports are pairwise disjoint. Delete that distinguished label: the remaining supports avoid \(S_i\) and their inventories cover precisely \(F\setminus S_i\). Conversely, insert any external family into a nonzero \(K_i\) with eligible support; the full cover is admissible. The algebraic product weights agree. Rearrangement is justified by `K_total`'s summable nonnegative majorants and `gasSeries`'s absolutely convergent family expansion. This is standard exact-cover marking combinatorics, applied to the exact upstream `Outside` interface; it carries **no novelty claim**. The current `Outside.lean` declares the exterior gas but no matching exported equation was located in the inspected files. Formal verification is still open.

If \(G(U)>0\), define a **signed** normalized marked weight \(W_i(U)=K_i(U)O_i(U)/G(U)\). Then \(\sum_{i:x\in I_i}W_i(U)=\mathbf1_{x\in F}\). It is a signed partition, not a probability distribution. The total variation \(\sum_{i:x\in I_i}|W_i(U)|\) is not bounded by 1 when `K` coefficients are signed.

## 3. An annealed denominator cancellation and precise missing hypothesis

Assume a selected SU(2) history yields strictly positive finite-volume coarse density \(v(U)=e^{c-T(U)}G(U)\) and partition \(Z=\int v\,d\mu>0\), with \(\mu\) product probability Haar. Define \(\nu(dU)=v(U)\,d\mu(U)/Z\). At each finite volume, under the above absolute summability and basic integrability,

\[
\boxed{\quad\mathbb E_\nu |W_i|
=\frac1Z\int e^{c-T(U)}|K_i(U)O_i(U)|\,d\mu(U).\quad}\tag{AC}
\]

The inverse \(G(U)\), fatal for *pointwise* relative bounds, has **canceled exactly** under the correct full normalized law. This is basic change-of-measure algebra, not a new dynamical estimate. The remaining integral may nevertheless be extremely large relative to \(Z\).

To make it quantitative define the **relative integrated cavity multiplier**

\[
\mathcal R_i:=\frac1Z\int e^{c-T(U)}\,|O_i(U)|\,
\mathbf1_{\{\mathrm{eligible}_i(U)\}}\,d\mu(U).
\]

If a history/source provides an explicit, volume/cutoff-uniform estimate

\[
\boxed{\quad\mathcal R_i\le C_m\exp\{\tau_m q_i\},\qquad
q_i=\mathrm{coverNumber}_{B_m}(S_i),\quad 0\le\tau_m<\sigma_m,\quad}\tag{CAV}
\]

then `KBound` and (AC) immediately give the **annealed long-address tail**

\[
\mathbb E_\nu\!\sum_{\substack{i:x\in I_i\\q_i\ge q}}|W_i|
\le C_m w_m\,e^{-(\sigma_m-\tau_m)q}.
\tag{TAIL}
\]

For distant endpoint region \(D\) with \(\mathrm{dist}(x,D)\ge R\), require also \(S_i\cap D\ne\emptyset\). Connected-cover geometry forces \(q_i\) to grow at least linearly with \(R/(B_m+1)\), with the exact torus geometry constants to be established by the source's cover lemmas. The estimate is independent of volume and cutoff **at fixed stage** only if \(C_m\) and the stated \(w_m,\sigma_m,\tau_m,B_m\) have that scope. To reach a physical limit requires explicit uniform physical rates and control of all short address/retained covariance terms.

**Proof of (TAIL):** `permit` implies \(|K_i|\le b_i\mathbf1_{eligible_i}\). Hence (AC) \(\le b_i\mathcal R_i\le C_m b_i e^{\tau_m q_i}\). Sum over \(i:x\in I_i\subseteq S_i\), use `KBound` \(\sum_{i:x\in S_i} b_i e^{\sigma_m q_i}\le w_m\), and factor \(e^{-(\sigma_m-\tau_m)q}\). All sums are of nonnegative terms. No physical correlation estimate is inferred.

**Precise missing Yang–Mills input:** There is no found source theorem giving (CAV) for the actual selected signed forced-gas *exterior* against the full normalized reference-plus-regular law. Even `Book.Cavity` is an extra source compatibility declaration, and `Gas.omitted` concerns a different, unforced gas after its own `Sufficient` assumptions. It would be circular to treat either as proving (CAV). A weaker probability-tail estimate for \(\mathcal R_i\) might also suffice after summation, but it must be checked at the correct integrated normalization.

## 4. Exact negative finite controls (genuine center-link flags, not a history)

In the reproducibility script, on a four-dimensional torus of side \(N=12(k+5)\), put \(-I\) on \(k\) parallel well-separated oriented links; all others carry \(+I\). The actual plaquette-center SU(2) curvature gives **six bad plaquettes and fourteen flagged sites per link**, with mutually disjoint connected 14-site stars. Put one eligible forced label of weight \(s=10^{-6}\), inventory and support equal to each star. Add one eligible bridge label whose *inventory* is the union of all stars but whose **support** includes the intervening connector path, with signed weight \(\theta s^k\). Both types obey the original exact-support/inventory distinction; bridge support is connected. This finite fixture verifies its flag sets by exact plaquette parity, not approximate numerical SU(2) integration.

For the two endpoint defective links toggled while the middle \(k-2\) remain flagged:

\[
G_{00}=s^{k-2},\qquad G_{10}=G_{01}=s^{k-1},\qquad
G_{11}=s^k(1+\theta),
\]
\[
\boxed{\quad \frac{G_{11}G_{00}}{G_{10}G_{01}}=1+\theta \quad}
\]

for all tested separations and positive \(G_{ij}\). The script tests \(k=2,3,4,6,8,12,20\) (endpoints up to distance 75), and \(\theta\in\{1,-1/2,-99/100\}\). Ratios remain \(2\), \(1/2\), \(1/100\). The last case gives signed marked total variation \((1+|\theta|)/(1+\theta)=199\). All combinations satisfy the *conservative illustrative weighted* per-site activity upper bound \(<6.67\cdot10^{-5}\), far below a cap \(w=0.01\) at support exponent \(\sigma=0.3\). The weighted bound uses `coverNumber_B(S)≤|S|` for each connected support. The weights decay exponentially faster than the cost for the chosen geometry, yet the relative logarithmic cross-ratio remains \(O(1)\).

An ordinary unforced gas with **all** its activities zero has \(\mathrm{fumes}=1\) and satisfies the unforced omission identity with \(l=0\); our forced ratio remains nontrivial. This illustrates why a valid unforced deletion theorem does not automatically furnish a forced cavity estimate.

**Scope caveat:** We did **not** construct the infinite translation/reflection `Moves` permutations, all-configuration `ForcedFamily`, full `PathData.Bounds`, `Book.Cavity`, or `History.Selected` for this fixture. Nor did we derive these coefficients from the nonlinear actual RG push. In particular, this is **not a counterexample to the selected Yang–Mills measure** or to any stronger source theorem. It is an exact, SU(2)-flag-realizable **countermodel to the unsupported deduction from flag geometry plus absolute activities alone**.

### Why the annealed route survives the control

Give each subset \(S\subseteq\{1,\ldots,k\}\) abstract counting measure and weight \(G(S)\) from the same finite coefficients; this defines a separate, toy binary law, not Haar SU(2). Its normalization is \(Z_{toy}=(1+s)^k+\theta s^k\). The flagged-middle event has probability
\[
P_{toy}(\text{all middle flagged})=
\frac{s^{k-2}(1+s)^2+\theta s^k}{(1+s)^k+\theta s^k},
\]
which becomes tiny even as the conditional endpoint ratio remains fixed. Its *annealed absolute bridge contribution* is exactly \(|\theta|s^k/Z_{toy}\). Thus the bad pointwise ratio is not by itself evidence against probability-weighted clustering; neither is this toy's annealed decay proof for the selected YM law.

## 5. Decision, priorities and reproducibility

**Positive:** a source-matched written `outsideGas` marked-deletion identity (MD) and its exact normalized-law denominator cancellation (AC), yielding the explicit *conditional* long-address estimate (TAIL) under the genuinely missing (CAV) hypothesis. These improve **problem formulation**, not physical decay.

**Negative:** the unforced `Gas.omitted`/`Deletion` smallness machinery does **not** automatically prove (CAV) for the fully forced signed exact-cover gas. A realizable flag arrangement shows why tiny absolute coefficients, good source geometry, and even positive full gas on tested backgrounds permit constant relative cross response. Signed coefficients can increase normalized cavity total variation arbitrarily as cancellation grows.

**Most discriminating next gate:** Ask a future worker to derive (CAV) or an integrated alternative from `StepData.push`, the actual full history normalizations, and any genuinely applicable `Book.Cavity` producer, *without dividing an absolute estimate by an unpriced tiny gas*. Test whether its constants survive stage schedule and whether it has the support needed for gauge-invariant retained observable covariance. A separate bounded formalization task could establish (MD) in Lean under `KBound` and `ForcedFamily.permit`. This would be a valid local theorem but should not be presented as a physical Yang–Mills breakthrough or a novelty claim.

**Reproduction (local only):**

```sh
python3 check_relative_cavity.py
python3 -m py_compile check_relative_cavity.py
```

The first command executes 21 geometric/exact-cover controls, exhaustive binary-configurations up to \(k=8\), exact rational signed activity arithmetic, marked-deletion checks, and abstract normalized binary-law sums. The script writes `verification.json`. It does not compile Lean or sample a YM law. All findings are subject to independent mathematical/source review before any PR.
