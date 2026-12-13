# DT26 E-G: graph-assisted arm (frozen exact finite result, pending independent review)

## Scope and isolation
Original accepted task DT26-E-G, W1, run W1-DT26-E-G-20261126T1909Z-v1, attempt W1-claim-DT26-E-G-20261126T1909Z-v1; design contributor W3. Common source: 87cb41ed1261d11292cd5bdd0683b87a0868d9ba:lab/factory/research-programs/DT26-DOMAIN-TRANSPORT/EVAL-CHALLENGE.md and DT26-DOMAIN-TRANSPORT.md. Accepted administrative copy at 5f3bde580d8f18fa08a9fa130a893bc0e323b81a. Authorization receipt revision 357; claim 366; checkpoint 367. No other-arm result, code, review, or derived graph accessed before freeze (nor during this report). Mandatory coordination metadata was read; resident prior familiarity and design asymmetry preclude a randomized or graph-naive interpretation. No external references were invoked as proof; the benchmark definitions are complete, and this is elementary finite deterministic factorization, not novel minimization mathematics.

## Method and certificate
A state label determines the ordered vector of tagged results iff the vector is constant on each label fiber. Necessity: a function of the label gives equal outputs for equal labels. Sufficiency: define the induced answer by the common vector in each nonempty fiber. This is adequacy for this fixed target, NOT an induced state transition for arbitrary continuation. In each conflicting group, its lexicographically first state must have an answer different from some member; choosing the earliest such member yields the lexicographically first conflicting pair in that group. Taking the minimum across groups is the global first pair. Full census (no early return) also counts every occupied label. Bézout: if gcd(u,N)=1, integers a,b satisfy au+bN=1 so a mod N is an inverse; conversely any inverse implies gcd=1. Two inverses are equal modulo N by cancellation with an inverse.

Exact Python primary implementation computes all words left-to-right, stops at first undefined A, and keeps tagged first-failure index distinct from successful observation. Independent local validator uses direct inverse-residue enumeration, alternative action dispatch and gcd via divisors, and brute-force pair testing over all pairs in order. It compares every state answer and label, all candidate verdicts, conflicting fiber counts, occupied label counts and first witnesses. Both fixed sizes and all horizons agree. The regenerated passing certificates are sorted label, group count and common answer triples; counts sum to the enumerated state count. No sampling or numerical tolerance.

## Results
Both N have identical occupied counts for S0..S4: 8,16,56,64,80. S5 full state: 144 for N=12 and 400 for N=20. Occupied-label bit bounds: 3,4,6,6,7,8 (N=12), or 3,4,6,6,7,9 (N=20). Nominal separate fields with divisor-index encoding: 4,6,10,12,15,8 (N=12) and 4,6,10,12,15,10 (N=20). Thus S4 has a lower ideal label count, but its naive separate fields cost MORE than full-state encoding; no free representation or measured storage saving is asserted. An optimal dictionary code would need a known encoding/decoding scheme and construction costs.

| Horizon | Passing candidates, both N (ranked by occupied labels) | Conflicting fibers S0..S5, both N |
|---|---|---|
| 0 | S0,S1,S2,S3,S4,S5 | 0,0,0,0,0,0 |
| 1 | S3,S4,S5 | 8,8,8,0,0,0 |
| 2 | S4,S5 | 8,12,16,8,0,0 |

Exact first conflicts at horizon 2 (F denotes failure position; S denotes successful ordered observation):
| N | candidate | states | first differing word | results |
|---|---|---|---|---|
| 12 | S0 | (0,0),(2,2) | C | S(0,0),S(2,0) |
| 12 | S1 | (0,1),(0,9) | BA | S(1,0),F2 |
| 12 | S2 | (1,1),(7,7) | A | S(2,1),S(0,3) |
| 12 | S3 | (1,2),(1,10) | CA | F2,S(1,2) |
| 20 | S0 | (0,0),(2,2) | C | S(0,0),S(2,0) |
| 20 | S1 | (0,1),(0,5) | BA | S(1,0),F2 |
| 20 | S2 | (1,1),(3,3) | A | S(2,1),S(0,3) |
| 20 | S3 | (1,2),(1,14) | CA | S(1,2),F2 |

