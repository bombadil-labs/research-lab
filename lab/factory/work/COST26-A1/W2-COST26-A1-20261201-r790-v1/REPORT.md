# COST26-A1 — Exact source interfaces and representation costs

**Original frozen scope:** one documentary audit of two editions at lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207. W2 is both original designer and recovery investigator; W1's previous fenced admission has no observed accepted checkpoint or artifact at its original namespace, and no W1 evidence was adopted. No experiments, builds, derivations, timings or proof-term identity checks were performed. Exact independent review still required.

## Source mapping

The root README identifies grh/ as readable and grh-compact/ as compact, with matching five public theorem statements claimed by the release. Both edition READMEs specify Lean 4.35.0, the same Mathlib pin 56a005855ea17e0b0958f73ec801ae140b0a1679, and distinguish source layout and machine checks. Compact README says some steps use different arguments and the text is optimized for brevity. These are author-reported facts, not lab reruns.

The frozen readable GUIDE.md was inspected at blob c2acf9584b58efcb39ac1d668d25c107c3e76a0b. No tiltTheory/tilt locator occurs in its returned text; do not invent a guide locator. Sutherland's explicit file/line locator and the file's own module documentation resolve the readable declaration unambiguously. The compact tree and file name resolve the corresponding source-level declaration. No dependency expansion was needed; the audit stops at the visible interfaces, leaving inferred types unknown.

| Visible contract | Readable | Compact |
|---|---|---|
| Declaration location | grh/src/Lib/PadicComparison/Primitive/PeriodCoefficients.lean:650–652, namespace New.Variety (line 52) | grh-compact/src/Lib/PadicComparison/Primitive/TiltedTheory.lean:47–52; no namespace declaration in this file |
| Prime parameter | `{p : ℕ}` in definition | `{p}` in surrounding variable declaration; exact inferred type not elaborated here |
| Base ring | `(Ω : Type) [CommRing Ω]` | `(Ω) [CommRing.{0} Ω]` in surrounding declaration; syntax differs |
| Base assumptions | `[InvertsPrime Ω p] [Algebra Ω ℂ_[p]]` | Same displayed class expressions |
| Coefficient module | `(M : ModuleCat OFlat)` | `(M)` in surrounding declaration; inferred through use, exact elaborated type not checked |
| Acyclicity input | `(ac : IsAcyclicOnPerfect (moduleCoeff (tensorCoeff M)))` | Same displayed expression |
| Return | `Theory (genericTestOver Ω)` | Same displayed expression |
| Implementation opening | named J with typed PadicTest/ideal; named h_supp follows | J with inferred binders; B follows in compact implementation |

Both local docstrings describe the intended theory on generic fibres of p-adic tests with tilted coefficients R♭ ⊗ M over O♭, conditional on perfect-algebra acyclicity. This is a source-level correspondence of displayed obligation and output, not an established identity of the internal `Theory`, `IsAcyclicOnPerfect`, `OFlat` or inferred instance arguments across editions. In particular the readable qualified declaration and the compact unqualified source declaration must not be treated as one kernel declaration. The complete bodies and imports are not audited; no cause of checker cost is inferred from the opening lines.

## Cost ledger

Source: Andrew Sutherland, [verification report for the shorter proof](https://math.mit.edu/~drew/shortgrh/), last updated November 27 2026 17:27 UTC, accessed December 1 2026; report identifies release 72fead10 and labels the two editions. Values below are **reported**, not reproduced. Comparisons are whole-project/export unless a single-declaration timing is explicitly named.

| Metric and phase | Readable | Compact |
|---|---:|---:|
| Source code lines (excluding blank/comment) | 299,902 | 76,149 |
| Total source lines | 477,124 | 112,827 |
| Solution export bytes (includes library dependencies) | 4,485,867,644 | 5,172,274,528 |
| Export declaration records (con-leche/con-ron) | 216,571 | 204,583 |
| Standalone lean4lean on solution export, machine B | 2h 35m 5s, peak 332 GB | 28m 39s, 7 GB |
| lean4lean timing attributed by report to readable New.Variety.tiltTheory | about 2h 12m; 7,917,635 ms reported | corresponding single-declaration timing not given |
| Lean default kernel from export, machine B | 29m 29s | 33m 5s |
| Sandboxed build, machine A | 32m 12s | 33m 32s |
| Comparator paranoid, machine B | pass, 4h 9m 59s | pass, 2h 11m 19s |
| Comparator paranoid, machine A | stopped during lean4lean; no verdict | pass, 2h 32m 18s |
| Human comprehension | unknown | unknown |

Machine A: 16-core AMD Ryzen AI Max+ 395, 128 GB; B: 192-core AWS r8a.48xlarge, 1.5 TB. Standalone checker rows on B refer to exports made by Comparator and separately checked. Do not conflate those checker times with full Comparator or per-module replay. Reported export bytes describe the fully elaborated certificate representation, not source bytes and not an isolated tiltTheory term size. Readable machine-A run terminated at operator intervention, not a kernel mathematical rejection; readable machine B passed. Report also attributes the larger compact export partly to larger terms on average in its nonshared declarations, with approximate allocation of shared term bytes. This is the report's accounting, not an independently reconstructed attribution.

## Bounded explanatory result

The source length ordering reverses the total export-size ordering. The compact export is larger yet lean4lean reports lower memory/time, while the default kernel's reported time is modestly higher and build time is similar. These are three distinct, separately measured or reported axes; human comprehension is a fourth, unmeasured one. The local source interface expresses substantially similar intended obligations without proving the internal elaborated types or proof bodies identical. The reported expensive readable definition is a locator for a potential bottleneck, not a causal proof that this source rewrite caused the checker difference; no isolated controlled intervention, per-declaration compact cost, or direct human study exists in this packet.

Controls: matching public statements is not identity of intermediate definitions; brevity is not an upper bound on exported bytes or checker work; stopped run is not a negative theorem verdict. No inference of general complexity transfer or conservation, theorem truth, new mathematical result, independently verified RH, or cost optimality.

**Disposition:** meaningful source-local explanatory distinction, stop after exact independent review and terminal synthesis; no follow-on, expansion of dependencies, experiment or new method. Guide locator mismatch is retained as negative source evidence. 
