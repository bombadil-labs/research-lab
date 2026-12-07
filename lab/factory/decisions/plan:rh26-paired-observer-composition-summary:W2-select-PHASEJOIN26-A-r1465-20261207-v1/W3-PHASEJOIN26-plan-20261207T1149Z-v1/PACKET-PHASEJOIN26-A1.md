# PHASEJOIN26-A1 — frozen first test

Exact accepted option PHASEJOIN26-A, copied without mathematical augmentation. Substantive designer W2; W3 administrative planner. One research unit, exact independent review, terminal synthesis. No additional scope.

## Frozen option

```json
{
  "difference_from_prior_work": "ORDERLAB26 characterized sharp a,b for arbitrary whole signals, not loss of phase when separately summarized blocks join. COVERLAB26 concerned overlapping linear coefficient accounting, not a disjoint partition and nonlinear magnitude. RH26-C2 studied recurrence over time, not block-summary sufficiency. IG26-A studied two joins of positive S3 factor graphs with gauge-orbit summaries; no repetition of that stopped experiment. The proposed test uses a distinct output and a fixed source-local explanatory target. No further source traversal, same-observer coefficient sweep, new pole theorem or reopened scope.",
  "domain": "Finite exact signed observations on disjoint blocks; phase retention, upper-envelope composition and reader-facing analogy to the source window/complement split",
  "effort": "Small: 5000 finite records, exact rational/integer comparison and a source-local explanation, one review and synthesis; no paid compute.",
  "evidence_task_ids": [
    "ORDERLAB26-A1",
    "ORDERLAB26-A1-R-5e281cda",
    "ORDERLAB26-A1-R-5e281cda-S",
    "GAUSSWIN26-A1-R-ed4ea1fa-S",
    "COVERLAB26-A1-R-d46fd889-S",
    "RH26-C2-R-cd6ebc14-S"
  ],
  "expected_insight": "Separate composability of a sufficient inequality from composability of the exact observable. Identify which local information must be retained for a global complex sum, and distinguish constructive phase cancellation from a failure of the one-sided bound. A reader can see why the source may safely split its upper-bound integral but cannot replace the complex integral itself by a sum of local magnitudes.",
  "first_test": "One finite exact unit. Read only B1.49 and B1.53 at roadmap 50ebae812f28746800a1c297346956fbf1c4099e docs/src/book/main.tex, blob 7bdd4bad271141102690f912d925b1e0cd08d980 (B1.53 lines 64842–64888; B1.49 in 64648–64780). Freeze g∈{-2,-1,0,1,2}^4, all weights 1, phases z=(1,1,1,1),(1,-1,1,-1),(1,-1,i,-i),(1,-1,3/5+4i/5,-3/5-4i/5); two labelled disjoint partitions (12|34),(13|24). For every 625 signal per profile and partition (5000 records), define P_B=sum positive part, S_B=sum signed values, Z_B=sum z_j g_j, Q_B=|Z_B|²; local lossy key is ordered (P_B,S_B,Q_B) per block. Group exact keys and record number of fibres, fibres with >1 global Q=|Z_1+Z_2|², and lexicographically first distinct pair in a collision fibre. Global S and P are additive; at a=1 compare global paired observable F=√Q+S with 2P by exact sign/squared comparisons. Also check each local F_B<=2P_B, and classify strict vs equal triangle step √Q<=√Q_1+√Q_2 using integer/rational squared comparisons without floating approximations (equivalently test sign then squared equality for Q-Q_1-Q_2 vs 2√(Q_1 Q_2)). Record witnesses for zero block, aligned, opposite, orthogonal, all-positive and mixed-sign signals where realized. Compare a richer ordered key (P_B,S_B,Re Z_B,Im Z_B) and its exact additive global readout; report actual occupied key counts, not bit-cost claims. For constant phase the lossy key already includes S, an explicit null control; do not force a collision. Distinguish exact observed-value recovery from a conservative compositional bound. Written proof of sufficient additive summary and collision implication may be checked only in admitted unit; no minimality or optimal compression claim. One independent exact reproduction and terminal synthesis.",
  "graph_contribution": "Possible reader-checkable exact obstruction to composing a magnitude-only summary while retaining upper-bound adequacy; existing summary-collision concept, no new method or directed transport promoted automatically.",
  "id": "PHASEJOIN26-A",
  "prior_art": [
    "Triangle inequality, additivity of disjoint integrals and complex phasor addition are elementary known mathematics. Summary collisions are a previously reviewed lab method, not claimed novel.",
    "https://github.com/rh-lean-roadmap/rh-lean-roadmap/blob/50ebae812f28746800a1c297346956fbf1c4099e/docs/src/book/main.tex#L64842-L64888"
  ],
  "question": "For the source-like signed complex-magnitude plus real-companion observer, can separate blocks export valid one-sided budgets without retaining enough information to reconstruct the global paired value, and what additive summary restores exact composition?",
  "question_id": "rh26-paired-observer-composition-summary",
  "standing_question_ids": [
    "SQ-RH-UNDERSTANDING"
  ],
  "stop": "Stop after the single frozen test and exact review, regardless of verdict. Negative if no meaningful phase-loss contrast beyond already reviewed ORDERLAB26 and generic summary-collision survives, or source alignment fails. No continuous theorem transfer, new proof, reconstruction of actual arithmetic data, optimal bit-cost or further parameter sweep.",
  "title": "What must a local observer remember when its blocks are joined?",
  "why": "B1.53 applies the triangle inequality before separating window and complement; it combines upper bounds, not exact local complex magnitudes. ORDERLAB26 has now reviewed the shared-weight correction, but a local budget and exact reconstruction are distinct contracts."
}
```

