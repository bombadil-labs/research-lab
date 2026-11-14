# Yang–Mills Night Lab — 03:33 Eastern source-matched research checkpoint

**Date:** 2026-11-13. **Read-only source pins:**
- Upstream `yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464` (still current upstream head in this check).
- Research `rohanarun/yang-mills-mass-gap-auto-research@3e4346626680f8ef782d0e2daca99056428d9c7d` (still current head).
- Groovy `bombadil-labs/groovy-commutator@b7dae73753ae4910f5373422d4dd76635c24e6bc` (no remote edits).

## Reorientation, performed before new work

**The missing YM obligation:** a cutoff-/period-/scale-compatible bound on separated gauge-invariant connected correlations for the **actual selected** interacting SU(2) law, with nonlocal predictor reads, masks, tag sharing and a generated forced gas, then the physical spectral/reconstruction bridge. There is **no mass-gap proof**.

**Where the last run left us:** `/mnt/data/ym_night_2026-11-13_0000/MERGED_HANDOFF.md` and `/mnt/data/ym_night_lab_2026_11_13/REFERENCE_HESSIAN_CANDIDATE.md` show an exact collar/tag separation and a written good-sector mixed-Hessian candidate from regular/path support budgets. The latter is *conditional on the globally strict all-good coarse configuration*. The forced/bad region is the missing term, not another algebraic noise coefficient.

**Falsifiable bounded question selected here:** Does independent central SU(2) output noise in the *actual* `StepData` kernel permit the entire all-good output sector to carry appreciable mass as the coarse volume grows at a fixed level? If not, the attractive pointwise Hessian result cannot by itself cover typical configurations. Prove a source-level quantitative bound and test source geometry and Haar constants. Use no ECA conjecture as evidence.

## Result: a two-sided conditional one-link finite-energy bound (written proof)

Fix any source `StepData` between finite four-dimensional periodic lattices, specialize the compact group to fundamental SU(2), and assume the actual `Branches` hypotheses so that the finite tag likelihoods are normalized (`StepData.chosen`). Let `lambda = S.kernel.penalty > 0`, `beta >= 0`, and `kappa = lambda*beta`. Give the fine input any **nonnegative, nonzero, integrable** weight `F(U)` (the selected fine density, if it exists, is one such input). Normalize its push to a probability law `nu` on coarse links. No independence or locality assumptions are imposed on `F`, `S.prediction`, or the tags.

The exact source kernel is

\[
 \nu(dV)=\int P_F(dU)\sum_t L_U(t)\prod_{e\in E_c}
       k_\kappa(V_eQ_e(U,t)^{-1})\,dH(V_e),
 \qquad
 k_\kappa(g)=Z_\kappa^{-1}e^{-\kappa\,\mathrm{price}(g)}.
\]

Here `L_U(t)=S.likelihood U t` is a probability distribution by `chosen`, `Q=S.prediction U t`, `Z_kappa=S.penaltyZ beta G`, and `H` denotes SU(2) probability Haar. From the pinned `Gauge.price_range`, `0<=price<=2`, hence

\[
 q_\kappa:=\frac{e^{-2\kappa}}{Z_\kappa}
 \ \le k_\kappa(g)\le\frac{1}{Z_\kappa},
 \qquad q_\kappa\ge e^{-2\kappa}>0.
\]

**Lemma (conditional finite energy).** For every coarse link `e`, the conditional density under `nu`, given all other output links, lies in `[q_kappa, 1/Z_kappa]` with respect to Haar (almost surely in the conditioning). **Proof:** before conditioning, the private link has `k_kappa(V_e Q_e^{-1})` density, independently of the other output links conditional on the complete hidden pair `(U,t)`. Conditioning on all other output links merely updates the hidden mixing distribution. The conditional density is therefore a convex mixture of such translates, each satisfying the displayed bounds. This uses the actual independent output-noise factorization but *does not* require hidden fine-field/tag mixing. The bound also holds after conditioning on any event measurable in the other links.

For this SU(2) representation,
\[
 Z_\kappa=e^{-\kappa}\frac{2I_1(\kappa)}{\kappa},\quad
 q_\kappa=\frac{\kappa e^{-\kappa}}{2I_1(\kappa)}
\]
for positive `kappa` (with limiting value 1 at zero). This formula is **not** claimed for arbitrary `Gauge` representations.

## Result: the zero-flag region is exponentially rare in coarse volume

Let `n` be the coarse torus side length; the selected source's `Schedule.side_four` gives `4|n`, and the square plaquettes are four-dimensional. Choose the `(0,1)`-oriented plaquettes whose lower-left coordinates have `x_0,x_1` even, with `x_2,x_3` arbitrary. There are exactly

\[
 M=(n/2)^2 n^2=n^4/4
\]

such plaquettes. Their four vertices, and hence their edges, are mutually disjoint across plaquettes, including periodic wrap. This was checked directly at `n=4,6,8,12` in `verify_finite_energy.py`; the 4-divisibility needed by the selected history is stricter than needed by this packing.

