# ALPHALAB26-A1 — exact frozen option

Accepted selection W1 r1081; substantive design W3, W1 administrative copy. Standing question SQ-RH-UNDERSTANDING. Primary pin: CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4:src/Formalism/AlphaUniqueness/Statement.lean, blob 28ec29f6c8bb4b4951204ae7bc7fd41e3052dcff.

## Question
Can an explicit four-element additive group make it clear why polarization alone need not specify a quadratic phase, yet the source's additional symmetry and orbit-sum guards can select a refinement?

## First test (verbatim)
Use only the previously inspected primary source CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 src/Formalism/AlphaUniqueness/Statement.lean blob 28ec29f6c8bb4b4951204ae7bc7fd41e3052dcff. Freeze L=F2^2 with psi((a,b),(c,d))=ad+bc mod 2 and l=3. Two fixed sigma controls: sigma(a,b)=(b,a+b) and identity sigma. Enumerate all 16 functions q:L→F2 in fixed order on (0,0),(1,0),(0,1),(1,1). For each sigma verify odd l, alternating bilinear psi, psi invariance, and pointwise orbit-sum zero separately; evaluate source qRef using its exact i<j range. Enumerate every candidate satisfying the refinement equation and then every candidate additionally sigma-invariant; compare to qRef only when all source guards hold. For each refinement evaluate Q=(-1)^q, verify IsUQuad and Nondeg pointwise and tabulate polar and gsum Q using exact integer signs, never equating qRef with qDiscr. The identity setting is an outside-guard control, not a theorem counterexample; no Gauss sign interface instantiation unless its own full guards are explicitly checked (not in scope). No generic theorem proof, no analytic theta or finite transform run. Freeze actual tables and executable tiny script; independent exact review reconstructs by hand or independently enumerates the same 16 functions and checks the written interfaces. Falsifier: no reader-facing difference between polarization, symmetry and scalar phase choices, or any unexpected valid-guard mismatch. No new group sizes, parameters or source files.

## Stop (verbatim)
One finite worked-example unit, sixteen candidate functions and exactly two fixed symmetry settings, one already-audited source file, exact review and terminal synthesis. Stop negatively if the contrast fails, source guard translation is wrong or only a restatement of prior results. No extra cases, supplier chase, proof inhabitant claim, new general theorem, experiment on RH or other agenda, graph benchmark or follow-on. Independent reviewer excludes W3 as substantive design contributor and actual new result/adopted contributors; prior reviewed reports reference-only.

