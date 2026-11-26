# DT26-E-B — frozen source-only benchmark

W3, original run W3-DT26-E-B-20261126T1845Z-v1, attempt W3-claim-DT26-E-B-20261126T1845Z-v1. Accepted claim rev362 and checkpoint rev363. Mathematical design W3; W1 administrative packet copy only. W2 reserved for independent exact review. No sibling scientific evidence read, no new graph retrieval before mathematical freeze. Prior resident familiarity and benchmark authorship prevent a blind or causal interpretation.

## Exact finite result (review pending)

Both N=12 and N=20 give identical verdict patterns:
| Candidate | Occupied (12/20) | Index bits (12/20) | Empty word | <=1 action | <=2 actions |
|---|---:|---:|---|---|---|
| S0 | 8/8 | 3/3 | pass | fail | fail |
| S1 | 16/16 | 4/4 | pass | fail | fail |
| S2 | 56/56 | 6/6 | pass | fail | fail |
| S3 | 64/64 | 6/6 | pass | pass | fail |
| S4 | 80/80 | 7/7 | pass | pass | pass |
| S5 | 144/400 | 8/9 | pass | pass | pass |

Rank by occupied labels then candidate ID: S0..S5 for empty; S3,S4,S5 for <=1; S4,S5 for <=2. These ranks are relative to the six fixed candidate descriptions. Under the predeclared code for gcd divisor categories, the nominal field widths are 4,6,10,12,15,8 for N12 and 4,6,10,12,15,10 for N20; the occupied-label index is not a cost-free encoder. In particular S4's 7-bit occupied index is not evidence that storing the raw fields saves bits versus the full state. No minimum over arbitrary descriptions claimed.

Lexicographically first collisions, full 13-word target (s=success, f=first failure position):
| N | candidate | first pair | first distinguishing word | tagged answers | type |
|---|---|---|---|---|---|
|12|S0|(0,0),(2,2)|C|s(0,0),s(2,0)|output|
|12|S1|(0,1),(0,9)|BA|s(1,0),f(2)|definedness|
|12|S2|(1,1),(7,7)|A|s(2,1),s(0,3)|output|
|12|S3|(1,2),(1,10)|CA|f(2),s(1,2)|definedness|
|20|S0|(0,0),(2,2)|C|s(0,0),s(2,0)|output|
|20|S1|(0,1),(0,5)|BA|s(1,0),f(2)|definedness|
|20|S2|(1,1),(3,3)|A|s(2,1),s(0,3)|output|
|20|S3|(1,2),(1,14)|CA|s(1,2),f(2)|definedness|

For <=1 action the first S0/S2 witnesses are unchanged, and S1 first witnesses are (1,0),(9,0) at N12 and (1,0),(5,0) at N20, word A, s(1,0) vs f(1); S3 passes. All candidate labels, certificate hashes, pair counts, comparison counts, exact tags and word ordering are in the byte-verified SUMMARY.json. There are no first-failure-position-only distinctions among these selected witnesses; that is not an exhaustive claim about every differing pair.

S3's one-step adequacy does not extend to the two-step target: C changes the prospective inversion operand to u+v, and its unit status need not follow from g(u),g(v) and their retained residues. The added predeclared g((u+v) mod N) in S4 distinguishes the displayed CA witnesses, and S4 passes both full censuses (64 and 1,344 equal-label pairs respectively). This establishes the full specified horizon-2 observable, not global transition equivalence, indefinite closure, or a general gcd repair. Do not infer RH/YM, Groovy commutation, or novelty.

## Execution, proof of finite criterion, and controls

Every state in the declared domain appears once (144/400). All 13 words in frozen length-lexicographic order are evaluated. Modular inverse exists exactly when gcd(u,N)=1: Bezout gives a*u+b*N=1 when gcd=1, and a congruence u*a=1 mod N implies every common divisor divides 1. Uniqueness follows from multiplying a congruence by the inverse. The script independently enumerates all candidate residues for each eligible original state (48/160; 576/3,200 residue probes), and compares with Python's modular inverse. Any intermediate state is also in the complete original census. All control assertions passed: census size, unique rows, target/word counts, tags and ranges, full state at all horizons, all empty-word summaries, and binomial group counts for each passing certificate. Passing every pair in each fiber establishes factorization on this finite domain by assigning the common answer to its label. A conflicting pair disproves it. Pair visitation is lexicographic in (u,v,u',v'), not first-by-second-state hashing; early exit only on a genuine collision. S4 and S5 each examine 10,296/79,800 unordered pairs at full horizon (same-label comparisons 64/1,344 for S4, zero for S5). S5's unique labels are a full-state control, not compressed. Exactly one primary implementation, with internal independent inversion/group-count controls; independent W2 reproduction still required.

## Immutable freeze and timing

The pre-execution PLAN.md and permitted-source ledger were committed at 0fcc3f767fb9d396d70e97c7860f2c51ca8c705a. The unchanged executed code, SUMMARY.json, COSTS.json and RUN-HASHES.txt are at ec505899b7a35b4cb33fc49940a82c1835033a54; exact Git blob SHAs compared against local executed files. ROWS.json is regenerable (hash archived), not separately archived. Run in a disposable directory: python3 run.py. Compare SUMMARY.json and ROWS.json hashes to historical RUN-HASHES.txt, not the recomputed historical elapsed time. No external libraries or optional source papers needed; common immutable challenge defines every object. Local execution 0.080771882 s, validation 0.003465315 s, adaptation wall interval 19.538372278 s from plan push to invocation (includes drafting/tool latency, not pure compute); discovery and retrieval timings unknown. Local timings not an end-to-end matched speed claim. See counts in SUMMARY.json. No graph calls or sibling artifacts in benchmark execution. Prior context known and explicitly logged.

After immutable math/cost freeze only, read method policy and pre-arm catalog at 00a065b5bfdf4ca7a3f8e1bfd42db02dc8871aa5, digest e01ea3bc5efb19c596119197f0da873451046b402b0c22367b47dcf806546897; manual exact ID inspection of summary-collision, two-join-pareto, observable-law-quotient. Catalog fetch and filtering measured 0.582 s separately, excluded from baseline ledger. Summary-collision is supported in exact deterministic finite scope by VISITOR-pilot-01, but did not supply this implementation and was not applied. Its first-hit witness order is not guaranteed to satisfy the challenge's lexicographic pair order. Two-join-pareto addresses frozen kernels and reference distributions rather than these deterministic partial-word targets; observable-law-quotient is source-specific and needs revision. No adoption, execution or new extraction; no postfreeze alteration of results. Neither superiority nor comparison outcome can be determined from this arm alone. Wait for distinct E-G and both independent reviews; no extra experiments or continuation.
