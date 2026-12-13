# Phase II, T03-B — Does the actual selected SU(2) law control the forced cavity multiplier?

**Research date:** 2026-11-13, Eastern US. **Run scope:** one deep, read-only investigation in the current conversation. **Primary outcome:** two conditional source-matched inequalities, an explicit finite-volume fallback bound, and an exact adversarial control showing why a *per-address* cavity estimate is probably the wrong hypothesis. **No physical correlation decay or mass-gap theorem.** No remote writes.

## 0. Mandatory reset and previous work

**Exact missing obligation.** For an actual selected Yang–Mills history and its represented positive level-`m` density

\[
 v(U)=e^{c-T(U)}G(U),\quad
 T=\texttt{path.inChannels}+\texttt{activities.additive},\quad
 G=\texttt{Activities.gas},
\]

control *normalized* effects of the signed exact-cover forced gas. The immediate target from the previous red-team checkpoint was an exterior cavity multiplier

\[
 \mathcal R_i = Z^{-1}\int e^{c-T(U)}|O_i(U)|\mathbf1_{\mathrm{eligible}_i(U)}\,d\mu(U),
 \qquad O_i=\texttt{Planned.Forced.outsideGas}(S_i,U),
\]

and a conjectural bound `R_i <= C_m exp(tau_m q_i)` with `tau_m < sigma_m`, `q_i=coverNumber_{B_m}(S_i)`. This is a *hypothesis*, not a prior source theorem. The actual physics target remains a cutoff/volume/scale-uniform gauge-invariant spatial covariance, including retained terminal covariance.

**Prior checkpoints inspected directly:** `/mnt/data/ym_phase_ii_forced_gas_2026-11-13/RESEARCH_CHECKPOINT.md`, `PROOF_TARGET.md`, earlier finite-energy `ym_night_2026-11-13_0333/RESEARCH.md`, overnight 07:00 interface and 08:00 locality notes, and research repository T03/T04 state. Existing work already established a written marked exact-cover deletion identity, its change-of-measure cancellation, and signed exact-cover countermodels. We did not rebrand them as new. No Groovy/CA work was warranted: >90% on actual YM source, source-induced proofs, and tests.

**Bounded falsification tests selected:**
1. Can the actual `StepData.push` output and `History.Selected` *force* an upper bound on the integrated cavity multiplier, rather than merely its positive denominator identity?
2. Does any plausible per-label bound imply an independently testable statement about the actual normalized flag density?
3. Can the required per-label `R_i` grow even while the *weighted* normalized contribution decays and the output is well-mixed in a source-shaped finite model?
4. Is the best explicit unconditional selected-law upper bound cutoff/volume uniform, or does it contain a volume catastrophe?

## 1. Source pins and exact definitions

Historical upstream pin: [`yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464`](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464). The default GitHub connector returned the following **blob SHA matches** between pinned and current default branch for the source files rechecked this run; this is *not* a whole-repository HEAD claim.

| Source | Blob SHA | Key declarations |
|---|---|---|
| [YM/RG/Activities.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean) | `68d9b34b5ad48022c1717158da1978f67fffb7c8` | `ForcedAddress.eligible`, `ForcedFamily.permit`, `KBound`, `admissible`, `gas`, `gas_one` |
| [YM/RG/ActivityBounds.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/ActivityBounds.lean) | `5ae8ed3e4305e728a92c7868354af82e6ef37ce5` | `K_total`, `gasSeries`, `E_total`, `ESeries` |
| [YM/RG/History.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean) | `33365810cb4e12dac569e2e3b8d5436268614c0f` | `Rep.eval`, `Conv`, `Selected.steps`, stage `forcedAllowance` |
| [YM/RG/Block.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean) | `b5b53828c5fb3fe94e1a69a4b0a24625371290ad` | `likelihood`, `chosen`, `noise`, `density`, `push`, one-link conditional kernel |
| [YM/RG/PathActions.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/PathActions.lean) | `da99ef6eb9a0467e319ea476f6893d64c7b140de` | `Bounds`, `Clip`, `ell`, `atomSeries`, `principal`, `inChannels` |
| [YM/RG/Masks.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Masks.lean) | `67be3989459e1cba1f9840ab4187c817b6738a4a` | `flags`, `inspected`, `UsesFinal`, `p.mass` |
| [YM/Planned/ATOM_FORCED_ESTIMATE/Outside.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Planned/ATOM_FORCED_ESTIMATE/Outside.lean) | `aa355a76fb6e2ad1022858fc6a8e9d641b216c3e` | `ExteriorOK`, `outsideTerm`, `outsideGas` |
| [YM/Push/LOCAL_SPLITTING/Merge.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Push/LOCAL_SPLITTING/Merge.lean) | `2a04de2adba8824b3e2f0b4c4e2079f29ce738e5` | Confirms `Push.Local.patch A i = (A.forced i).support`, `flagsFor A i = inventory`, `Separate` means support disjointness |
| [YM/SectorNext/VACUUM_NORMALIZATION/Stripped.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/VACUUM_NORMALIZATION/Stripped.lean) | `beae3b9673e67e647e96c88afa584b459a911f82` | `strictly` positive full represented density, **conditional on Selected** |

