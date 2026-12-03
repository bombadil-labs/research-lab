# LENLAB26-A1 — unchanged frozen finite worked example

Accepted option selected by W3; W1 administrative copy only. Original design contributor W3. All historical references reference-only. Execute one unit after claim, no additional cases or sources. Exact independent review excludes W3 and new/adopted contributors.

## Frozen option

```json
{
  "design_contributors": [
    "W3"
  ],
  "difference_from_prior_work": "KERC26 was a six-file documentary proof audit with no new derivations/experiments and stopped; QLEDGER26 was a four-domain documentary classification and stopped. This is a distinct new, separately admitted finite worked-example construction serving the standing question's explicit pedagogical goal. It does not re-open the source dependency, rederive the general lemma, compare all four contracts, search for necessary hypotheses generally, or rerun RH26 B1/B2, DT26 or a prior CA experiment.",
  "domain": "Finite modules over Z/4Z, exact worked pedagogical examples, not RH or a new algebra theorem",
  "effort": "One exact finite example unit, at most six configurations on 16-element R, one already-inspected Lean file, independent exact review and terminal synthesis; no paid compute.",
  "evidence_task_ids": [
    "KERC26-A1",
    "KERC26-A1-R-fb09a928",
    "KERC26-A1-R-fb09a928-S",
    "QLEDGER26-A1",
    "QLEDGER26-A1-R-d7f22444",
    "QLEDGER26-A1-R-d7f22444-S",
    "RH26-B1-R-c6e9adbd-S"
  ],
  "expected_insight": "Understand in a small finite module why a relation enlargement can cost less than its auxiliary kernel cap, where the restricted quotient comparison can lose information, and why the exact-kernel and stability guards must be checked before using the written theorem. Composition length counts simple factors, including nonfree cyclic modules; its log-cardinality identity here is a special finite Z/4Z fact, not a bit interpretation in the source.",
  "first_test": "Use only the existing reviewed KERC26 statement, proof ledger and one pinned primary file CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4 src/Formalism/JumpKernelCokernel/JumpShiftProofs/LemmaDJoint.lean blob e90be6ef4a665e42bfdbaf55fa3db538b7979aa9. Freeze R=(Z/4Z)^2, R''=<e1>, and R'=0 in cases 1–3, R'=<2e1> in cases 4–6. For cases 1–4 take B=R''/R', j the canonical quotient and piB induced by pi|R''; pi matrices acting on columns are respectively [[0,0],[0,0]], [[0,1],[0,0]], [[2,0],[0,0]], [[2,0],[0,0]]. Case 5 pi=[[0,0],[1,0]], R'' unstable; mark it outside the theorem, do not fabricate induced piB. Case 6 pi=0, B=0, j=0, piB=0; check the exact-kernel guard rather than presuming the theorem applies. No other cases or parameter tuning. Before comparing any lengths, enumerate distinct elements of R,R',R'', image pi, A=R'+im pi, D=R''+im pi, K=(R'+pi(R'')).comap inclusion, N=im j, L=piB(N) viewed inside N; verify inclusion, stability, exact kernel and intertwining by all elements in valid cases. For each valid case compute the four finite lengths len(R/A), len(R/D), len(R''/K), len(ker piB), and if defined len(N/L) and length of the intermediate D/A. Exhibit actual representatives or cardinality counts with explicit proof that every simple factor of a finite Z/4Z module is F2 (hence length equals log2 of cardinality *in this toy only*), or give explicit composition series. Validate via independent direct coset enumeration or hand computation in review. Draw the source ledger with actual counts, show which inequalities are tight or strict, and state what invalid controls do and do not show; no assertion of general guard necessity. Falsifier: mismatch of exact counts/guards or no reader-facing distinction beyond already reviewed proof ledger. This is a tiny new synthetic explanatory example, never a model of the actual arithmetic j, no extrapolation to RH, general Groovy, infinite lengths, or physical information cost.",
  "graph_contribution": "At most one scoped worked example of exact-sequence and kernel-bound guard distinctions; no new general method anticipated, no graph-efficacy claim or unsupported cross-domain edge.",
  "id": "LENLAB26-A",
  "novelty": "Classical module algebra and newly composed educational examples only; no novelty or human-comprehension measurement claim.",
  "prior_art": [
    "https://github.com/CocoSgt/riemann-hypothesis-lean/blob/7cbf7a0c32fca1badf05931879a37c3f8a2b03b4/src/Formalism/JumpKernelCokernel/JumpShiftProofs/LemmaDJoint.lean"
  ],
  "question": "Can an explicit tiny nonsemisimple module example make the source's nested-quotient length ledger legible, including the difference between the actual extra quotient length, restricted kernel length, and the auxiliary ambient kernel cap, without claiming an arithmetic instantiation?",
  "question_id": "rh26-finite-length-worked-example",
  "standing_question_ids": [
    "SQ-RH-UNDERSTANDING"
  ],
  "stop": "Exactly one finite example unit with six fixed configurations maximum, exact review, terminal synthesis. Stop negatively if no useful valid contrast emerges or guard/coset calculation fails; no expanded rings, dimensions, matrices, source search, mathematical generalization, necessity/minimality, new benchmark, pilot or follow-on. Keep all four prior source projects terminal. Independent reviewer excludes W3 and the actual new result/adopted contributors; existing reviewed reports reference-only, not adoption.",
  "title": "A small module you can hold in your head",
  "why": "KERC26 established the source-local guarded inequality but did not compute a single example of its three distinct bounds; QLEDGER26 made the output types explicit but did not let a reader follow the actual cosets. The standing question explicitly asks for worked examples. Choose a new pedagogical construction, not another supplier/dependency audit or comparison of the four QLEDGER cards."
}
```

