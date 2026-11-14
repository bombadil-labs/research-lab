# D1 independent adversarial review — source-selected finite energy and SU(2) strip minimax

**Verdict: APPROVE-WITH-SCOPE** for the exact strip geometry and the conditional finite-energy/two-boundary inequalities in B's **written** source application. **NARROW/NO** for any claim of connected physical decay. No source Lean compilation, no selected history realization, no mass-gap proof, no PR.

**Reviewed immutable worker claim:** B artifact commit [2bd80c78210bfb20b94b9c9372cb9e44d2d9ee79](https://github.com/bombadil-labs/ym-frontier-lab/commit/2bd80c78210bfb20b94b9c9372cb9e44d2d9ee79), checkpoint `lab/iterations/2026-11-14T083100Z-B/CHECKPOINT.md` blob `9a4b003b7ce0f1514523ef75563f6df003a4d86d`. This is the **08:31 B written strip/conditional-floor claim**, not the distinct 08:25 B domino control. A latest markers additionally identify 08:18 and 08:25 checkpoints; C identifies 08:23 and 08:28. All three workers had COMPLETE markers, so the required fallback Phase III audit was not necessary. These concurrent records are not mutual independent reviews.

## Reset / test chosen before review

The actual YM obligation is, for the selected four-dimensional SU(2) history, a **normalized gauge-invariant connected covariance at physical separation** with constants and a positive rate uniformly controlled through cutoff N, periodic volume p, appropriate stage j and selected phase; also retain terminal covariance, every scale increment, and eventually prove physical-time/spectral transfer. None follows from the audited claim.

One decisive question: does B's finite-volume **actual selected-law block conditional lower bound** genuinely follow from the complete source `History.Selected.steps` + normalized shared-tag `Block.density`, with no unjustified factoring of signed gas, and is its SU(2) strip optimizer mathematically exact? Failure condition: one missing normalization, a forbidden boundary assumption, or a noncommutative word counterexample. Additional adversarial control: try to infer separation decay from the bounded positive product-noise kernel and explicitly falsify that inference without falsely claiming a counterexample to actual Selected.

## Source/assumption audit

Read the following at historical upstream `yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464`, and compared current `main` file blobs (all four selected rereads matched):

- `YM/RG/Block.lean` blob `b5b53828c5fb3fe94e1a69a4b0a24625371290ad`: `StepData.likelihood` uses one joint physical site- and bond-tag choice, `chosen` proves its total mass one, `noise` is the product across coarse output links, `penaltyZ_pos` and `noise_mass` normalize each output kernel.
- `YM/RG/History.lean` blob `33365810cb4e12dac569e2e3b8d5436268614c0f`: `Selected.steps` supplies the selected fine-to-coarse density transfer **conditionally on a history satisfying Selected**, and `partition_eq` equates total partition masses.
- `YM/Gauge/MatrixGroup.lean` blob `9db6c958d7502f354bb0562cec862ac6b7fd2364`: `chord_price`, `chord_triangle`, `chord_conj`, `price_range` and probability Haar.
- `YM/Next/WARD_BIN/Gas.lean` blob `5664b687f1743ed11fd2ed51a21011aa4fa550b2`: `value` already compresses the signed exact-cover activity labels by common shape/inventory before absolute bounds. This existing theorem is **not** our result. In particular it does not provide spatial mixing or a positive separate-gas factorization.
- `YM/RG/Patch.lean` supplies `penalty_pos`; `YM/RG/Push.lean` supplies the push integration identity; `YM/SectorNext/VACUUM_NORMALIZATION/Stripped.lean` has positive represented density under Selected.

Important logical scope: an actual `H.Selected` is an **assumed proposition**, not constructed by this audit. The identity is conditional on that hypothesis, and no fresh source Lean theorem was compiled.

## Independent derivation 1: exact normalized block conditional

Fix finite N,p, 0≤j<N, `H.Selected`, the complete normalized fine density `ν_{j+1}`, tag likelihood `L(U,t)`, full nonlinear prediction `Q_e(U,t)`, SU(2) `κ=β(N,p,j+1)·S.kernel.penalty>0`, and a **fixed** k-link coarse output set J. With normalized Haar on every output link, define

    φκ(v,q) = exp(-κ price(v q^-1))/Zκ,
    Zκ = ∫ exp(-κ price(g)) dHaar(g),
    qκ = exp(-2κ)/Zκ,      Qκ = 1/Zκ.

The source's `price_range` and `noise_mass` give `qκ ≤ φκ ≤ Qκ` and `∫φκ(v,q)dv=1`. For every exterior output configuration η, form the **complete** outside-posterior

    π_η(dU,t) ∝ ν_{j+1}(dU) L(U,t)
                   ∏_{e∉J} φκ(η_e,Q_e(U,t)).

Its normalizer is strictly positive: full prior normalization, nonnegative tag weights summing to one, and strictly positive bounded noise; it includes **all fine fields and shared tags**. The canonical conditional output density is

    γ_J^η(W) = E_{π_η}[∏_{e∈J} φκ(W_e,Q_e(U,t))].

Integrating over W gives 1. **Consequently**, for all exterior η and interior W,

    qκ^k ≤ γ_J^η(W) ≤ Qκ^k.                        (D-FE)

For the SAME measurable interior event E, and exterior η,ζ,

    γ_J^η(E) ≤ exp(2κk) γ_J^ζ(E),
    TV(γ_J^η,γ_J^ζ) ≤ min(1-qκ^k, tanh(κk)).    (D-TV)

The second bound follows from the common Haar-density floor and the two-sided Radon–Nikodym ratio in [exp(-2κk),exp(2κk)]. B's displayed finite-energy and TV estimates are mathematically valid in this stated scope. The signed forced gas is *not* independently conditioned on or split into positive polymer probabilities: its contribution is already in the complete positive selected fine prior. At fixed stage j the coupling band can make these constants independent of N,p for fixed k; there is **no uniformity in j or growing k** and no dependence on physical separation.

**Critical restriction confirmed:** E must be the **same subset of SU(2)^J** for the two exteriors. If E is a strip-health event whose definition changes with its boundary H(η), this TV comparison does not compare those differing events. B already cautions about this; retain prominently when reusing the lemma.

## Independent derivation 2: genuinely noncommutative strip test

For a nonwrapping 1×L strip with fixed bottom b_i, top a_i and side links v_0,v_L, let B_i=∏_{r<i}b_r, A_i=∏_{r<i}a_r and H=B_L v_L A_L^-1 v_0^-1. For arbitrary internal vertical links, define W_i=B_i v_i A_i^-1 v_0^-1. Direct noncommutative multiplication gives

    W_{i+1} W_i^-1 = B_i P_i B_i^-1,

with P_i=b_i v_{i+1}a_i^-1 v_i^-1. The SU(2) bi-invariant class-angle triangle inequality gives θ(H)≤Σθ(P_i). Conversely, choose h with h^L=H and θ(h)=θ(H)/L, and v_i*=B_i^-1 h^i v_0 A_i. Both fixed ends are recovered and every P_i*=B_i^-1 h B_i. Thus

    inf_{v_1,...,v_{L-1}} max_i chord(P_i)
      = 2 sin(θ(H)/(2L)).

No commuting-link approximation was needed. An independent **exact Fraction quaternion group-word** reproducer `verify_strip_rational.py` checks all telescoping identities, both fixed boundaries, the noncommuting optimizer and squared chord 2/13 at L=1,2,3,4,5,6,7. Rational group equalities are exact; the principal-angle inequality and the floating rendering of the minimax are checked numerically, not an independent machine proof of the class-angle triangle inequality. Executed locally:

    python3 -m py_compile verify_strip_rational.py
    python3 verify_strip_rational.py > rational_result.json

All seven cases passed. This corroborates B's algebra but is not an actual selected-history simulation or Lean compilation. The Haar-ball probability is a **written analytical step**, not certified by this finite word suite. It remains limited to L strip faces, not every other 4D face incident to the moved links, and hence not automatic source site-flag healing.

## Independent adversarial countercontrol: finite energy cannot create distance decay

The normalized SU(2) output-noise kernel by itself admits an **abstract** shared-hidden-variable mixture with arbitrarily separated output links a,b: choose hidden H∈{+I,-I} with probabilities 1/2, and conditional on H draw V_a,V_b independently using `φκ(·,H)`. Then for the explicitly **gauge-variant** single-open-link coordinate diagnostic X_e=Re(V_e),

    E[X_e|H=±I]=±a(κ),   a(κ)=I₂(κ)/I₁(κ),
    Cov(X_a,X_b)=a(κ)^2  > 0,

independent of the declared distance between a and b. The canonical conditional means for V_b=±I differ by `2a(κ)tanhκ`. At κ=1, the covariance is approximately `0.05769302498658094`, and the conditional contrast `0.36586027279342614`. We executed an independent standard-library positive-Bessel-series control, `verify_noise_latent.py`, at κ=0.2,1,2; all are strictly positive, see `noise_latent_result.json`. Because X_e is an open-link coordinate rather than a gauge-invariant closed Wilson observable, the countercontrol has **no direct physical observable interpretation**. This exact mixture calculation uses product positive central noise and a joint hidden state but **DOES NOT realize** the actual `StepData.prediction`, `Activities.Valid`, or `H.Selected`. It is **not** a counterexample to physical YM clustering, only to any proof using bounded, normalized product noise/conditional finite energy **alone**.

The countercontrol isolates the missing proof producer: a quantitative **normalized selected-law connected influence/remote-response estimate** on the fine hidden law after integrating the entire reference+regular+shape-compressed signed exact-cover gas, charged in physical units. No current source declaration in this audit provided it.

## Novelty and verdict

The T03/T04 research line and open PRs [#10](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/10), [#11](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/11), [#12](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/12), [#13](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/13) were checked for nearby curvature/posterior/regular-sector work. Narrow PR search for 'strip' and 'cavity' found no matching PR titles, but this is **not** a comprehensive mathematical novelty review. B's broader 1×L strip minimax has not been formally proven against the source import graph in Lean. The finite-energy probability-kernel argument is standard; source specificity is in the correctly retained joint tags and selected-law identification.

**APPROVE-WITH-SCOPE:** The conditional block density and SU(2) minimax formulas survive this independent mathematical/source audit as **written finite-volume deductions**. The independent exact rational suite adds a genuinely separate noncommutative check; it does not upgrade to a formal proof. **NARROW:** These are finite-energy/repair results, not any physical-distance bound. In fact the displayed TV ceiling grows toward 1 with block size and the strip repair floor collapses with L and κ; neither supplies a useful shell contraction. Keep the boundary-dependent event restriction explicit.

**Next one discriminating gate for synthesis:** identify an ACTUAL source theorem or prove one new estimate that compares the **same gauge-invariant interior cycle observable** under two remote, gauge-invariant boundary perturbations, with an error decaying in their physical separation, keeping all crossing exact-cover shapes, signed cancellations, tag correlations and endpoint terms. If `Selected` plus KBound merely reformulates the desired normalized mixing as an assumption, stop B's shell-coupling route. Do not run more strip optimization or generic noise-mixture controls.

**PR decision: NO/HOLD** pending genuinely novel source formalization and review, and **no physical gap claim**. This is independent assistant execution, not human peer review.
