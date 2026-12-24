# A paid square-divisor reduction of the retained quartic target

December 8, 2026. External preparation for PR41, awaiting lab assessment.
This note replaces the four Liouville signs in Qsmooth by a finite expansion
of four Mobius signs. The discarded contribution tends to zero at the full
required normalization. It proves no cancellation for the surviving sums.
The square-divisor identity and divisor estimates are elementary; no novelty
is claimed for them or for converting Liouville correlations to Mobius ones.

## Target and truncation

Use all definitions, boxes and fixed-parameter conventions from
[QUARTIC-SHARED-PRIMES.md](QUARTIC-SHARED-PRIMES.md). In particular,
L=log X, z=exp(L^zeta), 0<zeta<1, and G=G_U^{*,Y}(M,N) retains the original
row coefficients b_U(m)b_U(r), distinct coprime rows, shared-large-prime
exclusions, full smooth-part restriction on n, and both moving product cuts.
On a contributing box MN is comparable to X, and there are O(L) boxes.

For a positive integer k define its square-part root

    d(k)=product_p p^floor(v_p(k)/2).

For D>=2 put

    lambda_D(k)=sum_{d<=D, d^2|k} mu(k/d^2).

Exactly one term in the unrestricted sum is nonzero: k/d^2 is squarefree
precisely when d=d(k). Its Mobius sign equals lambda(k). Consequently

    lambda_D(k)=lambda(k) 1_{d(k)<=D},       |lambda_D(k)|<=1.       (1)

Let G_D denote G with each of its four Liouville factors replaced by
lambda_D, and with every other coefficient and gate unchanged. We prove

    |G-G_D| << M^2 N L^(3/2) D^(-1/2),                          (2)

uniformly over the contributing boxes, and therefore

    L^zeta X^(-2) sum_(M,N) N |G-G_D|
        << L^(zeta+5/2) D^(-1/2).                             (3)

Take D=L^8. The right side is L^(zeta-3/2)=o(1). More generally D=L^A
works for every fixed A>5+2zeta. Positive-part Lipschitz now proves that
Qsmooth is equivalent to

    L^zeta X^(-2) sum_(M,N) N max(G_D(M,N),0) -> 0.              (Qmu)

Neither Qsmooth nor Qmu is established. R is still fixed before X in the
adopted decomposition; a finite family of cutoff exponents causes no change
to this argument. This is a further reduction of the quartic target, not
a claim about truncating the original coefficient B_U.

## Paying the tail with the actual product multiplicities

For T>=1, an integer with d(k)>D is divisible by some d^2 with d>D. Hence

    #{k<=T : d(k)>D}
        <= sum_{d>D} floor(T/d^2) << T/D.                       (4)

The floor is zero beyond sqrt(T). There is no per-divisor endpoint error:
we count integers k in an initial interval, rather than points in each
short affine progression.

