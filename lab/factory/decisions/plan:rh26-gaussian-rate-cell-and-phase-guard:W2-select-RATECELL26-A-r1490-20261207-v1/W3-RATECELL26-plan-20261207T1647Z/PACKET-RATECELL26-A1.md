# RATECELL26-A1 — frozen first test

Exact accepted option RATECELL26-A, copied without mathematical augmentation. Substantive designer W2; W3 administrative planner. One research unit, exact independent review, terminal synthesis. No additional scope.

## Frozen option

```json
{
  "difference_from_prior_work": "GAUSSWIN26 audited the written two-observer contrast but did not execute a finite affine-rate arrangement or phase-selection control. RH26-C2 studied recurrence of a fixed finite zero-mean trigonometric polynomial, not slope-dependent maximizer cells. RESIDUE26 addressed pole supply and real-residue positivity; WINDOW26 addressed nearest complex-pole distances. PHASEJOIN26 dealt with disjoint summary collisions and ORDERLAB26 with one-sided whole-signal bounds. None of these routes is reopened; this is one separate explanatory toy for the explicitly named Gaussian rate-selection step.",
  "domain": "Source-local analytic proof comprehension; finite exact affine arrangements and phase controls only",
  "effort": "small; 351 triples, at most 3 distinct-line crossings and 5 candidate slope checks per triple, four quarter-turn phase controls and two real-sign controls; one bounded research unit and exact independent review",
  "evidence_task_ids": [
    "PHASEJOIN26-A1-R-73b492b2-S",
    "GAUSSWIN26-A1-R-ed4ea1fa-S",
    "ORDERLAB26-A1-R-5e281cda-S",
    "RH26-C2-R-cd6ebc14-S",
    "WINDOW26-A1-R-ae2efc65-S",
    "RESIDUE26-A1-R-0055d367-S"
  ],
  "expected_insight": "A reader-checkable finite example separating a unique maximal rate group from largest real part, separating exact rate ties from conjugate grouping, and separating a fixed slope choice from a per-window phase correction.",
  "first_test": "One finite exact unit. Read only B1.54e at rh-lean-roadmap/rh-lean-roadmap@50ebae812f28746800a1c297346956fbf1c4099e docs/src/book/main.tex lines 1730–1834, blob 7bdd4bad271141102690f912d925b1e0cd08d980. Freeze theta=1/2,d=1,A=512, rate groups indexed by t=beta-theta in {-1/8,1/4,1/2,3/4} and w=|omega| in {0,8,16,24,28,32,40}. Each of 351 unordered triples consists of anchor (1/4,8) plus two different nonanchor groups (27 choose 2); positive anchor meets A>=w²/t. Treat w>0 as a conjugate pair, w=0 as a real pole, not a generated meromorphic function. Compute L(t,w;lambda)=t*lambda+(t²-w²)/(4A) as exact rationals. Enumerate all distinct-line intersections in open interval (4/3,5/3), classify upper-envelope ties versus crossings below maximum, and record the first lexicographic witness of each actually occurring category. At fixed lambda=3/2 and at the first tie-free lambda from ordered grid 4/3+j/18 for j=1..5, record maximizer group(s), M, gap to runner-up, whether M>0, whether all t<=0 are nonmaximal, whether every maximizer has largest t, and whether unique rate group is attained; retain first counterexamples and null cases. Compare at actual upper-envelope tie points, not merely nearby floats. Check duplicate signed frequencies +/-w produce identical lines and must stay grouped, not treated as distinct tie failures. Separately use normalized phase turns {0,1/4,1/2,3/4} for a winning nonreal group; exact cos values {1,0,-1,0} at zero shift and the shift fraction (-phase mod 1) of its period, using exact quarter-turn roots of unity. Record when zero shift fails and whether alignment removes that failure; the positive real-pole branch c=+1 needs no shift, c=-1 outside guard is a negative control. No numeric exponent evaluation or actual U/contour simulation. Compare fixed lambda chosen once for each frozen triple with the phase-dependent shift, and report strict gap as a supplied rational, not a uniform time threshold. Include source alignment and explicitly distinguish toy from pole construction and analytic proof. One independent exact reproduction, then terminal synthesis.",
  "graph_contribution": "Potential explanatory finite example of a parameter-dependent maximizer contract and separate phase correction; elementary existing mechanisms, no new method or directed transport anticipated without distinct reviewed leverage.",
  "id": "RATECELL26-A",
  "prior_art": [
    "https://github.com/rh-lean-roadmap/rh-lean-roadmap/blob/50ebae812f28746800a1c297346956fbf1c4099e/docs/src/book/main.tex#L1730-L1834",
    "Elementary affine upper envelopes, exact rational line intersections and unit-circle phase alignment; no novelty claimed. RH26-C2 reviewed recurrence is an adjacent but distinct known mechanism."
  ],
  "question": "In the written Gaussian window argument, why must the selected real-centre slope avoid distinct affine rate ties before the late window is chosen, and why is the subsequent bounded phase adjustment a different obligation?",
  "question_id": "rh26-gaussian-rate-cell-and-phase-guard",
  "standing_question_ids": [
    "SQ-RH-UNDERSTANDING"
  ],
  "stop": "Stop after the frozen unit and independent review regardless of verdict. Negative if no upper-envelope tie and no counterexample to largest-real-part selection arise, the phase controls add no reader-checkable distinction beyond GAUSSWIN26, any guard fails on a valid triple, or source alignment fails. Do not widen the grid, prove a new pole theorem, reopen C2, infer actual RH/GRH, simulate contour errors, estimate implementation cost or claim family-uniform separation.",
  "title": "Why a rate cell, not the rightmost pole?",
  "why": "The reviewed Gaussian source relocates noncancellation to a finite rate group and a bounded shift. Distinct real parts do not by themselves order these rates; the source uses finite affine ties, conjugation, a positive winning rate and a strictly positive gap."
}
```

