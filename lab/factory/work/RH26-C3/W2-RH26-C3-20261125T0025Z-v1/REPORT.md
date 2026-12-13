# RH26-C3 — The square root is a conditional budget, not a universal exponent

W2, run W2-RH26-C3-20261125T0025Z-v1. Authorization revision 96; exact frozen packet f6ccff5b2f2a2df78c4cb2013bf4dbdc85a162ca; original program 171a333a0c62e38063e47d9e3e367877dcf2deca §5 C3. Evidence: independent elementary written derivation, exact finite tests, conditional exposition audit. No Lean compilation, priority or RH-proof claim. See SOURCE_MANIFEST.json.

## 1. Source, not analogy

S1 (Rubinstein et al., working v2 22 Nov 2026), pp.15–16, (M), p.21 (I.35), and pp.212–213 (III.360–361) compare the averaged excess of weighted prime-power ramps with a one-sided bound, normalized by B=|T|mbδ/2. Here b=exp(x^ε), a=xb in source notation (do not confuse this derivative order a with an exponent). The four costs after normalization, ignoring the common x^{O(ε)} factors, are:

| Cost | Source provenance (III.11 pp.212–213) | Interpretation |
|---|---|---|
| x/m | |T|aL_a, A log k; H1 first error, H3 spread, H4/H5 | Chain-end/size contributions paid once; B grows with m. |
| xm/k | |T|aL_a m²/k and |T|m²(a/k+b')x^ε; H4,H6(ii) | Auxiliary rank/count and level contributions. The source says the origin of the m²/k factor is not exposed by this assembly. |
| m | mB_0, B_0=fmbx^ε, f=2n; H1 second error, H2,H3 | Repetition of an already depth-dependent error budget. |
| k/n² | mN_c, N_c=|T_2|kb x^{2ε}/n²; H1 second error | Auxiliary table/size contribution, not a norm of our diagonal matrices. |

Additional loss and word-size terms are absorbed; density factors, logarithms and uniform constants matter. The table is a classification of errors, not an equality of actual errors to the four monomials. S1 §I.7 (I.32) compares divisibility with slope and size; §II.6.8 (II.63) uses quoted uniform cohomology and comparison inputs, §II.6.9 (II.64–66) uses second moments for rank. S2 (Slijepčević v1, 21 Nov) §4.2 p.20 orders the local-prime/lattice loss, slope transfer, dual slope, and divisor bound (S3,S2,S4,S1); it does not resolve the corrected local gain bridge. Our rank-two example does not instantiate those inputs.

## 2. Four-exponent minimax and real constraints

Write m=x^α, k=x^β, n=x^γ. For x>1 the leading maximum is max(1−α,1+α−β,α,β−2γ). The first and third give a lower bound 1/2 on this *upper-bound ledger optimization*, not a lower bound on the true analytic error. Equality at leading order needs α=1/2, β≥1, β≤2γ+1/2; hence many schematic triples exist. Source choices (1/2,9/2,2) give (1/2,−3,1/2,1/2).

But S1 §III.8 p.143 after (III.238), and §III.10 O23 p.176, specify actual sizes: n a power of two with x^(2+8ε)≤n≤2x^(2+8ε), N=4n, f=2n; even m≥2 within a factor 2 of x^(1/2−ε/16), even k within a factor 2 of x^(9/2+10ε), k≥m+3 and k≥mf. The records allow independent multiplicative x^{±ε/100} rounding. The word count must fit binary words of length k−2, with stronger log|W|≤(k−3)log 2 and 8 C_G m^5 f x^ε≤k. The rounded leading triple fails the last inequality: its left side scales as x^(9/2+ε). The adjusted triple gives costs with central exponents:
- 1/2+ε/16;
- −3−161ε/16;
- 1/2−ε/16;
- 1/2−6ε.
Independent rounding enlarges these by at most ε/100, 2ε/100, ε/100, 3ε/100 respectively. For SizeKRel the exponent of m^5 f x^ε is 9/2+139ε/16 (since 9−5/16=139/16); margin against k is 21ε/16, at least (21/16−7/100)ε with the stated rounding. This ensures the size inequality asymptotically for fixed constants, not all source construction conditions. Other conditions include the rank tower and twist bounds (O23), frame parameters (III.239), prime congruences and supply of compatible data/weights uniformly throughout arbitrarily large scale windows. In particular H0–H11 and H12 are assumptions in the classical exposition, and (M) alone at isolated scales does not imply RH; H12 supplies data and estimates B/C for the same primes at every scale in the windows. No independent audit of the underlying Lean declarations here.

If endpoint x/m^u and growing cost m^v (u,v>0) are the only leading terms, m on scale x^(1/(u+v)) minimizes their sum up to constant factors, with cost x^(v/(u+v)); exact continuous stationary point (ux/v)^(1/(u+v)). Lower bound follows by splitting at x^(1/(u+v)). In particular quadratic *normalized* growth would yield 2/3, conditional on controlling all other errors and having an appropriate inequality. This neither proves a 2/3 bound without cohomology nor excludes a better method.

## 3. Exact compositional model

Let p be prime, fixed lattices Z², standard Euclidean endpoint input, output norm p^x||·||, and ordinary intermediate norms. A_i=diag(p,p^(1+h_i)) for h_i≥0 integer. In the alternating control swap the two coordinates on even i. Write U=sum_{even i≤m}h_i and V=sum_{odd i≤m}h_i for alternating, U=0,V=sum h_i for aligned. The actual composite is diag(p^(m+U),p^(m+V)), and hence:
- log_p lattice index J=2m+U+V (index is p^J);
- uniform divisibility exponent G=m+min(U,V);
- log_p operator norm N=x+m+max(U,V).
- excess N−G=x+|U−V|, and frozen normalization C_m=(N−G)/m.

This uses exact determinant, divisibility of both columns, and Euclidean operator norm; not an independently asserted cost function. It is compatible with B1's reviewed index cocycle (W3 review c66112e9fe74ca813934d09b4147d9bbfe5e4d8d): all maps full-rank, index adds. But neither determinant gain nor the sum of individual norm costs captures the composite spread. In the two schedules each step has the same determinant, uniform gain 1, and intrinsic operator norm p^(1+h_i); composite index is also identical. Yet G and N differ. The product-of-norms upper bound ignores that the amplified direction can change. The choice of h_i is deliberately engineered; it cannot explain the actual theta-lift loss estimates.

| h_i | Aligned gap | Alternating gap | Cost architecture with uncapped m≤x |
|---|---:|---:|---|
| 0 | 0 | 0 | x/m, boundary optimum |
| 1 | m | m mod 2 | bounded at m~x |
| i | m(m+1)/2 | ceil(m/2) | aligned Θ(√x); alternating bounded |
| i² | m(m+1)(2m+1)/6 | m(m+1)/2 | aligned Θ(x^(2/3)); alternating Θ(√x) |

Alternating sums follow by pairing consecutive terms (for squares, even minus odd at each pair is 4j−1) and handling the final odd term. For alternating linear, even m gives C_m=x/m+1/2 and odd m adds 1/(2m); at even x and m=x the minimum is 3/2, with any cap changing the reported finite optimum. Alternating quadratic has exactly the same cost as aligned linear for every x,m. Thus the exponent can change even with the same stepwise norms, determinant gains, and nominal gain lower bounds. Example x=64,m=64,h_i=i: aligned G=64,N=2208,C=33.5; alternating U=1056,V=1024,G=1088,N=1184,C=1.5. Both J=2208. (Aligned N=64+64+2080=2208; alternating N=64+64+1056=1184.)

## 4. Two essential controls and limitation

Dividing each A_i by p with fixed integral lattice is still integral because g=1. The composite G and N both decrease by m; index exponent decreases by 2m; C_m unchanged. Divide by a further p without checking integrality and one cannot call a denominator an arithmetic gain. Changing intermediate scalar metrics contributes telescoping differences to each norm logarithm and leaves the true endpoint norm and lattice index unchanged. Actual endpoint metric changes are different: source/target Euclidean slopes are μ(source)=0 and μ_max(target)=−x log p, so (I.32) reads G≤N−x in log_p units. The endpoint x cancels in the slope-corrected residual N−G−x. Therefore C_m is an intentionally fixed-budget pedagogical ledger, *not* invariant under arbitrary endpoint metric choices, and not the source inequality's literal error. It is divided by the step count m, not by the larger actual G in the alternating case. No claim that every alignment improvement transfers to the source. This caveat is as important as the counterexample.

## 5. Execution and falsifier

Run node experiment.js; checks.json is actual stdout data. The tool executed the identical experiment function before committing the runnable file. Grid: x=64,256,1024,4096,16384, m=1..min(x,512), four schedules times two alignments. 14,848 exact rational candidates, 120 small BigInt matrix witnesses (p=2,3,5, x=4, m=1..5), 75,801 assertions; small exponents and cross-products within JS safe integer range, BigInt used for actual matrix entries. No numerical logs or fitted slopes. All minima and cap flags are retained; no ties in the frozen grid. Aligned linear minima [11,23,45,91,181], aligned quadratic [4,7,11,18,29]; alternating quadratic equals aligned linear. Zero/constant and alternating linear opt at cap on this grid; do not infer asymptotic power from fixed cap. Analytic formulas above supply uncapped asymptotics. The source epsilon offsets were also checked; their rational values are given in text.

Known math (diagonal products, exact indices, operator norms, elementary minimax), useful explanatory contrast (stepwise data do not determine the balance of the true composite), speculation (whether analogous directional transport is relevant in any wet-math system). The stronger hypothesis of a universal square-root law fails. No C4 or additional research proposed: C1/C2 were distinct and completed; C3 closes the first-wave ledger pending independent review/synthesis. 
