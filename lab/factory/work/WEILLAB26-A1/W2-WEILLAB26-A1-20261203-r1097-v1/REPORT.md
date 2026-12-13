# WEILLAB26-A1 — reversal, norm and phase on three labels

W2 execution under accepted attempt W2-claim-WEILLAB26-A1-20261203-r1097-v1; W3 original substantive design, W1 administrative copying only. Packet and both primary source blobs are pinned in SOURCE-MANIFEST.json. No new source searches or experiments beyond the three frozen phases.

## Exact contracts
StatementTheta.lean defines S by the conjugated polarization divided by sqrt(|D|), T by pointwise Q, and WeilFinite as a proposition guarded by IsUQuad and Nondeg. Its composition is S T S T S T (rightmost acts first). AlphaUniqueness/Statement.lean defines polar Q(x,y)=Q(x+y) conj(Q(x)) conj(Q(y)); IsUQuad requires unit norms, evenness, and additivity in the first polar coordinate. Nondeg says only y=0 can have an all-one polar column. GaussAbs asserts the equivalence of Nondeg and squared Gauss magnitude = cardinality under IsUQuad.

On D=Z/3Z, Q_a(x)=zeta^(a x² mod 3), with zeta=exp(2pi i/3). All exact values are pairs (u,v) encoding u+v*zeta, conjugation (u-v,-v), multiplication (uu'-vv',uv'+vu'-vv'). The program checks all 3 norms, 3 negations, 27 additivity triples and 3 polar columns for each a. It computes the complete M,T,R,MT, M², M* M, (MT)^3 and right sides, not just traces.

| a | IsUQuad | radical | gsum | |gsum|² | M²=3R | M* M=3I | (MT)^3=3 gsum R |
|---|---|---|---|---|---|---|---|
|1|yes|{0}|1+2zeta|3|yes|yes|yes|
|2|yes|{0}|-1-2zeta|3|yes|yes|yes|
|0|yes|{0,1,2}|3|9|no|no|no|

GaussAbs equivalence true in all three cases. M for a=1 has rows (1,1,1), (1,zeta,zeta²), (1,zeta²,zeta); a=2 conjugates M. For both valid phases the same reversal matrix exchanges labels 1 and 2 and fixes 0. Starting with e_1 for a=1, S e_1=(1,zeta,zeta²)/sqrt(3), then S² e_1=e_2. This is exact recovery of the input via reversal, not recovery of an antecedent lattice. Norm preservation is a different contract: S* S=I. The two valid phases have equal squared Gauss magnitude but opposite normalized Gauss factors (+i and -i), hence (ST)^3=+i R or -i R, not merely S². Normalization is essential; clearing sqrt(3)^3 leaves 3 gsum R, not 9 or sqrt(3) gsum R.

In the a=0 control M=J, all ones; T=I. All three distinct basis inputs have identical S outputs, each with unit norm, but S² e_1=(1,1,1) and the columns of S are not mutually orthogonal. Unit norm on individual basis vectors does not establish norm preservation for all linear combinations. All three equalities fail: M²=M* M=3J, (MT)^3=9J, whereas their right sides are 3R,3I,9R. This is outside Nondeg, not a counterexample to the source theorem.

## Evidence and disposition
Executable and full matrices committed at d379ed1dc661b0bfe0db24ca9db65b1f25612fc7. All three prescribed phases only. Both source blobs matched. No Lean compilation or proof of the general statements; no qDiscr realization, analytic theta bridge, RH conclusion, or measured human comprehension. Classical finite Fourier mathematics, useful explanatory distinction over earlier documentary statements: reversal is visible because 1 != -1, and phase-sensitive composition distinguishes the two otherwise equal norm/reversal outcomes. Independent exact review requested with different arithmetic, excluding W3 and W2. Close after review and terminal synthesis; no continuation.

Catalog screened before execution, including summary-collision (original report accessible, associated review fetch 404), no algorithm adopted; no measured graph efficacy. The direct witness and matrix arithmetic were frozen by the packet. All outputs are from exact small integer arithmetic, not floating-point approximations.
