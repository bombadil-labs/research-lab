# Second spike: does the *entire reference action* have a good-sector spatial Hessian budget?

**Research status:** a source-inspected, written SU(2)-fundamental candidate lemma with explicit conservative constants. I have checked the defining paths, weights, color normalization, and 190 independent word-derivative examples. **This is not a Lean formalization or an independent proof review.** It is intended for adversarial scrutiny in the next pass before being promoted to a fully verified source theorem.

## Why this is the critical next refinement

The first note obtains, for the exact selected one-step coarse density on the strict all-good open region,

\[
\mathrm{Cov}_{\pi_V}(s_e,s_f)
=-D_eD_f\bigl(R.path.inChannels\bigr)(V)
-D_eD_f\bigl(R.activities.additive\bigr)(V)
\quad(e\ne f).
\]

The second term already has a weighted exponential estimate by `EBound`. To obtain exponential decay of the *whole score covariance on this open region*, we need the same for the reference path action, not another generic channel-noise bound.

## Path support and derivative pricing directly from `PathActions.lean`

A `Slot` consists of an explicit walk plus a plaquette at its endpoint. Its `length=walk.length+4`, and its stencil includes the complete walk reads and the plaquette reads. Every edge-anchor site in that stencil is within periodic maximum-distance `length` of the Slot's placement site. The `Slot.covered` theorem formalizes that it is truly a local function of this stencil. In the fundamental SU(2) representation, its value is the imaginary quaternion component of a conjugated plaquette; it can be written as the imaginary part of a word of length at most `2*Slot.length`. A unit left increment in a link that appears multiple times differentiates at most as many factors as the word length. Thus, in the SU(2) physical color norm, convenient loose bounds for the first and second derivatives are:

\[
\|D_e\mathrm{Slot.eval}\|\le2\ell,
\qquad \|D_fD_e\mathrm{Slot.eval}\|\le4\ell^2.
\]

The first derivative is zero if the link does not belong to the stencil; the second is zero unless *both* links do. Multiple reads or wraparound paths are already charged by the literal walk length, not collapsed to shortest torus distance. These bounds use the unit-quaternion multiplication norm and `G.colorMat`'s physical normalization from [`Colors.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Gauge/Colors.lean), specialized to the fundamental representation.

For a `k`-leg `Atom` with total length `L`, expanding its coordinate polynomial yields the conservative estimate

\[
|D_eD_f\mathrm{Atom.unmasked}|\le3\cdot2^k\,\mathrm{magnitude}\,L^2,
\]

and again the derivative is zero unless both edges belong to its full translated stencil. The source only uses `k=2,3,4` in the reference path action. The `Bounds` budgets charge `magnitude * exp(σ_path*L)` for each atom, and their sums are bounded by `Λ, C, C` respectively.

The `ell` row associated with a face is a weighted sum of Slot values. Source `Bounds.rows` charges `Σ|a_i|exp(σ_path*length_i)≤C`. On the strict all-good region, `kept=true` for every face. For the mixed Hessian of `||ell||²/2`, the product rule gives `〈D_e ell,D_f ell〉+〈ell,D_eD_f ell〉`. Charging an ordered pair of rows by `length_i+length_j` and using `|ell|≤2C`, the *per-face* weighted coefficient is bounded by `9 C²` times a universal length/Haar geometry factor. There are six plaquette orientations per site in dimension four.

Also on the strict all-good region, `clipped c t chord` reduces **exactly** to `c.direct*price(face)` via `chord²=2*price`; mixed derivatives of this local term are zero for edges that do not share a plaquette, so they incur no long-distance cost. The source's signed orientation average preserves absolute derivative bounds because each signed transform only permutes/inverts links and preserves periodic separation.

## Geometric conversion and a conservative explicit constant

Let `σ=σ_path>0`, `C,Λ` be the source's `PathData.Bounds` numerical budgets and `β` the actual `Rep.beta`. Set

\[
 a=\sigma/8,\quad
 M_\sigma=\frac{16e^{-2}}{\sigma^2},\quad
 S_\sigma=\left(\frac{1+e^{-\sigma/16}}{1-e^{-\sigma/16}}\right)^4.
\]

