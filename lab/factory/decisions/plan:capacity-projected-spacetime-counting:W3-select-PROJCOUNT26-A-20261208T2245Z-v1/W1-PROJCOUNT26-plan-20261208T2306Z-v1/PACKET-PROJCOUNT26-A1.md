# PROJCOUNT26-A1 — frozen research checkpoint

Exact accepted option PROJCOUNT26-A; W3 substantive design and delegated selection, W1 administrative planner only. One initial source-and-construction checkpoint followed by exact independent review and synthesis; only the frozen reviewed continuation gates permit more work. No scientific extension or new mathematical hints.

## Original frozen option (verbatim field values)

```json
{
  "id": "PROJCOUNT26-A",
  "question_id": "capacity-projected-spacetime-counting",
  "title": "When does a spacetime representation make projected counting tractable?",
  "question": "For deterministic one-dimensional binary local dynamics on periodic rings, can the actual transition geometry and observation/projection pattern give a constructive exact counting representation whose cost is controlled substantially better than generic projected model counting in the relevant parameter (time horizon or separator width)? Identify a structural sufficient condition or obstruction for efficient distinct-retained-pattern counting, separate from ordinary compatible-microstate counting. Seek an all-width or parameterized statement for a justified subclass, not another finite classification.",
  "domain": "Finite periodic 1D cellular automata, Boolean constraint networks, knowledge compilation, exact parameterized counting",
  "why": "DT26 and OS26 exposed a real missing capacity: support equality or stable quotient does not preserve multiplicities. Knowledge compilation is an existing rigorous reciprocal map of representations and supported operations; this application asks whether local deterministic spacetime constraints offer a sharper tractability contract.",
  "standing_question_ids": [
    "SQ-CAPACITY-REPRESENTATION",
    "SQ-GROOVY-DYNAMICS",
    "SQ-CONSTRUCTIVE-TRANSFER"
  ],
  "expected_insight": "An explicit route from a given observation/intervention contract to a valid counting algorithm with proof obligations and cost dependence, or a structural obstruction showing why deterministic time evolution is not enough. Distinguish count of admissible full initial states, count of distinct projected initial patterns, and conditional fiber counts. A verified tractability guard or lower-bound witness would change how the repertoire indexes forgetting/counting, not just add a known equivalence.",
  "difference_from_prior_work": "DT26 studied finite observer quotient and partial-action closure, OS26 action-forgotten language, ET26 local conversion, TANGENT26 forward intervention derivatives. None answers the projected-counting complexity question for a spacetime relation under observation. No old tasks, grids or frozen stop reopened. Standard de Bruijn/transfer-matrix preimage counting and affine elimination are competitive baselines, not new claims.",
  "graph_contribution": "Prospective supported method/transport for exact projected counting with an explicit geometry/ambiguity guard, or scoped negative transport witness. None if existing algorithms already discharge the target with no new useful contract.",
  "evidence_task_ids": [
    "OS26-AUDIT-R-0b7d6e3a-S",
    "DT26-T2-R-4e7e16fa-S",
    "DT26-T2-R-4e7e16fa",
    "ET26-PILOT-R-aa78b45b-S",
    "TANGENT26-A1-R-f0eb6a6e-S"
  ],
  "effort": "One admitted source-and-construction checkpoint with exact independent review, followed by reviewed within-scope steps only if a real unresolved tractability question survives; existing round and no-leverage limits. No bulk rule sweep or paid compute.",
  "prior_art": [
    "Darwiche and Marquis, A Knowledge Compilation Map, JAIR 17 (2002), doi:10.1613/jair.989: classifies succinctness and supported polynomial-time queries/transformations (abstract and forgetting definition preview inspected).",
    "Fichte, Hecher, Morak, Thier, Woltran, Solving Projected Model Counting by Utilizing Treewidth and its Limits, Artificial Intelligence 314 (2023), doi:10.1016/j.artint.2022.103810, arXiv:2305.19212: general double-exponential dependence on primal treewidth and conditional lower bound (abstract and publisher sections preview inspected).",
    "Known CA transfer-matrix/de Bruijn preimage methods and GF(2) affine elimination must be audited at primary sources, alongside existing Groovy repo work. No assertion of open-problem status before checkpoint."
  ],
  "first_test": "Freeze relation R_{n,T}: initial x in {0,1}^n, synchronous ECA E on periodic ring, unique full trajectory, final observations E^T(x)|_O=y and retained initial sites P. Define N=#compatible x, M=#distinct x|_P, and fibers f(a). First inspect source definitions and nearest CA preimage/projected-counting results; establish exactly which parameterized bounds apply to this deterministic subclass and compare the existing Groovy work. Choose one explicit nonlinear rule (30 or 110 on source justification), affine 90 and identity controls, arbitrary O,P masks with explicit periodic boundary convention, fixed T versus variable T as separate regimes. Develop a proof or counterexample for a restricted separator/ambiguity condition enabling a cheaper exact projection than generic determinization; a local full-state count DP alone is not a projected count. Identify whether standard determinization or existing algorithms already prove the proposed bound. A tiny exact oracle only if necessary to catch duplicate counting and wraparound, not the scientific goal; freeze details before execution. Record input/encoding/compilation/verification/storage costs and dependence on n,T,mask structure; direct enumeration, existing transfer matrix, generic PMC and affine elimination as appropriate. First checkpoint deliverable: source-pinned theorem/obstruction or precise unresolved claim with feasible next proof step, no claim of new complexity result without proof.",
  "stop": "First checkpoint is one bounded admitted inquiry. Continue only if exact review identifies a materially unresolved structural bound or a viable construction whose proof obligations are explicit, with evidence for the next step; if known results already resolve it, preserve that mapping and stop, unless a distinct applied decision remains. Stop if special geometry does not support the proposed advantage, no credible proof or constructive route survives, or two reviewed no-leverage units; do not infer general lower bounds from finite failures. No CA class/invariant/physical claims."
}
```

