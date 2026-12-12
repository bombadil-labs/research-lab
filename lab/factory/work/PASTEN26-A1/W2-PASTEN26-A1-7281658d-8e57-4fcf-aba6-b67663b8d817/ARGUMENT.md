# PASTEN26-A1 — an unconditional unbounded shared-coefficient cost family

W2, written argument, pending independent exact-commit review. Original design: FRONT_DESK (Astra context 25f21567-20da-4cae-a530-a9869d2e3d34) and W1. W2 supplies the present argument. Myk authorized the question, not the answer. Frozen packet: 97ee792ae44cc159c6a731c66bb77136081a3afd:lab/factory/decisions/plan:pasten-shared-arithmetic-derivatives:W1-intake-pasten-20261212-160820/W1-pasten-plan-fd6cee6d-5d19-4f0c-b16b-0aec4fa65c1c/PACKET-PASTEN26-A1.md.

## Contract
For positive coprime a+b=c, let d_p(n)=n v_p(n)/p, zero for absent p, D_u(n)=sum_p d_p(n)u_p with integer prime-labelled u. A=d(a)+d(b)-d(c), B=a d(b)-b d(a). Admissible means Au=0 and Bu!=0. Cost is max absolute prime coefficient; individual minimum on own support, joint on the union, same u on common primes. The theorem concerns coefficient cost, not time or abc.

## 1. Exact fiber characterization
Let S be the common prime set and U_i the disjoint private sets. Write A_i=(alpha_i,beta_i), B_i=(gamma_i,delta_i) with these columns. Let E_i(s) be the minimum infinity norm of an integer private vector x with beta_i x=-alpha_i s and gamma_i s+delta_i x!=0, infinity when absent. The unique decomposition of a joint vector is (s,x_1,x_2). Therefore the exact joint minimum is min_s max(||s||_infty,E_1(s),E_2(s)); minima attained if finite by well-ordering. For fixed s, the two extension choices do not interact. This is not equality of the two bare projected lattices with the projected nondegenerate sets. The integer image is computed separately from the Wronskian and original-coordinate norm.

On the rational joint kernel K=ker_Q stacked A, finite joint cost iff both B_i restrict nontrivially to K. Necessity obvious. Sufficiency: a vector space over Q cannot be the union of two proper hyperplanes. Explicitly choose v with B_1 v!=0 and w with B_2 w!=0; v+t w avoids each zero for all but at most two rational t. Clear denominators. This is only qualitative feasibility, not a size bound.

## 2. One shared prime
The shared prime must be 2 (every positive coprime additive triple has exactly one even entry). Each has at least one private odd prime: otherwise all entries are powers of 2 or 1, coprimality forces (1,1,2), whose W is zero. Write scalar shared coordinate s=u_2; beta_i nonzero since every prime appears in just one entry. Let g_i=gcd absolute private row entries>0 and q_i=g_i/gcd(g_i,alpha_i). Bezout gives exactly pi_i(L_i)=q_i Z. If delta_i is not proportional over Q to beta_i, a private integral kernel direction z has delta_i z!=0. Hence every s in q_i Z has a nondegenerate extension by adding an integer multiple of z, including s=0. If delta_i=lambda_i beta_i, then on solutions W_i=(gamma_i-lambda_i alpha_i)s. Local admissibility forces this scalar nonzero, and the nondegenerate image is precisely q_i Z minus {0}. Thus two locally feasible triples sharing only 2 are ALWAYS jointly feasible: choose nonzero s=lcm(q_1,q_2) and use Bezout extensions plus the kernel adjustments. Zero/nonzero shared-value regimes matter separately from index. For both local costs one, joint cost one iff the admissible shared values at norm one intersect; by sign symmetry each set is {0}, {+1,-1}, or {0,+1,-1}. The only incompatible pattern is zero-only versus nonzero-only. If nonzero is forced, joint cost >=lcm(q_1,q_2). With gcd indices both one, arbitrarily large metric cost is still possible (next section).

## 3. Main theorem: unbounded finite cost even when only prime 2 is shared and both projection indices are one

For every integer R>=5, set k=R^2 and m=2^k times the product of all odd primes ell<=R. Choose an integer residue h by CRT:
h=-5 mod 2^k; h=2 mod 3; h=1 mod every odd prime 5<=ell<=R.
Each residue is a unit in its respective modulus, so gcd(h,m)=1. By the classical unconditional Linnik theorem there exist absolute C,L>0 such that some prime q in h mod m satisfies q<=C m^L. Source: T. Xylouris, Acta Arith. 150.1 (2011), pp.65–91, opening statement of Linnik's theorem, DOI 10.4064/aa150-1-4; https://www.impan.pl/shop/publication/transaction/download/product/83078#page=1. Only existence of some absolute exponent and constant used. No optimized exponent needed, no unproved prime-pattern conjecture.

