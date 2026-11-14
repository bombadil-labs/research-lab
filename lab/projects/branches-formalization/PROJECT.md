# Project P2 — Branches hypotheses and fixed-tag gauge equivariance

**State:** READY · **Priority:** P1 proof engineering · **Ownership:** research/branches-formalization
**Motivation:** S4 selected C3+D5 as a conditional source-matched written lemma, independently assistant-audited but NOT compiled by Lean or externally reviewed.

## Mathematical objective
Investigate the *actual source* `YM/RG/Patch.lean` `Branches` field obligations and, if supported and novel, formalize a fixed-site-and-bond-tag gauge-covariance theorem for the actual `StepData`, including the full two-ended connector, branch cutoffs and a normalized posterior statement conditional on suitable `History.Selected`.

Actual source definitions:
```lean
structure Branches (C : KernelChoices) (G : Gauge) : Prop where
  frame_unique : ∀ U, P.usesMin C U → ∃! h, P.minimizing U h
  predictor_unique : ∀ Y, P.usesBest C Y → ∃! u, ∀ v, P.bondCost Y u ≤ P.bondCost Y v
  axial_exists : ∀ U, (P.eligible C U).Nonempty
```
These are assumptions requiring source proofs; do not silently treat them as established.

## First bounded research units
1. **Feasibility and exact hypotheses:** Reopen actual `Patch`, `Block`, `History`, `MatrixGroup`, lattice `Path` and `Subdivision` at pinned and current commits. Determine kernel parameter ranges. Explicitly test whether SU(2) `predictor_unique` follows from a strict threshold `predictor_cut≤1` and the quaternion mean nondegeneracy, *without claiming a global Branches proof*. Examine `frame_unique` and `axial_exists` separately; prove or find a source-admissible counterexample. State quantifiers.
2. **Formal theorem:** Only after proof dependencies are valid, encode and actually compile a precise tagged frame/connector/predictor/likelihood/noise gauge theorem with unchanged tags. Min branches require frame_unique/predictor_unique only when active. At equality branch tests fall back; zero-mass tags are algebraically equivariant but do not define positive conditioned posteriors. Distinguish pure symmetry from fallback tag-law normalization which uses axial_exists.
3. **Novelty audit:** Compare against upstream tag-summed `BlockControl.gauge`, T03 gauge-orbit-response/spin-j-prediction-mean, and PRs #10–#13. If duplicate, archive and stop, not a PR.

## Verification gates
- A written SU(2) proof is not Lean replay. No compilation claims without the exact Lean version, imports, commands, exit status and axiom report.
- The 288 Q8 and 51 Q8 controls in C3/D5 are finite diagnostics, not continuous SU(2) history checks.
- The C3/D5 theorem is **conditional** and has no spatial decay or gap implication.
- If no Lean toolchain is available, first produce an executable clean environment/setup plan or a minimal `.lean` draft, clearly UNCOMPILED; do not spend a whole cycle building unrelated machinery.

## Deliverables
Branch `research/branches-formalization` with source-pinned `CHECKPOINT.md`, `RESULT.json`, optional true `.lean` proof and compilation receipt. PASS = compilation/review of a source-instantiated new statement with actual valid premises; NARROW = valid explicit sublemma or source-aligned counterexample; FAIL/STOP = theorem duplicates source or hypotheses cannot be satisfied. Never open PR automatically.

The goal is a rigorous, modest contribution, **not** the physical mass-gap problem itself. Preserve conceptual separation from P1.
