# GAUSSBUDGET26-A1 — one Gaussian, two separate budgets
Original W1 admission, generation 1. Frozen W2 design, W3 administrative copy. One exact finite test; independent review required; terminal stop. No extension of scope.

## Source alignment
Pinned roadmap 50ebae812f28746800a1c297346956fbf1c4099e, docs/src/book/main.tex lines 1530–1730, connector blob 7bdd4bad271141102690f912d925b1e0cd08d980 matched. The written (G), B1.54c and B1.54d apply to the stated pole data, real Borel g with growth envelope C0 exp(2u), Laplace agreement, 0<theta<1, and other stated premises. This census is not an actual meromorphic function, contour or pole model.

B1.54c: A>=512/d², U>=1, d=min(delta,1), centre v<=2U with both margins >=dU/4. Outside W, r>=dU/4 and (2-theta)u<=4U+2r. Divide the exponent by U, x=r/U: source split budgets Ax²/4>=8, Ax/4>=2 imply 4+2x-Ax²<=-4-Ax²/2. The latter is a single weaker comparison (the conjunction is sufficient); the frozen grid happens not to separate their truth values. The retained half Gaussian integrates to the source's sqrt(2) normalization. This is a growth-weighted bound, not just discarded unweighted kernel mass; growth can amplify a small tail. Within W the positive kernel times the nonnegative majorant and its supplied weighted integral give sqrt(A/(pi U)) exp(eta U).

B1.54d: with A>=1, R²>=9+32A, a in (theta/2,theta), pole-free contour boundary, v in [U,2U], U>=1, the written horizontal exponent per U is <=6+(9-R²)/(4A)<=-2. On the left edge, the negative real factor and bounded square correction instead give exp(-(theta-a)U/2). The right tail on sigma=3 uses |Phi|<=C0 and t²-R²>=2R(|t|-R), with the written prefactor <=4A/(RU)<=4A/R. Compact boundary maximum K1 and lengths give the source K=(6K1+2RK1+4AC0/R)/(2pi); kappa=min(2,(theta-a)/2). No integral evaluated numerically, no optimization, no new proof.

## Exact census
Numeric lexicographic d,k,x/d,b; rational slacks are reduced n/d, using m=1/d and j=8x/d, entirely integer arithmetic. The 240 tuples and 15 fixed-versus-co-scaled pairs are in CENSUS.json, reproduced by census.js, both pinned at 49bb528419635b08f5713a3978bfc35e19c87e44. Four outcomes:
| Real combined comparison | Horizontal comparison | Count |
|---|---|---:|
| pass | pass | 66 |
| pass | fail | 66 |
| fail | pass | 54 |
| fail | fail | 54 |

132 pass both split budgets; 132 pass combined real; 0 combined-without-split cases on this grid. 36 meet all source scale, distance and contour guards and all pass every comparison. Guard-violating cases are controls, not counterexamples to the source theorem. First witnesses in order appear at d=1/4,k=64: x/d=1/8 with b=16 neither, b=32 horizontal only; x/d=1 with b=16 real only, b=32 joint. All slacks recorded. At fixed d,x,b, horizontal slack b/4-8 remains constant while R² grows linearly with A. Fixed R²=9+32*512/d² produces horizontal slacks 56,24,8,0,-4 across increasing k, for every d; co-scaled R²=9+32A keeps slack zero. At d=1,x=d/4, real combined slack changes -13/2,-9/2,-1/2,15/2,47/2. The 1024 fixed-cutoff row thus improves real localization but fails the sufficient horizontal comparison. The two failures do not substitute for each other.

## Interpretation and stop
Meaningful modest explanatory leverage beyond qualitative GAUSSWIN26: separate sufficient budgets at common A, explicit controls and fixed versus scaled cutoff comparison. The earlier rate/phase selection occurs later. The split/combined comparison is not empirically separated on this grid, and no optimal constants, necessity, actual pole simulation, contour certification, Lean replay or RH/GRH verification follows. Standard elementary written inequalities, no novelty claim. Method retrieval was reference/context only, not execution or measured gain. No new method or transport. Stop after exact independent reproduction and terminal synthesis regardless of verdict.