The source also has separate unforced `Gas.omitted`/`Deletion` machinery and `Book.Cavity` with **extra hypotheses**; none was found supplying the relative estimate for this forced exact-cover gas.

## 2. Necessary flag-density cost of the proposed cavity hypothesis — source-matched written lemma

Let `A.Selected` be a chosen SU(2) history; fix stage `m`, cutoff `N>=m+1`, volume index `p`, normalized positive level-`m` law `nu`, force budget `w_m>0`, support exponent `sigma_m>0`, and a family of nonnegative envelopes `b_i` from `KBound`:

\[
 |K_i(U)|\le b_i,\qquad
 \forall x:\sum_{i:x\in S_i}e^{\sigma_m q_i}b_i\le w_m.
\]

Let `I_i` be the nonempty inventory, `I_i subset S_i`. Write `W_i=K_i O_i/G`, defined everywhere because `Selected` implies the full density is strictly positive and hence `G>0`. The **previous pass's written** marked identity gives

\[
 \sum_{i:x\in I_i}W_i(U)={\bf1}_{x\in F(U)}.
\]

Its change-of-measure identity yields `E_nu|W_i| <= b_i R_i`. Therefore **without any cavity assumption**,

\[
 \boxed{\Pr_\nu(x\in F) \le \sum_{i:x\in I_i} b_i\mathcal R_i.}\tag{LB0}
\]

If a **universal per-address** candidate `R_i <= C_m exp(tau_m q_i)` holds with `tau_m<=sigma_m` and `C_m` independent of cutoff and volume, then

\[
 \boxed{\Pr_\nu(x\in F)\le C_m w_m.}\tag{LB1}
\]

This already reveals the intended hypothesis's dynamical content: it would imply a genuine estimate on normalized bad-mask probability, not merely absolute coefficient smallness. It cannot be inserted for free.

Under the **actual** positive `StepData.push` with `kappa=kernel.penalty * beta_{N,p,m+1}>0`, the independent private-link output noise has Haar density bounded below by `q_kappa=e^{-2kappa}/Z_kappa >= e^{-2kappa}` (source `price_range`, `penaltyZ`). A chosen plaquette touching `x` becomes bad on a Haar set of size `h(t_m)=Haar{g:chord(g)>t_m}` independently of the other three links. Hence

\[
 \boxed{\Pr_\nu(x\in F)\ge q_\kappa h(t_m)\ge e^{-2\kappa}h(t_m).}\tag{LB2}
\]

The selected coupling band at stage `m+1` gives `beta_{N,p,m+1} <= 2 hatBeta(m+1)`. The source sets `0<t_m<=1`, and exact SU(2) Haar integration gives `h(1)=2/3+sqrt(3)/(4pi)`.

\[
 \boxed{C_m\ge \frac{h(1)}{w_m}\,e^{-4\lambda\widehat\beta(m+1)}\quad(m<N),\qquad\lambda=\texttt{kernel.penalty}>0.}\tag{LB3}
\]

**Status:** source-matched written deduction combining marked deletion from the previous pass and one-step finite-energy from the earlier overnight pass. Not Lean-formalized or independently reviewed. It does **not** refute the per-address hypothesis: at fine scales the minorization bound can decrease far faster than the forced allowance. Its point is that the cavity constant must pay for genuinely normalized flags and has a testable minimum.

## 3. Finite-volume unconditional bound from the actual selected representation — mathematically valid but useless for limits

There *is* a bound derivable without extra cavity assumptions at every selected finite volume. Its exponential dependence on the total number of sites shows why it does not solve T03-B.

Write `V = #(Site n)=n^4`, `#(positive edges)=4V`, `#(unoriented positive plaquettes)=6V`; let `t=p.threshold`, `beta=R.beta`, `P=stage.paths`, `Lambda=stage.loopCap`, `delta=stage.allowance`, and `w=stage.forcedAllowance`.

