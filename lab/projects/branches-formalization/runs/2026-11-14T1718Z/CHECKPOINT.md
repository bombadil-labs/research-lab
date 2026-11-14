# P2 bounded source audit — sharp SU(2) predictor gate and prior theorem check

**UTC checkpoint:** 2026-11-14T17:18Z. **Evidence:** source-aligned written SU(2) argument + exact finite diagnostic; independently **UNREVIEWED**, **UNCOMPILED**. **Disposition:** NARROW, no PR.

## Claim and falsifiers declared before the test

Let (G=`YM.Next.Foundations.SUtwo`), (P) be any source `RG.Patch` (`L ≥ 3` odd, `J ≥ 4`) and (C) any source `RG.KernelChoices` with `0 < C.predictor_cut ≤ 1`. For every `Y : P.Connector G`,

`P.usesBest C Y → ∃! u : G.El, ∀ v : G.El, P.bondCost Y u ≤ P.bondCost Y v`.

This is a **written SU(2) specialization**, **not a newly compiled Lean theorem**. Moreover, the cutoff **1 is sharp uniformly across source-admissible patches**: for every source `C` with `C.predictor_cut > 1`, there exists a source-admissible patch `L=3,J=4` and connector `Y` for which `usesBest` holds and the minimizer is nonunique. This does **not** assert global `P.Branches C G`.

**Falsifier for the positive claim:** an active source connector with nonzero weighted quaternion mean and two distinct global optimizers; or an active connector with zero mean at cutoff ≤1. **Falsifier for the sharpness witness:** failure of the source `weight` to push the uniform `Rolls` distribution onto the connector, or a nonzero exact root-of-unity mean in the displayed patch.

## Exact source and SU(2) computation

[Source Patch.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Patch.lean) defines
`weight(x) = ∑_{z : Rolls} if addRoll z = x then (card Rolls)⁻¹ else 0`,
`bondCost(Y,u) = ∑ₓ weight(x) · G.price(Y(x)*u⁻¹)`,
`best Y = (bond_min Y).choose`, and
`usesBest C Y ↔ bondCost Y (best Y) < C.predictor_cut`.
`weight_nonneg` and `weight_sum` are **existing source Lean theorems**.

[Gauge/MatrixGroup.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Gauge/MatrixGroup.lean) defines `G.price(g) = 1 - Re(tr(mat g))/G.repDim`. [Next/FOUNDATIONS/SU2.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Next/FOUNDATIONS/SU2.lean) supplies the defining two-dimensional SU(2) representation. Identify its matrices with unit quaternions (q_x,u\in S^3\subset\mathbb H). Put (A=\sum_x P.weight(x)q_x). Then
[
P.bondCost(Y,u)=1-\langle A,u\rangle_{\mathbb R^4},\quad
\min_{u\in S^3}P.bondCost(Y,u)=1-\|A\|.
]
When (A\ne0) equality in Cauchy–Schwarz forces the **unique** optimizer (u=A/\|A\|). When (A=0), all SU(2) elements minimize at cost **exactly 1**. Since `usesBest` uses strict `<`, a cutoff ≤1 excludes (A=0), proving the written implication. Cutoff equality is fallback, not an active tie.

For sharpness, choose `P.L = 3`, `P.J = 4`, `radius = 21`, so each coordinate of `P.Small = box 1` takes values `-1,0,1`. Let (\omega=e^{2\pi i/3}) and for any point (x\in P.Points), define
[
Y(x)=\mathrm{diag}(\omega^{x_0},\omega^{-x_0})\in SU(2).
]
The source `weight` is the pushforward of the uniform four-step roll; other axes factor out. Thus
[
\sum_x P.weight(x)\,\omega^{x_0}
 =\left(\frac{\omega^{-1}+1+\omega}{3}\right)^4=0.
]
The conjugate lower diagonal also has mean 0, so (A=0). Hence every (u\in SU(2)) has bond cost 1; in particular (u=I) and (u=-I) are distinct optimizers. For **every** admissible `C.predictor_cut > 1`, `usesBest C Y` is true and `predictor_unique` fails. This is an explicit **source-compatible countermodel to unrestricted positive cutoffs**, not a counterexample to the upstream existential cutoff construction.

## Novelty and complete Branches dependency audit

