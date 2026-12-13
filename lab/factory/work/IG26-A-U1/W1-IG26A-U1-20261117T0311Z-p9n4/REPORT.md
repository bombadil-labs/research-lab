# IG26-A-U1 — exact three-block S3 gluing adequacy

**Status:** completed finite experiment, **awaiting independent different-worker scientific and narrative review**. Task `IG26-A-U1`; question `gluing-adequacy`; author W1; run `W1-IG26A-U1-20261117T0311Z-p9n4`; admitted v4 attempt `W1-claim-IG26A-U1-20261117T0311Z-p9n4`.

## Original question, protected scope and falsifier

The authorized question from the frozen IG26-A proposal and Myk's Turtle Beam / holographic-*rhyme* note is whether a **smaller boundary description** can preserve the declared **joint-response laws** under one join and again under a second join, with quantified cost and errors. The originating idea is a possible higher-order notion of *continuation-sufficient relation*, **not** a claim that this toy model realizes holography, AdS/CFT, quantum error correction, bulk reconstruction, or physical Yang–Mills clustering. The old 'boundary is a promise about joining' intake was fallow until explicit approval of IG26-A. Do not activate C; B is only conditionally armed after independently reviewed terminal A synthesis.

**Frozen falsifier:** If a candidate relational summary merely repackages all 11 simultaneous-conjugacy classes, if smaller summaries do not exhibit an informative response-error versus state-count tradeoff across the joins, or if the interpretation needs assumptions external to the exact finite model, stop after the single bounded test and preserve negative evidence. We do not optimize the features post hoc to turn a null result into success.

**Domain and quantifiers:** G=S3 (six permutations), boundary b=(x,y) in G² (36 raw states), all 36² AB assignments and 36³ ABC assignments, both positive globally normalized factor-graph laws P_AB and P_ABC, the predeclared two 9-category joint questions Y_k and Z_k after k=1,2, all six diagonal conjugations, the frozen summary maps, worst-case rational total variation across all b0 and prior-weighted mean error. There is no coupling, lattice continuum, thermodynamic limit, erasure channel, quantum Hilbert space, physical length, or selected Yang–Mills law.

## Reproducible exact evidence

- **Executed source and recorded stdout:** `research/factory-work@a896f19d7153d9bfa095f1be1015f3178c00e109:lab/factory/work/IG26-A-U1/W1-IG26A-U1-20261117T0311Z-p9n4/s3_exact.js` and sibling `s3_exact_stdout.json` at that same SHA. Command: `node s3_exact.js > s3_exact_stdout.json`. The program uses integer/BigInt histograms, BigInt rational reduction for all TV errors, explicit group permutations, multiplication and inverses; no stochastic sampling or downloaded package.
- **Frozen packet:** `research/project-coordination@5b20a7e74417966560855a38d6fedb5b240f1f86:lab/factory/decisions/plan:gluing-adequacy:frontdesk:approve-ig26-a-20261116/W2-plan-IG26A-20261117T0023Z-d4r8/PACKET-IG26-A-U1.md`.
- **Admitted stage-1 checkpoint:** `research/factory-work@14a660bfdceef3dbc936e4452db25fd45f318b13:lab/factory/work/IG26-A-U1/W1-IG26A-U1-20261117T0311Z-p9n4/checkpoints/1.json`, accepted at pool revision 36 on 2026-11-17 04:10:49 UTC. This establishes progress provenance, not scientific peer review.
- Source manifest lists actual primary declarations inspected and exact internal evidence. Immutable script/output already existed before any new typed-claim bundle was authored.

The enumerator verifies 1,296 AB and 46,656 ABC configurations, positive factors, conditional law normalization for every b0, all 6×36×36=7,776 simultaneous-conjugation transition controls, zero TV for full and orbit summaries, and exact counts of summary states. Computed global partition sums: **Z_AB = 3,240; Z_ABC = 194,400**. The 36 raw initial boundaries form exactly **11 simultaneous-conjugation orbits**. These controls concern the finite surrogate only.