For any relevant path or atom collection of total length `L`, with placed anchor `x`, first edge-anchor `e.1`, and edge-anchor separation `R`, source path geometry implies

\[
L\ge \max\{R/2,\ \mathrm{separation}(x,e.1)\}.
\]

Here `L` is the Atom's total leg length, one row's length (if both directions hit that row), or the *sum* of two row lengths when taking the first-derivative product in `ell²`. Splitting `L² e^{-σL}= (L²e^{-σL/2})e^{-σL/2}` produces

\[
L^2e^{-\sigma L}\le M_\sigma\,e^{-aR}
 e^{-(\sigma/4)\mathrm{separation}(x,e.1)}.
\]

Summing placed anchors over the periodic four-dimensional lattice costs at most `S_σ`, independent of its side length. All of this remains valid for winding literal paths because their budget measures actual traversed length.

If the SU(2) word derivatives above are accepted with the stated normalization, the source budgets consequently imply the **candidate bound**

\[
|D_fD_e(R.path.inChannels)(V)|
\le K_{path}\,e^{-\sigma R/8},
\]

with one deliberately excessive choice

\[
K_{path}=
96|\beta|\,c.direct\,e^{\sigma/8}
+M_\sigma S_\sigma
 \Big(|\beta|(54C^2+72C)+12\Lambda\Big).
\]

The terms are, respectively: local plaquette price (max 16 per plaquette derivative and at most six incident plaquettes); six face orientations times `9C²` for the `ell²` row; `3*2³+3*2⁴=72` for the cubic/quartic atom series; and `3*2²=12` for the spin-two-leg loop atom series. No claim is made that these coefficients are sharp. If any of the path/color bounds is stricter than justified, replace the corresponding numeric factors by representation-dependent finite constants; the **positive rate and period-independent structure** are the important part.

**Result if validated:** combine this with the earlier source `EBound` estimate to get

\[
|\mathrm{Cov}_{\pi_V}(s_e,s_f)|
\le K_{path}e^{-\sigma_{path}R/8}
+K_{reg}e^{-\sigma_{reg}R/[2(4B+2)]}
\quad(e\ne f),
\]

at every **strict all-good coarse output** `V` for the actual selected history. At a fixed selected stage, both prefactors and rates would be uniform in the cutoff and period. This is a genuine distance-dependent bound for the **score covariance conditioned on all coarse links in an open field sector**, not for the physical connected loop correlation.

### Critical limits

1. **Bad fields remain:** forced `gas` can be nonsmooth termwise and its absolute `KBound` does not price derivatives of `log gas`. Selected push smoothness forces cancellations across strata but gives no *spatially decaying* control of those derivatives by itself.
2. **Strong-conditioning issue:** the `π_V` above conditions on *all* coarse links. Physical Wilson-loop covariances integrate over coarse configurations and can retain long-range dependence even if conditional mixed derivatives are small on a limited good sector. The existing connected-source bridge carefully distinguishes coefficient-locality from normalized retained-field covariance.
3. **Dimension/physical units:** a positive lattice rate at one selected stage is not yet a positive physical mass gap. The rate and prefactor must survive limits and connect to the physical temporal correlations of a dense reconstructed observable family.
4. **Not yet formally checked:** this complete reference-path Hessian bound is a source-matched derivation proposal. An adversarial pass should rederive the exact derivative constants from the `G.Color` normalization, verify the `Signed.pull` transformation of directions and count, check all placements and nonwrapping cases, and try a counterexample exploiting repeated/winding reads before treating the explicit `K_path` as established.

## Local test

`python check_path_derivatives.py` executes 190 randomly generated repeated/inverted unit-quaternion words of length 4–44, comparing finite-difference first and mixed second derivatives against the general `L` and `L²` bounds. Both bounds passed; maximum ratios are recorded in `path_derivative_verification.json`. This is a useful attempt at falsifying the constant choices, but a finite toy cannot prove a universal derivative estimate or verify the source's entire `PathData` definition.

## Next decision

The most promising continuation is to attack **the bad-field bridge** now rather than refining prefactors. If we cannot control the log-gas response probabilistically under the actual normalized selected law, the all-good exponential score bound—however clean—cannot be promoted to a mass-gap route. That would be a useful negative finding, not a reason to resurrect CA experiments.
