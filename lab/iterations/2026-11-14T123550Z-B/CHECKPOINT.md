# B3 — Buffered signed-shape cut and the surviving reference-gate cross term

**2026-11-14 12:35 UTC start · outcome NARROW / STOP this particular shell-cancellation shortcut · PR NO.** No new physical exponential clustering estimate, actual selected history, new Lean checking, or mass-gap proof. This is a written source-specific four-density decomposition plus one executed **kinematic** SU(2) reference-term falsifier. An exact posterior-score compatibility identity is recorded with clear prior-art overlap.

## 0. Reset and exact target

**Authority:** read `research/synthesis:lab/SPRINT_2026-11-14.md` and active `lab/QUEUE.md` blob `1bc2d0916a520bee816c2a3e5b518f80078f79a3` (S2, B CONTINUE / priority 1). Read main `RESEARCH_CONTRACT.md`, `CLAIMS.json`, `RUN_INDEX.md`, previous B handoff and source B2 checkpoint. No PAUSE/RETIRE order was present. B2 completed at immutable `808d3061fb7bf29dd7d1cdbfa53f36fd48e783c6`; the earlier same-lane concurrent reports were explicitly preserved. This execution's task status was its own in-progress slot, not another unfinished B unit.

For a **hypothetical** `H.Selected`, each cutoff `N`, volume/period `p`, stage `j<N`, and gauge-invariant bounded physical modes `F_A,F_B` with complete expanded read supports separated by `R_phys = a_j d(A,B)`, the absent goal is

    |Cov_{ν_{j,N,p}}(F_A,F_B)| ≤ C(physical footprints) exp(-μ R_phys), μ>0

with `μ` and allowable constants uniform under the necessary UV, volume, stage and phase limits. It must control the **interacting terminal P0** and every fluctuation increment; reconstruction and exponential physical imaginary-time pairing are separate, unsolved obligations. `Selected` is a SOURCE HYPOTHESIS, not an established history construction.

**Single bounded test:** Can a geometric annular split of the actual `Rep.eval=exp(v·#sites-T)×WardBin.Gas.fest` make all *non-crossing* four-density terms cancel, leaving an R-small, **normalized** crossed-shell remainder using `WardBin.Holds`, `Activities.Valid/KBound`, `Masks.inspected`, `Outside` and source deletion? Falsifier: identify a source term coupling distant physical boundary changes to the interior despite gas shape-disconnection; or show the exact relative bound is absent. **STOP** if only absolute bucket sums, positive-density floors or a postulated normalized mixing rate survive. No bucket interpolation, synthetic matching examples, or repair loops.

## 1. Exact source cut of the shape-compressed signed gas

At one finite source stage, set `M(V)=flags(t,V)`, `b_V(q)=∑'_{i:shape(i)=q}K_i(V)` and

    G(V) = fest(M(V), b_V)

by the EXISTING upstream Lean theorem `WardBin.Gas.value`, with `Holds` imposing disjoint **original walls**, nonempty inventories and exact flag coverage. `b_V(q)` is signed. `extraTest` and eligibility were incorporated in each K_i before compression. There is no independent positive-shape probability.

Choose a fixed geometric partition of stage sites into P and Q=Pᶜ, with the separating cut inside an annulus between an interior plaquette I and a distant physical exterior cycle E. Define the **safe** shapes

    S_P = {q : wall(q)⊆P and inspected(wall(q))⊆P},
    S_Q = {q : wall(q)⊆Q and inspected(wall(q))⊆Q}.

All remaining shapes are `unsafe` (their original wall or their flag/payload read halo can cross the cut). The inspected restriction is essential: `Activities.ForcedFamily.reads` and `reads_test` plus `Masks.UsesFinal.allReads` give locality on **inspected(support)**, not wall alone. Define `G_P(V)` to be the finite sum over valid covers of `M(V)∩P` by shapes in `S_P` and `G_Q(V)` likewise. Define `H_×(V)` as the sum over valid full covers containing at least one unsafe shape. This is a **signed** remainder, not the probability of an event.

