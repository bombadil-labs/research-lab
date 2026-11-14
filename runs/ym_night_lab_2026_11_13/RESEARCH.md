# Yang–Mills Frontier Night Lab — first technical checkpoint

**Friday, 2026-11-13, 00:00 Eastern.** Read-only. The central question is whether the actual selected four-dimensional SU(2) RG construction can yield a **spatially small, cutoff/volume-uniform physical connected correlation**, eventually sufficient for a common positive mass gap. It has **not** done so here. The entry below separates (i) exact one-step identities, (ii) a written source-budget consequence that is exponential in separation but controls only the *regular correction on the strictly all-good output region*, (iii) small toy validations, and (iv) the missing physical bridge.

## Orientation check — before doing mathematics

- **Real YM obstruction:** estimate the spatial dependence of normalized observables under the actual selected interacting hierarchy, across volume, cutoff, branch masks, and physical scale. One-step independent noise does **not** generate a spatial rate.
- **Starting checkpoint:** `ym_reorientation/RESEARCH.md` (Nov. 12) already derived the exterior-score response and a positive finite-spin approximation. The `wet_ym_lab_final_2026-11-12.md` synthesis already covered SU(2) shared noise, source footprints, stochastic observer issues, and the missing retained covariance. Neither should be rediscovered.
- **This run's question:** can differentiating the **full coarse density**, rather than directly differentiating discontinuous fine-field branch choices, identify a smaller source-visible target? Can the existing source `EBound` buy anything distance-dependent without inventing fine-field independence?
- **Intuition retained:** based differentiation/commutation and the cost of relational observations. The proof contract is independent of Groovy.
- **Outcome:** yes to an exact score–Hessian dictionary and a conditional *regular-sector* exponential Hessian bound; no to the unqualified posterior or physical clustering estimate.

## Source pins and scope

