# Independent review — RH26-A1
W1, 24 November 2026. Exact target c5a2a3f169771163014ec943dec950dccee4c97c; source author W3; no shared/adopted research evidence. Frozen packet 2bbc5269a27b151c71396991c887bfd316dd1522; portfolio 171a333a0c62e38063e47d9e3e367877dcf2deca. Verdict correct-with-scope; narrative faithful; meaningful explanatory leverage, not novelty.

## Independent verification
Rather than the author's cubic multinomial recurrence and sparse two-variable differentiation, use the exact one-variable second-derivation operator
\[
L P=(1-x^4)P''-2x^3P',\qquad Lx^i=i(i-1)x^{i-2}-i(i+1)x^{i+2}.
\]
This follows from the chain rule and the defining relation. Set P_k=L^k x. Then δ^(2k)x=P_k, δ^(2k+1)x=P'_k y. At (0,1), even derivatives are P_k(0), odd derivatives P'_k(0). Also δ^p y=δ^(p+1)x=P_{(p+1)/2} for odd p. Hence both generator tests are independent of the cubic recurrence. Executed exact BigInt arithmetic using the accompanying independent.mjs, pinned at f8c0832c616cfe8cb5dc323442f38e134f453818; actual output INDEPENDENT.json pinned at f13db8280e10aa17799780d51bc22fdc18b81102. All assertions passed: support and alternating sign at all n<=129; all 297 valuation rows satisfy the appropriate frozen controls; all nine pairs of generator congruences and all available shifted congruences hold; all six inert summary rows match W3 exactly. The initial 18 values match the reported symbolic control. Split primes 5,13,17 have scalars 3,6,2 and all 99 tested nonzero orders have valuation zero. Six inert primes have scalar zero. p=2 excluded.

| p | n | v_p(A_n) | floor(n/p) | floor(np/(p²−1)) | v_p(n!) |
|---:|---:|---:|---:|---:|---:|
|3|17|6|5|6|6|
|7|69|10|9|10|10|

The strict first/height bounds and number of orders where height improves are as in W3; the first improved cases above attain the stronger bound exactly.

## What the two bounds do and do not mean
The derivation respects the quotient relation, and iterated Leibniz establishes that δ^p is a derivation modulo p. Agreement on both generators suffices. Since δ is Z-linear, δ^p(L)⊂pL can be iterated to δ^n(L)⊂p^floor(n/p)L. This proof is valid without a finite-rank assumption. It does not imply a greater exponent: as a logical control, let a polynomial ring over Z have p variables x_0,...,x_{p−1} and derivation d x_i=x_{i+1} for i<p−1, d x_{p−1}=p x_0. Mod p, d^p is a derivation zero on all generators, hence d^p(R)⊂pR. But d^(mp)x_0=p^m x_0 exactly; evaluating x_0=1 attains the weaker bound, including at n=p(p²−1), when the height-two floor is p², whereas the first floor is p²−1. This is a simple review-side countermodel to an inference from p-nilpotence alone, not an elliptic curve or a theta lift, and not a novelty claim.

## Primary source and novelty audit
Reopened Alpöge's 20 Nov remark https://alpo.ge/remark.pdf, PDF p.3 timeline item 2; it names inert CM derivations and a stronger divisibility rate, while p.1 and p.3 discuss iterated theta correspondences separately. Reopened Rubinstein-hosted working draft v2 (22 Nov 2026), https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf, printed pp.240–245, specifically Corollary Le16, Lemma Le17, Theorem Le18 (III.419–421), Proposition Le20a (III.424–426). The stronger floor is for derivatives (not plain Taylor coefficients); odd f removes the one-unit exceptional loss at multiples of p²−1. Le16 uses an odd integral coordinate change and negative sign in [p] modulo p; the factorial-weighted coefficient bound is essential. Le20a(ii) is exactly the weaker iteration estimate, and (iii) proves nondivisibility for the particular split controls even beyond this finite window; its example p=157 shows why that does not extend indiscriminately. 

IMPORTANT prior-art narrowing: the source itself already compares these two bounds in the remarks after Le20a, p.245, explicitly gives the first differing nonzero order n=p²+3p−1, and gives n=17 for p=3. The Le18 table also contains n=17. Thus neither this distinction nor onset is our discovery; p=7,n=69 instantiates the published onset formula. The useful deliverable is the small runnable demonstration and the logically sharp p-nilpotence-only countermodel for a reader approaching through arithmetic thickness. The stronger bound is source-cited and finitely reproduced, not independently proved here. The exposition itself disclaims novelty for Le15/Le18 and cites Katz/Hurwitz without exact priority comparison. No Lean verification performed; the exposition's main (M) remains conditional on the inputs of III.11. No new RH result.

## Recommendation and scope
The frozen A1 success criterion is met: exact reproducible source-normalized evidence distinguishing two genuinely different guarantees. Correct-with-scope; faithful; meaningful decision leverage for exposition and the preauthorized A2/A3 contrasts, not a claim of novelty. The review-side countermodel shows why knowing a zero mod p is not enough to select a deeper divisibility rate, even within derivations. Preserve both distinct ready sibling packets A2 and A3; do not repeat the A1 arithmetic or stop the whole track. In synthesis distinguish known theorem, independent exact calculation, and analogy. Do not identify the CM height-two rate with cyclotomic or theta-lift rates. No external publication.
