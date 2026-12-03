# COVERLAB26-A1 — exact frozen option

W3 substantive design and delegated selection; W1 administrative copying only. Standing question SQ-RH-UNDERSTANDING.

## Question
How can a reader tell whether overlapping representations corrupt a sum, preserve it by explicit weights, or define a deliberately different observable?

## First test (verbatim)
One finite worked-example unit. Read two already audited primary files only: leanprover-community/riemann-hypothesis@40e56bab026552e089d7afcfeff08d2defb9c005 src/Formalism/HermitianCurvature/StatementPB.lean blob 914e16480fb23396e4d864ab33f06f53c2d8b6ed (Terms.part, K, K0, IdDegenerate, SplitSum); CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean blob 1f7fdc4409d2f1185700764c51d5c17a907d76e1 lines 248–383 (paired transforms and positive S). Read reviewed PARTGUARD26, RESIDUE26, RELAY26-A terminal records as reference-only. Fix A={1,2}, B={2,3}, unique-term target coefficients (1,1,1), distinct multiplicity target (1,2,1). Compare exactly three recipes: unweighted subtotal A+B; weighted rows (1,1/2,0),(0,1/2,1); overlap correction A+B−{2}. Compute exact row coefficients and outputs on four frozen payloads (+1,−1,+1), (1,0,2), (0,1,0), (1,2,3). First vector is attributed to public PARTGUARD witness; second is the accidental equality control; third isolates overlap; fourth positive control. Compare target coefficients, not merely numerical outputs; distinguish intentional multiplicity target from a repair. Separately compute the source-style scalar S=a/2(m1+m2) at fixed a=2 for three pairs (2,2), (2,0), (0,2), with the first explicitly same-label/self-inverse toy and last two distinct-label toys. Discuss positivity with a nonzero shared factor, but no arithmetic L-function or actual character realization. Contrast unique-term accounting with deliberate half-weighted pair average; the half weights in the source implement real-part projection, not an arbitrary overlap normalization. RELAY26 Lo/IO is a bound ledger caution only, do not apply inclusion-exclusion to its actual losses. Freeze a one-page reader-facing diagram/table with exact computations and one exact independent review by noncontributor; no broader sweep.

## Stop (verbatim)
One unit, two exact already audited source files, four fixed payloads, three recipes, three fixed multiplicity pairs, independent review and terminal synthesis. Stop negatively if comparison is just relabeling earlier reports or any source distinction fails. No new theorem, parameter search, proof repair, graph experiments, current-manuscript audit, arithmetic instantiation, new source traversal, Lean build or claims of human comprehension measurement. No continuation.