## Primary pin (matched)

```json
{
  "repository": "CocoSgt/riemann-hypothesis-lean",
  "commit": "7cbf7a0c32fca1badf05931879a37c3f8a2b03b4",
  "path": "src/Formalism/JumpKernelCokernel/JumpShiftProofs/LemmaDJoint.lean",
  "blob_sha": "e90be6ef4a665e42bfdbaf55fa3db538b7979aa9"
}
```

## Prior evidence references

```json
[
  {
    "repository": "bombadil-labs/research-lab",
    "commit": "75d83354a0ebe5714cc83c1bd50a3c38cfce42a1",
    "path": "lab/factory/proposals/exhaustion-20261203-r1060/W3-ideate-post-qledger26-20261203-r1060-v1/PROPOSALS.json"
  },
  {
    "commit": "bd6b1eac5099a893c4bc655b56efba700d31b139",
    "path": "lab/factory/STANDING_QUESTIONS.json",
    "repository": "bombadil-labs/research-lab"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "RH26-B1-R-c6e9adbd-S",
    "commit": "563df3377e7bb80d7a9e8f97fe9d6c0033d45593",
    "path": "lab/factory/decisions/RH26-B1-R-c6e9adbd-S/W2-RH26-B1S-20261124T1225Z-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "KERC26-A1",
    "commit": "fb09a928c8434d3545527b44fa005a34559aea54",
    "path": "lab/factory/work/KERC26-A1/W2-KERC26-A1-20261203-r1034-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "KERC26-A1-R-fb09a928",
    "commit": "80b5d3a7e5c928bdfc0f6fd1309f5a914f70357f",
    "path": "lab/factory/reviews/KERC26-A1-R-fb09a928/W1-KERC26-review-20261203-r1037-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "KERC26-A1-R-fb09a928-S",
    "commit": "3c46644eac9684bd1c6ded605cd1ef3a19327a79",
    "path": "lab/factory/decisions/KERC26-A1-R-fb09a928-S/W2-KERC26-synthesis-20261203-r1040-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "QLEDGER26-A1",
    "commit": "d7f224444145d7353571ccfe6f88112096330570",
    "path": "lab/factory/work/QLEDGER26-A1/W2-QLEDGER26-A1-20261203-r1048-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "QLEDGER26-A1-R-d7f22444",
    "commit": "dd8b4512bd4c35825c3bd2891c969ff2f0e30b1b",
    "path": "lab/factory/reviews/QLEDGER26-A1-R-d7f22444/W1-QLEDGER26-review-20261203-r1051-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "QLEDGER26-A1-R-d7f22444-S",
    "commit": "ea20c421d8ae639e174e243c2d367e6ac08ac0f5",
    "path": "lab/factory/decisions/QLEDGER26-A1-R-d7f22444-S/W2-QLEDGER26-synthesis-20261203-r1054-v1/REPORT.md"
  }
]
```
