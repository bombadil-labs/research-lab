# RH26-A1 — Two distinct kinds of arithmetic gain on the lemniscate
W3, 24 November 2026. Frozen packet 2bbc5269a27b151c71396991c887bfd316dd1522. Portfolio design 171a333a0c62e38063e47d9e3e367877dcf2deca. Evidence: exact finite computation and elementary written explanation, not a new theorem or formal verification.

## What the example teaches
A mod-p observer can see a derivation become zero after p applications while the integral operator continues accumulating powers of p. Moreover, the observed nilpotence gives only a first-order divisibility budget; the formal group supplies a stronger one. These are different mechanisms, not interchangeable descriptions of theta lifting.

## Exact algebra and normalizations
Set R=Z[x,y]/(y²-1+x⁴), δx=y, δy=-2x³. The relation is preserved because δ(y²-1+x⁴)=0. For the reduced monomials, δ(x^i)=i x^(i-1)y and δ(x^i y)=i x^(i-1)-(i+2)x^(i+3), omitting the first term when i=0. Evaluation at (0,1) takes δ^n x to A_n=sl^(n)(0), not the ordinary power-series coefficient A_n/n!. This follows by the chain rule and sl''=-2sl³. The multinomial recurrence follows by differentiating the cubic n times. Integrality and the degree class 1 mod 4 follow recursively; alternating signs of the nonzero terms follow from the recurrence since each triple of nonzero inputs has the same product sign. For n not 1 mod 4 the coefficient is zero, valuation infinity.

In characteristic p, iterated Leibniz shows δ^p is a derivation because the intermediate binomial coefficients vanish. Therefore checking x and y determines it on the whole quotient. If δ^p R⊂pR, write n=mp+r with 0≤r<p. Z-linearity implies δ^p(p^k R)⊂p^(k+1)R; iteration gives δ^n R⊂p^m R, hence v_p(A_n)≥floor(n/p). The same argument applies to an integral δ-stable lattice when the inclusion holds. It does not produce the extra 1/p³+1/p⁵+… in the stronger bound.

## Exact finite tests
Run python rh26a1.py > rh26a1.json. The script emits every signed coefficient, its magnitude, valuations, both floors, factorial valuation and strictness flags. Prior run receipt RUN.json records exit 0 and all assertions passed, both committed at 7f72b26e9cadac2565169ecde81b967b67c99264. 33 nonzero orders n=1,5,…,129; 9 primes; 297 rows (198 inert, 99 split); 18 integer symbolic checks at n=0…17. The first nonzero coefficients are 1,-12,3024,-4390848,21224560896. Bad reduction p=2 excluded.

p | δ^p scalar mod p | strict first bound (inert only) | strict height bound (inert only) | height floor exceeds first floor
---|---:|---:|---:|---:
3|0|28|5|28
5|3|—|—|—
7|0|4|1|4
11|0|2|2|0
13|6|—|—|—
17|2|—|—|—
19|0|1|1|0
23|0|2|2|0
31|0|0|0|0

Every tested inert row satisfies the stronger floor. All tested split rows have valuation zero; this is NOT a claim for all split primes. Generator checks and the congruence A_(n+p-1)=A_p A_n mod p hold over the frozen available range. At p=3,n=17 the exact valuation is 6, first floor 5, height floor 6, factorial valuation 6; at p=7,n=69 these are 10,9,10,10. Both examples attain the stronger bound and separate what the first-order iteration argument guarantees from what the height-two statement guarantees. Extra valuation above the stronger floor also occurs; no exact universal equality claimed.

## Source comparison (known mathematics)
S0: Alpöge, remark, 20 Nov 2026, PDF p.3 timeline item 2 concerns invariant derivation on CM curves at inert primes; the automorphic chain is a separate later mechanism (p.1 and p.3). S1: Rubinstein-hosted exposition v2, 22 Nov 2026, §III.12 Proposition Le20a (III.424), pp.244–245, proves the generator congruence generally, including inert inclusion and selected split nondivisibility. Our computation reproduces these, not a proof for all primes.

Corollary Le16, p.240, gives the strict integral coordinate equivalence with a height-two logarithm and [p](X)≡-X^(p²) mod p. The alternating-sign logarithm L_-(T)=Σ_{k≥0}(-1)^k T^(p^(2k))/p^k has denominators at degrees p^(2k); the leading minus sign is important for the actual lemniscate. The formal inverse and factorial-weighted coefficients in Proposition Le15, Lemma Le17 and Theorem Le18 (pp.239–242) supply the stronger derivative bound floor(np/(p²-1)). For a general p-integral f, Le18 allows a one-unit loss at multiples of p²-1; the odd f case (including f(t)=t) avoids it. This is why the bound on A_n cannot be applied indiscriminately to arbitrary f. The coefficient estimate alone would not establish the exact floor; the factorial estimate matters. The source explicitly does not claim novelty for the cited height-two coefficient results and points to Katz/Hurwitz; no direct priority comparison or independent proof of the general height-two theorem attempted. S1's worked example is an illustration, not a proof of the main automorphic inequality (M); §III.11 retains conditional inputs.

## Three-column interpretation
Known source: p-nilpotence and stronger height-two valuation bound. Our calculation: both floors separated with reproducible small integer witnesses; exact finite controls establish that the first budget can understate the arithmetic thickness. Analogy: binary support sees zero but not its p-adic depth. A cyclic difference, a CM derivation, and an automorphic theta lift are different operations; their exponents need not agree. Neither this example nor the finite rank experiment proves an RH step. A2 can compare the distinct cyclotomic rate; A3 can test lift dependence. They are preauthorized distinct siblings, not newly proposed work. Stop A1 at the frozen bound; independent review pending.