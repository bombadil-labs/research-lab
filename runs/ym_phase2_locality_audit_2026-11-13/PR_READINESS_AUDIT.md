# Yang–Mills Phase II — Independent locality PR-readiness audit

**Audit date:** 2026-11-13, Eastern. **Disposition:** **NARROW / HOLD** (not yet submit). No remote writes.

## Orientation and checkpoint consumed

The specific obligation was an exponentially decaying *mixed finite-difference* estimate for the ACTUAL **reference-plus-regular** part of `RG.Rep.exponent` on **arbitrary flagged coarse configurations**, not an estimate for the signed `Activities.gas`, full selected coarse density, retained posterior, or physical Yang–Mills covariance. The 08:00 overnight `RESEARCH.md` and cumulative ledger were read from `/mnt/data/ym_night_2026-11-13_0800/`; the claimed explicit coefficient formula and its own finite controls were used as adversarial targets, not accepted as independent proof. No Groovy analysis was performed. All mathematical source retrieval used the default GitHub connector (`mcp__GitHub__`), with no mutation.

## Pinned sources and corrected current status

Upstream `yang-mills-group/OpenAI-YM-20261028`: latest returned `3456e5e75cf8d4cd558955a5c7638fba2d68f464`, also the source pin. Source modules at this pin:

- [`YM/RG/PathActions.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/PathActions.lean): `Slot.eval`/`covered`/`length`, `Atom.stencil`/`footprint`/`placed`, `PathData.Bounds`, `ell`, `kept`, `baseTerm`, `principal`, `inChannels`.
- [`YM/RG/Activities.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean): `RegularFamily.smooth`, per-address `EBound`, masked `regularOccurrence`, `additive`.
- [`YM/RG/Masks.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Masks.lean): `flags`, `Healthy`, `masked`, `inspected`, `Regular.sites`, `supBounds`, `BudgetPoint`.
- [`YM/RG/ActivityBounds.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/ActivityBounds.lean): `ESeries` and absolute domination/summability.
- [`YM/RG/History.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean): `Rep.exponent/eval`, `Lawful`, `Conv`, `Selected`.
- [`YM/Corona/Fit.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Corona/Fit.lean): theorem `extent` on `coverNumber`.
- [`YM/Lattice/Support.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Lattice/Support.lean): connected-ball `covers`, `coverNumber`, `halo`.
- [`YM/Wilson/Symmetry.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Wilson/Symmetry.lean): signed pull/push symmetry background.

Research repo `rohanarun/yang-mills-mass-gap-auto-research`: latest returned `ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6`. PRs **#4, #5, #6, #7, #8, #9 are now closed and merged**, confirmed individually via `get_pr_info`; zero open PRs were returned. Overnight status reporting them as open is stale. Source-matched predecessor: [connected-source bridge](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6/auto-research/general/2026-11-11-T03-connected-source-bridge/README.md) has an independently Lean-checked **abstract coefficient** support-decay theorem (not full `Rep` action). [Block-conditional audit](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/blob/ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6/auto-research/general/2026-11-11-T03-block-conditional-bounds/README.md) already notices finite-radius `kept`, the enlarged `inspected` support, and the need for a crossing budget. Do **not** claim those observations or the general exponential-weight argument as new discoveries. No equivalently complete source-instantiated result was found in this targeted search; absence is **not** proved.

## Proposed theorem, with quantifiers

Fix any four-dimensional `Site n` torus and the source SU(2) gauge, any `R : RG.Rep SU2 n` with `R.Lawful σ C Λ δ w` (in fact, only `PathData.Bounds` and `Activities.EBound` components are used). Let `σ>0`, `C,Λ,δ>=0`, `R.p.B=B>0`, `τ=R.p.threshold` with `0<τ<=1`, `η=R.p.supportExponent>0`, and `ρ=R.clip.relaxation>0`. `β=R.beta∈ℝ` need not be positive. Define

\[
T(V)=R.path.inChannels\ R.clip\ R.p\ R.beta\ V+R.activities.additive\ R.p\ V.
\]

For two *distinct* positively oriented link variables `e≠f` with endpoint distance `D=d(e,f)>=2`, any base `V`, any two replacement group elements `u,v∈SU(2)`, form the four configurations `V`, `V^e`, `V^f`, `V^{ef}` by independently replacing links `e,f` (other links unchanged) and put

\[
\Delta_e\Delta_f T(V)=T(V^{ef})-T(V^e)-T(V^f)+T(V).
\]

