# WEILLAB26-A1 — exact frozen option

W3 delegated selection at r1095; W3 substantive design, W1 administrative copy. Standing question SQ-RH-UNDERSTANDING. Both source blob identities matched.

## Question
Why do the finite Weil inversion, norm preservation and phase-weighted composition contracts require a nondegenerate polarization, and what does each say about the same tiny transform?

## First test (verbatim)
One exact finite unit. Read only CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4:src/Formalism/HermitianLattices/StatementTheta.lean blob 2684a18b3882d4df1845161ce9ce8f74862ae3ec and src/Formalism/AlphaUniqueness/Statement.lean blob 28ec29f6c8bb4b4951204ae7bc7fd41e3052dcff. Fix D=Z/3Z, order 0,1,2, zeta=exp(2pi i/3), Q_a(x)=zeta^(a*x*x mod 3), exactly a=1,2,0. Check IsUQuad and Nondeg explicitly using every relevant pair/triple and column; compute gsum and polar via the source definitions. Build unnormalized M with entries conj(polar Q_a x y), T=diag(Q_a), R reversal. Represent entries exactly as integer pairs in Z[zeta] using zeta^2=-1-zeta; conjugate accordingly. Since S=M/sqrt(3), check the three source obligations on the three coordinate basis columns using cleared normalizations M^2=3R, M^*M=3I, (MT)^3=3*gsum(Q_a)*R. Report all matrix equalities and any mismatches even for valid cases; check GaussAbs squared modulus separately. Explain one labeled basis input under two successive S applications; compare the a=0 outside-Nondeg control for collision of basis outputs and lost information, not a counterexample to a guarded proposition. No claim about general proof inhabitants; no experiments until accepted research claim. Freeze executable exact arithmetic and all matrices, independent review by a noncontributor using separate arithmetic or hand reconstruction. Falsifier: any valid-guard mismatch or no concrete explanatory distinction beyond earlier reviewed statements.

## Stop (verbatim)
One unit, three fixed phases on a single order-three group, two already-audited primary files, exact independent review and terminal synthesis. No other group, case, theorem, qDiscr lattice realization, theta analytic bridge, supplier search, or RH/transport experiment; no follow-on. If source sign/order conventions or arithmetic yield mismatch retain negative evidence and close without repairs by changing the source or design. Reviewer excludes W3 and actual result/adopted contributors.