**Exact finite combinatorial identity (written source unpacking):**

    G(V) = G_P(V) G_Q(V) + H_×(V).             (CUT)

Proof: each admissible full cover with no unsafe shape uniquely partitions into a cover by S_P of M∩P and a cover by S_Q of M∩Q; the converse union is valid because walls in P and Q are disjoint. All other full covers are precisely H_×. No sign, positivity, normalizer or asymptotic estimate was used. This extends B2's fixed-field component observation to a **cut with the mandatory inspected halo charged**. It is not new Lean code.

Now take actual fields `V_ab` (a,b∈{0,1}) from two link changes in disjoint interior and exterior blocks, with an unchanged **face-read buffer** across the cut. Require, and source-check via `Masks.flags_agree`, that `M(V_a0)∩P=M(V_a1)∩P` and analogously for Q; require that the varied links of the opposite block lie outside each safe shape's inspected read set. The source `UsesFinal` plus summability of `K_i` then gives `G_P(V_ab)=A_a`, `G_Q(V_ab)=B_b` (these signed quantities **may be zero**). Thus

    G_ab = A_a B_b + H_ab.                     (FOUR-GAS)

For `T(V)=path.inChannels(clip,p,beta,V)+activities.additive(p,V)` and `D_ab=e^{-T_ab}G_ab`, the full positive four-density cross-ratio is EXACTLY

    Xi = D_11 D_00 / (D_10 D_01)
       = exp(-Δ□T) [(A_1 B_1+H_11)(A_0 B_0+H_00)]
                     /[(A_1 B_0+H_10)(A_0 B_1+H_01)],

    Δ□T = T_11 - T_10 - T_01 + T_00.          (FOUR-CUT)

Source `Selected.steps` and strict kernel positivity give D_ab>0 at j<N; they **do not** give A_aB_b>0 or nonzero. Therefore one may not divide by A_aB_b, call H a conditional probability, or bound the ratio by bounding |H| alone.

One valid but generally useless **compression-first absolute control** is

    |H_×(V)| ≤ B_unsafe(V) exp(B_all(V)),
    B_unsafe=∑_{q unsafe}|b_V(q)|, B_all=∑_q|b_V(q)|.

It follows from selecting one unsafe factor in each signed cover and bounding all other shape choices by ∏_q(1+|b_q|). Upstream `KBound` and `K_total` yield the coarse `B_all(V)≤w_j·#Sites_j`, and thus an extensive exponential prefactor. Worse, a **short** unsafe shape at the interface has no diameter comparable to `d(I,E)`; a chain of overlapping short shapes can relay dependence without any individually long wall. Neither `KBound` nor `Outside.outsideGas` supplies a relative `|H_ab|/|A_aB_b|` bound or a suppression of a connected chain. `Book.Cavity` demands additional gas/bulk identities, not consequences of `Selected`.

## 2. Concrete source term that survives gas-shape disconnection

The **complete reference action is not a sum over the same gas components**. In `RG/PathActions.lean`:

    kept(c,t,x,U) := ∀ face f, chord(Hol_f(U)) ≤ t·exp(separation(x,anchor f)/c.relaxation)
    baseTerm(c,p,U,f) :=
       clipped(c,t,chord(Hol_f(U))) + (if kept(c,t,anchor f,U) then ||ell(U,f)||²/2 else 0).

Even if `H_ab=0` or the gas-safe part factorizes, the **four-field mixed reference contribution** may be nonzero. A physically remote plaquette with chord 2 can flip a near-`x` kept gate whenever

    distance(x, remote face anchor) < c.relaxation·log(2/t).          (GATE-RADIUS)

