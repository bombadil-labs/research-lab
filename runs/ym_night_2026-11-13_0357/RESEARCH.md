# Yang–Mills Frontier Night Lab — 03:57 ET continuation

**Date:** 2026-11-13. **Scope:** actual selected SU(2) RG interface, but only conditional statements about a `History.Selected` (whose existence is NOT proved), together with a bounded countermodel for the force-gas interface. **Read-only.**

Source pins checked using the **default GitHub connector**:

- Upstream `yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464`. The default-branch `YM/RG/Activities.lean` had the identical blob SHA `68d9b34b5ad48022c1717158da1978f67fffb7c8` when checked, so the definitions analyzed here were still current.
- Research `rohanarun/yang-mills-mass-gap-auto-research@3e4346626680f8ef782d0e2daca99056428d9c7d` (the prior conditional-normalization file's default-branch blob also agreed with the pinned copy).
- Groovy was not investigated beyond open PR metadata; no YM-facing prediction justified a CA excursion.
- No open PRs found in the upstream or research repository; Groovy has several open PRs, none needed for these claims. No remote mutations.

## 0. Orientation reset and prior art

**The actual obstruction:** a uniform physical-separation estimate for *the actual selected posterior/normalized coarse law*, including shared tags, nonlinear minimizers, configuration-dependent masks, forced activity gas, volume and cutoff; then a correlation/spectral bridge. No proof of mass gap.

**Previous handoff inspected:** `../ym_night_2026-11-13_0333/NEXT_RUN_HANDOFF.md` and `RESEARCH.md`, and `../ym_night_2026-11-13_0000/MERGED_HANDOFF.md`. The immediately preceding pass proves, at a fixed scale, a finite-energy lower bound and positive density of flagged sites in large volume, so the globally all-good sector is exponentially rare. Prior regular-sector Hessian bounds do not cover typical configurations. The prior research repository **already documents** that `Activities.gas` is exact-cover and not an unrestricted unit-term gas: [conditional-normalization control](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/3e4346626680f8ef782d0e2daca99056428d9c7d/auto-research/negative-results/2026-11-11-T03-conditional-normalization/README.md). It **also already derives** the local-output noise log-oscillation inequality: [block-conditional-bounds](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/3e4346626680f8ef782d0e2daca99056428d9c7d/auto-research/general/2026-11-11-T03-block-conditional-bounds/README.md). Neither fact is being claimed as new here.

**Fresh bounded questions:** (A) Can the actual `KBound` give a useful *local upper bound on the exact-cover gas*, even though it has no lower bound? (B) Can we combine that bound with the already-known *output-noise ratio bound* and evaluate an actual gauge-invariant SU(2) defect to derive an **explicit necessary feasibility inequality for a Selected history**? (C) Does the full `KBound` interface rule out strong relative long-distance log-gas interactions, or can one build a source-geometric finite control showing it does not?

## 1. New bounded lemma: anchor-bound for exact forced covers

Let `A : Activities G n` have `KBound p w` with `w >= 0` and its `ForcedFamily.permit`, as in `Activities.Valid`. For every finite configuration `V`, let `F = flags p.threshold V`. The source's `admissible` families are pairwise **support-disjoint**, with union of nonempty inventories exactly `F`. Let `b_i >= |K_i(V)|` be the bounds from `KBound`, and define, for each `x` in `F`,

\[
W_x=\sum_{i: x\in\mathrm{inventory}_i} b_i,
\quad W_x\leq\sum_{i:x\in\mathrm{support}_i}\exp(\sigma\,\mathrm{coverNumber}_B(\mathrm{support}_i))\,b_i\leq w.
\]

The middle inequality uses `inventory_sup` and `BudgetPoint.loMass` (each weighted mass is at least its bare coefficient). Then:

\[
\boxed{F\ne\varnothing\quad\Longrightarrow\quad
|\mathrm{gas}(V)|\leq W_x\prod_{y\in F\setminus\{x\}}(1+W_y)
\leq w(1+w)^{|F|-1}\quad\forall x\in F.}
\]

**Proof (written, not Lean formalized):** `gasSeries` gives absolute convergence. In any nonzero admissible family, exactly one address has `x` in its inventory (the supports are disjoint, inventories lie inside supports and cover `F`). Choose this address first; the sum of absolute coefficients for it is `<=W_x`. Every remaining address has nonempty inventory contained in `F\{x}`. Assign each remaining address its least inventory site, obtaining an injective choice of at most one address at each such site (inventories are disjoint). Dropping compatibility restrictions and expanding the product of `(1+sum b_i)` at the possible assigned sites bounds the sum of all remaining families. This deliberately overcounts and remains correct for signed `K`. Repeat for any `x`. If one keeps only addresses eligible at the given `V`, the same argument works with smaller `W_x(V)`.

**Important:** This is an **absolute upper bound** for a *fixed mask*, not a relative lower bound or a mixing inequality. For `F=empty`, the source proves exactly `gas=1` (`Activities.gas_one`). For `F` extensive, `(1+w)^{|F|}` may be enormous. It does not give physical decay. It adds a quantitative anchored local fact to the already-published qualitative exact-coverage warning. **Another crucial caveat:** `ForcedFamily` and `KBound` do *not* assume `K_i >= 0`. Even when the selected physical density and total gas are positive, normalized individual cover terms need not define a probability measure. This prevents treating the forced cover ensemble as an ordinary positive contour gas without additional sign/absolute-normalization control. The toy in §3 deliberately uses all-positive coefficients, so its relative-mixing failure persists even after imposing that stronger restriction.

## 2. New source-matched necessary condition: central-link defect consistency gate

Assume fundamental SU(2) and a conditional `History.Selected`, with a transition from level `m+1` to `m` (`m<N`), and the actual source `Conv`/`Valid`. Abbreviate

- `beta_f = A.beta N p (m+1)`, `beta_c = A.beta N p m`, both positive;
- `lambda = A.levels.clock.kernel.penalty > 0`, `kappa=lambda * beta_f`;
- `t = (A.rep N p m).p.threshold in (0,1]`, `ell = (A.rep N p m).clip.linear > 0`;
- `w = A.levels.clock.forcedAllowance m = exp(-monitor(m)^(1/5)) > 0`;
- `S(V)=R.path.inChannels R.clip R.p R.beta V`, `E(V)=R.activities.additive R.p V`, `G(V)=R.activities.gas R.p V`.

Take `V_0` with **every coarse link identity** and `V_*` identical except one positively oriented link equal to the **central element `-I`**. On a periodic 4D torus of side divisible by four and at least four, exactly six plaquettes have holonomy `-I` and their touched vertices form exactly **14 distinct sites**. For any `t in (0,1]`, `flags(V_0)=empty`, `|flags(V_*)|=14`; both endpoints of the flipped link are flagged.

**Exact reference and regular evaluations at these two fields:**

\[
E(V_0)=E(V_*)=0,\qquad S(V_0)=0,\qquad S(V_*)=12\,\beta_c\,\ell\,t.
\]

Reason for regular terms: `RegularFamily.at_flat` gives `E_i(V_0)=0`; at `V_*`, if its support meets the 14 flags, the masked occurrence vanishes; otherwise the support avoids both endpoints of the only altered link, so `RegularFamily.sites` (`LocalOn`) identifies its unmasked germ with that at `V_0`, again zero. For path terms: every face holonomy is `±I`, hence source `G.curvature = projectColor[(mat(g)-mat(g^-1))/2]=0` on every face. Therefore every `Slot.eval`, path-row `ell` and homogeneous `Atom.poly` vanishes, regardless of path lengths and masks. Only six clipped base terms survive. Each `-I` face has source chord `2>t`, so `clipped c t 2=2 c.linear t`. Averaging over signed channels still gives a single `-I` link (inverse equals itself and signed actions permute positive edges), hence exactly `6 * 2 beta_c ell t`.

**Noise oscillation, previously established in the research repo but used here with new probe:** For any nonnegative nonzero fine input, output densities at two coarse configurations differing in exactly one link have ratio in `[e^{-2kappa},e^{2kappa}]`, because `0<=G.price<=2` and every latent kernel factor obeys that ratio before hidden integration. The selected rep `eval(V)=exp(v * #sites -S(V)-E(V))G(V)` and the exact `Transfer` then give

\[
\exp(-2\kappa)\leq \frac{\mathrm{eval}(V_*)}{\mathrm{eval}(V_0)}
 =\exp(-12\beta_c\ell t)\,G(V_*)\leq\exp(2\kappa).
\]

Here `G(V_0)=1` and `G(V_*)>0` (positivity of the selected noisy push; the source also has `Stripped.strictly`). By the new anchored exact-cover upper bound, `G(V_*) <= w (1+w)^13`. Consequently **any such Selected history must satisfy**

\[
\boxed{\quad 2\lambda\beta_f\ \ge\
12\,\beta_c\,\ell\,t
+\log(1/w)-13\log(1+w).\quad}\tag{central-defect gate}
\]

Equivalent operational form: for **each** of the 14 flagged sites `x`, the sum of bounds of eligible forced addresses whose inventory contains `x` must obey

\[
W_x(V_*)\geq\frac{\exp(12\beta_c\ell t-2\lambda\beta_f)}{(1+w)^{13}}.
\]

This is a **necessary construction/parameter consistency test**, not a sufficient existence theorem, not a proof of inconsistent source parameters, and not a mixing or mass-gap theorem. The selected parameter definitions do not immediately violate it; for large scale the `2lambda beta_f` term can dominate the other terms. Its interest is tying the forced exact-cover amplitude to the *actual* noisy push without differentiating masks or minimizing branches.

**Caveats for independent review:** Verify the group-specific central matrix realization and `signed pull`-permutes-one-central-edge lemma in Lean; this is a written SU(2) proof. Check exactly which `G` representation and clock parameters are intended by any proposed construction. No assumption that the `History.Selected` object has been instantiated is made.

## 3. Source-geometric finite countermodel: tiny forced K budget does NOT bound relative log-gas interactions

The already-known qualitative exact-cover obstruction can be sharpened with **flags from actual SU(2) configurations**. On a side-12, four-dimensional torus, use central-link flips `V_A` at edge `(0,0,0,0; axis 0)` and `V_B` at `(R,R,R,R; axis 0)` for `R=3,4,5`. The code enumerates all 6 face orientations at all sites. Each separate excitation has six bad faces and a **14-site** flag cluster `F_A,F_B`, with `F_A ∩ F_B=empty`; together `flags(V_AB)=F_A ∪ F_B` of cardinality 28.

In an *abstract source-shaped exact-cover gas* include positive singleton inventory/support labels (one for each site), local labels with inventory/support `F_A` and `F_B`, and one bridge label whose inventory is `F_A∪F_B` and whose **connected support** contains a lattice path between the two clusters (but has no other flags for `V_AB`). All payloads are constant times their exact `eligible` indicator. This respects the core disjoint-support, inventory, eligibility, measurability and flag-read structure; it is **NOT a full `Activities.Valid`, symmetric Stage or `History.Selected`**, and no continuum YM statement is inferred. With singleton and local-cluster coefficient `eps`, bridge coefficient `b`, and `b=w/(16*2^(8*L))`, `eps=b^2`, where `L=bridge_support.card`, we have a conservative weighted `KBound` for `w=1/1000`, `supportExponent=1`, `B>=1` (the connected supports have coverNumber <= their number of sites). All masks have positive exact cover by singleton labels.

Exact direct cover enumeration then gives

\[
G(V_0)=1,\quad G(V_A)=G(V_B)=\epsilon+\epsilon^{14},\quad
G(V_{AB})=(\epsilon+\epsilon^{14})^2+b.
\]

The log double difference is

\[
\Delta_{AB}\log G=\log\frac{G(V_{AB})G(V_0)}{G(V_A)G(V_B)}
=\log\left(1+\frac{b}{(\epsilon+\epsilon^{14})^2}\right).
\]

Even though `b` is exponentially priced in connected support size, this mixed relative interaction becomes arbitrarily large as `eps` is allowed to be much smaller (indeed `eps=b^2` makes it grow as bridge length increases). The verification script obtains ~644.6, ~711.1 and ~777.6 at R=3,4,5 respectively; these huge numbers are deliberately artificial and **not predicted YM observables**. This provides a geometric control against deducing a *relative normalized log-gas crossing estimate* from absolute `KBound` alone, improving on the old scalar abstract control, while leaving the actual selected history free to supply additional hidden dynamical constraints.

**Reproduce:** `python verify_exact_cover.py` (stdlib plus `mpmath`, exit 0); outputs `verification.json`. Exact rational arithmetic is used for gas identities and bound comparisons; floating/`mpmath` is used only to format logarithms and for conservative weighted-price checks. Actual `coverNumber_B` was upper bounded by support cardinality using explicit connectedness, not computed by brute-force optimization. The SU(2) center-face flags were enumerated exactly.

## 4. Supplement: exponential **absolute** crossing bound with the real support price

The anchored argument also gives a directly source-priced exponential upper bound for **families containing a single forced address whose nominal support crosses two distant regions**. This is an actual positive partial estimate, but its distinction from a normalized log-gas estimate is the critical point.

Let `A,D` be finite sets of coarse *sites* with minimum separation `r`, and `F=flags(V) != empty`. Let `G_cross(V;A,D)` be the absolutely convergent subseries of `Activities.gas` restricted to admissible families containing at least one label `i` with `support_i` intersecting both `A` and `D`. Suppose the source's `KBound p w` has positive support exponent `sigma` and cover scale `B>=1`. `Corona.extent` says for any two sites `x,y` in `support_i`:

\[
\operatorname{sep}(x,y)\leq (4B+2)\,C_B(\mathrm{support}_i)+2B.
\]

Consequently `C_B(support_i) >= (r-2B)/(4B+2)` for a crossing label, and the weighted per-site budget gives

\[
\sum_{i:\ S_i\cap A\ne\varnothing,\ S_i\cap D\ne\varnothing} b_i
\leq |A|\,w\,\exp\left[-\frac{\sigma}{4B+2}(r-2B)_+\right].
\]

Choose one crossing label in each admissible family (overcount families with several). Removing it leaves addresses with disjoint nonempty inventories within at most `|F|-1` sites, bounded by the same `(1+w)` product argument. Thus the written, conditional bound is

\[
\boxed{
|G_{\mathrm{cross}}(V;A,D)|\leq |A|\,w(1+w)^{|F|-1}\,
\exp\left[-\frac{\sigma}{4B+2}(r-2B)_+\right].
}
\]

**Real read footprint correction:** [`Masks.UsesFinal.allReads`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Masks.lean#L87-L110) enlarges nominal support to `inspected(S)` by adjoining plaquette vertices that touch `S`. In the 4D max-distance metric, `inspected(S) ⊆ halo_1(S)` (written geometric observation, not yet separately Lean-proved). If a read footprint crosses `A,D`, the nominal support crosses `halo_1(A),halo_1(D)`, so the same bound applies with `A→halo_1(A)` and `(r-2B)_+→(r-2-2B)_+`. In 4D, `|halo_1(A)|≤81|A|`, yielding a finite constant for bounded `A`. The loss of two lattice sites in the exponent is important; the nominal support must *not* be misidentified with the true read support.

**Why this does not close the gap:** `(1+w)^{|F|-1}` can grow exponentially with volume on typical flagged configurations (the previous finite-energy theorem proves flags have positive density at each fixed stage). More fundamentally, *division* by the possibly tiny positive `G(V)` can defeat the exponential crossing factor: the concrete exact-cover model in §3 has bridge weight shrinking extraordinarily fast, yet `∆log G` grows with separation because independent local cover weights shrink even faster. Thus **absolute crossing localization and normalized posterior mixing are distinct mathematical obligations**. A useful continuation would prove a relative, conditioned version with a lower bound or a genuinely local cavity normalization, not just optimize this absolute estimate.

The source machinery for this is [`Activities.KBound`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean#L102-L105) together with [`Corona.extent`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Corona/Fit.lean#L84-L95), rather than a newly invented spatial price. It is a written counting proof, not Lean-compiled or an established bound on physical covariance. The finite countermodel script checks the special bridge term against the resulting numerical bound at three separations.

## 5. Audit of tempting existing modules

- [`YM/SectorNext/VACUUM_NORMALIZATION/Gas.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/VACUUM_NORMALIZATION/Gas.lean#L144-L164) proves exact deletion for **unrestricted disjoint-family sums**, whose empty family is always present. Its `Sufficient`/`catalog` hypotheses at lines 166–229 are not automatic for the **exact-cover** `Activities.gas`. Its `omitted` theorem at lines 230–271 is a genuine relative partition-function identity, but again for that other gas.
- [`YM/AnalyticNext/CONNECTED_LOG_IDENTITY/LogAction.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/AnalyticNext/CONNECTED_LOG_IDENTITY/LogAction.lean#L147-L184) restores forced-touching log clusters in an exact density identity, assuming explicit `Trees.Ready`, absolute summability and incidence data. It does not itself provide a relative lower bound on `Activities.gas` or the actual selected fine posterior.
- [`YM/SectorNext/LARGE_FIELD_REMAINDERS/Collar.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/LARGE_FIELD_REMAINDERS/Collar.lean#L41-L57) proves a *conditional geometrical* patch-agreement result, and `Window.torus` bounds counts in an annulus under `Window.annulus`. Its hypotheses concern charts/windows and do not imply an output law with spatial decay.

The upshot is **not** that those source modules are defective. It is that connecting unrestricted-gas deletion receipts to the forced exact-cover density needs an explicit additional normalization and relative-mixing construction. No cross-module proof of such a bridge was found in this pass.

## 6. Outcome, limitations, and specific next test

1. **New bounded source lemma:** `KBound + exact coverage` implies `|gas(V)| <= w(1+w)^(|flags|-1)` for each nonempty mask; no volume-independent constant when flags are extensive.
2. **New absolute spatial estimate:** the source `KBound` plus `Corona.extent` bounds **the subseries containing a forced address whose support (or enlarged read footprint, at a 1-layer cost) crosses two separated regions**, exponentially in separation, with an unavoidable global-mask prefactor `(1+w)^|F|`. The toy shows this is not a log-mixing bound.
3. **New conditional source-level feasibility gate:** exact `-I` single-link probe converts that upper bound into a lower bound on penalty/noise strength relative to reference clipping, running couplings and forced allowance in *any* `Selected` history. This is a construction diagnostic, not a physical estimate.
4. **Improved negative control:** actual realizable SU(2) flags embedded in an abstract exact-cover gas show relative long-range log interactions can overwhelm tiny bridge amplitudes when local covers are even smaller. Not a full Yang–Mills or `Valid` counterexample.
5. **No new spatial bound for the actual physical covariance.** Previous source-specific regular-good Hessian estimates remain conditional on a rare sector. No mass-gap proof, no actual Selected witness, no Lean compilation, no remote writes.

**Next priority (do not get stuck optimizing this gate):** Ask whether a *source-specific positive lower bound on local normalized cover weights* or a **contour probability under the true pushed output law** can be derived, with full `inspected` read footprints, and can combine with the unrestricted `Gas.omitted` bounds after the actual `LogAction.output_eq` restorations. If not, derive a sharper counterexample in the fully symmetric `Activities.Valid` interface. Keep the physical covariance and cutoff/volume quantifiers in view; do not rebrand these finite conditional calculations as a gap proof.