Define `M=4B+2`, `h=⌈ρ log(2/τ)⌉+2` and, for `a>0`,

\[
S_4(a)=2\sum_{r=0}^{\infty}(2r+1)^4e^{-ar}.
\]

The **written candidate**, not formalized, is

\[
\begin{split}
|\Delta_e\Delta_fT(V)|\leq {} &
 A_p e^{-\sigma D/4}+A_Ee^{-\eta D/(2M)},\\
A_p={}&S_4(\sigma/2)e^{\sigma h}
       (48|\beta|C^2+16\Lambda+96|\beta|C),\\
A_E={}&4\delta e^{\eta(2B+2)/M}S_4(\eta/(2M)).
\end{split}
\]

At a fixed selected level `m`, `Conv` supplies `B,τ,ρ,σ,η,C,Λ,δ` from the `m`-level schedule, and `Conv.band` bounds `|β|` uniformly over ultraviolet cutoff `N>=m` and volume index `p`. The resulting **fixed-m constants** can be made independent of `N,p`, conditional on `History.Selected`; the theorem itself does not need a selected history. **No common positive physical rate across all m is claimed.**

## Independent proof audit

**A. General cylinder estimate — derivation checks out at written level.** A local term `f_{x,i}` of amplitude `M_0 b_i`, with full link-read radius `L_i+h` about x, has zero mixed difference unless **both** altered links lie in that read set. For `a=d(x,e), b=d(x,f), D=d(e,f)`, triangle inequalities give `D≤a+b` and `max(a,b)≥a/2+D/4`. Therefore any contributing cylinder has `L_i≥a/2+D/4−h`. Weighted sum `Σ_i b_i e^{σ L_i}≤Q` implies

`Σ_{x,i}|Δ_eΔ_f f_{x,i}| ≤ 4 M_0 Q S4(σ/2) exp(σh) exp(−σD/4)`.

The shell bound is uniform over periodic volume: the cardinality of a distance-`r` site ball around either endpoint is ≤(2r+1)^4; the two endpoints account for the prefactor 2 in S4.

**B. `PathData.kept` — appears safe at fixed stage, but source wrapper is unformalized.** By `G.chord_le_two`, a face with anchor distance ≥`ceil(ρ log(2/τ))` from x automatically passes `chord≤τ exp(distance/ρ)`. Its four link reads lie within one lattice step of the anchor. Hence the full predicate is cylindrical with h at most `ceil(ρ log(2/τ))+2`, including any safety for positive-oriented link endpoints. This handles discontinuities without differentiability. The radius grows when τ decreases; uniform-in-scale behavior is not implied.

**C. Quadratic transported rows — checked algebraically, not in Lean.** `Slot.eval_norm ≤2` and `Slot.covered`, plus `Σ_i |row_i|e^{σ length_i}≤C`, let us expand each `||ell||²/2` into an absolutely convergent double sum. The pair term has absolute value ≤`2 |row_i row_j|`; weight and footprint lengths are at most the sums of individual lengths plus the `kept` radius. There are six positive plaquette axes in four dimensions, yielding `48 |β| C²` in the prefactor before the shell and halo factors. Need exact Lean receipts for double-series Fubini and the one-link/signed-pull footprint.

**D. Two-, three- and four-leg atoms — checked algebraically, not formally.** A k-leg `Atom.placed` is the unmasked product times a `Healthy` mask on `Atom.footprint`. The unmasked amplitude is ≤`2^k magnitude`; its path reads are within `Atom.length` and mask reads within `inspected(footprint)⊆halo_1(footprint)`. Apply weighted cylinder bound with `M0=2^k`; coefficient `4M0` gives `16Λ`, `32|β|C`, and `64|β|C`. The signed-channel average preserves bounds provided one proves that `pull s 0` maps each single-link replacement to one replacement at a reflected/translated edge (or its inversion) preserving endpoint separation.

**E. Regular masked activities — checked source logic, not formal.** `Regular.sites : LocalOn P E_i`, `RegularFamily.smooth`, and `supBounds` supply |E_i|≤b_i **where healthy**, while the mask is zero otherwise. Flag dependence extends only to `inspected P` (`Masks.flags_agree`). Every changed link that can affect the masked term lies within one step of some site in P. With anchor o∈P and `N_i=coverNumber_B P`, `Corona.extent` implies `d(o,e)≤MN_i+2B+1` and `D≤MN_i+2B+2`. Hence `N_i≥[D+d(o,e)−2(2B+2)]/(2M)`; `EBound` charges `Σ_{i:anchor=o} b_i e^{ηN_i}≤δ`. Together with the shell majorant this gives `A_E`. The concrete source-geometry inequalities still need formal construction of the witnesses `y_e,y_f∈P` from `LocalOn` and `inspected`.

