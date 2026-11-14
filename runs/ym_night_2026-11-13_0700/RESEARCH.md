# Yang–Mills Frontier Night Lab — 07:00 ET: forced-interface matching and a selected-history consistency gate

**Date:** Friday, November 13, 2026. **Status:** new *conditional, source-matched, written* necessary conditions for a represented selected one-step RG push, using exact normalized SU(2) output noise and source's exact-cover gas. No existence of `History.Selected`, Yang–Mills physical spatial mixing, spectral gap, or mass-gap theorem is established. Not Lean-compiled; finite numerical/geometry controls only. No remote writes.

## 0. Orientation, re-read, and rationale

**Mission:** extract real source hypotheses that can plausibly constrain normalized gauge-invariant connected correlations uniformly over cutoff, period, branches and stages. The previous 06:00 checkpoint found source-compatible 24-chord/read-14 lower tails but proved their rates too weak and nonuniform at fine scales. The previous 05:07 and 03:57 notes identified absolute long-support prices but a missing **relative normalized forced-gas** estimate under extensive flags. Re-read `/mnt/data/ym_night_2026-11-13_0600/RESEARCH.md`, `NEXT_RUN_HANDOFF.md`, `/mnt/data/ym_night_2026-11-13_0507/NEXT_RUN_HANDOFF.md`, and `/mnt/data/ym_night_2026-11-13_0357/RESEARCH.md` before the source audit.

This pass tests a different, bounded question: what *necessary matching equations* does the **actual smooth pushed density** impose on the discontinuous reference + regular + exact-cover representation? This is a construction-feasibility question, not the missing physical covariance estimate. No ECA experiment was performed; an analogy is not evidence.

## 1. Fresh verified source pins and repository states

All accessed through the **default** `mcp__GitHub__` connector, read-only, 2026-11-13:

