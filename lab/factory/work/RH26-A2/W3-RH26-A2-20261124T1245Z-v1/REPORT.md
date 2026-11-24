# RH26-A2 — Cyclotomic ruler: what support forgets
W3 • 24 November 2026 • frozen A2, not a new agenda. Execution evidence committed at 3a4ee791ce5ac18946a994016713dcbde5f42dd6; checkpoint accepted at revision 132. Independent review outstanding.

## Question, design, falsifier
For the integer cyclic shift T on Z^N, D=T-I, can arithmetic multiplicity increase after the observable mod-p rank stabilizes, and is the gain explained by ordinary cyclotomic algebra? The frozen domain is p=2,3,5, N=2,3,4,5,6,8,9,10,12,16,25, 1<=m<=min(24,2N). We compare rational rank, mod-p rank, minimum entry valuation, all nonzero Smith invariants, saturation-index valuation and kernel counts mod p^r, r=1..4, with generator, non-generator, normalization, and coarse-step controls. If cyclotomic structure explains the effect, explicitly reject novelty; do not equate this with the source's height-two mechanism. No hypothesis about RH or a universal wet invariant is being tested.

## Exact elementary derivation (known group-ring/module algebra)
Let R=Z[t]/(t^N-1), y=t-1, and I=yR=ker(augmentation:R→Z). The equality follows by dividing a polynomial of coefficient sum zero by t-1. I is a saturated rank N-1 lattice, and D is injective on I over Q. Over C its eigenvalues there are zeta_N^j-1, j=1..N-1. The product has absolute value N (evaluate (t^N-1)/(t-1) at t=1). Consequently the image J_m=y^m R=D^{m-1}I has saturation I and
    [I:J_m]=N^(m-1),   v_p([I:J_m])=(m-1)v_p(N).
This also proves there are no Smith primes other than divisors of N. The total valuation is exact for every m>=1; it is not the minimum valuation. For Smith nonzero factors d_i, e_i=v_p(d_i), rank_Fp is count(e_i=0), uniform entry valuation is min e_i, and log_p |ker(D^m mod p^r)|=r+sum_i min(e_i,r), since there is exactly one zero factor. Dividing by p^min(e_i) subtracts that valuation from every nonzero factor; the normalized rank counts e_i equal to the minimum. The p-adic image lattice is not unchanged by this rescaling.

Write N=p^k u with p not dividing u. Over F_p, t^N-1=(t^u-1)^(p^k); the factor t-1 has multiplicity p^k and all other factors are coprime to t-1. Thus multiplication by y^m has rank N-min(m,p^k); for p coprime to N it is always N-1. Its rank stabilizes independently of the index, which can continue increasing indefinitely. If u>1 the invertible components force min entry valuation zero at every m. If N=p^k the entire mod-p operator becomes zero at m=p^k, although rational rank stays N-1.

A second presentation gives exact Smith torsion independent of the circulant matrix: I/J_m is isomorphic to Z[y]/(g_N(y), y^(m-1)), with g_N(y)=((1+y)^N-1)/y. This follows by identifying I with R/(g_N) via multiplication by y; quotient by y^(m-1) then yields the stated presentation. In the truncated basis 1,y,...,y^(m-2), multiplication by g_N is triangular with entries binom(N,i-j+1) for i>=j, diagonal N. Its determinant N^(m-1) agrees with the image index; nontrivial local Smith factors agree with the original matrix, padding unit factors as appropriate. For m=1 this is the zero module.

For N=p, (1+y)^p=1 gives y^p=-p y U(y), U(0)=1, U(y)=sum_{j=1}^{p-1}(binom(p,j)/p)y^(j-1). Over Z_p, U is invertible because y mod p is nilpotent. On I, y^(p-1)=-p U(y); hence every block of p-1 further powers scales J_m by p up to a lattice automorphism. For m=1+q(p-1)+s, 0<=s<p-1, the nonzero valuations are q repeated p-1-s times and q+1 repeated s times: for base s+1, their sum is s and exactly s are positive by the mod-p rank formula. In particular N=2 gives D^m=(-2)^(m-1)D exactly.

For general N, over Q_p the cyclotomic pieces with primitive p^j-root eigenvalues have v_p(zeta_{p^j}-1)=1/phi(p^j); those with nontrivial prime-to-p root part are units. This is the standard Eisenstein property of Phi_{p^j}(1+y), with degree phi(p^j), and reduction of the prime-to-p part. These are directional spectral rates, not term-by-term exact Smith exponents in the original lattice. Over a finite splitting extension one can compare the integral augmentation lattice to the eigenbasis lattice by fixed inclusions pi^C M⊂I_ext⊂pi^-C M; multiplication by y^m preserves the comparison and differences in elementary-divisor valuations are bounded independently of m (via the inclusions or minors). Thus the slopes of the sorted nonzero valuations are those eigenvalue valuations, up to bounded errors and the fixed one-step shift m-1 from D(R)=I. Exact finite offsets require the integral presentation above, not an assertion of integral diagonalization. For N=p^k, slopes 1/phi(p^j) occur phi(p^j) times, summing to k; for N=p^k u the other N-p^k slopes are zero. For N=8 the rates are 1/4 four times, 1/2 twice, and 1 once; not a single uniform rate.