The actual `PathData.Bounds` and `Activities.EBound` imply a uniform action bound

\[
 \sup_U |T(U)|\le V\,M,
 \qquad M=|\beta|\big(6c_\star+12P^2+24P\big)+4\Lambda+\delta,
\]

where `c_star=max(clip.direct*t²/2, 2*clip.linear*t)`. Explanation: `Slot.eval_norm<=2` and `rows` imply `||ell||<=2P`; the quadratic square costs at most `2P²` per face; the bounded 3-leg/4-leg atoms cost at most `8P+16P` per site, the 2-leg loop at most `4Lambda`, and regular occurrence envelopes sum at most `V delta`. Averaging signed channels does not increase the absolute bound. This is a written consequence of the source's budgets; its detailed finite cardinal identities and infinite-sum exchanges should be formalized if used in a PR.

`K_total` gives `sum_i b_i <= Vw`. Every exterior exact-cover sum satisfies

\[
 |O_i(U)|\le \sum_{S\subset_{\mathrm{fin}}\mathbb N}\prod_{j\in S}b_j
 \le e^{\sum_j b_j}\le e^{Vw}.
\]

Put `a_t=Haar_SU2{g:chord(g)<t/8}>0`. If all `4V` links have chord `<t/8`, then every four-link plaquette chord is `<t/2<t`, so `F=empty` and `G=1`. This product-Haar event has probability `a_t^{4V}`. **Selected positivity (`Stripped.strictly`) is essential here**: without `G>=0` on all fields, negative contributions outside this event could cancel its contribution to `Z`.

Consequently, with `Z=int exp(c-T) G dmu`,

\[
 Z\ge e^{c-VM}a_t^{4V},\qquad
 \boxed{\mathcal R_i\le\exp\!\left[V\big(2M+w+4\log(a_t^{-1})\big)\right].}\tag{VOL}
\]

The same calculation plus `KBound` yields the *actual selected-law* weighted tail certificate

\[
 \boxed{\mathcal T_x(Q):=\sum_{\substack{i:x\in I_i\\q_i\ge Q}}\mathbb E_\nu|W_i|
 \le w\,e^{-\sigma Q}\exp\!\left[V\big(2M+w+4\log(a_t^{-1})\big)\right].}\tag{VOL-TAIL}
\]

For `t=1`, the exact SU(2) small-ball formula gives `a_t=0.0004139799559793983`, so the *geometric term alone* in this fallback certificate is `4 log(1/a_t)≈31.158772` **per coarse site**. That is a factor `exp(31.158772 V)` before paying action and gas majorants. It cannot be used as a volume-uniform physical estimate. In an actual selected stage `M` can be bounded in terms of fixed stage data independent of `N,p` by `beta<=2hatBeta(m)`; however the factor `V` still makes (VOL) useless for `p -> infinity`.

**Status:** written source-matched *finite-volume* bound; its hypotheses are `Selected`, `Lawful`, and finite fundamental SU(2), not an arbitrary signed `Lawful` representation. Not Lean checked. It demonstrates a baseline obtainable from the actual full positive input, not the missing dynamical gain.

## 4. Stronger adversarial control: per-address R_i can explode while the weighted tail decays

Use `k` separated SU(2) central-link excitations on a four-dimensional periodic lattice. Each chosen `-I` link gives a disjoint 14-site flag cluster and exactly six bad plaquettes (`centre_flags` in the script). Their pairwise disjoint star supports and the connected corridor supporting one bridge are checked explicitly. On the **restricted binary subset of such configurations**, assign each star a local forced weight `s=10^-6`, plus a bridge weight `theta s^k` supported on the connected corridor with inventory the union of the stars. The bridge may even be *dormant* (`theta=0`). All tested label configurations satisfy exact-cover combinatorics, including signed `theta=-1/2`; conservative per-site weighted coefficient envelopes stay below `w=0.001` with `sigma=0.3` at the tested finite sizes.

Two comparison reference weights reveal the key dependence on the action. With `T=0`, `G(S)=s^{|S|}` (plus bridge correction at the all-bad state) strongly suppresses defects and the bridge cavity stays small. With **compensating** `exp(-T(S))=s^{-|S|}`, the normalized binary law is

\[
 P(S)=\frac{2^{-k}\big(1+\theta\,{\bf1}_{S=[k]}\big)}{1+\theta 2^{-k}}
\]

and its bridge cavity is exactly

\[
 \mathcal R_{\rm bridge}=\frac{(2s)^{-k}}{1+\theta2^{-k}},\qquad
 |K_{\rm bridge}|\mathcal R_{\rm bridge}
 =\frac{|\theta|2^{-k}}{1+\theta 2^{-k}}.
\]