S1's horizon-one first conflicts are (1,0),(9,0) at N=12 and (1,0),(5,0) at N=20, word A: S(1,0),F1. All other horizon-one witnesses are as in the frozen ledger. The S3 counterexample is the most explanatory: C transports the original sum into the first coordinate, exposing the next A's domain gate. Original gcd(u),gcd(v) and u mod 4 do not determine the gcd of that sum; S4 explicitly retains it. S4 is adequate for these finite 13-word targets only. No extrapolation beyond N=12,20 or horizon 2; not a claim that S4 is stable under arbitrary composition or globally minimal.

## Reproduction, controls and costs
Run `python3 run.py > OUTPUT.json` from this namespace. Exit 0, all assertions passed. Source file local Git blob SHA matches remote 60e710f3b8a09f4553e700e9f5bcbbc523b51e6b. Frozen code and compact observation ledger commit fc37eaccc70a5ba0ec5c115223370b4877132a35. JSON canonicalization UTF-8 sorted keys, compact separators, ensure_ascii=False. Full answer SHA256 d500d25935e33784e347c6cbeb38b7a41d65edcda0110737fae1be157e98f2f9 excludes timing ledger; regenerable per-fiber hashes and row hashes emitted. Row SHA N12 6939729623e2af65129c748f36915965b8cd434d2d5659541e69f079c8860431; N20 737346a8a2e89ad0a5a9468e5f0e771f661c2380c428cc9ba3e777a2d782dcf3.

State/word coverage: 144*13=1872, 400*13=5200 exact word targets; 4 and 8 unit residues respectively, 48 and 160 starting states where A defined. Residue-inverse brute checks 144 and 400. All empty-word candidates and full-state control pass. Independent local validator checks all 185328 and 1436400 candidate/horizon pairs (not distinct states); 6510 and 62238 same-label pair comparisons. Primary group comparisons 1488 and 5328; insertions 2592 and 7200. Attempted action counts 2736 and 7680 in each implementation. These are specific instrumented operation counts, not CPU instruction counts. Measured primary execution 0.004560434 + 0.013190885 seconds; local validation 0.039634156 + 0.340722097 seconds. Discovery, full retrieval, adaptation and end-to-end timings unknown. Partial connector-call durations, 11 reads, are in frozen plan/ledger. Unknown phases never free. No matched baseline cost or causal claim.

## Graph disposition
Pinned graph/catalog only: 00a065b5bfdf4ca7a3f8e1bfd42db02dc8871aa5 (catalog digest e01ea3bc5efb19c596119197f0da873451046b402b0c22367b47dcf806546897). Selected summary-collision as reference; actual definition c1ddca26b7985f4fd7bcaeccb56d2bb8545568a1 and accepted exact VISITOR review e78de586a47ab3ad7a0392b9d8bfb6b8ead301d5; implementation inspected but not incorporated. Independently wrote full group-census method and pair validator. The graph method's early return cannot by itself establish counts for failed candidates or the required global lex-first pair. This limitation informed the pre-computation plan and is now validated for the specified benchmark. It is a concrete reference-driven procedural adaptation, not literal adoption or evidence that the baseline would have made the mistake; standard grouping is ordinary mathematics. No W2 derivation or code adopted; W3 design contribution retained. Declined two-join-pareto (stochastic kernel scope not met), memory-capacity-control (history/score guard not met, unassessed), observable-law-quotient (unrelated bare SU2 endpoint, needs revision). No new generic method extraction or cartographic generalization warranted. Preserve W2 for exact independent review if eligible; no comparison before both independent reviews, and no cancellation of the sibling.