Select one private edge on each such plaquette and condition on `(U,t)` and **all nonprivate output links**. The `M` private noises remain independent. With the other three edges of a selected square fixed, its holonomy is `A V_e^{\pm1} B`, so under Haar the holonomy is Haar. By the single-link lower density, if `t<=1`, the conditional probability the plaquette is **bad** (`chord(faceValue)>t`) is at least

\[
 c_\kappa(t)=q_\kappa h(t),\qquad
 h(t)=H\{g:\mathrm{chord}(g)>t\}.
\]

For fundamental SU(2), writing `x=Re Tr(g)/2`, Haar has density `(2/pi)*sqrt(1-x^2)` and `chord(g)^2=2(1-x)`. Thus

\[
 h(t)=\frac12+\frac{\arcsin(1-t^2/2)
  +(1-t^2/2)\sqrt{1-(1-t^2/2)^2}}\pi,
 \quad 0\le t\le2.
\]

In particular, for `0<t<=1`, `h(t)>=h(1)=2/3+sqrt(3)/(4*pi)=0.804498890522...`. All selected plaquette-bad indicators are conditionally independent given hidden and nonprivate output links, with respective probabilities at least `c_kappa(t)`. Integrate those variables out to get

\[
 \boxed{\nu\{\mathrm{flags}_t(V)=\varnothing\}
       \le(1-c_\kappa(t))^{n^4/4}.}
\]

The source `Masks.flags` marks **every vertex touched by a bad face**. Since the chosen plaquettes are vertex-disjoint, if `X` chosen faces are bad then `|flags_t(V)|>=4X`. Conditional Chernoff stochastic domination by `Binomial(M,c_kappa(t))` therefore yields the stronger, nonasymptotic statement

\[
 \boxed{\nu\left\{\frac{|\mathrm{flags}_t(V)|}{n^4}
         <\frac{c_\kappa(t)}{2}\right\}
      \le \exp\left(-\frac{c_\kappa(t)n^4}{32}\right).}
\]

In particular, `E_nu[|flags_t(V)|]/n^4 >= c_kappa(t)`.

**This is a bound on the actual one-step *output law*, not a statement about any independently invented coarse model.** It is conditional on the asserted selected history when specialized to that history, but it already holds for any normalized nonnegative fine input and branch-normalized `StepData` likelihood. It relies on output noise only and deliberately makes no mass-gap assertion.

### Uniformity in the selected history, where it actually exists

At any fixed level `m`, if `N >= m+1`, the `History.Selected`/`Conv` clauses state `beta(N,p,m+1) <= 2*hatBeta(m+1)` while `lambda = clock.kernel.penalty` is fixed; `Levels.budget m` has `threshold <= 1`, and the volume side `n=Schedule.side m p` grows with period `p`. Consequently, for the **normalized selected** level-`m` law (assuming a Selected history is supplied), set

\[
 c_m=h(1)\exp[-4\lambda\widehat\beta(m+1)]>0.
\]

Then uniformly in `N>=m+1` and `p`,

\[
 \nu_{N,p,m}\{\mathrm{flags}_{t_m}=\varnothing\}
  \le(1-c_m)^{n^4/4},
\quad
 \nu_{N,p,m}\{\,|\mathrm{flags}_{t_m}|/n^4<c_m/2\,\}
  \le e^{-c_m n^4/32}.
\]

At fixed `m`, these statements become exponentially strong as `p -> infinity`, **even though `c_m` can be absurdly tiny**. They are *not* uniform with a positive lower bound on `c_m` when `m -> infinity`; running `beta` grows and the minorization deteriorates exponentially. The stage-specific distinction matters.

### Significance: what this validates and what it does not

- The previous good-sector score-Hessian candidate is still a plausible *pointwise, source-specific* algebraic estimate. This calculation does not falsify its local derivative argument.
- It does prove that **globally zero-flag configurations carry exponentially vanishing probability as coarse volume grows at any fixed level** under the exact selected noise. Thus good-sector control alone cannot cover typical large-volume configurations, nor can `gas=1` be used as a typical-event substitute.
- Even stronger, the flags have a positive (possibly tiny) volume density with high probability at fixed level. A useful estimate must cope with **extensive** bad masks, via localized contour/cavity/cluster methods or a different invariant treatment. Small *coefficients* in `KBound` cannot justify ignoring the entire bad sector by event probability.
- The conditional finite-energy property has no implication of spatial mixing by itself. Previous research already has a gauge-averaged correlated-loop toy counterexample at [T03 loop-noise-transfer](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/3e4346626680f8ef782d0e2daca99056428d9c7d/auto-research/general/2026-11-11-T03-loop-noise-transfer/README.md): after the same independent SU(2) noise, distant vertex-disjoint loop covariance can remain `a(kappa)^8`, with no separation rate. We intentionally **do not rebrand this old lesson as a new finding**.
- The findings do *not* show the source `History.Selected` has been constructed, and do not establish a physical mass gap, a connected-correlation bound, differentiability of `log gas`, or spectral reconstruction. This is a conditional finite-volume theorem supported by source definitions and a written proof, **not Lean-formalized or independently reviewed**.