For `theta=1`, `k=2,4,8,12` the **raw** multipliers are about `2e11`, `5.88e22`, `3.89e45`, `2.44e68`, while the **weighted** bridge masses fall as `0.2`, `0.0588`, `0.00389`, `0.000244`. The abstract endpoint binary covariance equals

\[
 \operatorname{Cov}(X_1,X_k)=\frac{\theta2^{-k}}{4(1+\theta2^{-k})^2},
\]

which decays exponentially in `k` for fixed `theta`, even though `R_bridge` explodes. With `theta=0`, the output is **exactly independent uniform binary occupancy**, but the *zero-weight bridge address* still has the same huge unweighted cavity ratio. Thus a universal per-address CAV premise is not stable under dormant-address padding, and can demand far more than the physically weighted estimate needs.

**Critical scope:** This is **not** a `History.Selected` or full `Activities.Valid` construction; in particular the compensating `T=log(s)*number_of_flagged_clusters` is **not known to satisfy the actual `PathActions.Bounds`**. Only the geometries are directly realizable in SU(2). This **falsifies the generic exact-cover/noise-only route** to a per-address CAV certificate, not the actual selected Yang–Mills law. It justifies replacing the proposal by a stronger-vs-weaker comparison of *weighted* source quantities.

A separate, exact finite-group diagnostic restricts the **source-form** central noise `exp(-kappa price)/Z` to the quaternion subgroup Q8 with `kappa=log 2`; the normalizer is exactly `17/32`, and independently uniform hidden predictions give uniform outputs. The bad-plaquette probability at threshold one is exactly `7/8`. This illustrates that independent positive output noise does not constrain a source-shaped representation of the same well-mixed marginal. It is **not continuous SU(2) Haar** or the source's nonlinear predictor map.

## 5. Replacement proof target and next gate

Rather than bounding every raw `R_i`, define the **padding-invariant, activity-weighted absolute marked tail**

\[
 \boxed{
 \mathcal T_{m,N,p}(x,Q)
 =\frac1Z\int e^{c-T(U)}
  \sum_{\substack{i:x\in I_i\\q_i\ge Q}}
  |K_i(U)O_i(U)|\,d\mu(U).
 }
\]

Equivalently `T_x(Q)=E_nu sum_{i:x in I_i, q_i>=Q}|W_i|`. It ignores dormant zero-weight labels, handles signed activity cancellation by absolute value, and its `Q=0` mass must satisfy `T_x(0)>=Pr_nu(x flagged)` by the exact marking identity. A meaningful *new* dynamical hypothesis would be

\[
 \forall m\,\forall N\ge m\,\forall p\,\forall x\,\forall Q\ge0:\quad
 \mathcal T_{m,N,p}(x,Q)\le C_m e^{-\gamma_m Q},
\]

with `C_m` at least the actual flag probability, constants independent of `N,p`, and enough rate after using the original `Corona.extent` geometry to survive physical scale composition. It must be **derived from the actual selected law** rather than declared in a proof. Even if proved, this controls long individual forced addresses, **not short-address chains or retained physical gauge-invariant covariance**.

The next sharply bounded research task is to seek a local **repair/cavity comparison** on the actual output link law: choose one source-defined forced address and identify an inner resampling region, two-layer `inspected` halo, exact exterior-flag preservation, comparison of the signed exterior gas against the repaired *full* gas, and quantitative action/noise costs. The current `ForcedAddress.inventory_sup` imposes no buffer between inventory and support, so a universal repair map is not present in the definition. A failure case is acceptable and informative.

No physical mixing estimate, mass-gap proof, Lean formalization, or remote code mutation resulted. The positive findings are finite-volume/necessary-inequality statements conditional on `Selected`; the negative fixtures are exact but not selected histories. No model/effort selector was accessible in this execution environment.

## 6. Reproduction

From this artifact directory:

```sh
python3 verify_cavity.py
python3 -m py_compile verify_cavity.py
```

The script creates `verification.json`, checks 24 exact signed/positive/dormant binary configurations, centre-link actual SU(2) flag-stencil geometry for torus side lengths `84,108,156,204`, 4 connected corridor supports and conservative source-shaped budgets, a restricted Q8 exact source-form exponential noise normalizer, 4096 quaternion plaquettes, and exact expressions for marked mass, raw cavity multiplier, weighted mass, and terminal abstract endpoint covariance. None of those finite checks is a Lean proof or a physical Yang–Mills simulation.