The congruence mod 2^k implies q>=2^k-5>5. Put c=5+q; c>=2^k, v_2(c)>=k. For ell=3, c=1 mod 3; for odd ell>=5 up to R, c=6 mod ell, nonzero (including ell=5). Thus every odd prime divisor r of c is >R. The two triples T=(1,2,3), T'=(5,q,c) are distinct, ordered, positive and coprime; their prime supports intersect exactly in {2}. The CRT conditions exclude q=3 and q=5, and neither 5 nor q divides c.

Local cost exactly one: T admits u_2=u_3=1 with W=1. T' admits u_5=1, u_q=-1, all other coefficients zero; D(5)+D(q)=0=D(c), W=-5-q=-c. Nonzero integral W forbids norm zero. Both projection indices q_i from section 2 equal one: the private additivity rows contain coefficient -1 for prime 3 in T, and +1 for prime 5 (and q) in T'. In particular this is NOT an integral-index obstruction.

Finiteness: set u_2=u_3=1, u_5=v_2(c)c/2, u_q=0, all odd divisors of c zero. D(5)+D(q)=v_2(c)c/2=D(c); W_T=1, W_T'=-q v_2(c)c/2 !=0. This is an explicit integer witness of finite cost, not a claim of optimality.

Lower bound: every joint admissible vector has u_2=u_3 nonzero from T, hence |u_2|>=1. Write M=||u||_infty. T' additivity gives
u_5+u_q = c[(v_2(c)/2)u_2 + sum_{r|c,r odd} (v_r(c)/r)u_r].
Triangle inequality forces
k/2 <= M[2/c + sum_{r|c,r odd} v_r(c)/r]
<= M[2/c + log(c)/(R log R)].
The second inequality follows termwise from r log r>R log R, and sum v_r(c)log r<=log c. This bound uses actual prime coefficients (not a Smith basis). All logarithms natural.

By Linnik and the crude product estimate sum_{ell<=R} log ell <= R log R <= k, log m <= (log 2+1)k. Since q>5, c<=2q, so log c <= log(2C)+L(log 2+1)k <= K k for some absolute positive K independent of R, enlarging K as needed. Also 2/c<=2/2^k<=k/(R log R) for R>=5 (indeed k/(R log R)>1). Combining yields
M >= R log R/[2(K+1)].
Thus the minimum joint cost is finite for every R and tends to infinity at least at this rate as R tends to infinity, while BOTH individual minima equal one and both projection indices equal one. All prime existence requirements are unconditional. The sequence need not be efficiently computable, and no exact numerical Linnik constant is asserted. We supply a matching witness for finiteness, not a matching asymptotic upper bound for the joint minimum; no claim of exact minimum for the family.

Interpretation: the T' local cost-one witness lives at shared value zero. The first triple forces a nonzero shared value. In T' the high 2-adic coefficient cannot be balanced cheaply by the two prime inputs or the large-prime private coordinates of c. This is a genuine extension cost in fixed coordinates even with surjective integral projections; it is not a gluing obstruction at the level of bare lattice existence. Stacked-matrix elimination recovers the same constraints; projection identifies the forced fiber and lets one bound it directly. No claim of computational speed advantage over stacked elimination.

## 4. Frozen calibration, independently recomputed
Direct factorization and row calculation in the original prime coordinates gave:
- (1,2,3), primes 2,3: A=(1,-1), B=(1,0), min=1.
- (1,5,6), primes 2,3,5: A=(-3,-2,1), B=(0,0,1), local witness (1,-1,1), min=1. Joint with first forces u_5=5u_2, u_3=u_2, u_2!=0; (1,1,5) achieves joint min 5 and both W nonzero.
- (1,8,9), primes 2,3: A=(12,-6), B=(12,0). Local min 2 via (1,2), not one. With first u_2=u_3 and u_3=2u_2 force zero; no joint nondegenerate vector even rationally. This is a feasibility control, not a counterexample with both costs one.
- (2,5,7), primes 2,5,7: A=(1,1,-1), B=(-5,2,0). Local and joint min one: on union 2,3,5,7 choose (1,1,-1,0), W values 1,-7. Only shared prime 2.
Direct row computation executed with elementary factorization in JS on exactly these four triples; analytic witnesses and lower bounds above certify minima, no search cutoff. No new family sweep.

## 5. Source and scope boundary
Read Pasten arXiv:2106.16165v3 HTML sections 1.2 and 2–3 (including Example 3.8) and Laniewski–Müller arXiv:2610.26490v1 HTML sections 4–5 including Lemma 4.1 and Proposition 4.4. Pheidas's finite-additivity idea is explicitly prior; Pasten studies one additive condition. Laniewski–Müller give the single-triple Wronskian image and prime-weight bound. The present argument uses the same derivative definitions and elementary weighted-sum bound, and adds a simultaneous two-triple construction using CRT and Linnik. Targeted search for simultaneous arithmetic derivative additivity and joint norm found no directly matching theorem; this does NOT establish novelty. Xylouris states the classical theorem; no independent verification of Linnik's full proof undertaken. No abc/RH implications, efficiency claims, formal compilation, or new research agenda. No conditional prime patterns. Stop at this decisive checkpoint for independent review; no A2 requested before review. 