## Source audit and adversarial checks

Pinned source lines supporting exact hypotheses:

- [YM/RG/Block.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean#L44-L80): `prediction`, `likelihood`, normalized `penaltyWeight`, `noise`, `density`, `push`.
- [YM/RG/Block.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean#L123-L155): `chosen` (tag normalization), `noise_mass` (each link's Haar-probability normalization).
- [YM/Gauge/MatrixGroup.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Gauge/MatrixGroup.lean#L111-L145): `price`, `chord`, `price_range`.
- [YM/RG/Masks.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Masks.lean#L28-L41): `touched`, `flags`.
- [YM/RG/History.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean#L98-L109): `Fits.smallField`; [L141–L159](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean#L141-L159) `Levels.budget`, [L213–L240](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean#L213-L240) band and `Selected.steps`.
- [YM/Lattice/Scale.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Lattice/Scale.lean#L73-L79): periodic side divisible by four; [L169](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Lattice/Scale.lean#L169) side/period relation.

**Checks actually run:** `python verify_finite_energy.py` (exact set combinatorics at n=4,6,8,12; Haar S^3 Monte Carlo at t=.5,1 vs closed integral with 200,000 draws; exact Bessel normalization and pointwise kernel floor at kappa 0,.5,2,5; exact analytic Z2 shared-latent-sign finite-volume control across 9 parameter/volume cases). All checks passed. They check algebra/geometry but are not proofs of the selected `History` or of a new Lean theorem. Source files were read through the *default* GitHub connector, and no remote writes were made. No open upstream or research PRs were found in this check; Groovy has open PRs but none yielded a YM-facing hypothesis needed here.

Sample number: at `kappa=2`, exact `q=0.0850824516`, `c_2(1)=0.0684487379`. On a periodic `n=8` lattice, `M=1024` selected vertex-disjoint plaquettes, so the **log** of the rigorous all-good probability upper bound is `-72.6058`, or a probability bound around `2.9e-32`. This is *illustrative*, not a claimed actual coupling at level zero. The conservative `c_m` from the selected band can be far smaller.

## Next priorities, with vetoes

1. **Do not continue polishing a global all-good Hessian prefactor.** The result may be valid but is on an exponentially rare sector. Move to source-defined **local** healthy conditions, regular/forced expansions and genuine normalized estimates that tolerate an extensive defect set.
2. Examine a conditional/cavity decomposition that integrates *one localized flagged contour at a time*, preserving full `Activities.admissible` exact coverage, `ForcedAddress.inventory`, `UsesFinal.inspected`, branch masks, and the positivity forced by the selected push. Seek a bound on a **spatially separated observable covariance**, not merely on the all-good action Hessian. Explicitly test whether `KBound` has enough control; it lacks `log gas` derivatives.
3. Apply the coarse single-link finite-energy floor to formulate and falsify a prospective **local conditional defect bound**. It is useful for testing incorrect 'zero flags typical' hypotheses; it is *not* a high-temperature uniqueness criterion, and its scale-uniformity is insufficient in the UV.
4. Keep the previous `PathActions` Hessian candidate open for independent technical checking (especially signed inversions shifting positive-link anchors and exact derivative constants), but do not mistake it for a mass-gap bridge.
5. Keep Groovy as an intuition source only when it gives a testable inequality for the actual YM posterior. No new CA experiment was warranted this pass.

**Bottom line:** The actual output noise makes bad masks *unavoidable at positive density in the large-volume limit at each fixed stage*. This is a genuine structural obstruction to a proposed proof strategy, not a negative result about mass-gap existence.

### Follow-up cross-audit of existing large-field machinery

The upstream repository contains much more than the compact `YM/RG` interface. Read-only GitHub connector searches located [YM/SectorNext/VACUUM_NORMALIZATION/Gas.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/VACUUM_NORMALIZATION/Gas.lean) with **exact finite hard-core deletion** identities, [YM/AnalyticNext/CONNECTED_LOG_IDENTITY/LogAction.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/AnalyticNext/CONNECTED_LOG_IDENTITY/LogAction.lean) with explicit restoration of interactions overlapping forced supports, and [YM/SectorNext/LARGE_FIELD_REMAINDERS/Collar.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/LARGE_FIELD_REMAINDERS/Collar.lean) with conditional local annulus geometry. These are plausible *existing proof infrastructure* for the more relevant normalized/local-defect route; they are **not** an already proved physical mixing theorem, and no cross-module completed construction was established here. The next pass should inspect their exact hypotheses before inventing new gas expansions.

The source also already states [YM/SectorNext/VACUUM_NORMALIZATION/Stripped.lean#L95-L113](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/VACUUM_NORMALIZATION/Stripped.lean#L95-L113), `strictly`, proving the selected represented density is positive at every finite level conditional on `History.Selected`. This supports the normalized-positive-input specialization above; again, it does not construct `Selected`.
