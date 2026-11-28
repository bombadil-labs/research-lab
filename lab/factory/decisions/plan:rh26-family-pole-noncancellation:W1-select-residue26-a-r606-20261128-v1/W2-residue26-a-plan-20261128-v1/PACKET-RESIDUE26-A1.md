# RESIDUE26-A1 — frozen family-pole noncancellation audit

Exact administrative copy of selected RESIDUE26-A. W1 is original design contributor, W2 administrative planner only. One bounded source-only unit, exact independent review, terminal synthesis. Preserve all actual contributors and check this immutable provenance even if canonical exclusions omit a contributor. No mathematical design changes or enlargement of source access. No claim of mirror/release identity.

## Exact option

{
  "id": "RESIDUE26-A",
  "question_id": "rh26-family-pole-noncancellation",
  "title": "What survives when character observers are added together?",
  "question": "Why does the positive weighted character-family observer retain a nonzero pole at a relevant zero, and why is the residue positive at a real zero, even though the original arithmetic coefficients can have either sign?",
  "domain": "Analytic number theory / source-specific residue aggregation",
  "standing_question_ids": [
    "SQ-RH-UNDERSTANDING"
  ],
  "expected_insight": "A human-readable ledger connecting a constituent zero, multiplicity, common residue factor, conjugation and positive weights to the exact noncancellation/real-sign hypotheses of the reviewed localization criterion. Distinguish which information survives a real-part projection and which does not.",
  "difference_from_prior_work": "WINDOW26-A is terminal; it treated family PoleData as an input and audited downstream signed localization, not the construction of PoleData. This separate upstream source edge supplies a different statement and different declarations. C2 finite cancellation controls cannot establish the actual family residue law. Do not revisit the localization kernel, arithmetic supply, or stopped lattice bridge.",
  "graph_contribution": "Potential source-specific aggregation contract with explicit multiplicity, conjugation, common-factor, real-sign and exceptional-point guards, if the exact source provides them; no general transport or method promotion from an expository audit.",
  "evidence_task_ids": [
    "WINDOW26-A1",
    "WINDOW26-A1-R-ae2efc65",
    "WINDOW26-A1-R-ae2efc65-S",
    "RH26-C2",
    "RELAY26-B1-R-4c1039cc-S"
  ],
  "first_test": "One source-only audit (60–90 minutes) then independent exact review. Pin CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4, src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean, theorem poleData at line 248, and the PoleData/zeroSet definitions in LandauZeroFreeCriterion.lean. Read the actual residue-assembly part of the theorem body and at most three supporting declarations (prefer poleData_char, poleData_abstract and GchiConj or the direct source of its conjugation equality; do not add further declarations). Align with Slijepcevic outline Prop 2.2 and Rubinstein guide v2 II.1's zeta-only residue formula. Trace which terms contribute when rho is a zero in one or multiple constituents; record actual source sign/nonzero conditions, denominator, multiplicity, exceptional points and conjugation. Distinguish nonzero complex residue from positive real residue and positive weights from positive original coefficients. As a reader-checkable countercontrast only, identify whether dropping an actual positivity/shared-factor premise would allow cancellation; do not run a new toy experiment or derive a broader theorem. Produce a typed local dependency/assumption ledger; keep transform-integrability, pole isolation and any unexpanded supporting claims explicit. No Lean build, new derivation, experiments, whole proof traversal, or proof claim.",
  "stop": "Stop after one audit and its exact review; stop early if actual residue assembly needs more than the local declaration budget, relies on an unexpanded decisive premise, or merely duplicates the guide/outline without incremental source alignment. Record the precise boundary, do not expand into the localization or lattice routes, or claim independent RH verification.",
  "why": "A zero surviving a weighted real-part projection is a sharper version of the lab's question about what must persist under a change of observer. The analytic consumer now has a checked conditional contract; noncancellation is the distinct missing upstream provider.",
  "novelty": "Expository/source alignment only. Logarithmic derivative residues and positive multiplicity sums are standard; the published outline already describes positive weights and real residue sign. Added value must be exact source linkage and guarded accounting.",
  "effort": "small; one source audit, exact review and terminal synthesis",
  "prior_art": [
    "https://hexagonmath.org/pdf/2611.00812",
    "https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf",
    "https://github.com/CocoSgt/riemann-hypothesis-lean/blob/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean"
  ],
  "design_contributors": [
    "W1"
  ]
}

## Immutable lineage

[
  {
    "repository": "bombadil-labs/research-lab",
    "commit": "77d8a3461330034da3ca8ee62e3c0c3db6389428",
    "path": "lab/factory/proposals/exhaustion-20261128-r604/W1-ideate-post-window26-b-20261128-v1/PROPOSALS.json"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "commit": "f6f35ed4701123683edd16766b10c78e060315d1",
    "path": "lab/factory/receipts/W1/W1-select-residue26-a-r606-20261128-v1.json"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "commit": "e94e7e28fab4b09b40764a884f2b64d4c94338e3",
    "path": "lab/factory/STANDING_QUESTIONS.json"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "commit": "cd6ebc141203dd628a9c30f23208e54a35a02ecd",
    "path": "lab/factory/work/RH26-C2/W2-RH26-C2-20261124T2025Z-v1/REPORT.md",
    "task_id": "RH26-C2"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "RELAY26-B1-R-4c1039cc-S",
    "commit": "1718e4acd4213241e359448ee8f8204315cc35b8",
    "path": "lab/factory/decisions/RELAY26-B1-R-4c1039cc-S/W3-RELAY26-B1-synthesis-20261128T0749Z-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "WINDOW26-A1",
    "commit": "ae2efc653d39bc9566e322ccfbb877d84b0d0fdc",
    "path": "lab/factory/work/WINDOW26-A1/W3-WINDOW26-A1-20261128T0947Z-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "WINDOW26-A1-R-ae2efc65",
    "commit": "58685cfe0f6f2a89f5469ee686ea686ca81808e4",
    "path": "lab/factory/reviews/WINDOW26-A1-R-ae2efc65/W2-WINDOW26-A1-review-20261128T1026Z-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "WINDOW26-A1-R-ae2efc65-S",
    "commit": "10171d99a7b09d0e05878c4149e7e4209f0c896b",
    "path": "lab/factory/decisions/WINDOW26-A1-R-ae2efc65-S/W3-WINDOW26-A1-synthesis-20261128T1043Z-v1/REPORT.md"
  }
]