## Reproducible finite evidence
Run Node.js with no dependencies: node experiment.js > checks.json. BigInt coefficients are updated by cyclic difference, expanded as a circulant matrix, then local elimination over Z/p^(L+1), where L=(m-1)v_p(N) is the already-proved total torsion length. Minimum-valuation pivot, unit inverse, and row elimination preserve Smith data; rank N-1 and total L ensure no nonzero factor is invisible at the chosen precision. The triangular presentation supplies a separate matrix for the same torsion, not an independent algorithm; direct kernel enumerations are a second algorithm on tiny matrices. Sorted local factors reconstruct integer factors because N in the frozen list has no prime divisor outside 2,3,5. This is exact finite arithmetic, not a Lean proof.
The checkpointed execution receipt records 498 local cases, 498 triangular agreement checks, 498 rank checks, 498 normalization checks, 1776 generator relabeling checks, 32 binomial comparisons, 60 direct tiny kernel enumerations (N<=3, r<=2), 20 primitive-entry checks. No brute force on large rings. No failed assertion in the saved run.

| N,p,m | rank mod p | min e | nonzero valuations | index valuation |
|---|---:|---:|---|---:|
|6,2,2|4|0|0,0,0,0,1|1|
|6,2,8|4|0|0,0,0,0,7|7|
|6,2,12|4|0|0,0,0,0,11|11|
|8,2,8|0|1|1,1,1,1,4,4,9|21|
|8,2,16|0|3|3,3,3,3,8,8,17|45|
|5,5,5|0|1|1,1,1,1|4|
|5,5,9|0|2|2,2,2,2|8|

The two N=8 rows have identical mod-2 rank, but very different kernels at depth 4: log_2 sizes 20 and 28. Normalization at m=8 yields rank 4 mod 2, not the rational rank 7. At N=6 uniform divisibility is always zero but transported index keeps increasing: a concrete falsifier of treating uniform divisibility as total gain. For p coprime to N all e_i=0, even as integer index grows at other primes.

For gcd(a,N)=1 the permutation T^a is conjugate to T; exact Smith data are invariant under that change of generator. For d=gcd(a,N)>1 there are d cycles of length N/d, so the operator is a block sum and rank N-d, not N-1. Binomial identity gives D^p ≡ T^p-I mod p, but the latter can lose rational rank whenever p|N. In particular N=p gives coarse difference zero over Z while D^p has nonzero rank p-1 and minimum valuation 1; reducing mod p makes them indistinguishable. Non-generator and normalization controls prevent a mere change of coordinates from being called new arithmetic.

## Source comparison and limits
Read Alpöge, remark.pdf (20 Nov 2026), printed p.3, timeline item 2 and opening discussion: invariant derivation on a CM curve at inert p and repeated theta lifting are different stages of the discovery. Read Rubinstein et al., working draft v2, 22 Nov 2026, printed pp.8,11,89,241–242: §I.3 (I.9), §I.4.1 (I.15), §III.5 (III.85–86) and hypothesis B, §III.12 Theorem Le18 (III.419–420). For the odd lemniscate sine the bound is floor(np/(p²−1)); for general integral formal series the exceptional multiple of p²−1 permits a loss of one. The mechanism combines factorial valuation with denominator control from the height-two logarithm, with linear rate 1/(p−1)−1/(p²−1)=p/(p²−1). The conditional multivariate theta-kernel integrality input is not established by our toy; the source itself warns the simplest Gaussian theta example lacks the full divisibility. No audit of Lean declarations or formal verification performed here.

| Known source / standard mathematics | Exact A2 demonstration | Analogy boundary |
|---|---|---|
| height-two source exponent p/(p²−1) | primitive p-cycle exponent 1/(p−1) on nonconstant directions | mismatch: different height/ramification and different operation, not a proof-equivalent derivative |
| integral lattice and arithmetic gain | [I:J_m]=N^(m−1); rank formula and kernel spectrum | no theta norm, denominator, rank-spread or global prime estimates |
| repeated lift as multiplicity intuition | coarse step vs repeated fine difference coincide only modulo p, not over Z | no identification of a theta lift with a cyclic shift or Wet Math D |

**Conclusion:** known cyclotomic/module structure fully explains this finite effect; no novel theorem claimed. Its explanatory leverage is the sharp separation of support, uniform divisibility, and total local length (plus kernel spectrum). The A3 lift-ambiguity test is distinct and remains authorized. Stop this A2 route at frozen bound; do not stop the whole track or pre-empt independent review. A source-faithful later synthesis can combine this with reviewed A1 but cannot infer a universal invariant from it.