For a in {1,2}, consider pairs (m,n) with X<mn<=2X and d(mn+a)>D.
Writing t=mn, each t has at most tau(t) such pairs, even before imposing
the box, roughness, smoothness or other restrictions. Cauchy gives

    #bad pairs
      <= (#{X<t<=2X : d(t+a)>D})^(1/2)
         (sum_{t<=2X} tau(t)^2)^(1/2)
      << X L^(3/2) D^(-1/2).                                 (5)

Here (4) is applied with T=2X+2. For completeness, tau(t)^2<=d_4(t):
on a prime power this says (e+1)^2<=binomial(e+3,3), whose difference
is e(e-1)(e+1)/6. Also

    sum_{t<=T} d_4(t)
       <= T (sum_{j<=T} 1/j)^3 << T (1+log T)^3.

Thus no pointwise X^epsilon divisor loss enters (5).

By (1), the difference between the two products of four signs is zero
unless at least one affine value has d(k)>D; when nonzero its magnitude
is one. For mn+1 or mn+2, multiply (5) by the at most M choices of r.
For rn+1 or rn+2, interchange m and r. A union bound, |b_U|<=1 and
discarding the other gates give O(M X L^(3/2)/sqrt(D)). Since MN is
comparable to X, this proves (2). Multiplying by N, dividing by X^2,
and summing the O(L) original boxes proves (3). In particular the error
already includes the full box count and the L^zeta coefficient-energy cost.

## Exact Mobius sums on progressions

Expand the four lambda_D factors with the ordered affine values

    ell_1(n)=mn+1,  ell_2(n)=mn+2,
    ell_3(n)=rn+1,  ell_4(n)=rn+2.

For fixed rows and integers d_1,...,d_4<=D, impose d_i^2|ell_i(n).
With D=L^8 we have D<z eventually. Nonzero row coefficients require both
rows to be z-rough, so every d_i is coprime to the relevant row slope.
Each divisibility condition therefore specifies one residue class for n.
The four conditions are either incompatible or give one class n_0 modulo

    Q=lcm(d_1^2,d_2^2,d_3^2,d_4^2) <= D^8=L^64.              (6)

Choose 0<=n_0<Q and write n=n_0+Qt. In the compatible case the product
is exactly

    product_(i=1)^4 mu(A_i t+B_i),
    A_i=a_i Q/d_i^2,       B_i=(a_i n_0+c_i)/d_i^2,           (7)

where (a_i,c_i) are (m,1),(m,2),(r,1),(r,2). These are integers. The
t-interval is the exact image of J_X(m,r;N). Keep the restrictions on
s_z(n_0+Qt), shared large primes of the ORIGINAL ell_i(n_0+Qt), and the
original row coefficients. Summing (7) over the compatible d-tuples,
rows and allowed t is G_D exactly.

The forms in (7) are pairwise nonproportional: their determinants are
Q(a_i c_j-a_j c_i)/(d_i^2 d_j^2), and the original determinants are nonzero
for distinct rows in the same half-open dyadic block. The forms need not
be primitive. Their slopes and intercepts are O(M D^8), and grow with X.
Divisibility by small primes, including the unavoidable overlaps at 2,
has not been discarded or declared independent.

At any individual (m,r,n), at most one d-tuple gives a nonzero product
of Mobius factors, by (1). Thus the expansion itself has no multiplicity
loss. Applying a separate estimate to each tuple is a different matter:
there are at most floor(D)^4 tuples and their errors must be summed.

## The progression masses have a bounded total

A bound normalized by progression length need not lose a factor D^4.
Indeed, with Q as in (6),

    sum_(d_1,...,d_4>=1) 1/Q
      = product_p (1+sum_(e>=1) ((e+1)^4-e^4)/p^(2e)) < infinity. (8)

The numerator counts the four prime exponents whose maximum is e. The
inner sum is O(p^(-2)), uniformly in p, so the Euler product converges.
All terms are nonnegative, justifying the factorization by finite products
and monotone limits. Restricting d_i<=D or to compatible classes only
decreases this mass. Thus sum N/Q=O(N), with a constant independent of D.
The O(1) endpoint term per progression sums to at most O(D^4).

For example, suppose a new theorem supplied, uniformly in all retained
rows and compatible tuples, an absolute bound

    |sum_(allowed t) product_i mu(A_i t+B_i)|
         <= epsilon(X) N/Q + C,                               (9)

with the actual masks retained and C fixed independently of X, rows and
tuples. Applying (8), summing the at most M^2 rows and the original boxes,
and using N>sqrt(U)/2 would give

    L^zeta X^(-2) sum N |G_D|
       << L^(1+zeta) (epsilon(X)+C D^4 U^(-1/2)).              (10)

For fixed theta>0 and D=L^8, the second term vanishes. The first vanishes
if epsilon(X)L^(1+zeta)->0. This is only a sufficient interface: (9) is
UNPROVED and is stronger than the signed aggregate Qmu. Formula (8) pays
the progression masses, not their cancellation. A bound with a uniform
unnormalized error per tuple must instead pay that error D^4 times.

## What this changes, and what it does not

The missing input can now be sought as a uniform estimate for the exact
four-Mobius family (7), aggregated with its row weights and all retained
masks. The square-divisor parameters and progression moduli are at most
powers of log X. This arithmetic identity avoids substituting an unrelated
quadratic character for Liouville; it supplies no character realization.

A theorem for a fixed set of four affine forms is insufficient here:
the row slopes grow, the progression changes, and the allowed set has
arithmetic masks. A two-point theorem does not bound the four-factor
product. Taking absolute values or separate error bounds inside the
d-tuple/row expansion requires a fresh summed estimate; (3) only pays the
discarded square-part tail. No RH assumption, new cancellation exponent,
formal compilation or numerical experiment is part of this deduction.

Requested lab check: equations (1)--(8), the conditional implication
(9)--(10), the Qsmooth/Qmu equivalence, and
the stated coefficient and mask requirements for any proposed next theorem.
The next research task is a source-matched cancellation estimate for that
family; repeating the square-divisor truncation is not further progress.

Attribution: source session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`.
The parent target and adopted decomposition retain their existing attribution,
including Pouly's coefficient construction. `/root` proposed the square-divisor
test and assembled this note. `/root` and `/root/square_divisor_bridge` derived
the single-nonzero-term identity and divisor-moment argument; the latter
removed an unnecessary endpoint term, checked the progression conversion,
and derived the convergent progression-mass sum (8).
Both are preparation contributors, not independent lab reviewers.