## Exact adequacy–compression results

For J in {Y,Z}, k in {1,2}, E_k^J(S) is the **maximum over all 36 b0** of the total-variation distance between the exact joined conditional joint law of J and its law conditioned on the summary S(b0). AB and ABC laws were separately normalized, and the conditional prior for each reconstruction was selected from its own law.

| Summary | States | E1(Y) | E1(Z) | E2(Y) | E2(Z) | Pair (E1,E2) |
| --- | ---: | ---: | ---: | ---: | ---: | --- |
| Full raw (x,y) | 36 | 0 | 0 | 0 | 0 | (0,0) |
| Gauge orbit | 11 | 0 | 0 | 0 | 0 | (0,0) |
| Separate classes S_sep | 9 | 1/45 | 0 | 3/200 | 0 | (1/45,3/200) |
| Relational S_rel | 9 | 1/15 | 0 | 0 | 1/300 | (1/15,1/300) |
| Joint class triple S_joint | 11 | 0 | 0 | 0 | 0 | (0,0) |
| class(x0) only | 3 | 17/210 | 0 | 19/1200 | 1/160 | (17/210,19/1200) |
| class(y0) only | 3 | 3/20 | 0 | 19/1200 | 3/200 | (3/20,19/1200) |
| class(x0*y0^-1) only | 3 | 5/28 | 0 | 0 | 13/840 | (5/28,13/840) |
| (class(y0), class(x0*y0^-1)) | 9 | 2/15 | 0 | 0 | 1/75 | (2/15,1/75) |

The frozen optional subset `(class(x0),class(y0))` duplicates S_sep exactly, including state count and errors. On the declared representative candidate set, the nondominated objective triples (state count, max first-join error, max second-join error) are represented by S_sep, S_rel, class(x0), class(x0*y0^-1), S_joint and S_orbit; S_joint and S_orbit have identical objectives. The original script computes the Pareto predicate using floating conversion for *ranking only*; an additional exact BigInt rational comparison of the recorded pairs reproduced this frontier. **Every actual probability and TV bound is rational BigInt**, not floating-point.

Selected **prior-weighted mean TV errors** give a second diagnostic of cost: S_sep Y1=13/2430 and Y2=13/3600 (Z1=Z2=0); S_rel Y1=13/810 and Z2=13/16200 (Y2=Z1=0); for both full and orbit every mean is zero. All remaining means are present in the immutable JSON output.

**Compression and compositional tradeoff:** each 9-state map uses 9/11 of the gauge-orbit state count, a reduction of **2/11 (~18.2%)**, but neither is exact for all four requested response laws. S_sep has better first-join worst-case error (1/45 versus 1/15); S_rel has better second-join worst-case error (1/300 versus 3/200). S_rel makes Y2 exact yet introduces a positive Z2 error absent at join 1; its two-join performance cannot be characterized by monotonic error propagation from the first join. A 3-state summary costs 3/11 of orbit states but has larger errors. S_joint uses **all 11** gauge orbit classes, so exactness alone provides *no* extra compression over the gauge quotient. This is a genuine finite two-join response/error–cost frontier, but **not** a proof of uniform context-adequate strict compression and not a method that improves S_sep at no larger cost on both declared questions simultaneously.

**Concrete nonadequacy witness:** the recorded S_rel boundary pair `(x0,y0)=(021,012)` (b0 index 6) and `(021,120)` (index 9) have the same S_rel but different conjugacy orbits and different second-join Z2 joint distributions, at **TV = 1/200**. For the alternative 9-state class(y0)/class(diff) map, indices 1 and 19 share the summary but have Z2 TV=1/50. These pairwise discrepancies are separate from summary-averaged reconstruction errors; do **not** replace E2^Z(S) by those witness distances. The recorded S_sep chosen Z2 witness has pairwise TV=0, consistent with Z2 exactness for S_sep; S_sep's failure is in Y1/Y2. This distinction prevents false witness claims.