By `Gauge.chord_le_two` the gate is actually cylindrical **outside** this radius; its finite-radius property and fixed-stage locality were already recorded in the earlier locality audit (DO NOT CLAIM as a novel discovery). But `Fits.smallField` only bounds 0<t≤1, and `slow_selector` constrains relaxation×width, **not** a regulator-uniform physical radius. In particular, the action cross term cannot be dropped merely because the **signed-gas walls** do not span the two probes.

**Executed 4D SU(2) diagnostic (not Selected):** `repro.py` evaluates actual sparse oriented plaquette holonomies on a 501⁴ torus, with SU2 unit quaternions. Set `t=1/2`, `relaxation=120`, `clip.direct=1/2`, `clip.linear=0.01` and β=1. A local link at origin is rotated through angle 0.1; a remote link 100 sup-norm sites away is either I or central −I. Use one zero-walk same-plaquette curvature row per plaquette axis with coefficient sqrt(1−direct), which satisfies the source *algebraic* `metric_zero` relation `direct + (1−direct)=1`; other atom terms are zero. This is a single principal channel and does NOT certify the entire `PathData.Bounds`/history.

In the four fields `V_00,V_10,V_01,V_11`, the 6 noncentral local faces have gate states on in `V_10` and off in `V_11`. Remote central faces have zero SU2 curvature but chord 2. The measured source-shaped four-point differences are

    Δ□(quadratic kept-gate) = -1.5 sin²(0.1) = -0.014950066619068779
    Δ□(sum of clipped faces) ≈ -6.94e-18 (numerically zero)
    Δ□(single-channel reference principal) = -0.014950066619068787.

The radius `120 log(4)=166.3553` exceeds remote distance 100 but remains below the torus half-side 250; the source cut is not simply the whole torus. All checks/assertions and Python bytecode compilation passed. This is a **finite algebra/geometry diagnostic** of a source term, NOT a full Selected four-density cross-ratio, a full signed-channel result, or a physical covariance counterexample. The actual forced gas could compensate it; only a sourced relative connected estimate could settle that.

## 3. Exact compatibility with the source's complete positive push (not a decay theorem)

There is a useful way to avoid illegal differentiation through mask jumps. Under `H.Selected`, for j<N the exact source `History.Transfer` writes `D(V)=Rep.eval(V)=StepData.push(β_{j+1},D_f)(V)`. `Block.density` uses one joint fine `U` and one joint site/bond tag choice `t`, with likelihood independent of output `V`, and **product output noise conditional on those joint latent variables**.

For smooth two-parameter changes `V(s,z)` in two DISJOINT output-link sets (one local, one remote), define the complete posterior `Π_{s,z}(dU,t)` proportional to `D_f(U)·StepData.likelihood(U,t)·StepData.noise(Q(U,t),V(s,z))`, with normalized positive denominator. Let `S_I=∂_s log noise` and `S_E=∂_z log noise`, carrying κ=β_{j+1}·kernel.penalty and every shared tag. Since the conditional noise is a product over links and the link sets are disjoint, `∂_s∂_z log noise=0`. At a **fixed finite** stage, compact smooth SU2 link paths and integrable `D_f` justify differentiation under the source push. Standard mixture-score calculus yields

    ∂_s∂_z log D(V(s,z)) = Cov_{Π_{s,z}}(S_I,S_E).

Consequently, with `Δ□f=f(1,1)-f(1,0)-f(0,1)+f(0,0)`,

    Δ□ log G - Δ□ T = ∫₀¹∫₀¹ Cov_{Π_{s,z}}(S_I,S_E) dz ds.  (WARD-CROSS)

This equality is in terms of FINITE DIFFERENCES of the actual source `G=fest(flags,vacuum)` and `T`; no smoothness of the separate signed gas or its flag mask is assumed. It is the precise cancellation/response obligation for the complete source density. Derivation is a written application of a **standard, already-related posterior Hessian identity**, with strong overlap to rohanarun T03 PR #11, and related C/D score work. **Do not submit it as a novel independent theorem.** To obtain physical response one must prove an actual selected-law off-diagonal bound for the JOINT posterior covariance along the whole path, uniformly in N,p,j,physical separation, plus the terminal/increment/spectral gates. Neither `WardBin.value`, `KBound`, `Outside`, `Book.Cavity`, nor `StepData` source provides that bound.

