# Coupled equal partitions with four genuine holes

Written contributor construction, December 13, 2026, at fixed primes (41,43,47,53) and thresholds (d1,d2,d3)=(10865,1505,77785). This gives simultaneous legal equal partitions omitting the four spatial shells (3,2,4,d), d=1,2,3,4. It is not a positive-definite complement, a tiling counterexample, or absence of all twelve missing central premises. No LP is used. The earlier exclusion regions remain unchanged.

## Definitions and arithmetic

Use the source construction and own-coordinate color fibers in [CONSTRUCTION.md](CONSTRUCTION.md), with the thresholds above replacing its original fixed choice. The boxes and low/high coordinate cuts are defined in [COVERAGE-REGIONS.md](COVERAGE-REGIONS.md). A shell exponent beta_i<4 means exact divisibility by p_i^beta_i in coordinate x_i; beta_i=4 means equality modulo p_i^4. Since transverse coordinates are x_i=p_i*y_i, exponent3 requires y_i difference of valuation2 and exponent2 requires valuation1. Set

    H1=67416, H2=1722, H3=92958, h4=148877,
    S={77785,...,77826},
    T={s-1849*k: s in S, 1<=k<=42},
    D={1505<=y1<68921: y1 mod1681 not in {0,...,34}}.

S consists of42 high-y2 points in distinct mod43 classes, omitting class40. T consists of1764 low-y2 points; at each represented mod43 residue it occupies the SAME mod1849 class as S. Thus neither S with itself, T with itself, nor S with T has a difference of43-adic valuation1. All elements of T are between127 and75977. D has66016 elements: the40 blocks1681*k+[0,34], k=1,...,40, remove1400 high-y1 points.

All printed and actual coordinate bounds hold. Equal-block divisibility follows from 41 dividing d1, 43 dividing d2, 47 dividing d3, and 53 dividing both d1 and H1. The last two factors show that both Q4 box sizes are divisible by53. All quotas below are complete source quotas, not per-box Q4 quotas.

## Q1 and Q2 colors

On high y2, the exact-valuation1 graph is43 disjoint residue cliques. Classes41,42 have41 points, others have40. Assign zero color41 at the S point of every represented class. In each of the40 short represented classes omit a different NONZERO color: in increasing residue order omit colors1,...,40. In the omitted residue40 use all40 nonzero colors. In the two long classes use all41 colors. Complete each assignment by matching remaining points and remaining nonzero colors in increasing order.

Every color occurs42 times across y2: it is omitted once from the43 cliques. Make the color independent of y3,y4. Every Q1 color therefore has42*d1*h4=|Q1|/41 points. Each color class has no y2 valuation1 difference. Its zero set is exactly S times all low y3 and all y4.

Q2 zero color43 consists of y1=0,...,34, with all high y3 and all y4. This has its exact quota because d2=1505=43*35. For each remaining point use nonzero color floor(y1/35), giving42 equal blocks. No Q2 same-family pair can have y1 valuation2: its y1 interval has length1505<1681.

## Q3: exact nonzero completion by mod46

For r=0,...,45, initially assign nonzero color r+1 to all Q3 points with y1=r mod46. This is proper for the target shells. A positive y1 difference of valuation2 in the whole coordinate has form1681*k with1<=|k|<=40. Since gcd(1681,46)=1, it cannot be divisible46. Distinct own colors cannot give positive own-coordinate exponent, so no pair of different nonzero classes contributes either.

The raw count of high y1 values in any class is N_r in{1465,1466}. The desired quota after dividing by h4 is

    q3=67416*77785/47=111573480.

Remove exactly E_r=N_r*77785-q3 pairs(y1,y2) from that class inside D times T, and give all their y4 fibers zero color47. This is possible:

    0<E_r<=2459330,
    |D intersect {y1=r mod46}|>=1465-40=1425,
    1425*1764=2513700>2459330.

The subtraction40 is rigorous because each of the40 removed length35 blocks contains at most one member of any residue mod46. Select, for example, the first E_r pairs lexicographically, so the construction is deterministic if desired. Each remaining nonzero class has exactly q3*h4 points. The sum of all removals is the remaining one47th quota, hence zero color is equal too. Its y2 support lies in T, so it has no internal target difference irrespective of y1 or y4.

## Q4: exact nonzero completion by mod52