## Important structural limitation: row-sum degeneracy

Although the frozen packet correctly defines **globally normalized** laws rather than assuming row-stochastic kernels, for this PARTICULAR choice of weights the row sums are in fact constant. For each fixed b0, sum over 36 b1 of wB(b0,b1) is 36 + 2×6 + 6 + 6 = **60**; for each fixed b1, sum over 36 b2 of wC(b1,b2) is 36 + 6 + 2×6 + 6 = **60**. This follows because each equality indicator fixes one of the two S3 variables and leaves six choices for the other. The initial a(b0) sums to 54. Consequently Z_AB = 54×60 and Z_ABC = 54×60² as enumerated, and P_ABC's (b0,b1) marginal **coincides exactly** with P_AB. Likewise its b0 prior is unchanged. The script directly reports 0/36 different initial priors; this is explained algebraically here.

This does **not** invalidate the exact second-join Y2 and Z2 response test: the new endpoint b2 is still summed over, and the second-join response distributions differ. It does sharply LIMIT interpretation: the experiment cannot demonstrate reweighting of earlier boundary data by the second spatial join, nor test a general non-Markovian/strongly interacting gluing context. The accidental constant-row structure makes these fixed finite laws equivalent to a particular normalized two-step stochastic channel; it was **discovered after obeying the globally normalized packet**, not silently imposed as a replacement. It is an important negative/limitations datum for independent review and A synthesis.

## Novelty and relation to the motivating holographic rhyme

Primary literature checked: Oeckl–Pfeiffer already provide exact non-Abelian lattice gauge/spin-network duality, applicable also to finite groups; Donnelly–Freidel give gauge-boundary subsystems and gluing; Shalizi–Crutchfield give minimal predictive causal-state representations under temporal-process assumptions. Almheiri–Dong–Harlow discuss AdS/CFT bulk locality through operator-algebra QEC; Pastawski–Yoshida–Harlow–Preskill construct holographic toy codes using special isometric tensors; Dong–Harlow–Wall link bulk reconstruction to entanglement wedges. This work only uses a **positive classical S3 factor graph and class-character joint outcomes**. It constructs **no** quantum code subspace, isometry, erasure recovery, tensor-network RT law, entanglement wedge or actual bulk-boundary map. We did not audit every theorem of these papers or prove novelty. See SOURCE_MANIFEST.json for URLs and scope of reading.

Myk's holographic association is preserved as a disciplined *question*: whether adequacy is a relation among a summary, its declared observable family and the set of allowed continuations, rather than an ontologically privileged 'boundary copy' of an interior. The finite data suggest different summaries trade error differently across composition; they do not show a general higher-order equivalence or universality. Comparing temporal memory in IG26-B is a **future separately gated task**, not a conclusion or a permitted present experiment.

## Scientific verdict, stop boundary and next gate

**Finite result:** exact, reproducible bounded adequacy–state-cost tradeoff over two joins, including strictly compressed **approximate** summaries; zero-error 11-orbit/joint control; concrete second-join nonequivalence witnesses; and a meaningful row-sum/Markov-like degeneracy limiting broader significance. Scientific verdict: **finite-tradeoff-with-important-limitation**, unreviewed. Narrative fidelity: maintains 'boundary as continuation promise' and 'holography as rhyme' without physical claims.

**Caution:** This one frozen unit does NOT establish a useful genuinely adequate *strictly compressive* 9-state summary for all contexts or a new theorem. The absence of one in the **frozen competitors** is not a no-go theorem over all possible functions of the boundary, nor a proof that the 11-orbit data are always necessary. We recommend honoring the packet's stop gate unless an independent exact-commit reviewer identifies new, source-grounded decision leverage. A different stable worker must assess scientific correctness **and** fidelity to the original narrative, and then a separate A synthesis must record continuation/stop. Do not activate conditional IG26-B until that terminal synthesis and all reviews meet the gateway conditions. No Yang–Mills physical decay or mass gap is established.
