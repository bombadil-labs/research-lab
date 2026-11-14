# Yang–Mills Frontier Night Lab — sparse-defect relative decoupling

**Date:** 2026-11-13, 05:07 Eastern scheduled continuation. **Status:** written mathematical lemma / candidate for a selected history; exact finite controls passed; NOT Lean formalized or independently reviewed. No Yang–Mills mass-gap proof. **No repository mutations.**

## 0. Orientation and prior work inspected

**YM-first objective:** Obtain a uniform physical-spatial bound on *normalized selected-law* gauge-invariant correlations, including nonlinear block minimizers, branch flags, shared tags, and exact-cover forced gas, before claiming spectral/continuum decay. The research repository already separates pointwise connected coefficients from the retained covariance; it has **not** closed that gap. The overnight work has established: (i) tag collar conditional separation, (ii) source-matched score–Hessian identities, (iii) rare globally all-good configurations in large volume, (iv) an anchored exact-cover upper bound, a central-link necessary feasibility gate, and an abstract signed/positive counterexample in which an exponentially tiny bridge overwhelms even tinier local covers. See:

- `/mnt/data/ym_night_2026-11-13_0357/NEXT_RUN_HANDOFF.md` and `RESEARCH.md` (read in full before work)
- `/mnt/data/ym_night_2026-11-13_0333/RESEARCH.md` (read; extensive flags)
- `/mnt/data/ym_night_2026-11-13_0000/MERGED_HANDOFF.md` (read)
- Research repo [connected-source bridge](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/3e4346626680f8ef782d0e2daca99056428d9c7d/auto-research/general/2026-11-11-T03-connected-source-bridge/README.md) and [finite-block conditional bounds](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/3e4346626680f8ef782d0e2daca99056428d9c7d/auto-research/general/2026-11-11-T03-block-conditional-bounds/README.md) (re-read this pass; no overlap with their specific results).

**Specific bounded question:** Does a TRUE *selected* push, unlike the previous unconstrained `KBound` toy, force enough local cover weight to turn absolute long-address suppression into relative factorization for two finite, widely separated SU(2) center-link defects? Keep the volume/cutoff/scale quantifiers explicit. Aim for a checkable limited statement, not global mixing; no ECA computation unless an actual YM hypothesis demands it (none did).

## 1. Source pins and dependencies

The default GitHub connector was used to retrieve actual source. Upstream `yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464` was the latest returned upstream commit. Research `rohanarun/yang-mills-mass-gap-auto-research@3e4346626680f8ef782d0e2daca99056428d9c7d` was the latest returned research commit. The PR search returned some older research PR results whose `state` was not supplied; no state/merge assertion is made. All data fetched **read-only**.