## 4. Outcome and next decision

**NARROW / STOP this exact B shell-cancellation route.** A usable cut identity with required inspected halos exists, but its crossed remainder is signed, its safe factors can vanish, source absolute budgets are volume-extensive and nondecaying at interface, and the complete reference action has a separately surviving finite-range `kept` cross term. In the actual selected push these effects are tied to full posterior score covariance, for which no distance-dependent bound was found. An assertion of small posterior covariance would merely restate the missing dynamical ingredient.

**Recommendation to coordinator:** PAUSE/RETIRE B's current annular shape-factorization strategy rather than conduct another bucket, strip, generic likelihood, or shell-definition cycle. If a distinct actual-source producer for normalized **joint** latent posterior mixing appears, reassign with a separately falsifiable premise; do not extend this four-slot sprint. **PR NO.**

## 5. Evidence, provenance, verification and scope

- Upstream historical pin `yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464`. Re-fetched current default blobs for Gas, PathActions, Outside and History matched the pin **file by file**, not a whole-repo HEAD assertion.
- `YM/Next/WARD_BIN/Gas.lean` blob `5664b687f1743ed11fd2ed51a21011aa4fa550b2` — existing `Holds`, `fest`, `series`, `value`.
- `YM/RG/Activities.lean` blob `68d9b34b5ad48022c1717158da1978f67fffb7c8` — `KBound`, `permit`, full signed covers.
- `YM/RG/Masks.lean` blob `67be3989459e1cba1f9840ab4187c817b6738a4a` — `flags`, `inspected`, `UsesFinal`.
- `YM/RG/PathActions.lean` blob `da99ef6eb9a0467e319ea476f6893d64c7b140de` — `Slot.eval`, `metric_zero`, `kept`, `baseTerm`, channels.
- `YM/RG/ActivityBounds.lean` blob `5ae8ed3e4305e728a92c7868354af82e6ef37ce5` — `K_total`.
- `YM/RG/History.lean` blob `33365810cb4e12dac569e2e3b8d5436268614c0f` — `Rep.eval`, `Selected`.
- `YM/RG/Block.lean` blob `b5b53828c5fb3fe94e1a69a4b0a24625371290ad` — `prediction`, joint `likelihood`, `noise`, `push`.
- `YM/Planned/ATOM_FORCED_ESTIMATE/Outside.lean` blob `aa355a76fb6e2ad1022858fc6a8e9d641b216c3e` and `Vacuum.lean` blob `07eb50113576f85d33319a177b01171d08e8f7e8` — pointwise external covers and EXTRA `Cavity` requirements, not mixing.
- Re-read prior Phase II cavity and flux-repair checkpoints, B2 immutable checkpoint, S2 active queue/synthesis and locality PR audit, which already knew the finite kept radius.
- Related `rohanarun/yang-mills-mass-gap-auto-research` open PRs #10–#13 rechecked (notably #11's posterior Hessian and #13's regular-only fixed-stage tail). No full literature novelty search or independent Lean review.
- **Actually run:** `python3 /mnt/data/ym_b_cycle3/repro.py` (exit 0; writes `checks.json`); `python3 -m py_compile /mnt/data/ym_b_cycle3/repro.py` (exit 0). `repro.py` and `checks.json` are committed alongside this checkpoint. This did NOT numerically test shape-cut identity or posterior Ward-Cross on an actual selected history, nor compile a Lean theorem.
- No remote change except this branch's append-only dated files and its final LATEST pointer. No PR, merge, comments, main, upstream, paid external models or Actions.