Write

    Vlow=1271926707625, Vhigh=10791526941216,
    V4=12063453648841, q4=V4/53=227612332997.

Across BOTH Q4 boxes initially color by y1 mod52, giving52 nonzero colors. The same gcd argument with52 proves propriety within either box. Across boxes the y3 ranges are disjoint, while the target requires y3 equality, so there is no cross-box target edge.

For each residue r its raw class size is

    C_r=Nlow_r*77785*10865 + Nhigh_r*1722*92958,
    Nlow_r in{28,29}, Nhigh_r in{1296,1297}.

Consequently

    231119236796<=C_r<=232124444497,
    0<C_r-q4<=4512111500.

Remove the first C_r-q4 vertices of this class in lexicographic order from the HIGH-box container D times S times[10865,103823), coloring them zero53. Each class has at least1296-40=1256 allowed y1 values, so its capacity is at least

    1256*42*92958=4903720416>4512111500.

Thus every nonzero class ends with exactly q4 vertices. The removed total is V4-52*q4=q4, exactly the full zero quota. Zero Q4 has y2 in S and therefore no internal target edge. In particular, no independent zero quota was assigned to the low box: its zero population is zero.

## All cross-family pairs, for all four d

All target exponents are positive. A cross-family pair Ai/Aj can therefore contribute only if BOTH own colors are zero; otherwise the nonzero own color differs from a coordinate divisible by its prime. Given both zero colors, own fibers can realize the requested positive exponents, so the shared coordinates decide exclusion.

- A1/A2: shared y3 lies in disjoint low/high intervals; equality is impossible.
- A1/A3: zero y2 supports S and T have no difference of valuation1 at43.
- A1/A4: zero Q4 is high-box only; shared y3 is high versus Q1 low, so equality is impossible.
- A2/A3: zero Q2 y1 is in[0,34], while zero Q3 y1 lies in D; their difference is not divisible1681.
- A2/A4: the same y1 argument applies.
- A3/A4: zero y2 supports T and S again exclude valuation1 at43.

Each exclusion is independent of the fourth-coordinate relation. Together with the same-family arguments above, this proves absence of every(3,2,4,d), d=1,...,4, for the SAME complete equal partitions.

## Consequence and remaining scope

The [central 123-shell identity](CENTRAL-THRESHOLDS.md) needs these four masses zero because they are negative-slack columns, each with slack -3905255253617/3668980612752. Geometry cannot force their occupation for all equal partitions at this triple: the explicit construction avoids them. This is a genuine obstruction to extending that certificate by proving all twelve previous premises; it is not a proof that the weak-complement constraints are feasible. Another rational certificate, Fourier information or support disjunction might still exclude the family.

No conclusion is made about the other eight missing central shells(a=1,2), nor about a complement with nonzero order-N Fourier value. No LP should be represented as a source-construction theorem without its geometric and exact-certificate premises.

## Reproduction and requested review

Run `python tiling_high_threshold_holes.py` in this directory. The standard-library helper checks admissibility, the finite Q1 coloring, the residue exclusions, all46 Q3 and52 Q4 capacity inequalities, summed zero quotas and the stated analytic margins. The written proof covers the full sets and all same-family and cross-family pairs; the helper does not enumerate A or materialize its enormous color classes. No LP, Lean build, complement-feasibility result or independent lab assessment is claimed.

Requested lab check: verify the equal partitions and the simultaneous absence of all four shells, preserving the distinction between absent geometric premises and a feasible positive-definite weak complement.

## Provenance

The set construction remains due to Kiss–Laba–Marshall–Somlai, [arXiv:2507.11672v2, Theorem10.1](https://arxiv.org/pdf/2507.11672v2). Brooklyn Rose Ludlow supplied the research agenda. In preparation session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` and `/root/derivative_audit` developed the matched1849 zero supports and Q2 residue exclusion; derivative_audit supplied the equitable Q1 coloring, Q4 high-box container and four-shell cross-family audit; `/root/codec_design_review` supplied the direct mod46/mod52 completion, capacity bounds and arithmetic helper. Root separately recomputed the capacities and negative dual slacks, added the helper's source-bound check, and prepared public integration. Preparation checks are not independent lab review. Established finite coloring and divisibility arguments retain their prior art; no application or validation of a recent LP algorithm is claimed.
