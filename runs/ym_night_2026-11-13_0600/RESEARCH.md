# Yang–Mills Frontier Night Lab — 06:00 ET: 24-chord stars and read-14 concentration

**Date:** Friday 2026-11-13, ~06:00 America/New_York. **State:** written source-matched measure lemma with executable finite-geometry checks; not Lean-formalized, not peer reviewed. **No mass-gap theorem, no physical connected-correlation bound, no remote repository mutation.**

## 0. Research orientation and inspected prior checkpoint

The real task is uniform (cutoff, volume, selected history and scale) decay of normalized *gauge-invariant* connected correlations for the selected nonlinear SU(2) RG push, including all masks/tags and exact-cover forced gas. Earlier passes extracted source-matched algebraic identities and an unnormalized connected-support price but found the relative/cavity normalization gap. The 05:07 handoff `../ym_night_2026-11-13_0507/NEXT_RUN_HANDOFF.md` and its RESEARCH.md were read, as were the earlier 03:57 and 03:33 findings. The prior result `P(Y⊆flags)≤exp(-ρ_old |Y|/625)` charged a 56-link identity-centered local-good witness with radius `t/8`, a greedy 625-site packing, and `ρ_old=(e^{-2κ}H(B_{t/8}(1)))^56`. Goal here: verify whether exact source geometry allows a more efficient local-good certificate, and whether that leads to stronger *true pushed-law* annealed estimates without claiming physical mixing. No ECA computation needed.

## 1. Fresh GitHub connector pins and upstream definitions