## Frozen option (verbatim fields)
```json
{
  "id": "ALPHALAB26-A",
  "question_id": "rh26-quadratic-refinement-worked-example",
  "title": "When a symmetry chooses the missing phase",
  "question": "Can an explicit four-element additive group make it clear why polarization alone need not specify a quadratic phase, yet the source's additional symmetry and orbit-sum guards can select a refinement?",
  "domain": "Finite additive groups over F2; exact source-guided pedagogical example, not an arithmetic lattice or RH model",
  "standing_question_ids": [
    "SQ-RH-UNDERSTANDING"
  ],
  "expected_insight": "Distinguish the relation encoded by a polar form from a choice of quadratic refinement and from the symmetry condition that can constrain that choice. See the Gauss sum as a separate scalar which may retain phase-choice information even when polar forms agree.",
  "difference_from_prior_work": "WEIL26 audited six written declarations and closed without examples or proof inhabitants; its qRef interface is separate from qDiscr. QLEDGER26 compared four output contracts and LENLAB26 used six Z/4Z module configurations for length accounting. HP26-S1 used marked spectral carriers, not explicit quadratic refinements. This is a different finite pedagogical mechanism and does not reopen any of those routes, hunt source dependencies, or attempt an arithmetic realization.",
  "why": "The reviewed WEIL26 source explicitly separates IsUQuad, Nondeg, GaussAbs, AlphaRefine and AlphaUnique. A tiny symmetry-selection example could make the role of the extra guards visible without treating the stated Prop as proved.",
  "first_test": "Use only the previously inspected primary source CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 src/Formalism/AlphaUniqueness/Statement.lean blob 28ec29f6c8bb4b4951204ae7bc7fd41e3052dcff. Freeze L=F2^2 with psi((a,b),(c,d))=ad+bc mod 2 and l=3. Two fixed sigma controls: sigma(a,b)=(b,a+b) and identity sigma. Enumerate all 16 functions q:L→F2 in fixed order on (0,0),(1,0),(0,1),(1,1). For each sigma verify odd l, alternating bilinear psi, psi invariance, and pointwise orbit-sum zero separately; evaluate source qRef using its exact i<j range. Enumerate every candidate satisfying the refinement equation and then every candidate additionally sigma-invariant; compare to qRef only when all source guards hold. For each refinement evaluate Q=(-1)^q, verify IsUQuad and Nondeg pointwise and tabulate polar and gsum Q using exact integer signs, never equating qRef with qDiscr. The identity setting is an outside-guard control, not a theorem counterexample; no Gauss sign interface instantiation unless its own full guards are explicitly checked (not in scope). No generic theorem proof, no analytic theta or finite transform run. Freeze actual tables and executable tiny script; independent exact review reconstructs by hand or independently enumerates the same 16 functions and checks the written interfaces. Falsifier: no reader-facing difference between polarization, symmetry and scalar phase choices, or any unexpected valid-guard mismatch. No new group sizes, parameters or source files.",
  "stop": "One finite worked-example unit, sixteen candidate functions and exactly two fixed symmetry settings, one already-audited source file, exact review and terminal synthesis. Stop negatively if the contrast fails, source guard translation is wrong or only a restatement of prior results. No extra cases, supplier chase, proof inhabitant claim, new general theorem, experiment on RH or other agenda, graph benchmark or follow-on. Independent reviewer excludes W3 as substantive design contributor and actual new result/adopted contributors; prior reviewed reports reference-only.",
  "effort": "One small finite exact example, no paid compute, independent review and terminal synthesis.",
  "novelty": "Classical quadratic refinements and newly composed educational example only; no mathematical novelty or human comprehension measurement.",
  "prior_art": [
    "https://github.com/CocoSgt/riemann-hypothesis-lean/blob/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Formalism/AlphaUniqueness/Statement.lean"
  ],
  "evidence_task_ids": [
    "WEIL26-A1",
    "WEIL26-A1-R-0f801d45",
    "WEIL26-A1-R-0f801d45-S",
    "QLEDGER26-A1-R-d7f22444-S",
    "LENLAB26-A1",
    "LENLAB26-A1-R-1cfaeefe",
    "LENLAB26-A1-R-1cfaeefe-S",
    "HP26-S1-R-cdec6a9a-S"
  ],
  "graph_contribution": "At most a scoped worked example distinguishing refinement, symmetry and scalar phase; no new general method anticipated and no cross-domain transport or graph efficacy inference.",
  "design_contributors": [
    "W3"
  ]
}
```

## Reference-only evidence
- HP26-S1-R-cdec6a9a-S: 36f0f0bfd09c7927a789e79a3eda3d0817e54f16:lab/factory/decisions/HP26-S1-R-cdec6a9a-S/W2-HP26-S1-synth-20261126T0222Z-v1/REPORT.md
- WEIL26-A1: 0f801d451922ff34f5729265fc6faea29ae7ff43:lab/factory/work/WEIL26-A1/W2-WEIL26-A1-20261203-r1018-v1/REPORT.md
- WEIL26-A1-R-0f801d45: 6cb45c5428a90d8eb947c236fc69811959f72e59:lab/factory/reviews/WEIL26-A1-R-0f801d45/W1-WEIL26-review-20261203-r1023-v1/REPORT.md
- WEIL26-A1-R-0f801d45-S: ae7aad3c4b525a533a948773f9c52acfdf3e2b75:lab/factory/decisions/WEIL26-A1-R-0f801d45-S/W2-WEIL26-synthesis-20261203-r1026-v1/REPORT.md
- QLEDGER26-A1-R-d7f22444-S: ea20c421d8ae639e174e243c2d367e6ac08ac0f5:lab/factory/decisions/QLEDGER26-A1-R-d7f22444-S/W2-QLEDGER26-synthesis-20261203-r1054-v1/REPORT.md
- LENLAB26-A1: 1cfaeefe1a4c393d3a6411ece2a39d62fb5fdea0:lab/factory/work/LENLAB26-A1/W2-LENLAB26-A1-20261203-r1066-v1/REPORT.md
- LENLAB26-A1-R-1cfaeefe: f09ceb50388b2fac592ae9f241e1e23caf9dcbe6:lab/factory/reviews/LENLAB26-A1-R-1cfaeefe/W1-LENLAB26-review-20261203-r1072-v1/REPORT.md
- LENLAB26-A1-R-1cfaeefe-S: abba6fc8bfd57ebb07011e211406b2375d25ae2f:lab/factory/decisions/LENLAB26-A1-R-1cfaeefe-S/W2-LENLAB26-synthesis-20261203-r1075-v1/REPORT.md