**The source already contains the requested Lean proofs for appropriately chosen kernel cutoffs.** [YM/Branch/Uniform.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Branch/Uniform.lean) states `YM.RG.predictor_unique`: there exists **some** `δ>0` (for any compact matrix `Gauge`) such that for all `C` with `C.predictor_cut ≤ δ`, all patches and connectors on the active branch have a unique optimizer. Its proof invokes `Branch.weighted_unique` from [YM/Branch/Center.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Branch/Center.lean). It does **not** state the explicit sharp SU(2) threshold 1 in that theorem.

The same [Uniform.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Branch/Uniform.lean) separately proves `YM.RG.frame_unique` under sufficiently small **`frame_cut`**, using the existing `Branch.align` / minimizing-frame argument. [YM/Branch/Pick.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Branch/Pick.lean) proves `Axial.eligible` for **`16 ≤ C.axial_factor`**, then the existing Lean lemma
`Axial.viable (G : Gauge) (κ : ℝ) (hn : 0 < κ) : ∃ C : RG.KernelChoices, C.penalty = κ ∧ ∀ P : RG.Patch, P.Branches C G`.
It constructs `frame_cut=δ`, `predictor_cut=ε`, `axial_factor=16` uniformly in patches. This directly resolves all THREE `Branches` obligations **existentially for suitable parameters**. The bare `Patch.lean` commentary correctly identifies proof obligations locally but must not be mistaken for an assertion that no source proof exists elsewhere. Arbitrary positive `C` do **not** satisfy `Branches`.

Gauge-related prior Lean also exists in [YM/Branch/Transport.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Branch/Transport.lean) (`frame_gauged`) and [YM/Branch/Predict.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Branch/Predict.lean) (`bond_gauge`, `StepData.updateGauged`). [Related PRs #10–#13](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pulls) were checked for topic/changed-file overlap: #10 has an already-compiled curvature/branch bound; #11–#13 address posterior curvature, averaged curvature and regular tails. This is **not** a comprehensive novelty certification of the sharp cutoff outside these sources.

**Decision:** Do not replicate `predictor_unique`, `frame_unique`, `axial_exists`, or `viable` as “new Lean”. The explicit SU(2) threshold and source-aligned witness are a narrow written mathematical diagnostic, potentially useful when vetting actual kernel choices. Novel external mathematical content is NOT asserted.

## Verification and limitations

`verify_predictor_witness.py` enumerates exactly `3^4=81` first-axis roll tuples and verifies residues `27/27/27`. Each extends by `3^(3·4)` independent other-axis rolls; of `3^16=43,046,721` source `Rolls`, each residue occurs exactly `3^15=14,348,907` times. In `Q[ω]`, the upper and lower mean are zero. Three displayed `SU(2)` phase optimizers cost exactly 1, and strict gate tests at cutoffs `1/2`, `1`, `3/2` pass. The universal all-`u` conclusion follows from the written matrix identity, **not** finite sampling. Script uses only Python standard library and exact `Fraction`.

`python3 verify_predictor_witness.py > DIAGNOSTIC.json`: **exit 0**; `python3 -m py_compile verify_predictor_witness.py`: **exit 0**, Python **3.13.5**. The initial harness attempt failed a sanity assertion because Python parses `-L // 2` as `(-L)//2`; corrected to `-(L//2)` and reran cleanly. No scientific hypothesis was discarded. Lean and Lake binaries were **not present** on the local PATH, no `.lean` proof was written or compiled, and no GitHub Actions were run. Upstream declares `leanprover/lean4:v4.32.0` and Mathlib pinned `81a5d257c8e410db227a6665ed08f64fea08e997`. Replay of **existing** source in a suitably provisioned environment: `lake env lean YM/Branch/Center.lean`, `lake env lean YM/Branch/Uniform.lean`, `lake env lean YM/Branch/Pick.lean` (not executed here).

**Physical boundary:** No estimate of normalized connected response at positive physical separation, no proof of `History.Selected`, no rate uniform in cutoff/volume/stage, no terminal/increment/reflection/spectral bridge, and **no Yang–Mills mass gap**. This is finite-patch optimizer geometry only.

**Next gate for P2:** Audit *full fixed-site/bond-tag* `StepData` likelihood, prediction, noise and normalized posterior against preexisting source transport lemmas and `BlockControl.gauge`; only attempt a genuinely unproved, source-instantiated Lean statement if nonduplicative and a real Lean toolchain is available. If it merely restates existing gauge transport, **retire P2**, not a PR.

**Source pin:** `yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464`; checked that its current `main` still equals this SHA on 2026-11-14. **No upstream mutation.**
