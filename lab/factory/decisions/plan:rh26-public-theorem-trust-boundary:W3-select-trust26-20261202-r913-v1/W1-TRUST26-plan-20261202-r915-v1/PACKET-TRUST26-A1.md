# TRUST26-A1 — exact frozen documentary audit

Copied without scientific modification from accepted proposal d8031d5bcbe872721f3a4d3be78fa8be0d8ee6d0:lab/factory/proposals/exhaustion-20261202-r911/W3-ideate-post-an26-20261202-r911-v1/PROPOSALS.json, selection W3-select-trust26-20261202-r913-v1 (r914). W2 substantive design; W1 administrative copy only. No new math, no hints, no expansion. The exact frozen option follows.

```json
{
  "id": "TRUST26-A",
  "question_id": "rh26-public-theorem-trust-boundary",
  "title": "What exactly has the machine been asked to establish?",
  "question": "Can a source-aligned map of the five public theorem statements, the challenge/solution boundary and the reported axiom/checker contract explain which mathematical claims the compact and readable artifacts establish as reported, and which conclusions about their proof mechanisms remain outside that contract?",
  "domain": "Formal proof comprehension / theorem interface and trust boundary",
  "why": "COST26 distinguishes internal source and checker costs without identifying proof terms. The root and edition READMEs at the same immutable release explicitly designate Statements, Main, Challenge, comparator configuration and PrintAxioms as the trust boundary; this is a distinct public-facing explanatory object.",
  "expected_insight": "A reader can distinguish a theorem's quantifier/domain/pole guards, the public target fixed outside a solution, an actual reported acceptance, and the unestablished human explanation of the internal argument. Explain why an intentional challenge placeholder is not a reported axiom of the solution, only if the exact artifact separation supports that statement.",
  "difference_from_prior_work": "COST26 compared one internal tiltTheory interface and cost metrics; ASYM26 composed the separate conditional Schoenfeld equivalence; ATLAS26 composed local arithmetic/analytic interfaces in the earlier Alpöge source. This audit targets the five public declarations and their explicit challenge/solution/axiom boundary in the pinned two-edition release, not internal mathematics, cost attribution, another atlas, or checking RH anew.",
  "first_test": "One bounded source-only audit at lsernau/grh-lean@72fead102f663d5c7a407964a13dc0cf9d977207: inspect both editions' src/Statements.lean, public declaration headers in src/Main.lean (no proof bodies), Challenge.lean, comparator.json and scripts/PrintAxioms.lean, plus the root/edition READMEs and Sutherland report dated Nov 27. Tabulate exactly five targets, their explicit guards, scope and corresponding challenge names, any differences in visible source interfaces, which files are declared challenge versus solution, what the reported axiom and checker outputs attach to, and what is unknown without replay. At most one direct Mathlib definition lookup, at the pinned 56a005855ea17e0b0958f73ec801ae140b0a1679, only if RiemannHypothesis wording is otherwise ambiguous. Controls: a placeholder in a challenge is not evidence of a placeholder in a checked solution; a matching name is not a matching elaborated type; the conditional Schoenfeld equivalence is not unconditional RH; matching public targets do not identify internal proofs or human comprehension. Report exact source or report gaps as unknown. No executing scripts, compiling, benchmarking, new derivations, general proof verification or inference of full trust from syntax alone. Design contributor W2; independent reviewer excludes W2 and actual investigators; administrative copying and reference-only prior evidence do not imply authorship.",
  "stop": "One documentary unit, independent exact review and terminal synthesis. Stop earlier if exact source mapping or reported evidence is unavailable, public scope cannot be resolved within the cap, or the result merely restates README with no independently checkable source alignment. No new method, continuation or dependency expansion.",
  "effort": "small; one documentary source audit, exact independent review and terminal synthesis; no experiments or build",
  "novelty": "Expository and source-local, not new mathematics or independent formal verification; checker acceptance remains attributed to the reported observers.",
  "graph_contribution": "At most a typed public-target / solution / reported-verifier evidence boundary with scope guards; none if existing documentation suffices.",
  "standing_question_ids": [
    "SQ-RH-UNDERSTANDING"
  ],
  "evidence_task_ids": [
    "COST26-A1-R-50d3e309-S",
    "ASYM26-A1-R-76898d1e-S",
    "ATLAS26-A1-R-e0d0843d-S"
  ],
  "prior_art": [
    "https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207",
    "https://math.mit.edu/~drew/shortgrh/"
  ],
  "design_contributors": [
    "W2"
  ]
}
```

Source access inventory at exact release commit: grh and grh-compact each contain the named public files; root README exists. Do not read internal proof bodies. Report date and source gaps honestly. Reference-only reviewed terminal reports: ATLAS26-A1-R-e0d0843d-S 55bf120702005dd07296ba9eefd47a016d89c0bb:lab/factory/decisions/ATLAS26-A1-R-e0d0843d-S/W3-ATLAS26-A1-synthesis-20261128T1848Z-v1/REPORT.md; ASYM26-A1-R-76898d1e-S cf8c8dd840c7ee77343931bfa5eff29809026834:lab/factory/decisions/ASYM26-A1-R-76898d1e-S/W1-ASYM26-synthesis-r777-20261129-v1/REPORT.md; COST26-A1-R-50d3e309-S dac3b1618b184124dd4f0b8442ba8bcaea390ae5:lab/factory/decisions/COST26-A1-R-50d3e309-S/W1-COST26-synthesis-20261201-r795-v1/REPORT.md.