- Upstream `yang-mills-group/OpenAI-YM-20261028` head [`3456e5e75cf8d4cd558955a5c7638fba2d68f464`](https://github.com/yang-mills-group/OpenAI-YM-20261028/commit/3456e5e75cf8d4cd558955a5c7638fba2d68f464), no open PRs.
- Research `rohanarun/yang-mills-mass-gap-auto-research` head [`3e4346626680f8ef782d0e2daca99056428d9c7d`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/commit/3e4346626680f8ef782d0e2daca99056428d9c7d), no open PRs.
- Groovy `bombadil-labs/groovy-commutator` head [`b7dae73753ae4910f5373422d4dd76635c24e6bc`](https://github.com/bombadil-labs/groovy-commutator/commit/b7dae73753ae4910f5373422d4dd76635c24e6bc); open PRs include #330, #329, #328, #327, #326, #325, #324, #323. No Groovy claims were imported.

Relevant upstream code at pinned commit:

- [`YM/RG/Block.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean), blob `b5b53828c5fb3fe94e1a69a4b0a24625371290ad`: `likelihood`, `chosen`, `noise`, `density`, `push`, `penaltyZ`, noise mass. Crucial: hidden fields and branch tags enter only through the predictions, **not through observed output links**, while conditional output noises factor over links.
- [`YM/RG/Activities.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean), blob `68d9b34b5ad48022c1717158da1978f67fffb7c8`: `ForcedAddress.inventory_ne`, `.eligible`, `ForcedFamily.permit`, `KBound`, `admissible`, `gasOccurrence`, `gas`, `gas_one`, regular masks.
- [`YM/RG/ActivityBounds.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/ActivityBounds.lean), blob `5ae8ed3e4305e728a92c7868354af82e6ef37ce5`: `K_total`, `gasSeries`, `E_total`, `ESeries` supply global absolute dominating series.
- [`YM/RG/Masks.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Masks.lean), blob `67be3989459e1cba1f9840ab4187c817b6738a4a`: flags are **strict** `threshold < chord(face)`, and `Regular.smooth` includes healthy equality.
- [`YM/RG/History.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean), blob `33365810cb4e12dac569e2e3b8d5436268614c0f`: `Rep.exponent`, `Rep.eval`, `Conv`, `Transfer`, `Selected`; `forcedAllowance(m)=exp(-monitor(m)^(1/5))`.
- [`YM/RG/PathActions.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/PathActions.lean), blob `da99ef6eb9a0467e319ea476f6893d64c7b140de`: `clipped` is **discontinuous at `s=threshold`** because `Clip.kink` requires `linear<direct/16`; `kept` and atom masks can also jump; the weighted path/atom series have summable uniform majorants.
- [`YM/Gauge/MatrixGroup.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Gauge/MatrixGroup.lean), blob `9db6c958d7502f354bb0562cec862ac6b7fd2364`: `price=1-ReTr/d`, `chord=||mat g-I||_F/sqrt(d)`, `chord²=2 price`; [`YM/Gauge/Colors.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Gauge/Colors.lean), blob `b220cc11047cb318a16a67eacc898ccb7763cc8f`, physical color normalization.

Source check: the vacuum gas theorem and `Stripped` mechanisms must not be confused with optional-subfamily `SectorNext/VACUUM_NORMALIZATION/Gas.lean`. This argument uses **exact** `Activities.gas` only.

## 2. Full pushed density has a sharp one-link log-chord continuity modulus

Assume finite side, fundamental SU(2), `κ=β_f×kernel.penalty≥0`, and any nonnegative, not-a.e.-zero integrable fine input. Normalizing fine input into a probability law and choosing tags with source `likelihood` produces a probability law `M` on hidden fine fields + tags and predictions `Q`. Its coarse density against probability Haar is

`v(V)=E_M [ ∏_e Zκ^{-1} exp(-κ price(V_e Q_e^{-1})) ] >0`.

The predictions can depend arbitrarily and discontinuously on the **hidden** variables; crucially they do not depend on the observed output `V`. From normalized Hilbert–Schmidt Cauchy–Schwarz and unitarity, for any group elements `u,v,q`:

`|price(u q^{-1})−price(v q^{-1})| = |ReTr((u-v)q^{-1})|/2 ≤ ||u-v||_F/sqrt(2) = chord(u v^{-1})`.

Apply this pointwise in each hidden `Q`, exponentiate, and integrate nonnegative terms. For any two coarse outputs:

`|log v(V')−log v(V)| ≤ κ Σ_{e changed} chord(V'_e V_e^{-1})`.  **(sharp one-link Lipschitz, source-matched)**

No volume, branch or selected gas denominator enters. At fixed `κ`, the bound is uniform in hidden inputs and cutoff; it has **no decay with separation** and grows with `κ` at fine scales. This strengthens the earlier center-only ratio `e^(±2κ)` to every one-link perturbation. As both configurations coalesce, the ratio tends to one. The same dominated-kernel argument proves the output density `v` is strictly positive and smooth in all output links (indeed real analytic on the compact SU(2) manifold).

### Bonus exact Hessian consistency inequality

For a physical-color direction `a_e∈su(2)≅R³` set `V_e(h)=exp(h a_e)V_e` simultaneously. Fundamental SU(2) gives `a_e²=-||a_e||² I`, hence the hidden conditional log kernel's second derivative is

`-κ Σ_e ||a_e||² [ReTr(V_e(h)Q_e^{-1})/2] ≥ -κ Σ_e ||a_e||²`.

The log-integral Hessian identity is conditional expected second derivative plus nonnegative score variance. Thus

`(d²/dh²) log v(V(h)) ≥ -κ Σ_e ||a_e||²`.

On a strictly all-good open region, `Activities.gas=1`, so `v=exp(const−T)` with `T=path.inChannels+activities.additive`. Therefore a **necessary selected-history good-sector curvature constraint** is

`(d²/dh²) T(V(h)) ≤ κ Σ_e ||a_e||²`.

This says *nothing* about spatial decay of the hidden posterior; the mixture's score covariance can remain O(1) for distant output links (see finite control below). This is a structural/checkable constraint, not a gap.

## 3. One-link threshold interface geometry: precisely six bad plaquettes, fourteen flagged sites

Let the coarse torus be four-dimensional with side `n≥4`. Fix one positive link `e`, set all other links to identity. Set the exceptional link to `q(s)∈SU(2)` satisfying `chord(q(s))=s`, `0≤s≤2`: for instance the quaternion with scalar `1−s²/2` and positive axial imaginary component `sqrt(1−(1−s²/2)²)`. The **six plaquettes** incident to `e` have holonomies `q(s)` or `q(s)^{-1}`, all with chord `s`; every other plaquette has holonomy `I` and chord zero. Their vertices form precisely **14 distinct sites**.

For source flag threshold `t∈(0,1]`:

- At and below `s=t`, `flags_t(V_s)=∅`, so **`G(V_s)=1` by `Activities.gas_one`**.
- For every `s>t`, `flags_t(V_s)=F_e`, the same 14-site set, so exact forced covers are nonempty.

Finite torus enumeration n=4,5,8 confirms six plaquettes / fourteen sites. This geometry is source-specific and does not require center group elements (`q(s)` need not be central).

## 4. Main new conditional lemma: action/forced-gas interface-matching gate

Assume a **`History.Selected`** and a represented *nonterminal* stage `m<N` so the displayed `R.eval` equals a source push of a positive integrable fine input. Let

`T(V):=R.path.inChannels R.clip R.p R.beta V + R.activities.additive R.p V`,  `G(V):=R.activities.gas R.p V`, `w:=R's KBound allowance`, so

`R.eval(V)=exp(R.v · #sites−T(V)) G(V)`.

For the one-link family `V_s` of §3, define `T_t:=T(V_t)` and `T_+:=lim_{s↓t,s>t}T(V_s)`.

**Existence of the one-sided finite action limit:** `clipped` and `kept` see finitely many plaquettes with only the values 0 or `s`; their predicates are constant for sufficiently small `s>t` (except for the one jump at `s=t`). Each path row/atom is continuous in its underlying field; rows and atom series are uniformly dominated by `PathData.Bounds`. Regular masked terms either remain present and are continuous at the all-good boundary by `Regular.smooth`, or are identically absent for `s>t` because the 14-site flags are fixed; the summable majorants from `EBound` give dominated convergence. Signed-channel pull is finite and preserves this argument. Consequently `T_+` is finite. This is a written source-based argument, not a Lean proof.

Since `R.eval` is strictly positive and continuous from both sides and `G(V_t)=1`, the exact identity forces the **interface matching**

`lim_{s↓t, s>t} G(V_s) = exp(T_+−T_t) >0`. **(A)**

From the 03:57 source-matched anchored exact-cover lemma (re-read and audited), for every configuration with a nonempty flag set F,

`0< G(V) ≤ w(1+w)^(|F|−1)` under selected positivity. For the present one-link interface `|F|=14`:

`exp(T_+−T_t) ≤ w(1+w)^13`, so

**`J := T_t−T_+ ≥ log(1/w)−13 log(1+w)`. (B)**

This is a **necessary lower bound on the downward jump of the entire reference+regular action**. It is **independent of the output noise κ**, because we take a vanishing one-link perturbation while the pushed density stays continuous. It does *not* assert that `T_t−T_+` is solely the direct clip jump: the `kept` row terms, masked atoms and masked regular activities can also jump (and have either sign). The direct clipped part alone contributes exactly `6 β_c (direct/2−linear) t²` to `J`; `Clip.kink` makes this strictly positive. Whether the **total** jump meets (B) is an additional construction obligation, not proved or disproved by current parameter hypotheses.

An equivalent active-label condition, for each newly flagged site `x∈F_e`, is

`liminf_{s↓t,s>t} Σ_{i:x∈inventory_i} |K_i(V_s)| ≥ exp(−J)/(1+w)^13`.

The sum can be restricted to eligible labels because `ForcedFamily.permit` kills ineligible nonzero coefficients. Both sign cancellations and extensive flags are handled by the anchored inequality; no probabilistic contour model is being silently assumed.

### Increasing jump is required across selected stages

For the selected `Calendar`, `w_m=exp[-monitor(m)^(1/5)]`, `monitor(m)=exp[(log log hatBeta(m))²]`. Since the scale diverges and the simple-group slope is positive, `hatBeta(m)→∞`, `monitor(m)→∞`, and

`J_m^{N,p} ≥ monitor(m)^(1/5) − 13 log[1+exp(−monitor(m)^(1/5))] → +∞`.

This lower bound is **uniform in selected depth N>m and period p**, conditional on `History.Selected` existing. It is not an inconsistency: clipping/kept/mask jumps of order `β_c threshold²~monitor²` might supply the required jump. It is an explicit scale-sensitive gate that any proposed construction must pass. In early stages the RHS can be negative and thus not restrictive; it becomes positive once `w_m` is sufficiently small (roughly `w<0.1545`).

## 5. Stronger no-go for continuously extended forced coefficients

A second, more qualitative result requires **no smallness** of w:

**Claim (conditional written no-go):** At such an interface, a selected exact-cover representation cannot have *every forced payload* `K_i` continuous along the one-link curve at the point `V_t`.

Proof: By `ForcedFamily.permit` and every `inventory_ne`, `K_i(V_t)=0` for *each* index i because `flags(V_t)=∅` makes eligibility impossible. If every `K_i` were continuous along `V_s` at `s=t`, then `K_i(V_s)→0` as `s↓t`. For `s>t`, admissible exact-cover families must be nonempty. Every fixed nonempty family's product tends to zero. `ActivityBounds.K_total` supplies a summable nonnegative `b_i≥|K_i|`, and `gasSeries` supplies the absolutely summable family majorant `∏_{i∈family}b_i`. Thus dominated convergence over all finite subsets yields `G(V_s)→0`, **contradicting (A)**.

So some forced coefficient must jump (or otherwise fail continuity) at the threshold. This is not a flaw in the current source because `ForcedFamily` explicitly only requires measurability/`UsesFinal`, not continuity. It *does* rule out a natural but incorrect construction shortcut: approximating the exact-cover coefficients by globally continuous small activities without changing the representation. The discontinuity of the full `eval` is precisely cancelled by that of `T` and the exact-cover gas.

**Interpretation:** The selected representation, if it exists, contains an obligatory boundary layer. A smooth physical law is expressed by two individually discontinuous pieces. This is a sharpened structural condition on the representation, not evidence of a physical phase transition or of long-range correlation decay.

## 6. Adversarial checks and what they do NOT establish

Execute:

`python /mnt/data/ym_night_2026-11-13_0700/verify_interface.py`

Output `verification.json` is written beside the script; 300 finite quaternion-mixture trials verify the global log-chord bound and Hessian lower bound against direct finite differences. The script checks one-link flags on n=4,5,8, the numerical interface gate at w=.01 (`J_min≈4.4758158849`), and a continuous K toy with 14 singleton inventories for which the exact cover goes to zero as the threshold is approached. All checks passed.

An adversarial *correlated latent variable* control uses hidden `Q_{e1}=Q_{e2}=exp(±a σ)` with equally likely signs. At output identity the mixed Hessian of `log v` for the two links is `κ² sin²(a)`, independent of the geometric separation of their labels; numerical finite differences reproduce this. This model is **not an actual selected fine YM input** and can violate gauge invariance as posed. Its sole purpose is to falsify the temptation to infer spatial mixing from global output smoothing, semiconvexity or noise minorization.

Important scope limits:

- No full `History.Selected` object has been constructed. Every gate B and no-go in §5 is **conditional on existence** of that selected history, its proper regular and path budgets, and a fundamental SU(2) representation.
- The regular+path one-sided limit argument is written and source-matched, not formally checked in Lean; explicit termwise and series controls would be useful formalization targets.
- The numerical controls test finite SU(2) mixtures and lattice flags, not the full nonlinear fine-field predictor or selected physical measure.
- This is a necessary *representation consistency condition*, not a normalized gauge-invariant two-point covariance decay estimate, continuum limit or positive spectral gap. The previous negative examples on extensive-background relative mixing remain valid for abstract source-shaped gases.
- The full local log-chord bound is *uniform in volume/cutoff at fixed κ*, but κ grows and this estimate has no spatial rate. The scale-dependent threshold jump goes in the opposite direction to the desired correlation estimate.
- We do not infer any proof inconsistency: the source deliberately permits K discontinuities and chooses a discontinuous clip branch (`linear<direct/16`), and the required action jump may be supplied by its other masked terms.

## 7. Research priorities for the next wake

1. **Adversarial validation of the threshold interface gate:** Check whether the directional clipping jump `6β(direct/2−linear)t²` plus the `kept`/atom/regular mask jump can be bounded *from below* under the actual source `PathData.Bounds`, `EBound` without assuming their signs. If impossible, record what independent sign/energy assumption is missing. This is a concrete `History.Selected` feasibility check, NOT automatically a mass-gap route.
2. **Make normalization do work:** The local exact-continuity ratio fixes a relative one-link cavity increment for every extensive background, but no distance-dependent influence bound. Test whether any existing `Selected` identities supply an annealed bound on *mixed* increments under the normalized law. Avoid wrongly transferring optional-gas `Vacuum.ReLog.Gas` identities to exact-cover gas.
3. **Potential formalization:** First prove the all-output log-chord Lipschitz bound and the exact 14-flag interface in Lean; then use `gasSeries` to derive the continuity no-go. These are bounded, finite-stage lemmas. They can be valuable negative construction tests even if no physical decay emerges.
4. **Physical target stays explicit:** uniform, physically scaled decay for gauge-invariant connected Wilson observables and eventual spectral support, including the retained posterior covariance. Avoid further noise constant optimization or ECA gravity wells.

**No remote repository modifications.**

## 8. Further source-audited improvement: a **lower** bound on the required action jump

The interface gate above is a necessary inequality `J ≥ J_required`. We can also extract a **sufficiently explicit lower estimate for `J` from the denotational activity budgets** that is useful for testing whether chosen stage parameters are plausibly compatible. This strengthens §7 item 1 beyond a mere handoff question. It is a written argument, not Lean formalization.

Write `a = R.clip.direct`, `ℓ = R.clip.linear`, `β = R.beta>0`, `t = R.p.threshold`, `σ_s=R.p.supportExponent>0`, `B=R.p.B`, `C = stage.paths`, `Λ=stage.loopCap`, `δ=stage.allowance`. These last three are precisely the right-hand sides in `PathData.Bounds.rows/three/four/two` and `Activities.EBound`, respectively. Fix the one-link threshold family `V_s` of §3 and `F` the 14 newly flagged sites.

**Direct clip contribution.** Exactly six affected plaquettes have chord t at the threshold, and just above it they select the `linear*t*s` branch. The signed-channel average preserves the count. Thus

`J_clip = 6 β (a/2−ℓ) t² > 0`.

The source's `Clip.kink` ensures `ℓ<a/16`, so `J_clip > (21/8) β a t²`.

**The nonnegative row/kept contribution.** At `V_t`, every plaquette has chord ≤t, so the global `kept` predicate holds for *every* base face. As s increases above t along this single-link family, all nontrivial plaquette chords increase monotonically and no others change. Thus each `kept` predicate can only stay true or switch **true→false**. The `||ell||²/2` term is nonnegative and underlying rows have continuous limits, so `J_ell≥0`. This is why a general unconstrained-sign argument would be too pessimistic.

**Cubic/quartic/two-leg atom losses.** Source [`Gauge.curvature_norm`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Gauge/Curvature.lean) bounds each transported slot color by its terminal plaquette chord, ≤t on the entire `V_t` configuration. Consequently a k-leg atom has absolute polynomial value ≤`magnitude×t^k`. Moreover a fixed k-leg atom can be nonzero at no more than **two placements** x: fix its first leg (k=2,3,4), whose terminal face orientation is fixed, and note that precisely two of the six affected plaquettes have that orientation. Any other placement gives first-leg curvature 0 and hence the whole homogeneous product vanishes. Winding slots do not change this count; the terminal face is `wrap(x+offset)` with a unique x for each affected face. The masks can only remove, not create, atom terms in the immediate right-hand sector; the unmasked polynomials are continuous. Therefore

`|J_atom| ≤ 2 Λ t² + 2 β C (t³+t⁴)`.

This is a constant independent of the torus volume/cutoff at fixed stage, based on the actual `PathData.Bounds.two/three/four` weights. The signed-channel average cannot worsen it.

**Regular masked loss.** Source `RegularAddress.anchor` puts the address anchor o inside its support. Let a masked regular term disappear when its support intersects the new flag set F. At `V_t` every support is healthy, so the `EBound` zero-th derivative bound supplies `|E_i(V_t)|≤b_i`. By [`Corona.extent`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Corona/Fit.lean), if support_i contains both o and some x∈F, then

`separation(o,x) ≤ (4B+2) coverNumber_B(support_i)+2B`.

Using the per-anchor `EBound` budget `Σ_{i:reg.site_i=o} b_i exp(σ_s coverNumber_B(support_i))≤δ` and union-bounding over x∈F, the total regular jump has absolute value at most `14 δ S_4(B,σ_s)` where the explicit volume-independent majorant can be chosen

`S_4(B,σ_s) = Σ_{r=0}^∞ (2r+1)^4 exp[-σ_s (r−2B)_+/(4B+2)] <∞`.

This overcounts torus distance shells but is valid. For `σ_s≥σ_0>0`, it grows only polynomially in B and σ_0^{-1}; `History.Fits.deepExp` makes the stage support exponent nondecreasing. Source `EBound` does not restrict the signs of E, so this is an absolute error term.

Putting the four pieces together yields the **candidate source-budget lower bound**

`J ≥ 6 β (a/2−ℓ)t² − 2 Λ t² − 2 β C(t³+t⁴) − 14 δ S_4(B,σ_s)`. **(C)**

This is more informative than the blanket statement that all masked terms might undo clipping. It captures the positive clipped+kept terms and isolates the only possible harmful contributions in two explicit, summably bounded quantities. (C) is not itself the interface condition (B); it is a lower certificate for J. If its right side exceeds the required threshold in (B), then **that particular necessary gate** is automatically passed, but existence and spatial decay remain open. If it does not exceed the threshold, the gate might still pass because positive kept-row losses were discarded.

**A further sharpening of the exact-cover ceiling:** Since every forced support contains a nonempty inventory, its `coverNumber_B(support)≥1` (a zero-center cover could cover only the empty support). Therefore `KBound` actually gives every site's *bare* activity sum at most `w̃:=w exp(−σ_s)`, not just w. Repeating the anchored counting proof sharpens the immediate bad-side gas bound to `G≤w̃(1+w̃)^13`, and hence the interface requirement to

`J ≥ log(1/w)+σ_s−13 log(1+w exp(−σ_s))`. **(B+)**

This dominates (B), and remains a conditional source-matched necessity. At illustrative `w=.01, σ_s=.4`, the required jump rises from `4.4758158849` to `4.9183193452`. The numeric controls were updated. The scale-asymptotic divergence from §4 persists and is strengthened by `σ_s≥σ_0>0`. No other new assumption is needed beyond positivity of the source support exponent and nonempty inventories.

**Cautions:** This step uses source-specific placement counting and `Corona.extent` to propose (C), not a Lean checked theorem. Verify carefully the `Signed.pull` placement bijections and terminal-face `Slot.atSite` equivalence if formalizing. `stage.paths=C` is not known to remain bounded across stages, and `Clip.direct` is positive but can be arbitrarily small under the written stage hypotheses; therefore (C) **does not automatically imply (B+) uniformly in stage**, let alone spectral mass gap. Its value is in making the feasibility check quantitative and falsifiable for any particular proposed selected stage.