**F. Clipped face term and signed channels.** Each `clipped(chord(faceValue))` reads the four links of one elementary face. No face can contain both distinct altered link variables if `D>=2`, hence its two-link difference is zero. `principal` has only finitely many placements x and faces; `inChannels` averages whole pulled actions. Verify exact changed-link mapping in Lean.

**G. Summability.** `ActivityBounds.ESeries` already supplies global domination of `regularOccurrence`; finite regrouping by anchor and the per-anchor exponential budget justify the writeup's absolute exchanges. `PathData.ell_dominated`, the row product budget, and `atom_dominated` supply the analogous absolute majorants. A formal theorem still must prove the *weighted* rearrangements in the exact types and avoid assuming summability of a signed series from a bare `tsum`.

**No definite counterexample found to the qualitative or quoted quantitative fixed-stage bound.** This does not establish a proof. The strongest concern is whether all the read-footprint witness inequalities and regroupings, especially under signed pull and winding cover paths, can be established in the actual Lean library without an unlisted assumption. The upstream `Slot.covered`, `Regular.sites`, `Masks.flags_agree`, `Corona.extent` already provide much of the needed machinery; they do not yet provide the assembled theorem.

## Finite exact and numerical controls completed

Command actually run:

`python /mnt/data/ym_phase2_locality_audit_2026-11-13/check_geometry.py`

Result: exit 0. Tested 4D torus sides **3,4,5,7**, `80` sampled geometries per side, 3500 per-side distance inequalities, periodic signed walks of length ≤10 with elementary face stencil, complete `inspected(P)` and halo containment, `kept` local link perturbations in the actual SU(2) center ±1 sector for variable threshold/relaxation, elementary-face separation, universal shell comparisons at exponents 0.2,0.8,1.5; additionally **500 exact rational discontinuous cylinders**, including signs, with zero two-link differences whenever one changed link is outside the term's read set. Output `verification.json`.

Limitations: These are geometric, center-sector, and abstract-cylinder tests. They do **not** verify a real, general SU(2) `PathData` action, the source's countably infinite rows, `History.Selected`, gauge reflections in Lean, or the final theorem. The checker is separate from the 08:00 script and does not reproduce its tests verbatim.

**Stage failure mode (not a contradiction to fixed-stage theorem):** If `ρ=1,σ=1`, the *halo part* `exp(σh)` grows from about `20.1` at `τ=1` to about `2.42×10^7` at `τ=10^-6`. Therefore the derived fixed-stage certificate alone supplies no uniform rate/prefactor across running stages; no physical decay or gap claim is justified.

## PR decision: NARROW / HOLD

- **Positive:** a concrete and apparently sound source-level claim on the entire reference plus regular action in **arbitrary flags**, more useful than another good-sector Hessian bound. It could be a reviewable non-physical supporting lemma. Quantifiers and constants are explicit, and source assumptions appear sufficient for a *written* derivation.
- **Negative:** the geometric/cylinder technique is elementary, `kept` finite radius and flag-read inflation already occur in the research repository, and source-instantiated Lean proof is missing. No novel physical estimate or extension to `log gas`/posterior covariance follows.
- **Recommendation:** First submit **no PR**. Narrow to a Lean lemma for the regular masked `additive` contribution plus a general weighted-cylinder lemma, then independently instantiate the path terms (quadratic double series, atoms, signed channels), audit and combine. Only after source-level Lean checking (with `--trust=0` and axiom report) and duplicate search should a research PR be considered. If formalization requires extra locality assumptions not in `Lawful`, report and archive that failure; do not patch it by assuming the desired bound.

## Physical non-claims and next priorities

`Rep.eval(V)=exp(v·#sites−T(V)) * gas(V)`; the sign-changing, exact-cover gas has no established uniform **relative** log-difference bound in extensive flagged backgrounds. Even if `ΔΔT` is exponentially small, `ΔΔlog gas` can retain long-range effects, and physical connected correlations require an additional normalized mixing estimate. Nothing here constructs a selected history, bounds physical correlation decay, or proves a mass gap. The next separable work is the real retained-posterior/loop-response problem, not further optimization of this exponent.