The **default** `mcp__GitHub__` connector returned latest upstream commit [`3456e5e75cf8d4cd558955a5c7638fba2d68f464`](https://github.com/yang-mills-group/OpenAI-YM-20261028/commit/3456e5e75cf8d4cd558955a5c7638fba2d68f464) and latest research commit [`3e4346626680f8ef782d0e2daca99056428d9c7d`](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/commit/3e4346626680f8ef782d0e2daca99056428d9c7d), both unchanged from previous pass. Groovy repository latest [`b7dae73753ae4910f5373422d4dd76635c24e6bc`](https://github.com/bombadil-labs/groovy-commutator/commit/b7dae73753ae4910f5373422d4dd76635c24e6bc). `search_prs` reported zero open PRs for the upstream and research repositories; Groovy has open research PRs including #330 and #329. No claims about historical PR states.

Source pin and blob references:

- [`YM/RG/Block.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean), blob `b5b53828c5fb3fe94e1a69a4b0a24625371290ad`: `StepData.likelihood` is the normalized joint tag law (`chosen`); conditional on `(U,tags)`, `noise` is a **product over output links** with translated density `kκ`, where `κ=β×kernel.penalty≥0`. This is the only independence used.
- [`YM/RG/Masks.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Masks.lean), blob `67be3989459e1cba1f9840ab4187c817b6738a4a`: site x flagged iff it touches a plaquette with `G.chord(faceValue)>t`; fixed output-link read stencil.
- [`YM/Gauge/MatrixGroup.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Gauge/MatrixGroup.lean): `price=1−normalized trace.re`, `chord=normalized Frobenius norm ||mat g−I||/sqrt(repDim)`, `chord²=2 price`, `chord` invariant under inverse/conjugation.
- [`YM/RG/Activities.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean), blob `68d9b34b5ad48022c1717158da1978f67fffb7c8`: `ForcedFamily.permit`, exact-cover `admissible`, fixed inventories, and per-site weighted `KBound`.
- [`YM/RG/History.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean), blob `33365810cb4e12dac569e2e3b8d5436268614c0f`: `Calendar.threshold`, `hatBeta`, `monitor`, `Conv.band`, `Selected` conditional history.
- [`YM/Lattice/Scale.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Lattice/Scale.lean), blob `4efad799c5afc57f59cda001d6708a6f88de80df`: scale divergence.
- [`YM/SectorNext/VACUUM_NORMALIZATION/Gas.lean`](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/SectorNext/VACUUM_NORMALIZATION/Gas.lean), blob `d4a8afb2d009284d81eb9fa0b91e69fce0c9da6e`: `stock` / `fumes` sums **all allowed subfamilies with an empty term**, not the exact-cover forced gas of `Activities.lean`. Its deletion and positivity estimates cannot automatically be transferred to the exact-cover gas.

## 2. The star is a 24-chord cycle basis, not a 56-edge independent event

For a site x of the four-dimensional periodic lattice of side `n≥4`, the set of plaquettes touching x consists of `6 axis-pairs × 4 sign choices = 24` plaquettes. Their 1-skeleton has exactly `33` vertices: x, its `8` axial neighbors `x±e_i`, and `24` diagonal corners `x±e_i±e_j`. It contains exactly `56` undirected/positively oriented physical links: `8` spokes from x and `48` edges from axial neighbors to diagonal corners.

Construct a **spanning tree of 32 links** as follows: retain all eight spokes, then for each of the 24 distinct diagonal corners retain exactly one of the two outer edges connecting it to an axial neighbor. Every diagonal corner is a leaf attached to a spoke, so this is connected and acyclic. The `24` omitted outer edges are distinct *chords*. Every one of the 24 plaquettes then contains **exactly three tree edges and exactly one unique chord**. Consequently, after fixing the tree-link variables, each plaquette holonomy is a left/right translate (and possibly inverse/conjugate) of its **own** chord variable, with no chord shared by two plaquettes.

This is an exact finite graph construction, with NO choice of gauge fixing in the probability measure and no claim that distinct noise predictions are independent. In particular, at `κ=0`, output links are product Haar and the **24 touching plaquette holonomies are themselves independent Haar**; the change of variables is a product of Haar-preserving translations/inversions conditional on the tree values.

`verify_star_readk.py` constructs these graphs explicitly on tori n=4,8,12; at each tested side it verifies: 24 faces, 33 vertices, 56 links, 32 tree links, 24 unique chords, 3 tree + 1 chord per face. This combinatorial script is not a Lean verification.

## 3. Improved actual-output minorization / local-good theorem

Write `κ=β λ≥0` and let `ν` be the **normalized selected one-step output**, or more generally the output of any normalized nonnegative fine input and source-normalized tags. Conditional on all hidden fields and tags, each positively oriented link V_e has density

`kκ(V_e Q_e^{-1}) = Zκ^{-1} exp[-κ price(V_e Q_e^{-1})] ≥ e^{-2κ}`

relative to probability Haar, since `0≤price≤2` and `Zκ≤1` for κ≥0. This remains true after conditioning on other output links and on the local tree links. For any fixed tree-link realization, choose for each chord e its unique tree-determined value `g_e^*(tree)` that would make its plaquette holonomy exactly I. The acceptable chord interval `{g : G.chord(g(g_e^*)^{-1})<t}` has Haar mass

`h(t) := H{g : G.chord(g)<t}`

by bi-invariance. Because each plaquette has a private chord, if all 24 chord links lie in their corresponding ball of **radius t** (not t/8), all touching plaquettes obey `chord<t`, hence x is unflagged. The chord events are independent *conditional on hidden variables and tree links*, and the local-good conditional probability is therefore at least

`ρ24(κ,t) := (e^{-2κ} h(t))^24`.

Thus for every x, **even after conditioning on output links outside the 56-edge star**,

`Pν(x not flagged | V_{E_x^c}) ≥ ρ24(κ,t)` almost surely.

This includes all branch-mask correlations in the hidden posterior and works without a selected-history existence theorem. The *site event* is gauge invariant even though the tree-determined chord targets depend on a particular link representation. A stricter improvement is possible using exact `Zκ` in the one-link minorization, but that is not the bottleneck and is not pursued here.

For fundamental SU(2) Haar, the chord ball is exact:

`h(t) = [θ − sin θ cos θ]/π`, `θ = 2 arcsin(t/2)`, for 0<t≤2.

At t=1, κ=0, `h(1)≈0.1955011095` and the **exact**, not merely bounded, site-good probability under Haar output is `h(1)^24≈9.71810155×10^(-18)`. At t=1, κ=1 the conservative new floor is `ρ24≈1.38499×10^(-38)`, compared with the previous 56-link floor of order `10^(-238)`. Parameters κ=0,1 are diagnostic illustrations, not actual selected-history couplings.

## 4. Read-14 theorem improves 625 packing: annealed concentration on every prescribed region

A fixed positive link e belongs to exactly six unoriented plaquettes (two for each perpendicular axis), and the union of the 4 site-vertices touched by those plaquettes has exactly `2 + 2×6 = 14` sites on a torus of side n≥4. Equivalently **each independent output link is read by exactly 14 distinct site-flag indicators**. The script verifies global link read multiplicity 14 on all 1024, 16384 and 82944 positive links for n=4,8,12 respectively. These events form a **read-14 family** conditional on the hidden fields/tags.

The appropriate general probability theorem is NOT novel. It is Finner's generalized Hölder inequality, and the read-k Chernoff bound of Gavinsky, Lovett, Saks, and Srinivasan, *A Tail Bound for Read-k Families of Functions*, Random Structures & Algorithms 47 (2015), 99–108, DOI [10.1002/rsa.20532](https://doi.org/10.1002/rsa.20532) (preprint [arXiv:1205.1478](https://arxiv.org/abs/1205.1478)). Source-specific novelty here lies in the 24-chord conditional probability and the **14-read** incidence audit of the actual RG output flags, NOT in the known concentration inequality.

Let `G_x=1{x unflagged}` and `Y` any predetermined set of m coarse sites (not chosen adaptively from the output). Conditional on hidden variables, the output links are independent and `P(G_x=1|hidden)≥ρ24` uniformly. Applying read-14 generalized Hölder to `f_x=1−G_x` yields

`Pν(Y⊆flags) ≤ (1−ρ24)^(m/14) = exp(-γ24 m)`

with exact symbolic `γ24 := -log(1−ρ24)/14 > 0`.

More generally, for any `0≤a<ρ24`, read-14 exponential-moment Hölder yields

`Pν( sum_{x∈Y} G_x ≤ a m ) ≤ exp[-(m/14) D_Ber(a || ρ24)]`,

where `D_Ber(a||p)=a log(a/p)+(1−a)log((1−a)/(1−p))`. Proof sketch: for λ≥0, conditional on hidden,

`E exp(-λ∑_Y G_x) ≤ ∏_Y (E exp(-14λG_x))^(1/14) ≤ (1−ρ24+ρ24 exp(-14λ))^(m/14)`.

Use Markov with threshold `am`, optimize λ. All constants are **uniform in the hidden fields, branches, fine law, and output volume at fixed κ,t**. Integrating the hidden posterior preserves both estimates. They also hold conditional on all links exterior to the union of the 56-link stars, by the same argument.

The old rate `ρ56/625` is improved to `[-log(1−ρ24)]/14`. For t=1 κ=1 it is of order `9.89×10^(-40)` rather than `~10^(-241)`. This is an **enormous algebraic improvement and an astronomically weak absolute spatial rate**, not a mass-gap estimate.

## 5. Two-currency certificate for actual forced activities

Let an actual `Activities.Valid` forced family have fixed address `i`, support `S_i`, inventory `I_i`, and pointwise bound `|K_i(V)|≤b_i`. By `ForcedFamily.permit` and `ForcedAddress.eligible`, `K_i(V)≠0` implies `I_i⊆flags_t(V)`, so the new bound gives

`Eν|K_i(V)| ≤ b_i exp(-γ24 |I_i|)`.

This enhances the former inventory exponent `ρ56/625` to `γ24`. The source `KBound` states `∑_{i:x∈S_i} exp(σ coverNumber_B(S_i)) b_i ≤ w` for every site x. Therefore the **fully source-compatible annealed weighted budget** follows:

`∑_{i:x∈S_i} exp(σ coverNumber_B(S_i)+γ24 |I_i|) Eν|K_i(V)| ≤ w`.

The infinite sum is justified by nonnegative comparison with the certified summable `KBound` majorant. It simultaneously prices geometric support size and how many distinct flagged sites an actual coefficient requires. This statement concerns *individual forced coefficients under the true normalized output law*, NOT the signed exact-cover gas's logarithm, a joint cluster expansion, or the normalized physical two-point covariance.

## 6. Serious negative conclusions: no Peierls or scale-uniform physical decay follows

1. **Entropy loss at the outset.** For 0<t≤1, κ≥0, `ρ24≤h(1)^24≈9.718×10^(-18)` because `e^{-2κ}≤1`; hence `γ24≤6.942×10^(-19)`. This is vastly smaller than even `log 2`, the exponential entropy rate of a family of monotone length-L paths that step +e1/+e2 without winding. Summing this uniform bound over potential connected flagged paths yields no subcritical contour estimate, even at the best noise parameters. The earlier 56/625 strategy was not merely numerically loose: this *whole universal local-noise-minorization route* cannot overcome path entropy without additional selected-law energy information.
2. **Actual selected scale destroys the rate.** Source `hatBeta(m)=bar+G.slopeConstant×schedule.scale(m)` with simple-gauge slope>0 and `schedule.scale(m)→∞`; `monitor(m)=exp((log log hatBeta(m))²)` and `threshold(m)=hatBeta(m)^(-1/2) monitor(m)`. Therefore `log threshold(m)=−½ log hatBeta(m)+(log log hatBeta(m))²→−∞`, so `threshold(m)→0`. Since SU(2) `h(t)~(2/(3π)) t³`, `ρ24_m≤h(threshold(m))^24→0` **even without accounting for the increasing κ_m**. There is no scale-uniform positive annealed inventory exponent from this certificate.
3. **No hidden-field mixing.** For site events with disjoint output-link stars, their conditional covariance given hidden/tags is zero, but the unconditional covariance is `Cov_hidden(m_x,m_y)` where `m_x=P(G_x=1|hidden)`. An arbitrary long-range correlation of hidden predictions survives. `P(Y⊆flags)` bounds are one-sided joint tail estimates, not truncated two-point spatial decay or a spectral gap.
4. **The exact-cover normalizer is still uncontrolled.** A signed exact-cover `gas` may be tiny in an extensive background even when each rare bridge coefficient is absolutely small, so no division/relative cavity ratio follows from the double-priced `E|K_i|` bound. The 05:07 finite control of an `O(1)` conditional log interaction in a long flagged corridor remains valid; the new rate alone is far too weak to dismiss the corridor under a union bound. Do not import the `Vacuum.ReLog.Gas` deletion theorem: it is for a different gas with an optional empty term.
5. **No Lean proof.** The tree/chord and hypergraph-read assertions are finite-combinatorial written deductions backed by direct enumeration. The read-k concentration is established external mathematics, applied here to the source. The `History.Selected` hypothesis itself has not been constructed/verified here.

## 7. Reproducibility

Run `python /mnt/data/ym_night_2026-11-13_0600/verify_star_readk.py`. It emits `/mnt/data/ym_night_2026-11-13_0600/verification.json`. Checked side n=4,8,12: each site's star has (24 faces, 33 vertices, 56 links, 32 tree, 24 unique chords); every positive edge is read by exactly 14 site flag indicators; numerical SU(2) Haar radius calculations; finite exact-rational controls for a read-2 Finner inequality both with independent bits and a hidden correlated mixture. All checks pass. It is not an independent proof of infinite-volume Yang–Mills mixing or of selected RG existence. No remote writes.

## 8. Next bounded directions

- Stop optimizing purely universal output-noise constants. They demonstrably cannot yield uniform scale rates or beat contour entropy. Instead ask whether **selected-law path-action + forced exact-cover structure** supplies a *relative* excess-energy estimate for long connected flagged corridors that is stronger than this trivial noise minorization. Inspect why the unit-term vacuum gas deletion is insufficient and whether a source-matched ratio/partition representation can be proved.
- Alternatively bypass exact-cover logarithms and work directly with retained-source gauge-invariant covariance under the actual fine interacting law. An ordinary controlled 24-chord region is an auxiliary local-event tool, **not** the missing mass-gap theorem.
- Verify at each future pass that finite-site indicator bounds do not get silently turned into true connected-correlation bounds; preserve the distinctions among conditional-hidden independence, selected-law normalization, and spectral/continuum extrapolation.
