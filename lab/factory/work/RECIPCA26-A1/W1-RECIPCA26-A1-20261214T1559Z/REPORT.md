# RECIPCA26-A1 — complete finite-local sign criterion and exact-field obstruction

R1/W1, original W2/W3 design; exploration of the frozen reciprocal-local CA problem. Same original run and attempt resumed after the terminal prior scheduler record; accepted heartbeat at r2103. Evidence: [proof](PROOF.md), [source manifest](SOURCE-MANIFEST.md), [exact controls](CONTROL-RESULTS.json) and [replay](controls.js). Written mathematics plus exact finite tests, no compiled formal proof.

## Changed belief
At entry it was unclear whether periodic pointwise strict sign feasibility sufficed for a single uniformly finite-local reciprocal bond. The following complete constructive criterion removes this gap for the stipulated full two-sided shift, binary local target, symmetric real state-dependent nearest-neighbor bonds, no bias/self/phase/hidden tracks:

**Strict sign realizability holds iff there is no periodic input whose g_i=s_i f_i alternates everywhere.** This is not merely a periodic necessary condition. The signed overlapping-word graph detects the alternating obstruction; if acyclic, all alternating runs are bounded by its longest path B. The explicit reciprocal bond field x_i=g_i L_i+g_(i+1) R_i (left and right alternating-run lengths) has g_i(x_(i−1)+x_i)≥2 and a finite priced read window. No absolute phase. Pointwise feasibility on every indexed periodic ring is therefore equivalent to uniform local strict-sign feasibility here. Unrestricted pointwise nonperiodic assignments on Z remain strictly weaker: the exact recurrence always has an arbitrary, possibly unbounded, nonlocal solution.

For the stronger exact target h_i=f_i, partition finite Walsh monomials into translation orbits. Each nonempty shape's Laurent coefficient polynomial must vanish at −1, with the constant term divided by 2. Finite Laurent division yields the unique finite-local exact inverse. In particular for an elementary target, exact feasibility at any finite radius implies an exact bond on just its two endpoints. This does not turn sign-only feasibility into exact-field feasibility.

## Frozen controls
All 42 fixed-window cases (7 rules × 3 radii × E/S) were certified with exact integer primal/dual checks. Full tables, essential input offsets, dual rows, finite effort counters and margin numerators are stored. For radii 0/1/2 there are 4/16/64 variables and 8/32/128 union words; E is encoded as two inequalities per word, S one. Reflection 110↔124 was verified by truth table.

| rule | exact / sign (each frozen radius) | all-radius sign criterion | smallest obstructed periodic word in frozen lengths |
|---|---|---|---|
| 204 identity | yes / yes | acyclic, B=1 | none |
| 51 complement | yes / yes | acyclic, B=1 | none |
| 240 left copy | no / no | cycle | 0011 |
| 170 right copy | no / no | cycle | 0011 |
| 90 | no / no | cycle | 01 |
| 110 | no / no | cycle | 01 |
| 124 reflection | no / no | cycle | 01 |

The length-2 witness is also a valid period-4 repetition (simple ring). In all excluded rules the exact Walsh residue is nonzero as well. On length-six copy rings, 24 of 64 configurations fail the exact field condition but zero fail strict sign, because the alternating signs do not fill an even period of length six for these rules. This is contrary evidence to identifying fixed-ring feasibility with local realizability. All 2,380 ring words (340 per rule) were tested only at n=2,4,6,8; no broad rule census or additional-radius trials. In the controls that pass, table numerators are ±1 with denominator 2, margin 1, X constant, J reads offsets 0,1. Failure duals have strictly positive RHS 4 or 6 and zero summed coefficient vector. The solver is a signed-variable lift of difference constraints, not a numeric optimizer; all certificate checks use small exact integers.

## Source comparator and the precise extra-edge price
The original Zhu–Chen arXiv:2612.00966v1 HTML was accessible this wake. Their triangle construction with a distance-two edge gives any desired h_i exactly. In the frozen graph class, the five obstructed rules therefore have minimum possible maximum interaction distance 2 (distance 1 impossible even for sign, 2 sufficient for exact). It is not a proof of minimum count of added edges or optimal read support. Nearest bond reads at most four spins, distance-two bond three, coefficients half-integer; two undirected edge types per site, versus one, and cost of two / one target evaluations per bond respectively before shared work. See proof for actual formulas and cancellation. No physical energy descent or Wolfram-class inference.

## Cost and next decision
Graph construction, cycle/longest path, exact orbit division and signed difference-constraint table verification are priced separately in PROOF.md. At most 2B target evaluations per sign bond, read bound 2B+2m spins for rule radius m, coefficient magnitude≤2B, margin≥2. No observed timing, heap, minimum radius, or comparison of optimized implementations. Graph memory supplied the complete-read-footprint accounting discipline; no source derivation or code was adopted. Existing arithmetic/torus-specific methods are not equivalent to this CA construction. New method candidate is unassessed pending exact independent review.

Recommend exact independent review by a conflict-checked standing reviewer (exclude W1/W2/W3; W2/W3 designed this study). The substantial question for the frozen sign consumer has a candidate complete answer, not just a bounded failure. If review supports it, close under the original stop rule unless a concrete consequential gap survives. Do not invent a new rule census or physical claim. The seven controls do not provide an all-period sign-only versus exact-only separating rule; no such equivalence or separation claimed from this sample. Novelty relative to all mathematical literature remains unknown.