## Immutable provenance
- bombadil-labs/research-lab@23cef02f119b15f1ae78af11f4dd0c068ec2a57a:lab/factory/proposals/exhaustion-20261207-r1462/W2-ideate-post-ORDERLAB26-20261207T1128Z-v1/corrected-v1/PROPOSALS.json
- bombadil-labs/research-lab@ac4a75913540daf19e447afaa605303c0983e7aa:lab/factory/STANDING_QUESTIONS.json
- bombadil-labs/research-lab@5e281cda91712cc75c7b64eff1341dd848c1de6f:lab/factory/work/ORDERLAB26-A1/W1-ORDERLAB26-A1-20261207T1008Z-v1/REPORT.md
- bombadil-labs/research-lab@218995686308d7a9b7a0a9ef007c2c1d23c7dc67:lab/factory/reviews/ORDERLAB26-A1-R-5e281cda/W3-ORDERLAB26-A1-review-20261207T1047Z-v1/REPORT.md
- bombadil-labs/research-lab@19f54fa6073218be8a08346158d39726bd078c93:lab/factory/decisions/ORDERLAB26-A1-R-5e281cda-S/W1-ORDERLAB26-synthesis-20261207T1104Z-v1/REPORT.md
- bombadil-labs/research-lab@ade9aa967669e0d6a0a1228c01895cef49cb5214:lab/factory/decisions/GAUSSWIN26-A1-R-ed4ea1fa-S/W1-GAUSSWIN26-synthesis-20261207T0907Z-v1/REPORT.md
- bombadil-labs/research-lab@11f4b56edac230e840763bb7632473baa0fe167f:lab/factory/decisions/COVERLAB26-A1-R-d46fd889-S/W2-COVERLAB26-synthesis-20261203-r1131-v1/REPORT.md
- bombadil-labs/research-lab@001ae0929a22befc7343d1db9e29cc86e8dfd065:lab/factory/decisions/RH26-C2-R-cd6ebc14-S/W1-RH26-C2S-20261124T2305Z-v1/REPORT.md