Research repository at [`3e4346626680f8ef782d0e2daca99056428d9c7d`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/commit/3e4346626680f8ef782d0e2daca99056428d9c7d); upstream source at [`3456e5e75cf8d4cd558955a5c7638fba2d68f464`](https://github.com/yang-mills-group/OpenAI-YM-20261028/tree/3456e5e75cf8d4cd558955a5c7638fba2d68f464). The repository heads were verified unchanged during the run. No PRs or repositories were modified.

Essential sources, all at the upstream pin:

- [`YM/RG/Block.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean): actual `prediction`, `likelihood`, `noise`, `density`, `chosen`, `noise_mass`.
- [`YM/RG/History.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean): `Rep.exponent`, `Rep.eval`, `Conv`, `Selected`, `Transfer` and `BlockControl.gauge`.
- [`YM/RG/Activities.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean): anchored, cylindrical, gauge-invariant regular `E` and forced `K` labels; per-anchor weighted `EBound` and `KBound`; gas.
- [`YM/RG/Masks.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Masks.lean): `Healthy`, `masked`, `Regular`, `supBounds`, native `BudgetPoint`.
- [`YM/Lattice/Support.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Lattice/Support.lean): connected ball-cover number.
- [`YM/Corona/Fit.lean`, `extent`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Corona/Fit.lean#L84): `separation x y ≤ (4*B+2)*coverNumber B X + 2*B` when both sites are in `X`.
- [`YM/RG/ActivityBounds.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/ActivityBounds.lean): `E_total` and absolute-series consequences.
- [`YM/Extra/MULTISOURCE_TRAJECTORIES/Block.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Extra/MULTISOURCE_TRAJECTORIES/Block.lean): the existing smooth-ambient extension for a **continuous** fine input; its proof does not cover arbitrary merely Borel inputs verbatim.

**Important source correction:** [research PR #6](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/6) reports an upstream trust-zero replay of already-existing producers for all `Branches` hypotheses. The earlier claim that the upstream construction has no such producers is obsolete. [PR #9](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/9) limits a simple Bakry–Émery argument to strong coupling; the present note makes no positive curvature claim.

## 1. Exact score–Hessian dictionary for the **actual** one-step marginal

Fix a selected history, cutoff `N`, volume `p`, level `m<N`, and its step `m+1 → m`. Write `v_f(U)=(A.rep N p (m+1)).eval U`. By the bare endpoint, positivity of the source kernel, and the selected `Transfer`, the full coarse density `v_c(V)=(A.rep N p m).eval V` is positive everywhere. Let

\[
\rho(dZ) = v_f(U)\,S.\mathrm{likelihood}(U,t)\,d\mu_f(U),\quad Z=(U,t),\quad Q_e(Z)=S.\mathrm{prediction}(U,t)_e.
\]

This is a **finite positive measure**, not necessarily probability-normalized; all tags are joint, and site tags are shared. For SU(2) in the fundamental representation let

\[
k_\kappa(g)=Z_\kappa^{-1}\exp[\kappa\operatorname{Re}(g)],\quad
\kappa=S.\mathrm{kernel.penalty}\,A.\beta(N,p,m+1)>0.
\]

Then, literally by the selected source push,

\[
v_c(V)=\int\prod_e k_\kappa(V_eQ_e(Z)^{-1})\,\rho(dZ).
\]

(The global finite normalization of `v_f` is irrelevant to derivatives of `log v_c`.) Let `\pi_V` be the **full** hidden posterior conditional on the entire coarse configuration `V`. For `X∈su(2)` and a specific coarse edge `e`, write

\[
s_e^X(V,Z)=\kappa\operatorname{Re}\big(XV_eQ_e(Z)^{-1}\big).
\]

Use ordered **left** link increments `V_e(t)=exp(tX)V_e`, as in the source's derivative convention. Differentiating the smooth, positive likelihood in the *output*, without differentiating `U↦Q(U,t)` or its cutoff masks, gives the exact identities

\[
\boxed{D_e^X\log v_c(V)=\mathbb E_{\pi_V}s_e^X}\qquad
\boxed{D_f^Y D_e^X\log v_c(V)=\operatorname{Cov}_{\pi_V}(s_e^X,s_f^Y)\quad(e\ne f).}
\]

These are standard latent-variable/observed-information identities, related to the **Louis identity** (Thomas Louis, 1982; DOI `10.1111/j.2517-6161.1982.tb01203.x`), not a novelty claim. Higher mixed derivatives with all distinct edges are corresponding score cumulants. Repeated-edge derivatives contain the extra direct derivatives of `log k`.

The output `v_c` is `C∞` in all links **even when the hidden fine density and branch maps are merely bounded measurable**. Proof: the output kernel and every output derivative are continuous on a compact product of group variables, bounded uniformly over the hidden prediction values. Differentiate under the *finite positive* hidden measure. Positivity gives a smooth logarithm. This is a mathematical strengthening of the input regularity used in the existing upstream `extended_smooth` API, though it is not Lean formalized here. For every selected stage `m<N`, the exact equality of `Rep.eval` with this push forces this global smoothness, despite its piecewise masked representation.

### Universal finite-volume score controls

If `|X|=1` in the quaternion metric, `|s_e^X|≤κ`, so

\[
|D_e^X\log v_c|\le\kappa,\qquad
|D_f^Y D_e^X\log v_c|\le\kappa^2\quad(e\ne f,\ |X|,|Y|\le1).
\]

The second bound uses Cauchy–Schwarz and the variance bound for scores in `[-κ,κ]`, **not** the looser `4κ²`. For the simultaneous product geodesic `V_e(t)=exp(tX_e)V_e`,

\[
\frac{d^2}{dt^2}\log v_c(V(t))\bigg|_{0}
=-\kappa\sum_e|X_e|^2\,\mathbb E_{\pi_V}\operatorname{Re}(V_eQ_e^{-1})
+\operatorname{Var}_{\pi_V}\Big(\sum_e s_e^{X_e}\Big)
\ge -\kappa\sum_e|X_e|^2.
\]

Thus the product-Riemannian Hessian of `log v_c` is bounded below by `-κ I`, for **any** hidden interactions and branch decisions. This is a useful necessary consistency check on candidate density producers, but the wrong curvature sign to prove a Bakry–Émery gap for the physical measure. It is *not* a distance-dependent estimate.

At the coarse endpoint `m=0`, the selected band `β(N,p,1)≤2\hatβ_1` makes these per-edge constants uniform in cutoff `N≥1` and volume `p` for a fixed selected history. At deeper `m`, `κ_m` may grow and no all-stage uniform bound is asserted.

## 2. Exact gauge Ward identity for the mixed Hessian at the flat field

The actual coarse density is gauge invariant by the source `bare_gauge`, `Selected.steps`, `BlockControl.gauge` and Haar invariance. At the identity field `I`, global SU(2) conjugation rotates the three tangent color directions transitively and thus forces the first derivative to vanish, and makes the color-space Hessian isotropic:

\[
D_e^{X_a}\log v_c(I)=0,\quad D_f^{X_b}D_e^{X_a}\log v_c(I)=h_{ef}\delta_{ab}
\]

for any orthonormal `su(2)` basis. Let `B` be the oriented vertex-edge incidence matrix of the coarse graph. Infinitesimal gauge transformations at the identity have link tangent `B^T\lambda`. Gauge invariance and the vanishing first derivative give the **exact graph Ward constraint**

\[
\boxed{hB^T=0.}
\]

For any one fixed color direction, put `C_{ef}=Cov_{\pi_I}(s_e,s_f)` and `r_e=E_{\pi_I}[Re(Q_e^{-1})]`. The diagonal score identity contains a direct `-κr_e` term, while distinct-edge entries do not. Hence

\[
\boxed{\big(C-\kappa\,\mathrm{diag}(r_e)\big)B^T=0.}
\]

This is an exact **posterior covariance cancellation** required by gauge invariance of the *marginal* source density. It does **not** assume the unintegrated site/frame tag choices transform covariantly individually. It is a compact regression invariant for a proposed approximation: checking only off-diagonal raw hidden correlations can obscure the cancellations that make the physical gauge orbit well-defined.

The Ward constraint does not prove any spatial decay: an interacting action can have an arbitrarily long-loop contribution whose Hessian still annihilates gauge gradients. We retain that tension rather than pretending the gauge quotient is automatically local.

## 3. A source-budget **spatial** estimate — only for the regular additive correction on the all-good region

This is the most useful bounded new calculation. It is independent of the source's coefficient-to-integrated-correlation audit and does **not** pretend the generated forced gas is smooth with controlled derivatives.

At one source level let `p` be the actual `BudgetPoint`; put `t=p.threshold>0`, `B=p.B≥1`, `σ=p.supportExponent>0`. Assume the actual `Activities.Valid p δ w`, hence `EBound p δ`. For each regular label `i`, set

- `o_i=(A.reg i).site`, `P_i=(A.reg i).support`, `N_i=coverNumber B P_i`,
- `b_i≥0` with all source derivative `supBounds` through `p.order≥6`,
- `Σ_{i:o_i=x} e^{σN_i} b_i≤δ` for every lattice site `x` (this is exactly the anchor-resolved source `EBound`).

Choose a coarse configuration `V` in the **strict all-good open set**: every face has `chord(faceValue V)<t`. On an open neighborhood of `V`, there are no flags, every `masked E_i=E_i`, and `gas=1` by the source's `gas_one` argument. Write `\mathcal E(V)=A.additive p V=\sum_iE_i(V)` there.

For two unit-norm link tangent directions supported at edges `e` and `f`, with anchor vertices `a=e.1` and `b=f.1` at periodic lattice distance `R=separation(a,b)`, we obtain the **written** inequality

\[
\boxed{\big|D_fD_e\mathcal E(V)\big|
\le K_{\mathrm{reg}}\,e^{-\mu R},\qquad
\mu=\frac{\sigma}{2(4B+2)}.}
\]

Here one explicit **volume-independent** (very conservative) constant is

\[
K_{\mathrm{reg}}=\frac{\delta}{t^2}
\exp\!\left(\frac{2\sigma B}{4B+2}\right)
\left(\frac{1+e^{-\mu/4}}{1-e^{-\mu/4}}\right)^4.
\]

**Derivation and quantifiers.** `RegularFamily.smooth` and `p.supBounds` bound the second left derivative of an individual `E_i` by `b_i/t²`, by scaling the two unit link directions by `t`. Its `LocalOn P_i` means a nonzero mixed derivative must have *both* endpoints of each link inside `P_i`, hence `a,b∈P_i`; also the regular anchor `o_i∈P_i` by construction. Apply the upstream `Corona.extent` lemma twice:

\[
R\le(4B+2)N_i+2B,\qquad
separation(o_i,a)\le(4B+2)N_i+2B.
\]

Add, rearrange and exponentiate to get, with `S=4B+2` and `μ=σ/(2S)`, 

\[
e^{-\sigma N_i}\le e^{2\sigma B/S}\,e^{-\mu R}\,e^{-\mu\,separation(o_i,a)}.
\]

Multiply by the weighted charge `e^{σN_i}b_i`, sum labels at each fixed anchor using the source `EBound`, and then sum anchors. The finite four-dimensional torus sum of `exp(-μ separation(x,a))` is bounded by the displayed infinite `Z^4` product constant, independently of period. The source's `E_total` supplies absolute summability of `b_i`; the common strict all-good neighborhood and the bounded derivatives justify twice differentiating the series termwise. No distributional derivative of threshold masks is taken.

The same proof applies to different unit SU(2) color directions. **Stage dependence:** for a fixed stage `m`, `B,σ,t,δ` are furnished by its chosen calendar/`Conv` and do not vary with finite cutoff `N` or period `p`. In particular, at the physical coarse endpoint `m=0`, the bound is uniform in `N≥1,p` **on the strict all-good set**. A small numerical prefactor is *not* guaranteed; the explicit constant can be enormous.

### Why this controls an actual posterior score component

On the same strict all-good neighborhood, `Rep.eval = exp(R.v·#Sites − R.path.inChannels − \mathcal E)` exactly, since `gas=1`. By the exact selected push and the distinct-link score identity,

\[
\boxed{\left|\operatorname{Cov}_{\pi_V}(s_e,s_f)
+D_fD_e (R.path.inChannels)(V)\right|
\le K_{\mathrm{reg}}e^{-\mu R}\quad(e\ne f).}
\]

This is source-specific: **the generated regular correction to the posterior score covariance is exponentially localized** on the strict all-good region. The reference path action is not omitted—it is explicitly the remaining term. This is a *distance-dependent estimate for a well-defined component of a source-matched response*, not an estimate of the physical connected two-point function.

To promote it one would still need: a similarly supported and derivative-priced estimate for `R.path.inChannels`, including `ell²`, path atoms and signed channels; an actual, normalized treatment of the **bad/forced** region where `gas` need not even be differentiable term by term; a coercive/mixing mechanism for the resulting effective law; and uniform physical separation, cutoff/volume and reconstruction bridges.

## 4. A useful negative: small `KBound` does not bound derivative of `log gas`

`KBound` charges sup norms and support sizes of forced coefficients but does not independently charge their derivatives. A simple positive function `1+ε sin(Mθ)` has sup deviation `ε`, yet its second logarithmic derivative can grow like `ε M²`. Thus even tiny `forcedAllowance` does **not**, by itself, bound the Hessian of the forced-gas logarithm. Nor is `log gas` even defined from `Activities.Valid` alone unless positivity is supplied. In a genuinely **selected** history `gas` must be positive everywhere, because the exact positive push equals `exp(exponent)*gas`. This is a *necessary consistency condition* for the candidate representation, not a standalone proof of it.

The global selected density is smooth despite potentially discontinuous terms in the `Rep` formula; any exact producer must achieve their cancellation at all flag/clip interfaces. A theorem about the regular term on the open all-good stratum therefore cannot be extended blindly to the full measure. A quantitative *bad-region probability/conditional response* estimate is the actual remaining issue.

## 5. Independent local checks and falsifiers

Execute in the accompanying directory:

```bash
python verify.py
python check_regular_sector.py
```

- `verify.py`: 200 independent Haar-gauge orbit samples and 144 mixed-Hessian finite-difference comparisons for a positive, gauge-invariant SU(2) 4-cycle model; exact incidence-null check; 112 independent latent-sign score/covariance calculations at sizes 2,4,16,64; semiconvexity eigenvalue tests; 31 derivative checks of output smoothing with discontinuous hidden data. All passed. Numerical maximum mixed-Hessian error `7.6e-10` on the 4-cycle.
- `check_regular_sector.py`: 45 randomly generated abstract weighted-label tests in a 9⁴ periodic mock lattice, respecting the necessary geometric extent lower bounds and per-anchor budgets. All passed. This validates constant manipulation only; the core inequality is the written argument from source declarations, **not** a numerically discovered theorem.

The positive cycle model has fine density `1+0.25 W_C(U)` and **direct** predictions `Q_e=U_e`, not the source's real branch-dependent predictor. With independent SU(2) noise at `κ=2`, its output density is analytically `1+0.25 a(2)^4 W_C(V)` where `a=I_2/I_1≈0.4331274`. The flat-field Hessian has one nonzero cycle eigenvalue `−0.0348866` and exactly annihilates the incidence gradients; it is an exact **toy gauge-law** control. The global hidden-center-sign example is *not gauge invariant* and makes mixed derivatives nondecaying at arbitrary graph separation, emphasizing that the score identity itself supplies no physical rate.

Not checked: Lean source compilation, complete selected-history construction, `EBound` instantiation for a new history, proof of the entire reference action's Hessian decay, bad-region estimates, physical correlation decay, or any mass-gap/reconstruction theorem. No publication novelty is claimed for Louis/score identities, Ward identities or basic cover-budget estimates. The possible contribution lies in the *source-specific combination and explicit bound*, subject to independent scrutiny.

## 6. Priority for next pass

**First:** audit whether `PathData.Bounds` really suffices for a uniform two-link Hessian estimate of `R.path.inChannels` on the strict all-good stratum, with all long-path and `ell²` support costs. Attempt a written lemma with genuine constants; falsify the anchor and derivative assumptions. Do not merely repeat the easy score identity.

**Second:** determine what a selected-history producer must supply to control `log gas` and rare bad-region contributions in a *normalized* physical estimate. Inspect source's exact forced-gas/contour budgets and whether `KBound` plus positive transfer furnishes any quantitative derivative or probability controls. Construct a small source-compatible negative case if the tempting bound fails.

**Third:** only then ask whether the full score-Hessian decay can be converted into physical connected-correlation decay without a high-temperature Dobrushin assumption (which is inappropriate at the selected coupling). Preserve the source's distinct scalar Fourier/loop couplings, gauge Ward cancellations, and measured support geometry. If the answer is no, name the missing dynamical ingredient rather than invent it.

**Research orientation:** no pressure, no Groovy evangelism. The source gets veto power. One narrow, real bound is preferable to ten charming analogies.

## Addendum: reference-path extension attempted in the same pass

See [`REFERENCE_HESSIAN_CANDIDATE.md`](REFERENCE_HESSIAN_CANDIDATE.md). Using the *actual* `PathData.Bounds` row/atom weighted path-length budgets, I sketched a stronger positive-rate statement for the **full reference path action** on the same strict all-good region. Combining it with the regular `EBound` estimate would produce exponential decay of the **complete mixed posterior score covariance** there, rather than only of its regular-correction component. Explicit conservative candidate constants are provided, including the six face orientations, the `ell²` row-pair term, cubic/quartic/loop atoms, signed-channel transport, winding path reads, and product-Haar SU(2) word derivative estimates.

This is not yet fully verified: the exact normalization-dependent word constants and signed-direction transport need an adversarial source check, and a 190-example quaternion word test is not a proof. Even if the candidate checks out, the strict good-region restriction remains a decisive obstacle. The next pass should scrutinize/falsify this lemma and then seek a genuinely normalized bad-region response estimate—**not** spend the night merely improving the good-sector prefactor.