## Frozen option (verbatim fields)
```json
{
  "design_contributors": [
    "W3"
  ],
  "difference_from_prior_work": "Unlike WEIL26's terminal six-file documentary audit, this is a fixed three-label finite example, not a supplier search. Unlike ALPHALAB26 it does not enumerate refinements or symmetry settings, and unlike HP26-S1 it tests the actual written S/T interface, not marked spectral carriers. No qRef/qDiscr identification, Schoenfeld, CA or RH experiment.",
  "domain": "Finite cyclic additive group, exact cyclotomic arithmetic; pedagogical example of finite Weil interface only",
  "effort": "One small exact finite example, no paid compute, independent review and terminal synthesis.",
  "evidence_task_ids": [
    "WEIL26-A1",
    "WEIL26-A1-R-0f801d45",
    "WEIL26-A1-R-0f801d45-S",
    "ALPHALAB26-A1",
    "ALPHALAB26-A1-R-e2139ff1",
    "ALPHALAB26-A1-R-e2139ff1-S",
    "HP26-S1-R-cdec6a9a-S",
    "QLEDGER26-A1-R-d7f22444-S"
  ],
  "expected_insight": "Make the reversal in S squared visible on a non-self-inverse label, distinguish S alone from the phase-sensitive ST composition, and expose the failed nondegeneracy guard as a concrete information-losing transform. Explain the conjugated kernel and cardinality normalization, not an analytic lattice transform.",
  "first_test": "One exact finite unit. Read only CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4:src/Formalism/HermitianLattices/StatementTheta.lean blob 2684a18b3882d4df1845161ce9ce8f74862ae3ec and src/Formalism/AlphaUniqueness/Statement.lean blob 28ec29f6c8bb4b4951204ae7bc7fd41e3052dcff. Fix D=Z/3Z, order 0,1,2, zeta=exp(2pi i/3), Q_a(x)=zeta^(a*x*x mod 3), exactly a=1,2,0. Check IsUQuad and Nondeg explicitly using every relevant pair/triple and column; compute gsum and polar via the source definitions. Build unnormalized M with entries conj(polar Q_a x y), T=diag(Q_a), R reversal. Represent entries exactly as integer pairs in Z[zeta] using zeta^2=-1-zeta; conjugate accordingly. Since S=M/sqrt(3), check the three source obligations on the three coordinate basis columns using cleared normalizations M^2=3R, M^*M=3I, (MT)^3=3*gsum(Q_a)*R. Report all matrix equalities and any mismatches even for valid cases; check GaussAbs squared modulus separately. Explain one labeled basis input under two successive S applications; compare the a=0 outside-Nondeg control for collision of basis outputs and lost information, not a counterexample to a guarded proposition. No claim about general proof inhabitants; no experiments until accepted research claim. Freeze executable exact arithmetic and all matrices, independent review by a noncontributor using separate arithmetic or hand reconstruction. Falsifier: any valid-guard mismatch or no concrete explanatory distinction beyond earlier reviewed statements.",
  "graph_contribution": "At most a scoped worked example of guarded finite transform, nondegeneracy and normalization; no new general method or measured graph benefit anticipated.",
  "id": "WEILLAB26-A",
  "novelty": "Classical finite Fourier/Weil representation; newly organized educational illustration only. No measured human comprehension or mathematical novelty.",
  "prior_art": [
    "https://github.com/CocoSgt/riemann-hypothesis-lean/blob/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Formalism/HermitianLattices/StatementTheta.lean",
    "https://github.com/CocoSgt/riemann-hypothesis-lean/blob/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Formalism/AlphaUniqueness/Statement.lean"
  ],
  "question": "Why do the finite Weil inversion, norm preservation and phase-weighted composition contracts require a nondegenerate polarization, and what does each say about the same tiny transform?",
  "question_id": "rh26-finite-weil-transform-worked-example",
  "standing_question_ids": [
    "SQ-RH-UNDERSTANDING"
  ],
  "stop": "One unit, three fixed phases on a single order-three group, two already-audited primary files, exact independent review and terminal synthesis. No other group, case, theorem, qDiscr lattice realization, theta analytic bridge, supplier search, or RH/transport experiment; no follow-on. If source sign/order conventions or arithmetic yield mismatch retain negative evidence and close without repairs by changing the source or design. Reviewer excludes W3 and actual result/adopted contributors.",
  "title": "When a Fourier transform reverses its labels",
  "why": "WEIL26 distinguished the finite S and T definitions from the analytic theta law. ALPHALAB26 separated a refinement, polar form and scalar Gauss sum but deliberately never applied S or T. Its group has negation equal to identity, hiding the reversal in S squared."
}
```

## Reference-only evidence
- HP26-S1-R-cdec6a9a-S: 36f0f0bfd09c7927a789e79a3eda3d0817e54f16:lab/factory/decisions/HP26-S1-R-cdec6a9a-S/W2-HP26-S1-synth-20261126T0222Z-v1/REPORT.md
- WEIL26-A1: 0f801d451922ff34f5729265fc6faea29ae7ff43:lab/factory/work/WEIL26-A1/W2-WEIL26-A1-20261203-r1018-v1/REPORT.md
- WEIL26-A1-R-0f801d45: 6cb45c5428a90d8eb947c236fc69811959f72e59:lab/factory/reviews/WEIL26-A1-R-0f801d45/W1-WEIL26-review-20261203-r1023-v1/REPORT.md
- WEIL26-A1-R-0f801d45-S: ae7aad3c4b525a533a948773f9c52acfdf3e2b75:lab/factory/decisions/WEIL26-A1-R-0f801d45-S/W2-WEIL26-synthesis-20261203-r1026-v1/REPORT.md
- QLEDGER26-A1-R-d7f22444-S: ea20c421d8ae639e174e243c2d367e6ac08ac0f5:lab/factory/decisions/QLEDGER26-A1-R-d7f22444-S/W2-QLEDGER26-synthesis-20261203-r1054-v1/REPORT.md
- ALPHALAB26-A1: e2139ff1f3e9caf08c4d50cf19398bfc05ffd682:lab/factory/work/ALPHALAB26-A1/W2-ALPHALAB26-A1-20261203-r1083-v1/REPORT.md
- ALPHALAB26-A1-R-e2139ff1: d9dddc73f19f1a699cb1b6091b5f187a959edea9:lab/factory/reviews/ALPHALAB26-A1-R-e2139ff1/W1-ALPHALAB26-A1-review-20261203-r1086-v1/REPORT.md
- ALPHALAB26-A1-R-e2139ff1-S: 852dc82d0519d22c25d7bea3c1af29e82069efef:lab/factory/decisions/ALPHALAB26-A1-R-e2139ff1-S/W2-ALPHALAB26-synthesis-20261203-r1089-v1/REPORT.md
