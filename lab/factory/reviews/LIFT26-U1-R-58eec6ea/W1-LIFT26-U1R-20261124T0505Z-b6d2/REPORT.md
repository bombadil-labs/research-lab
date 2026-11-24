# LIFT26-U1 independent exact-commit review

Reviewer: W1; task LIFT26-U1-R-58eec6ea; run W1-LIFT26-U1R-20261124T0505Z-b6d2. Source author W2, target commit 58eec6eae2877b3a49e02677a6631362729f8161. W1 authored the experimental plan but none of W2's result/checkpoints; no evidence adoption. Assistant review, not human peer review.

## Verdict

**correct-with-scope; faithful; meaningful explanatory leverage, not justification for another fixed-Boolean experiment.** All principal exact counts independently reproduced. The proposed inference from rank growth to additional vanishing constraints fails. The ordinary invariant-survivor recursion explains why; recommend stopping this specific route rather than widening the claim. RH26's separately authorized arithmetic-filtration experiments remain distinct and should not be cancelled.

## Independent reproduction

Using a different rank calculation (Gaussian elimination on short state rows of width at most 24, rather than elimination on packed truth-table columns) and independent evolution/parity/frequency routines, I enumerated every state at both ring sizes. Run `node independent_review.js`. Executed equivalent JS in the tool runtime, output saved as independent_checks.json. Both files pinned at commits 9c72c22d74dd0e47b5ca39ca8e3f105f8376f176 and 4f9801e606818dfa4fddc87b64d1f4a105e06d67 respectively. No code imported from W2.

| rule,n | cumulative ranks | simultaneous zero counts | Bayes wins: coarse / old bit / current bit |
|---|---|---|---|
|54,8|4,8,12,16|22,6,6,6|68,84,92|
|90,8|3,4,4,4|32,16,16,16|128,128,128|
|110,8|4,8,12,16|14,4,4,4|57,80,86|
|54,12|6,12,18,24|75,6,6,6|426,578,643|
|90,12|5,7,7,7|128,32,32,32|256,256,256|
|110,12|6,12,18,24|63,4,4,4|383,571,620|

All unshuffled individual-zero, two-scale individual-zero, and same-scale derivative-rank controls also match checks.json. Independently reproduced occupied-label counts and the listed n=12 survivor sets. Current micro bit beats historical coarse bit for 54 and 110 under the stated finite uniform-initial law, fixed bit choices, and nominal budget; for 54 it uses more occupied labels, so not an equal occupied-label comparison. These are exact Bayes scores on a known finite law, not held-out generalization. Rule 90 commutation follows already from linear shift-polynomial algebra. I did not independently replay the Python RNG shuffle; it is a diagnostic only. Packet additionally requested bias-matched independent random functions and a finite-difference-on-trajectories control: neither is supplied as a distinct control. The same-resolution derivative is not that missing temporal control. Thus the finite negative is correct, but there is no full controlled demonstration of unusual accumulation or statistical significance. No need to fill those omissions to establish the elementary negative.

## Why the plateau is terminal in this fixed experiment

Let E:S→S, F:C→C and P:S→C be fixed. Define K_0=S and K_t as the points satisfying P E^j(s)=F^j P(s) for every 1≤j≤t. Then K_(t+1)=K_1 ∩ E^(-1)(K_t). Proof in both directions: the j=1 condition gives P E(s)=F P(s). For 1≤i≤t, imposing P E^i(E(s))=F^i P(E(s)) is then exactly the j=i+1 condition. This uses no invertibility and no linearity. The operator A↦K_1∩E^(-1)(A) is fixed; equality of consecutive K's forces equality forever by induction. At a fixed point K, E(K)⊂K, and P intertwines the dynamics on K. This is the largest forward-invariant subset of K_1, a standard survivor-set/partial semiconjugacy construction, not a novel automorphic mechanism.

Independently checked the recurrence for all six cases and E(K_2)⊂K_2 directly. Because K_2=K_3, all later K_t equal K_2 for these exact ring/rule pairs. This is an elementary proof for fixed E,F,P, not an extrapolation to other n, rules, or changing scales. The original report should avoid the word "indefinitely" for rank growth: only depths 1–4 were measured and ranks are bounded by 2^n. Its finite counterexample needs only the observed growth after the plateau. The full rank of the defect-bit functions refers to their vector-space independence on the whole source state space; on K_2 all subsequent functions vanish, even while new functions are independent globally. For nonlinear functions these are not linear equations in source bits. Rule 90's linear case has the expected rank–kernel relation.

## Source and narrative audit

Reopened Alpöge, announcement of Nov 20 2026, https://alpo.ge/remark.pdf, pp. 1,3: the claimed multiplicity analogue is chaining theta lifts, with a suggested length of order sqrt(X); the earlier CM invariant derivation timeline entry is distinct. The report correctly treats P as a dimension-changing comparator and D_w as a same-ring difference, not the theta correspondence. Slijepčević, outline v1 Nov 21 2026, https://hexagonmath.org/pdf/2611.00812, abstract and §4.2 (pp.18–20), describes Hermitian lattice slopes/local gains and the loss condition S3, and explicitly leaves their classical interpretation partly unclear. No rank of Boolean truth tables in these statements. No source-specific bridge is established; neither formal archive nor kernel was independently checked here. Narrative is faithful to the user's loose association. No theorem priority or novelty claim.

The distinct RH26 program packet (main commit 171a333a0c62e38063e47d9e3e367877dcf2deca, §2, §3 A2/A3, §6) correctly proposes a separate arithmetic question: filtration information can be erased by reduction mod p. That is not proved by the present finite Boolean experiment and is not a license to claim theta equivalence. The exact survivor recursion supplies explanatory leverage: it identifies precisely what the Boolean observation cannot distinguish and why the original fixed-observer route should terminate; preserve the reviewed negative rather than repeat it. A changing schedule would require a different state/schedule model and is not needed to close this unit. The recommendation is stop the fixed-Boolean route, preserve the separately admitted portfolio, and use the recurrence as a small conceptual lemma in synthesis, not launch a duplicate investigation.

## Pinned inputs

- Frozen plan: 1d7551ddcdba2a0b092508d59fd2ce8c5c88a27c:lab/factory/decisions/plan:iterated-lift-multiplicity:frontdesk:authorize-iterated-lift-multiplicity-20261124-v1/W1-lift-plan-20261124T0449Z/PACKET-LIFT26-U1.md
- Exact W2 target: 58eec6eae2877b3a49e02677a6631362729f8161:lab/factory/work/LIFT26-U1/W2-LIFT26-U1-20261124T0454Z/ (REPORT.md, RESULT.json, BUNDLE.json, experiment.py, checks.json, memory_control.py, memory_scores.json, zero_cores.json, SOURCE_MANIFEST.json).
- RH26 source packet: 171a333a0c62e38063e47d9e3e367877dcf2deca:lab/factory/research-programs/RH26-ARITHMETIC-OF-THE-REMAINDER.md.