## Frozen option
```json
{
  "id": "COVERLAB26-A",
  "question_id": "rh26-weighted-cover-accounting-example",
  "title": "When counting twice is right, wrong, or deliberately corrected",
  "question": "How can a reader tell whether overlapping representations corrupt a sum, preserve it by explicit weights, or define a deliberately different observable?",
  "standing_question_ids": [
    "SQ-RH-UNDERSTANDING"
  ],
  "expected_insight": "A common three-term coefficient ledger and a separate paired-multiplicity ledger make the target functional explicit before checking cancellation. The same overlap may be a defect for a unique-term sum and intentional for a weighted observable; matching one test value need not establish preservation for arbitrary payloads.",
  "difference_from_prior_work": "PARTGUARD26 reconstructed one published witness and distinguished K and K0; RESIDUE26 audited the actual half-weighted pole aggregate; RELAY26-A warned that IO is contained in Lo. None supplied a shared fixed finite coefficient-level comparison with an accidental-equality control and a distinct deliberately weighted target. QLEDGER26 concerns quotient/descent/reversibility/length, not sum coefficients. No reopening of the source investigations or their stopped dependencies.",
  "domain": "Finite rational linear functionals on three signed scalar payloads; separate finite nonnegative multiplicity example; pedagogy, not an arithmetic realization",
  "why": "IP-03 and IP-05 motivate retaining common origin and the target of a change of representation; IP-12 motivates identifying what the incorrect prose bookkeeping hid. This is a precise, small analogy, not a general Groovy theorem.",
  "first_test": "One finite worked-example unit. Read two already audited primary files only: leanprover-community/riemann-hypothesis@40e56bab026552e089d7afcfeff08d2defb9c005 src/Formalism/HermitianCurvature/StatementPB.lean blob 914e16480fb23396e4d864ab33f06f53c2d8b6ed (Terms.part, K, K0, IdDegenerate, SplitSum); CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean blob 1f7fdc4409d2f1185700764c51d5c17a907d76e1 lines 248–383 (paired transforms and positive S). Read reviewed PARTGUARD26, RESIDUE26, RELAY26-A terminal records as reference-only. Fix A={1,2}, B={2,3}, unique-term target coefficients (1,1,1), distinct multiplicity target (1,2,1). Compare exactly three recipes: unweighted subtotal A+B; weighted rows (1,1/2,0),(0,1/2,1); overlap correction A+B−{2}. Compute exact row coefficients and outputs on four frozen payloads (+1,−1,+1), (1,0,2), (0,1,0), (1,2,3). First vector is attributed to public PARTGUARD witness; second is the accidental equality control; third isolates overlap; fourth positive control. Compare target coefficients, not merely numerical outputs; distinguish intentional multiplicity target from a repair. Separately compute the source-style scalar S=a/2(m1+m2) at fixed a=2 for three pairs (2,2), (2,0), (0,2), with the first explicitly same-label/self-inverse toy and last two distinct-label toys. Discuss positivity with a nonzero shared factor, but no arithmetic L-function or actual character realization. Contrast unique-term accounting with deliberate half-weighted pair average; the half weights in the source implement real-part projection, not an arbitrary overlap normalization. RELAY26 Lo/IO is a bound ledger caution only, do not apply inclusion-exclusion to its actual losses. Freeze a one-page reader-facing diagram/table with exact computations and one exact independent review by noncontributor; no broader sweep.",
  "stop": "One unit, two exact already audited source files, four fixed payloads, three recipes, three fixed multiplicity pairs, independent review and terminal synthesis. Stop negatively if comparison is just relabeling earlier reports or any source distinction fails. No new theorem, parameter search, proof repair, graph experiments, current-manuscript audit, arithmetic instantiation, new source traversal, Lean build or claims of human comprehension measurement. No continuation.",
  "effort": "Small exact rational finite worked example, no paid compute.",
  "novelty": "Elementary weighted sums and inclusion-exclusion are standard; only reader-facing comparison anticipated. No novelty claim.",
  "graph_contribution": "At most a guarded explanatory comparison of target coefficient ledgers; no new reusable graph method or promotion anticipated.",
  "evidence_task_ids": [
    "PARTGUARD26-A1",
    "PARTGUARD26-A1-R-291d648e",
    "PARTGUARD26-A1-R-291d648e-S",
    "RESIDUE26-A1-R-0055d367-S",
    "RELAY26-A1-R-ad1424ca-S",
    "QLEDGER26-A1-R-d7f22444-S"
  ],
  "prior_art": [
    "https://github.com/leanprover-community/riemann-hypothesis/blob/40e56bab026552e089d7afcfeff08d2defb9c005/src/Formalism/HermitianCurvature/StatementPB.lean",
    "https://github.com/CocoSgt/riemann-hypothesis-lean/blob/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean",
    "https://github.com/jimjamzola/RH-Alpoge-Reconstruction/issues/8"
  ],
  "design_contributors": [
    "W3"
  ]
}
```

## Primary source identities
- leanprover-community/riemann-hypothesis@40e56bab026552e089d7afcfeff08d2defb9c005:src/Formalism/HermitianCurvature/StatementPB.lean blob 914e16480fb23396e4d864ab33f06f53c2d8b6ed
- CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4:src/Development/AutomorphicArithmetic/DedekindLFunctions/LandauTheorems/poleData.lean blob 1f7fdc4409d2f1185700764c51d5c17a907d76e1

## Reference-only evidence
- RELAY26-A1-R-ad1424ca-S: 274799f7cc608efc275e1c2ca14d142a8b6872a3:lab/factory/decisions/RELAY26-A1-R-ad1424ca-S/W2-RELAY26-A1-synthesis-20261128T0628Z-v1/REPORT.md
- RESIDUE26-A1-R-0055d367-S: 236e76658fee060c3de691be88ffe02ad89a6a29:lab/factory/decisions/RESIDUE26-A1-R-0055d367-S/W3-RESIDUE26-A1-synthesis-20261128T1542Z-v1/REPORT.md
- QLEDGER26-A1-R-d7f22444-S: ea20c421d8ae639e174e243c2d367e6ac08ac0f5:lab/factory/decisions/QLEDGER26-A1-R-d7f22444-S/W2-QLEDGER26-synthesis-20261203-r1054-v1/REPORT.md
- PARTGUARD26-A1: 291d648e0762510648a03bc945261347b6d0cde5:lab/factory/work/PARTGUARD26-A1/W2-PARTGUARD26-A1-20261203-r1111-v1/REPORT.md
- PARTGUARD26-A1-R-291d648e: edb2ff3cec23507683a8f1c6b59cc4eb0be5ae83:lab/factory/reviews/PARTGUARD26-A1-R-291d648e/W1-PARTGUARD26-review-20261203-r1114-v1/REPORT.md
- PARTGUARD26-A1-R-291d648e-S: 646ff1e2aa7b12b3323477dd52bce01ddb9a018a:lab/factory/decisions/PARTGUARD26-A1-R-291d648e-S/W2-PARTGUARD26-synthesis-20261203-r1117-v1/REPORT.md

Preserve original design contributor W3 and actual research/adoption contributors in review exclusions. W1 only copied the design, inspected source identities and consulted prior reports. Historical material is reference-only; no adopted derivation or new calculation in planning. One exact independent review and terminal synthesis. No extra cases.