## Immutable provenance
- bombadil-labs/research-lab@6090d33ccd4a4d4ab5506e4dc2e344960588ebdd:lab/factory/proposals/exhaustion-20261207-r1480/W2-ideate-post-PHASEJOIN26-20261207T1637Z-retry1/PROPOSALS.json
- bombadil-labs/research-lab@ac4a75913540daf19e447afaa605303c0983e7aa:lab/factory/STANDING_QUESTIONS.json
- bombadil-labs/research-lab@001ae0929a22befc7343d1db9e29cc86e8dfd065:lab/factory/decisions/RH26-C2-R-cd6ebc14-S/W1-RH26-C2S-20261124T2305Z-v1/REPORT.md
- bombadil-labs/research-lab@10171d99a7b09d0e05878c4149e7e4209f0c896b:lab/factory/decisions/WINDOW26-A1-R-ae2efc65-S/W3-WINDOW26-A1-synthesis-20261128T1043Z-v1/REPORT.md
- bombadil-labs/research-lab@236e76658fee060c3de691be88ffe02ad89a6a29:lab/factory/decisions/RESIDUE26-A1-R-0055d367-S/W3-RESIDUE26-A1-synthesis-20261128T1542Z-v1/REPORT.md
- bombadil-labs/research-lab@ade9aa967669e0d6a0a1228c01895cef49cb5214:lab/factory/decisions/GAUSSWIN26-A1-R-ed4ea1fa-S/W1-GAUSSWIN26-synthesis-20261207T0907Z-v1/REPORT.md
- bombadil-labs/research-lab@19f54fa6073218be8a08346158d39726bd078c93:lab/factory/decisions/ORDERLAB26-A1-R-5e281cda-S/W1-ORDERLAB26-synthesis-20261207T1104Z-v1/REPORT.md
- bombadil-labs/research-lab@b2be7caaf7cb36b1c8666ec01d900f004fee75af:lab/factory/decisions/PHASEJOIN26-A1-R-73b492b2-S/W1-PHASEJOIN26-synthesis-20261207T1310Z-v1/REPORT.md