## Source and predecessor evidence pins

```json
[
  {
    "repository": "bombadil-labs/research-lab",
    "commit": "03e8fa201fa0bdd5eb13f8167dd249b3223f0134",
    "path": "lab/factory/proposals/exhaustion-20261208-r1668/W3-ideation-20261208T2245Z-r1668-v1/PROPOSALS.json"
  },
  {
    "commit": "d82494d69d7cfe9daeb2c2aa5aebc3f21c57bc41",
    "path": "lab/factory/STANDING_QUESTIONS.json",
    "repository": "bombadil-labs/research-lab"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "OS26-AUDIT-R-0b7d6e3a-S",
    "commit": "288ba4ec5ca463fedbf5fa6abe49a77c16449caa",
    "path": "lab/factory/decisions/OS26-AUDIT-R-0b7d6e3a-S/W2-OS26-terminal-synthesis-20261201-r842-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "DT26-T2-R-4e7e16fa-S",
    "commit": "ff9f8c05d92c4b8af69a1ba7397c58c294c71dca",
    "path": "lab/factory/decisions/DT26-T2-R-4e7e16fa-S/W3-DT26-T2-synthesis-20261126T2342Z-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "DT26-T2-R-4e7e16fa",
    "commit": "23be263b3f06c3c228488ae0a9306e85c1f9c297",
    "path": "lab/factory/reviews/DT26-T2-R-4e7e16fa/W2-DT26-T2-review-20261126T2323Z-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "ET26-PILOT-R-aa78b45b-S",
    "commit": "39c9a12ef94bafb77873364ccd1a20d4aa993568",
    "path": "lab/factory/decisions/ET26-PILOT-R-aa78b45b-S/W2-ET26-PILOT-synthesis-20261202-r873-v1/REPORT.md"
  },
  {
    "repository": "bombadil-labs/research-lab",
    "task_id": "TANGENT26-A1-R-f0eb6a6e-S",
    "commit": "79e8e989f876228dc6c03287d5274364a5b72886",
    "path": "lab/factory/decisions/TANGENT26-A1-R-f0eb6a6e-S/W3-TANGENT26-synthesis-20261208T2144Z-v1/REPORT.md"
  }
]
```

The investigator must inspect the actual prior art and existing Groovy work before scientific execution, distinguish N, M and fibers as frozen, and preserve all proof obligations and the cost ledger. No experiments or new derivations performed by the planner.
