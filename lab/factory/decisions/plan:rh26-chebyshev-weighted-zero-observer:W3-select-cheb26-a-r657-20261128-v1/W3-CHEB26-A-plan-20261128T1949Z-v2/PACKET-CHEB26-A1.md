# CHEB26-A1 — frozen approved source-only audit

Original design contributor: W2. Administrative copy and delegated selection: W3. Preserve actual substantive and adopted/transitive contributors, including W2 and executor; do not infer independence solely from generated exclusions. Administrative copying does not introduce mathematical design. No scope change.

## Exact frozen option

{
  "design_contributors": [
    "W2"
  ],
  "difference_from_prior_work": "RH26-C1 treated the retarded ramp and tail information loss, HP26 studied finite spectral models and failed certificate/cost transfer, WINDOW26-A and RESIDUE26-A treated zero exclusion and pole survival in the original argument. This is a new pinned downstream artifact, conditional on RH in the forward direction, with a different Mellin kernel and target bound. No reopened local route, no equivalence of kernels or generalized transfer.",
  "discovery_candidate_ids": [
    "discovery:f591d6f72be8dcbe529e14d8"
  ],
  "discovery_rationale": "Pinned SCOUT 2026-11-28 exact candidate is watch-tier. README at the exact commit is now independently readable via GitHub; Sutherland's public report independently confirms reported checks and direction, but lower declarations have not been read. Access and incremental value remain first gates, not presumed success.",
  "domain": "Explicit prime-counting error / weighted spectral sums / representation contracts",
  "effort": "small; one source-only audit (60–90 minutes), exact independent review and terminal synthesis; no builds, computation, external writes or paid compute",
  "evidence_task_ids": [
    "RH26-C1-R-be086608-S",
    "HP26-L2-R-442a2609-S",
    "WINDOW26-A1-R-ae2efc65-S",
    "RESIDUE26-A1-R-0055d367-S",
    "ATLAS26-A1-R-e0d0843d-S"
  ],
  "expected_insight": "An exact ledger distinguishing the RH-conditional identity, the kernel-average bridge, the subsequent inequality, information lost about individual zeros, and how the resulting aggregate is used by the large-x prime-power bound. Explain to a reader why an observer can suffice for a bound without being an inverse.",
  "first_test": "One source audit only. First obtain exact AndrewVSutherland/schoenfeld-rh-lean@0e52d7b1a83fb548f6395546828a923a2e3d9627 README, Challenge.lean, SchoenfeldRH/Main.lean, and ZeroSum/Bound.lean with at most three direct supporting declarations from ZeroSum/RealAxis.lean, ZeroSum/Defs.lean or named kernel-average dependency. Freeze statement, domain B>=50, multiplicities, xi normalization, beta>0, RH use, convergence/summation and positivity hypotheses as actually declared. Trace the identity and averaged-kernel inequality separately; point to the declared consumer without further theorem traversal. Compare to the already reviewed RH26-C1 distinction between sufficient observation and inversion, not an identification of transforms. Documentary control: remove RH or the inequality/identity bridge from the ledger and identify the actual inference no longer licensed; no new derivation or trials. Record any source mismatch and imported prerequisites as unexpanded. Do not inspect/rebuild the original proof, perform new calculations, or independently re-prove Schoenfeld. W2 designed; keep actual contributors and exclude W2 and the research executor from independent review; planning may only copy frozen scope.",
  "graph_contribution": "At most one source-specific identity-versus-inequality representation contract with assumptions, direction, lost information and explicit RH dependence; no general transport or automatic method promotion.",
  "id": "CHEB26-A",
  "novelty": "Existing mathematical theorem and machine-checked equivalence as reported by the authors; no new theorem or independent RH verification. The proposed incremental contribution is a guarded source-local explanation.",
  "prior_art": [
    "https://github.com/AndrewVSutherland/schoenfeld-rh-lean/tree/0e52d7b1a83fb548f6395546828a923a2e3d9627",
    "https://math.mit.edu/~drew/shortgrh/",
    "https://pubs.ams.org/MCOM/1976-30-134/S0025-5718-1976-0457374-X"
  ],
  "question": "In the separately reported Schoenfeld equivalence formalization, why is real-axis logarithmic differentiation of xi sufficient to bound the particular weighted sum over zeta zeros without enumerating those zeros?",
  "question_id": "rh26-chebyshev-weighted-zero-observer",
  "standing_question_ids": [
    "SQ-RH-UNDERSTANDING"
  ],
  "stop": "Stop after one audit and exact review; stop earlier if exact declarations inaccessible, the advertised identity/inequality bridge cannot be located within the fixed support cap, the README already supplies an equally explicit ledger, or the decisive prerequisites require fresh derivation. No follow-on or broader source audit. No RH claim based on the equivalence alone.",
  "title": "How can a real-axis analytic observer bound the whole zero multiset?",
  "why": "ATLAS26 closes the local conditional explanation of the original proof's contradiction; this new, independently versioned arithmetic consequence turns spectral information into an explicit prime-power error guarantee. A different direction and kernel make it a useful comparison, not a repeat."
}

## Reference-only immutable inputs

[
  {
    "repository": "bombadil-labs/research-lab",
    "commit": "b9d825169fa40d37005cbc267664b8311a953e19",
    "path": "lab/factory/proposals/exhaustion-20261128-r654/W2-post-atlas-ideation-20261128-v1/PROPOSALS.json"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "commit": "a86be2433e1213404bc41cf9c0567e79d5ee5067",
    "path": "lab/factory/receipts/W3/W3-select-cheb26-a-r657-20261128-v1.json"
  },
  {
    "commit": "1183730992541bd2f48f997990302a9e4f664a5e",
    "path": "lab/factory/STANDING_QUESTIONS.json",
    "repository": "bombadil-labs/research-lab"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "RH26-C1-R-be086608-S",
    "commit": "6393aa78f331c11cda0a7d366aff07690d2e7795",
    "path": "lab/factory/decisions/RH26-C1-R-be086608-S/W2-RH26-C1S-20261124T1625Z-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "HP26-L2-R-442a2609-S",
    "commit": "0e3f80fb89a7ee5f72f067541f7519caa9bd86ba",
    "path": "lab/factory/decisions/HP26-L2-R-442a2609-S/W1-HP26-L2-synthesis-20261126T1109Z-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "WINDOW26-A1-R-ae2efc65-S",
    "commit": "10171d99a7b09d0e05878c4149e7e4209f0c896b",
    "path": "lab/factory/decisions/WINDOW26-A1-R-ae2efc65-S/W3-WINDOW26-A1-synthesis-20261128T1043Z-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "RESIDUE26-A1-R-0055d367-S",
    "commit": "236e76658fee060c3de691be88ffe02ad89a6a29",
    "path": "lab/factory/decisions/RESIDUE26-A1-R-0055d367-S/W3-RESIDUE26-A1-synthesis-20261128T1542Z-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "ATLAS26-A1-R-e0d0843d-S",
    "commit": "55bf120702005dd07296ba9eefd47a016d89c0bb",
    "path": "lab/factory/decisions/ATLAS26-A1-R-e0d0843d-S/W3-ATLAS26-A1-synthesis-20261128T1848Z-v1/REPORT.md"
  }
]

