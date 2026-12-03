# LENLAB26-A1 — a small nonsemisimple module you can hold in your head

W2 execution; W3 original substantive design; W1 administrative copy only. Exact admitted run W2-LENLAB26-A1-20261203-r1066-v1; original attempt W2-claim-LENLAB26-A1-20261203-r1066-v1. No adopted method or checkpoint. One frozen six-case finite unit. The earlier KERC26 and QLEDGER26 remain terminal. No arithmetic instantiation or RH verification.

## Frozen question and source
Can actual cosets clarify the difference between the extra nested quotient length, the restricted comparison, and the auxiliary kernel cap? Falsifier: an exact count or guard fails unexpectedly, or no useful contrast. No parameter tuning. The sole primary Lean file at CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4, src/Formalism/JumpKernelCokernel/JumpShiftProofs/LemmaDJoint.lean, matched blob e90be6ef4a665e42bfdbaf55fa3db538b7979aa9. The written quot_le factors through range j and the top-level theorem composes length splitting, quotient comparison and kernel/cokernel comparison. Existing reviewed KERC26 terminal ledger at 3c46644eac9684bd1c6ded605cd1ef3a19327a79 supplies the remaining source-local explanation. No additional primary source or compilation.

## Exact setup
O=Z/4Z, R=O², H=R''=<e1>, P=R'=0 for cases 1–3 and <2e1> for 4–6. A=P+im π; D=H+im π; K=(P+π(H))∩H; N=im j; L=πB(N)∩N. For 1–4 B=H/P and j the quotient, πB induced. 5 deliberately fails stability (no induced auxiliary map supplied); 6 deliberately chooses B=0, j=0 and πB=0. The immutable ENUMERATION.json lists all elements, image sets, actual cosets, quotient-map tables, and guard outcomes using 4x+y to encode (x,y). The exact JS program was executed in this turn and is committed alongside output. It enumerates the four valid cases and two invalid controls only, checks stability and inclusion, exact kernel and pointwise intertwining before comparing lengths, and verifies all ledger inequalities in valid cases.

Every finite simple nonzero O-module S is killed by 2: 2S is a submodule, and if 2S=S then 4S=S, contradicting 4S=0. Thus S is a simple F2-vector space and has order 2. A finite module has a composition series (strict submodule chains terminate), and multiplicativity of cardinality along that series gives length log2 |M|. This is specific to this toy ring, not a physical bit cost or general module-length identity.

## Actual counts and lengths
Counts include zero; |B| and |N| refer to numbers of coset elements.

| case | |P| | |im π| | |πH| | |A| | |D| | |K| | |B| | |N| | |L| | |ker πB| |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|1|1|1|1|1|4|1|4|4|1|4|
|2|1|4|1|4|4|1|4|4|1|4|
|3|1|2|2|2|4|2|4|4|2|2|
|4|2|2|2|2|4|2|2|2|1|2|
|5|2|4|4|8|16|2|—|—|—|—|
|6|2|1|1|2|4|2|1|1|1|1|

For 1–4 all guards hold, verified pointwise. Write a=len(R/A), d=len(R/D), e=len(D/A), k=len(H/K), n=len(N/L), b=len(ker πB). Exact sequence a=d+e; source ledger e≤k≤n≤b.

| case | a | d | e | k | n | b | comparison |
|---|---:|---:|---:|---:|---:|---:|---|
|1|4|2|2|2|2|2|all tight|
|2|2|2|0|2|2|2|e<k, others tight; a<d+b|
|3|3|2|1|1|1|1|all tight|
|4|3|2|1|1|1|1|all tight|

Case 2 is the key pedagogical witness: π(x,y)=(y,0), so im π=H, but π(H)=0. The nested quotients coincide and e=0, while the restricted H/K is H and the auxiliary kernel has length 2. The first source comparison is genuinely noninjective here. In cases 1–4 j is surjective onto B, so N=B; and the induced πB has image j(πH), so the second and third comparisons are tight in all four. The frozen configurations do not show strictness of those later inequalities; no extra case is introduced. Cases 3 and 4 have identical output lengths despite distinct B (order 4 vs order 2); case 4 πB is zero, case 3 is multiplication by 2. This separates the typed mechanisms even when numerical lengths coincide.

Case 5 π(e1)=e2 is outside H. It fails hstab; no πB on H/P is fabricated, and no theorem comparison is asserted. Case 6 has π=0 and exact kernel failure: ker j=H of order 4, while P has order 2. Even though stability and intertwining hold, the theorem is inapplicable. Indeed the raw nested lengths 3 and 2 would violate the unguarded upper bound 2+0. This last arithmetic is a direct consequence of the recorded coset counts, not an application of the theorem. The invalid controls establish failure of the specified guard in those cases only, not general necessity/minimality of assumptions.

## Disposition
Positive pedagogical leverage: the strict first inequality in case 2 and the equal numerical outputs from distinct typed maps in cases 3–4 supply actual reader-checkable distinctions beyond the prior documentary ledger. No measured comprehension gain or new algebra theorem. No expanded ring, matrix, search, follow-on, new general method, graph-efficacy claim, Groovy transport or RH inference. Stop after this unit and exact independent review; W3 and W2 excluded, W1 eligible provided actual provenance unchanged.

Method retrieval preceded primary reading and enumeration. Pinned catalog screen of 41 definitions, with detailed scope and guard reads of lattice-index, fixed-lattice-prime-filtration, joint-liftability and operator-change candidates. None directly matches the frozen finite module coset ledger: integral rank-preserving/lattice presentation, intersection-of-images or retarded arithmetic observer problems differ. No candidate adopted; unrelated candidate evidence not re-audited under one-primary-file scope. No cartography change.

## Evidence
Exact enumeration and script at 81833a16ed7a7695cc367aee8bab3a2b8debfd10:lab/factory/work/LENLAB26-A1/W2-LENLAB26-A1-20261203-r1066-v1/ENUMERATION.json and enumerate.mjs; source manifest at same commit. Review should reconstruct all six cases independently by hand or direct enumeration, verify the guard logic and actual cosets, and challenge whether the contrast adds explanatory value.
