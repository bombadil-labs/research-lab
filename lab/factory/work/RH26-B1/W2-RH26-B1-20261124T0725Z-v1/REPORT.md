# RH26-B1 — Track the image, not the ambient determinant

**Frozen question:** Which local divisibility measure adds across compatible integral rectangular maps? Bounded model only: integer matrices, rank 1 or 2 in computation, preserved rational image rank, p=2,3,5, seed 2601, dimensions at most 4, depth at most 5. Authorization and exact source references in SOURCE_MANIFEST.json. This is an elementary written argument and exact finite diagnostic, not Lean verification or a new theorem.

## Proposition (standard lattice algebra)
Let J_i be the actual transported lattice, S_i=(Q J_i) ∩ Z^{d_i} its saturation. Suppose A_i is integral and injective on Q J_i, so J_{i+1}=A_i J_i and all three lattices J_{i+1} ⊂ A_i S_i ⊂ S_{i+1} have rank r. Then

0 → S_i/J_i → S_{i+1}/J_{i+1} → S_{i+1}/A_i S_i → 0

is exact: the first arrow is induced by A_i, injective on the rational span; its image is A_i S_i/A_i J_i and is the kernel of the last quotient. Hence if h_i=v_p([S_i:J_i]) and g_i=v_p([S_{i+1}:A_i S_i]), then h_{i+1}=h_i+g_i. Over Z_p these are lengths. Induction gives h_m=h_0+Σ g_i, not a sum of ambient determinants. The Smith normal form of a full-column-rank integer basis B gives [sat(B):col_Z(B)] as the gcd of its maximal minors.

If A_i=p^e U with U integral, A_i S_i ⊂ p^e S_{i+1}: dividing an image by p^e remains integral and in the same rational span. Thus g_i≥r e. More generally compatible declared lattices L_i with A_i L_i⊂p^{e_i} L_{i+1} yield composite uniform inclusion by induction, provided all denominators have already been accounted for. Total index is not equivalent to uniform divisibility: diag(p^2,1) has index p^2 but uniform exponent zero. Rank loss invalidates the displayed exact sequence as a finite index ledger at fixed r; stop and redefine the domain, do not retain h as if rank were unchanged.

## Small falsifiers
Start with the primitive line Ze1 in Z². The maps diag(1,p^a) and diag(p^a,1) have identical ambient determinant p^a. The former contributes zero along the line, the latter contributes a. The rank-two plane spanned by e1,e2 in Z³ is likewise unchanged by diag(1,1,p²). A nonprimitive input p e1 with map diag(p,1) has h0=1, increment 1, h1=2; counting h1 as the new gain double-counts inherited thickness. For p^e times a unimodular 2×2 map, the local increment is exactly 2e. A rank-killing map is a stop control.

Coordinate changes: the map pI from Z² into fixed target Z² has index p². If the target lattice itself is instead pZ², the same physical linear map has identity matrix in the new target basis and index 1 relative to that lattice. This is a change of lattice, not a unimodular coordinate relabeling of the original. The norm and endpoint covolumes must be held consistently. In fact for nonsingular square integral A, the restriction index divides |det A|: extend primitive bases of S_i and S_{i+1} to ambient unimodular bases, making A block upper triangular, and use determinant multiplication. The ambient valuation is then an upper bound, not the desired gain; rectangular matrices need no ambient determinant at all.

## Frozen exact computation
Pinned b1.py was run again from byte-identical code in a local Python environment; RUN.json has counts and full stdout digest. For rank 2, the saturation algorithm selects a prime q dividing the gcd of maximal minors and finds a nonzero modular column relation whose coefficient in the replaced column is 1. Replace that column with the relation divided by q. The new lattice contains the old lattice with index q, spans the same rational subspace, and decreases its maximal-minor gcd by q. Iterate to gcd 1. Rank 1 uses the same one-column enlargement. Compute g_i from A_i applied to this explicit saturated basis, never by subtracting h_i from h_{i+1}. Assert full integer-index multiplication and all three prime-specific equalities and uniform lower bounds.

| rank | chains attempted | rejected starts | preserved steps | rank drops | prime checks | nonzero increments | strict uniform bounds | ambient overstates* |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 100 | 4 | 275 | 10 | 825 | 101 | 77 | 45 |
| 2 | 100 | 7 | 267 | 7 | 801 | 136 | 135 | 79 |
| Total | 200 | 11 | 542 | 17 | 1626 | 237 | 212 | 124 |

*Prime-step comparisons for nonsingular square ambient maps only; no understatements in this restricted comparison. Counts not independent statistical observations. All assertions passed; 41 structured cases including kill/inject/rescaling controls. No random result is used as proof of the proposition. This is reproducible by python3 b1.py; no third-party installs.

## Source, toy, non-transfer
- S1 v2 §I.7 (I.32), pp.19–20: integral-map divisibility and operator norm constrain slopes; lift composition multiplies matrices. Our inclusion and local length isolate the elementary accumulation step. For a rank-r real Euclidean source S and saturated target image S', Hadamard yields µ(S)+(log [S':A S])/r≤µ(S')+log ||A||, where µ=-log(covol)/r. This follows directly from covol(A S)=[S':A S]covol(S') and covol(A S)≤||A||^r covol(S). One prime contributes g_i log p / r to the index term. This matches S1 II.6.8 (II.60–62), not the actual CM normalization or the main inequality (M). S1 III.11 M3 (III.313), p.200, treats number-field lattices with Hermitian norms and a normalized height.
- S1 §III.6 and §I.7 distinguish gluing, local comparisons, denominator losses and spread of many images. Our fixed Z-lattice chain assumes compatibility and injectivity; it does not prove these conditions in the source. A single preserved direction cannot control a mean slope over a larger target. B2 and B3 are separate, authorized diagnostics for these issues.
- S2 §4 Proposition 4.5 is conditional on arithmetic/slope data and matching/error hypotheses; §11 p.80 identifies the difficulty of comparing inert-prime contributions with corrected local gains. Our index identity supplies neither this comparison nor a Sha/cohomology estimate. It cannot be substituted for (S3) or for construction of the underlying data.

## Decision and scope
Known Smith/index multiplicativity, with a useful explanatory negative control: arithmetic gain depends on the incoming image and compatible lattice, not the size of a determinant elsewhere. No novel arithmetic invariant, RH implication, physical mass-gap claim, or equivalence between a theta lift and a Wet Math derivative. Stop B1 at its finite bound; no repeat or autonomous B4 request from this unit. Preserve already authorized distinct siblings RH26-B2 and RH26-B3. Independent review must check the exact commit, algebra, computation and source framing before any synthesis or leverage decision.