| Source | Blob | Relevant definition |
| --- | --- | --- |
| [`YM/RG/Activities.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean) | `68d9b34b5ad48022c1717158da1978f67fffb7c8` | `ForcedFamily.permit`, `reads`, `inventory_sup`, `admissible`, `gas`, `KBound` |
| [`YM/RG/Masks.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Masks.lean) | `67be3989459e1cba1f9840ab4187c817b6738a4a` | `flags`, `inspected`, `UsesFinal.allReads` |
| [`YM/Corona/Fit.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Corona/Fit.lean) | `4c5b9c1d6555f1b3fdccf9fbc0051c965ec4b9d7` | `extent`, connected-cover geometric diameter price |
| [`YM/RG/History.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean) | `33365810cb4e12dac569e2e3b8d5436268614c0f` | `Selected.steps`, `Conv.band`, `Rep.eval`, `Calendar.forcedAllowance` |
| [`YM/RG/PathActions.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/PathActions.lean) | `da99ef6eb9a0467e319ea476f6893d64c7b140de` | central-configuration `inChannels` evaluation |
| [`YM/RG/Block.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean) | `b5b53828c5fb3fe94e1a69a4b0a24625371290ad` | positive product SU(2) output noise, one-link ratio |
| [`YM/Gauge/MatrixGroup.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Gauge/MatrixGroup.lean) | `9db6c958d7502f354bb0562cec862ac6b7fd2364` | `price_range 0..2`, center group values |

## 2. New unconditional gas lemma: approximate factorization for TWO isolated finite masks

**Setup.** Fix a genuine `Activities.Valid p δ w` with `KBound` and the source's parameter `σ=p.supportExponent>0`, `B=p.B≥1`, `w≥0`. Work on the source's four-dimensional periodic coarse lattice with native max separation. Take four center-like configurations `V_0,V_A,V_B,V_AB` with:

1. `V_0=1`; `V_AB` changes the disjoint edge sets of `V_A` and `V_B`, each relative to `V_0`; both endpoints of every changed A (resp. B) edge lie in the corresponding flag set;
2. `flags(V_A)=F_A`, `flags(V_B)=F_B`, `flags(V_AB)=F_A ⊔ F_B`, and `flags(V_0)=∅`; `F_A,F_B` are disjoint finite nonempty site sets;
3. Their minimum site separation is `R=sep(F_A,F_B)≥4`.

Set `f_A=|F_A|`, `f_B=|F_B|`, `f=f_A+f_B`, `L=floor((R-1)/2)`, `D_A=halo_L(F_A)`, `D_B=halo_L(F_B)`. The domains are disjoint by the triangle inequality, and `inspected(S)⊆halo_1(S)` for any support `S` (an elementary plaquette geometry lemma, **not** yet independently Lean-proved). Thus if `support_i⊆D_A`, the complete `UsesFinal` read footprint does not see the B-edge changes, and similarly exchanging A/B. Explicitly `K_i(V_AB)=K_i(V_A)` on all A-short labels, and ditto for B-short; the same applies to `extraTest` and `eligible` where relevant.

Define `Z_A` as the exact-cover gas at `V_A` *restricted to labels whose whole nominal support lies in `D_A`*, and similarly `Z_B`. Define `Z_AB` analogously, restricting **each** label to support contained in either `D_A` or `D_B`. These are absolutely convergent subseries of the genuine gas by [`Activities.gasSeries`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/ActivityBounds.lean).

**Exact algebraic factorization:**

\[
\boxed{Z_{AB}=Z_A Z_B.}
\]

Proof: short addresses split uniquely into A and B because their supports are contained in disjoint `D_A,D_B`; all inventories are nonempty and contained in their own supports; exact coverage of `F_A⊔F_B` becomes separate exact coverage of `F_A` and `F_B`; support compatibility across the two domains is automatic; and the source's actual `UsesFinal` ensures the individual `K_i` coefficients agree between `V_AB` and the respective single-defect configuration. Countable series multiply legitimately by absolute convergence. There is **no assumption of independent fine fields, tags, or positive K** here.

**Quantitative tail.** Let
\[
q_R=\exp\left[-\frac{\sigma}{4B+2}(L-2B)_+\right],\qquad M_k=w(1+w)^{k-1},\qquad T_k=k\,w(1+w)^{k-1}q_R.
\]
For nonzero `F` of size `k`, the previous anchored exact-cover lemma gives `|gas_F|,|Z_F|≤M_k`. If a nonzero exact-cover family contains an address which is NOT short, choose its `inventory` site `x∈F_A` or `x∈F_B`. Its support leaves the respective `halo_L(F_A/F_B)` and contains some `y` with `sep(x,y)>L`. The source's `Corona.extent` implies `coverNumber_B(support)≥(L-2B)_+/(4B+2)`. Removing `exp(σ coverNumber_B)` from the per-site `KBound` gives a summable tail `≤w q_R` for addresses charged to each inventory site. Anchoring the long address and freely summing remaining compatible covers costs at most `(1+w)^(k-1)`. Summing possible inventory anchors yields
\[
|G_A-Z_A|≤T_{f_A},\quad|G_B-Z_B|≤T_{f_B},\quad|G_{AB}-Z_A Z_B|≤T_f.
\]
Since `|G_A|,|Z_A|≤M_{f_A}` and similarly B,
\[
\boxed{|G_{AB}-G_A G_B|≤T_f+T_{f_A}M_{f_B}+T_{f_B}M_{f_A}.}\tag{A}
\]
No division by `G`, no positivity assumption, and no global-flag prefactor: `f` is a *finite defect size*, not total volume. This is stronger than the prior crossing-subseries bound by proving actual **approximate multiplication**, not merely bounding one specially chosen long label.

**Precise proof status:** written combinatorial proof from named source definitions, with finite exact controls. The intended general formal theorem needs (i) Lean lemma `inspected(S)⊆halo_1(S)`; (ii) a formal `KBound` weighted long-address tail; (iii) an absolute-series Fubini/product argument for the short covers; (iv) the source-specific existence and positivity premise separately for the normalized result. **No Lean proof was compiled.**

## 3. New conditional *relative* estimate for true SU(2) center defects

Now assume `G` is fundamental SU(2) and that there is an ACTUAL `History.Selected` at a level `m<N` and period `p`. Let `β_c=H.β(N,p,m)>0`, `β_f=H.β(N,p,m+1)>0`, `λ=H.levels.clock.kernel.penalty>0`, `κ=λβ_f`. Let `t=(H.rep N p m).p.threshold∈(0,1]`, `ℓ=(H.rep N p m).clip.linear>0`, `w=H.levels.clock.forcedAllowance m`, `σ=(H.rep N p m).p.supportExponent>0`, `B=(H.rep N p m).p.B`. Choose two distinct positive coarse links of the same direction, separated so their 14-vertex flag clusters have `R≥4`. Let `V_A,V_B` set the respective link equal to central `−I`, with all other links `I`, and `V_AB` flip both.

On these source configurations the gauge curvature is **zero at every plaquette**, since every holonomy is central `±I`. Every path row / polynomial atom vanishes, and the only `PathData.inChannels` contribution is the clipped base face term. At the identity and the two single-link configurations, the regular additive correction vanishes (same `RegularFamily.at_flat` + masking/local-support argument as the previous checkpoint). The analogous argument works for the pair because every modified link endpoint is flagged. Six -I faces per isolated defect yield exactly:

\[
E(V_0)=E(V_A)=E(V_B)=E(V_{AB})=0,\quad S(V_0)=0,\quad S(V_A)=S(V_B)=s:=12\beta_c\ell t,\quad S(V_{AB})=2s.
\]

Crucial: positive `StepData.noise` applied to a nonzero nonnegative fine density and the `Selected.steps` equality imply for **any** two configurations differing on a single output link
\[
e^{-2\kappa}≤v(V')/v(V)≤e^{2\kappa},\]
from actual `Gauge.price_range`, regardless of hidden correlations. Positivity at every selected level follows inductively from `Selected.starts` (positive bare finest density), positivity of the finite-tag/noise kernel and integration. The representation `v(V)=exp(c-S(V)-E(V))G(V)` and `G(V_0)=1` then imply the *period-independent-in-form* **local floor**
\[
\boxed{G_A,G_B≥e^{s-2\kappa}>0.}\tag{B}
\]
For the two-defect positive-density ratio, the reference and regular terms cancel in the four-point difference:
\[
\boxed{\frac{v(V_{AB})v(V_0)}{v(V_A)v(V_B)}=\frac{G_{AB}}{G_A G_B}.}\tag{C}
\]
Applying (A), (B) with `f_A=f_B=14`, `f=28`, obtains
\[
\boxed{\left|\frac{v(V_{AB})v(V_0)}{v(V_A)v(V_B)}-1\right|
≤\varepsilon_R
:=28w(1+w)^{26}(1+2w)e^{4\kappa-2s}
\exp\left[-\frac{\sigma}{4B+2}\left(\left\lfloor\frac{R-1}{2}\right\rfloor-2B\right)_+\right].}\tag{D}
\]
For `ε_R<1` the **relative log interaction** is controlled:
\[
\boxed{|\log v(V_{AB})+\log v(V_0)-\log v(V_A)-\log v(V_B)|≤-\log(1-\varepsilon_R).}\tag{E}
\]
If `ε_R≤1/2`, the RHS is `≤2 ε_R`.

**Uniformity:** Fix a level `m`. `Conv.band` bounds `β_f≤2 hatBeta(m+1)` independently of cutoff `N≥m+1` and period `p`. `s≥0`; the other `σ,B,w` are frozen stage choices by `Conv.vac`. Thus (D) has a uniform period/cutoff prefactor `28w(1+w)^26(1+2w)exp(8λ hatBeta(m+1))` and positive separation exponent `σ/(2(4B+2))` (up to the floor/`2B` offset). For sequences of allowed periods with lattice separation `R→∞` at **this fixed m**, the logarithmic cross ratio tends to zero uniformly in `N`. That is a **source-shaped pointwise effective-density decoupling of two isolated finite central defects**, NOT a physical connected-correlation/mass-gap estimate.

**Where it stops:** (i) these four configurations have Haar measure zero and typical output flags are extensive; (ii) the constant is awful and not uniform as `m→∞` (`B_m`, `σ_m`, `κ_m` are scale-dependent); (iii) no control for a generic flagged background or arbitrary source insertions, and no control for integrated `Cov_{P_m}(T_α/v_m,T_β/v_m)`; (iv) a conditional theorem assuming existence of Selected, not existence itself; (v) gauge representation and central `−I` require the fundamental SU(2) specialization, not a generic simple gauge group.

## 4. Exact finite adversarial tests

Command: `python verify_sparse_decoupling.py`. Tested eight exact-cover controls, separations `R=8,12,20,30` and both nonnegative and signed coefficients. Each control includes:

- six singleton covers, two local full-cluster covers, two local pair covers, two long one-cluster covers whose eligibility disappears when the opposite cluster is flagged, and two connecting covers;
- exact rational `gas`/`gas_short` sums over admissible support-disjoint, inventory-exact subsets, including the source `K`-eligibility mask;
- exact `Z_AB=Z_A Z_B` and checked actual absolute discrepancies against (A);
- conservative per-site `KBound` using `coverNumber_B(support)≤support.card` for explicitly connected interval supports, with `σ=0.3`, `B=1`, `w=0.4`;
- hypothetical one-link floor check `s=2`, `κ=4` (NOT a selected history) and resulting log ratio;
- exact four-dimensional SU(2) central-link plaquette face checks on side-12 torus: each defect has six -I faces and 14 flag vertices, the two defect flag sets are disjoint, site separation five.

For nonnegative toy controls, log cross ratio fell from ~`4.716e-4` at `R=8` to ~`1.1e-10` at `R=30`. Those are toy values only; they do not test a full selected YM history. The signed controls check the same absolute inequalities without falsely treating cover labels as probabilities. See generated `verification.json` for recorded details. The old `eps=b²` bridge counterexample still demonstrates why `KBound` alone cannot imply **relative** mixing: its arbitrarily tiny `G_A` violates the positive fixed-scale Selected local floor (B) once `b` is sufficiently small. There is no contradiction between the old counterexample and the new conditional theorem.

## 5. What to do in the NEXT run

**Do NOT overgeneralize (E).** The interesting transfer question is whether a localized analogue survives *nonvacuum flagged backgrounds* under an actual conditional law. Specifically, test **conditional cavity normalization**, with a shell of arbitrary exterior flags, rather than a global flag-free reference. The obstacle is that `f` in (A) grows with the global background and the denominator can be tiny; Selected gives only a one-link finite-energy ratio, not a uniform relative bound for arbitrary many background flags. A promising bounded hypothesis to falsify: after conditioning on an annulus and fixing a boundary sector, can the exact-cover partition function be renormalized by local cavity weights with a `KBound`-uniform positive lower floor? Examine `VACUUM_NORMALIZATION/Gas.lean`'s `Sufficient` and `omitted` only after verifying their *unrestricted unit-term* gas does not get silently substituted for `Activities.gas`. Also test whether the pointwise central-defect four-point interaction can constrain the true retained covariance via *actual gauge-invariant observables*; likely it cannot without a new measure-level argument. Ultimately need a uniform scale-compatible physical correlation bound, not a rare-configuration local action estimate.

For future source work: proof obligations in §2 and §3, especially `inspected` support price; keep all quantifiers. No repo writes. Groovy is an intuition resource, not a shortcut.

## 6. Further adversarial finding: the sparse assumption is genuinely essential

After the sparse-defect estimate was verified, I tested whether the same relative normalization survives a long corridor *already populated by flags*. This is the physically relevant regime: the previous finite-energy result proves that flags are extensive at each fixed stage in large volume (even though their guaranteed density may be minuscule).

### 6.1 A mathematically exact cavity countermodel

Take an interval of `R+2` sites, with two endpoint flag bits `A,B` and `R` interior flag bits fixed **on**. Give each site a singleton forced address of positive coefficient `s=1/20`, whose payload is active precisely when that site is flagged. Add one long connected bridge address with inventory all `R+2` sites, support the interval and coefficient `b=s^(R+2)`, active only when the full interval is flagged. All cover configurations are exact and support-disjoint. The four masks `F_0` (all interior only), `F_A`, `F_B`, `F_AB` have partition sums

\[
 G_0=s^R,\quad G_A=G_B=s^{R+1},\quad G_{AB}=2s^{R+2},\qquad
 \boxed{\frac{G_{AB}G_0}{G_A G_B}=2.}
\]

The logarithmic endpoint cross-interaction is **exactly `log 2`, independent of R**. For all masks, every *single flag toggle* changes the gas by a ratio in `{s,2s}`; thus this countermodel has a uniform local finite-energy analogue, rather than the arbitrarily tiny single-defect local covers in the previous toy. With `σ=0.3`, `B=1`, `w=0.1`, the per-site weighted `KBound` is bounded conservatively by `s exp(σ)+s^(R+2) exp(σ(R+2))<w` for `R≥4`. This uses `coverNumber_B(support)≤|support|` for a connected interval, and it is a deliberately generous bound. A uniform local finite-energy floor in *flag-bit* variables plus exact-cover `KBound` is therefore **not** sufficient to deduce relative mixing across an extensive flagged corridor.

**Crucial qualification:** changing one abstract flag bit is not literally changing one output SU(2) link; this toy is NOT a counterexample to any true selected-history theorem.

### 6.2 Geometric upgrade with *actual SU(2) center-link flag sets*

To avoid relying on impossible isolated one-site flags, the new script independently generated six-face / fourteen-vertex flag sets from the genuine four-dimensional central SU(2) link excitation, placed many such flips along a corridor, and checked they remain disjoint. Place `k` background center-link excitations between two endpoint center-link excitations, at center spacings four. Then `F_0` has `14k` actual realizable flagged sites, `F_A,F_B` each have `14(k+1)` and `F_AB` has `14(k+2)`. Assign singleton forced labels of weight `s` for each flagged site, plus a bridge label supported on the connected corridor enclosing `F_AB`, with inventory exactly `F_AB` and weight `b=s^(14(k+2))`.

For `k=2,4,8,12`, the script checks connectedness of this actual four-dimensional support, disjointness of all 14-site flag clusters, a conservative `KBound` upper bound using the real nominal support cardinality, and the exact four-mask identity

\[
 G_0=s^{14k},\quad G_A=G_B=s^{14(k+1)},\quad G_{AB}=2s^{14(k+2)},\quad \frac{G_{AB}G_0}{G_A G_B}=2.
\]

The endpoint separation increases with `k`, but the log interaction remains `log 2`. With a **mock**, explicitly nonselected reference-action increment `s_action=2` per endpoint and `κ=30`, both one-link density-ratio requirements for the *four test configurations* are respected: `exp(-2) s^14` and `2exp(-2)s^14` lie between `exp(-2κ)` and `exp(2κ)`. Thus even satisfying the *necessary* SU(2) output-noise one-link ratio at these four configurations does not close the background cavity gap. The selected history could impose additional constraints elsewhere; this toy does **not** satisfy/prove complete `Activities.Valid` (notably `Moves`), `History.Selected`, or the full smooth output density.

**Why it matters:** the sparse-defect proof has an absolute remainder `w(1+w)^(f-1)` with `f` the number of flags under consideration, and a lower floor based on comparing to an actually flag-free vacuum with only a finite number of modified links. In the extensive-background case, the relevant denominator `G_0` can shrink like `s^(14k)` while the bridge coefficient is also exponentially tiny in `k`; both factors cancel in the **normalized** cross-ratio. The source's per-site `KBound` and local output finite-energy constraints do not automatically supply *relative cavity normalization uniform in all exterior flags*. This is an explicit reason not to promote the successful sparse-defect theorem to a general mixing claim.

The geometric test is still a *source-shaped forced-address interface control* with realizable SU(2) flag masks, not a selected YM history. See `verification.json`, keys `background_cavity_controls` and `real_su2_flag_background_controls`; all checks passed.

### 6.3 Revised next-step discrimination

A useful new theorem must choose one of the following nontrivial inputs rather than claiming it follows from `KBound` alone: (a) a *positive relative* forced-activity/cavity normalization with influence bounds conditioned on every possible exterior mask, including extensive flags; (b) a probability-weighted large-field/contour expansion under the **actual selected normalized law** which bounds the bad-background events that defeat relative normalization; or (c) direct control of the full normalized retained-source covariance bypassing an intermediate pointwise log-gas expansion. The last is closest to the actual mass-gap obligation. The existing `VACUUM_NORMALIZATION/Gas.omitted` bridge only applies to a different unrestricted, unit-term gas until its hypotheses are explicitly transferred.

### 6.4 Important counterweight: the normalized *toy* correlation nevertheless decays

To avoid over-interpreting the background countermodel, normalize its **full abstract binary flag law** on `n=R+2` sites: `P(F) ∝ G(F)`. Since `G(F)=s^|F|` except for the all-flagged configuration, whose weight is doubled, the partition sum is exactly `Z=(1+s)^n+s^n`. Let `p=s/(1+s)`, `q=s^n/Z`. Then this law is the mixture `(1−q) Bernoulli(p)^{⊗n}+q δ_all`, and the unconditional endpoint-flag covariance is exactly

\[
\boxed{\operatorname{Cov}(1_A,1_B)=q(1-q)(1-p)^2,\qquad q\sim\left(\frac{s}{1+s}\right)^n.}
\]

Thus the **worst-case conditional** log interaction remains `log(2)` at arbitrary separation, but the **unconditional** connected covariance decays exponentially because the exceptional all-background-flagged event is rare. The verification script computes this quantity exactly as a rational and records its decimal value, e.g. `~1.06e-8` at four background flags and `~3.43e-109` at eighty. This is not a YM prediction. It demonstrates that failure of a uniform all-boundaries Dobrushin-style criterion is NOT a no-go result for *probability-weighted* physical mixing. The distinction is important: the next YM task should seek a source-justified **annealed** estimate under the true selected output law, not insist without justification that every possible background admits uniform cavity ratios.

## 7. New *actual-output-law* annealed estimate: prescribed dense flag sets are exponentially unlikely

This section moves beyond abstract exact-cover models and uses the real SU(2) `StepData` product noise law. It complements the 03:33 theorem that the globally all-good event is exponentially rare in large volume. Both can hold: flags can be **extensive**, yet a *particular fully flagged extended set* can be exponentially unlikely.

**Setup:** Fix a four-dimensional coarse torus side `n≥4`, the source `StepData` kernel with normalized tag likelihood, fundamental SU(2), `κ=λβ≥0`, and any nonnegative, nonzero, integrable fine input. Let `ν` be its normalized output. Fix `0<t≤1`, the same `Masks.flags t` threshold as the forced activities. Conditional on `(U,tags)`, output links are independent, with SU(2) Haar densities

\[
k_\kappa(vQ_e^{-1})=Z_\kappa^{-1}\exp[-\kappa\,\mathrm{price}(vQ_e^{-1})]\ge e^{-2\kappa}.
\]

The final inequality uses `0≤price≤2` and `0<Z_κ≤1` for `κ≥0`, and is independent of the predicted link `Q_e` and the hidden interacting law.

For any coarse site `x`, let `E_x` be **all positively oriented links appearing on any of the plaquettes touching x**. There are exactly 24 incident 4D plaquettes, whose union contains **56 distinct positive links** (and 33 involved vertices) for side `n≥4`, checked by direct enumeration on sides `4,8,12,16`. Every vertex of these links is in `halo_1({x})`. If all 56 output link matrices lie in the **fixed identity-centered** Haar ball

\[
B_u(1)=\{g:\mathrm{chord}(g)<u\},\quad u=t/8,
\]
then the chord of each four-link incident plaquette product is at most the sum of its four edge chords, `<4u=t/2<t` (bi-invariant unitary chord triangle inequality). Thus **x is certainly unflagged**. This local-good witness need not itself be gauge invariant; its implication for the gauge-invariant flag event is sufficient.

Write `h_t=H(B_{t/8}(1))>0` and

\[
\boxed{\rho_{\kappa,t}:=(e^{-2\kappa}h_t)^{56}>0.}
\]

Independence of the **56 private output links** conditional on all hidden variables implies `P(x unflagged | hidden)≥ρ`. If `x,y` have native max separation at least 3, their 56-link sets are disjoint, hence their local-good witnesses are independent conditional on the hidden variables. For a separated set `X` with pairwise site separation ≥3:

\[
\nu\{X\subseteq\mathrm{flags}_t\}\le(1-\rho_{\kappa,t})^{|X|}.
\]

For an **arbitrary specified** finite site set `Y`, a greedy radius-2 packing selects `X⊆Y` with pairwise separation ≥3 and `|X|≥|Y|/5^4=|Y|/625`. (Each selection removes at most `5^4` candidate sites from `Y`.) Since `Y⊆flags` entails `X⊆flags`,

\[
\boxed{\nu\{Y\subseteq\mathrm{flags}_t\}\le
 (1-\rho_{\kappa,t})^{|Y|/625}
 \le\exp[-\rho_{\kappa,t}|Y|/625].}\tag{F}
\]

This is a **source-matched spatial/probabilistic bound on a specified fully flagged site set**. It assumes no hidden independence, no high-temperature/strong-coupling regime and no regular-sector derivative estimates; it uses only independent *output* noise with uniform positive support. It applies to any normalized nonnegative fine input, then in particular to any selected one-step history if one exists.

**Actual source forced activity consequence.** For any forced address `i` with `ForcedFamily.permit` and bound `|K_i(V)|≤b_i`, `K_i(V)≠0` requires `inventory_i⊆flags_t(V)` (because `eligible` and `inventory_sup`). Therefore (F) implies

\[
\boxed{\mathbb E_\nu |K_i(V)|\le b_i\exp[-\rho_{\kappa,t}\,|\mathrm{inventory}_i|/625].}\tag{G}
\]

This is a new **annealed inventory-size price** on actual source-shaped forced coefficients, in addition to the existing deterministic support-cover price. It is not a logarithmic gas/normalization bound and is not a physical correlation estimate. Signed payloads cause no problem because we bound absolute values. The dependence on `inventory_i` cannot be replaced by `support_i`: a long connector support can carry a tiny inventory, and then (G) gives no separation suppression beyond the original `KBound`.

**Cutoff and volume uniformity, at fixed level only.** For a conditional `History.Selected`, `t_m=Calendar.threshold m>0` is fixed by `Conv.vac`, and `κ=λβ_f≤2λ hatBeta(m+1)` by `Conv.band`. Thus one can replace `ρ` by the positive period-/cutoff-independent

\[
\rho_m^{\rm safe}=
 \big(e^{-4\lambda\widehat\beta(m+1)}\,h_{t_m}\big)^{56}.
\]

The rate `ρ_m/625` is generally **astronomically weak** and certainly not yet uniform as `m→∞`. Exact SU(2) Haar for `u=t/8` is `h_t=(θ−sinθ cosθ)/π` with `θ=2asin(u/2)`; at the illustrative values `t=1, κ=1` the conservative `log10 ρ` is about `−238`, at `t=0.5, κ=2` about `−337`, and at `t=0.2, κ=2` about `−404`. These are arbitrary parameter illustrations, not actual selected couplings. The script verifies the 24-face/56-link geometry and computes these Haar-ball numbers; the conditional probability argument is a written analytic proof, not a Lean compilation.

**Adversarial scope:** (F) addresses the special *fully saturated prescribed bad background* in §6. It cannot imply that *every* long forced address is rare: an address may traverse a mostly good corridor with only a small inventory, although then its long support is geometrically expensive under `KBound`. Nor does it automatically give control of ratios of partition functions, since probability weighting of the numerator and denominator may differ. It does, however, suggest a rigorous two-currency strategy: 

- long nominal supports are charged by `exp(σ coverNumber_B)` from `KBound`;
- *large actual inventories* are charged by the additional annealed `exp(ρ_m|inventory|/625)` from output minorization.

Determining whether these two currencies suffice for a **probability-weighted cavity** or a fully integrated marked-source covariance estimate is the next nontrivial task; no claim that they do is made.
