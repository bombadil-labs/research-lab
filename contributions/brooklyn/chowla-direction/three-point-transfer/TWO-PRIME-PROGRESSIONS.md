# Two-prime comparison on the progressions needed for descent

Under Dirichlet GRH, the actual two-supply product indicator and its
intermediate sieve model have the same progression sums up to an absolute
error O(H exp(-c B^(1/3))). This is uniform on every subinterval of the
original retained bin and for q<=exp((log L)^C), with C fixed. It closes
the larger-modulus arithmetic gate left by the
[same-phase selection statement](TWO-PRIME-SELECTION.md). It does not by
itself prove product U3 uniformity, Liouville cancellation or Chowla.

This is a written deduction from a classical GRH prime estimate and
elementary truncated inclusion-exclusion. No novelty is claimed. The sieve
calculation below is unconditional; only the actual prime count uses GRH.

## Objects, quantifiers and claim

Use the fixed-J order of limits in [PARAMETERS.md](PARAMETERS.md#fixed-count-order-of-limits)
and the [shape-retained full bins](TWO-PRIME-MODEL.md#shape-cut-with-a-controlled-mass-cost).
Fix J>=2, W, tau>0, w>=5, 0<theta<.1 and C>0. In this note J is the
supply count; a subinterval is called K. Let L tend to infinity and set

```text
B=L^.995, eta=exp(-J), Y_k=B exp(6Wk),
P_k={primes p : p=1 mod5, Y_(k-1)<=log p<Y_k},
f_k(u)=1_[Y_(k-1),Y_k)(u)/u,
rho(t)=(f_i*f_j)(log t)/16,              i<j,
A(n)=1_{n=rp, r in P_i, p in P_j},
z=exp(B^theta), P_z=product_(ell prime, ell<=z) ell,
C_z=P_z/phi(P_z), b_z(n)=4 C_z 1_{n=1 mod5}1_{gcd(n,P_z)=1}.
```

Define b_w by the same sieve formula with cutoff w. The supplies are
disjoint, so A is an indicator and the factor labels
are unique. There is no symmetry factor 1/2. The original bin is
I=(X,X+H], with H comparable to eta*X, H<=X and log X comparable to B
with constants depending on J,W. Here X is the product scale, not the
much larger origin cutoff. Endpoint conventions inherited from half-open
source bins change the estimates below only by the stated absolute errors.

Keep the original exact masses and normalization:

```text
m=sum_(n in I) A(n)/n,
m0=sum_(n in I) rho(n)b_w(n)/n,
kappa=m/m0,  D(n)=A(n)-kappa*rho(n)b_z(n).
```

The denominator m0 belongs to the FIXED w-model, not to a new model or a
selected subinterval. From the shape-cut result, for sufficiently large L,

```text
m0 >= c*tau*eta/B,
|kappa-1| << B exp(-c0 sqrt(B)),
sup_I rho + TV_I(rho) << 1/B.                           (1)
```

For every integer q<=exp((log L)^C), residue a mod q and real subinterval
K of I, we claim

```text
|sum_(n in K, n=a mod q) D(n)|
 <= C0 H exp(-c B^(1/3)).                               (2)
```

Constants and the starting threshold may depend on the fixed parameters
above. In particular this is not a result uniform in growing J. There is
no lower bound on the length or population of K. Error is measured against
the ORIGINAL H, not the possibly tiny selected progression. For any other
fixed C'>0, the right side is eventually smaller than
H exp(-(log L)^C'), since B^(1/3)=L^(.995/3).

## Residue classes and the common main term

Put Q=lcm(5,q). Eventually Q<exp(B) and every prime divisor of Q is at
most z. A class a mod q meets the support in exactly one reduced class
c mod Q with c=1 mod5 if and only if

```text
gcd(a,q)=1 and a=1 mod gcd(5,q).                         (3)
```

If (3) fails, both A and b_z vanish on the class. For A, every prime
factor is greater than Q; for b_z, a nonunit class has a sieving prime
dividing every member. Incompatible mod-5 classes vanish directly.
For a compatible class define alpha_q(a)=4/phi(Q); otherwise define it
to be zero. Thus alpha_q(a)=1/phi(q) when 5 does not divide q and a is
reduced, or 4/phi(q) when 5 divides q and a is reduced and 1 mod5.
Prime powers in q cause no additional factor.

We compare both terms before normalization with

```text
alpha_q(a) integral_K rho(t) dt.                         (4)
```

## The actual prime product

The input is Montgomery and Vaughan, *Multiplicative Number Theory I*,
[Chapter 13, Theorem 13.7 and Corollary 13.8, pp.425-426](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/17.0_pp_419_451_Conditional_estimates.pdf#page=7).
Under GRH for the Dirichlet L-functions modulo Q, their character estimate
and orthogonality give, uniformly for reduced c and x>=2,

```text
theta(x;Q,c)=x/phi(Q)+O(sqrt(x) log(x) log(Qx)).           (5)
```

The source handles imprimitive characters by induction from their primitive
characters, and treats the principal character separately. Its range does
not impose x>=exp(Q). We use Dirichlet GRH explicitly; RH for zeta alone
is not this hypothesis. The theorem statements and their local proofs
were inspected; their full transitive proof dependencies were not audited.

For B<=u<v within either actual supply band, partial summation with
1/(x log x) yields

```text
sum_(u<=log p<v, p=c mod Q) 1/p
 = (1/phi(Q)) integral_u^v ds/s + O(B exp(-B/2)).         (6)
```

Indeed log Q=o(B). The endpoint error at x=exp(s) is O(s exp(-s/2));
the integrated error is bounded by a constant times
integral_B^infinity (s+1)exp(-s/2) ds. Endpoint atoms cost O(exp(-B)).
Intersecting either band with any interval preserves this bound.

Let H_Q be the subgroup of reduced residues equal to 1 mod5, of size
phi(Q)/4. For a compatible product class c, sum over factorizations
c=a1*a2 with a1,a2 in H_Q. In log coordinates, replace each reciprocal
prime measure by f_i(u)du/phi(Q) or f_j(v)dv/phi(Q). Fixing the other
coordinate leaves an interval, so (6) applies even when that slice is
empty or short. Each other positive measure has bounded mass depending
only on W. Two replacements, even charging Q^2 residue pairs, cost
exp(-c1 B), since log Q=o(B). The resulting density is exactly

```text
(|H_Q|/phi(Q)^2)(f_i*f_j)(s) ds
 = (4/phi(Q))rho(exp(s)) ds.
```

Hence the harmonic measure in class c differs on every interval from
(4/phi(Q))rho(t)dt/t by O(exp(-c1 B)). Stieltjes partial summation
with weight t on K subset [X,2X] costs O(X), giving

```text
sum_(n in K, n=a mod q) A(n)
 = alpha_q(a) integral_K rho(t)dt + O(X exp(-c2 B)).      (7)
```

No division by an individual interval or residue mass occurs.

## Elementary sieve count on every fragment

Assume (3). In its unique class c mod Q, primes dividing Q already do
not divide n. Let S be the set of primes ell<=z not dividing Q. Write

```text
V=product_(ell in S)(1-1/ell),
k=2 floor(B^(1/3)/2),
T_j(n)=sum_(d|n, d squarefree, primes(d) subset S, omega(d)<=j) mu(d),
v_j=sum_(d squarefree, primes(d) subset S, omega(d)<=j) mu(d)/d.
```

Here omega counts distinct prime factors and k is even. If r of the
primes in S divide n, the elementary alternating binomial identity gives

```text
T_(k+1)(n) <= 1_{gcd(n,product_S ell)=1} <= T_k(n).       (8)
```

For r>=1, the partial sum through j equals (-1)^j binom(r-1,j);
for r=0 it is 1. Apply the same inequalities to independent Bernoulli
variables with success probabilities 1/ell and take expectations. Then

```text
v_(k+1) <= V <= v_k,
v_k-v_(k+1)
 = sum_(d squarefree, omega(d)=k+1, primes(d) subset S) 1/d
 <= (sum_(ell in S)1/ell)^(k+1)/(k+1)!
 <= (log z)^(k+1)/(k+1)!.                              (9)
```

Thus we bound the gap of the two actual sieve brackets; we do not assume
that an alternating infinite tail can be replaced by its absolute value.
The last inequality uses only sum_(2<=n<=z)1/n<=log z. Also the elementary
telescoping comparison gives

```text
C_z <= product_(2<=n<=floor(z)) n/(n-1) = floor(z) <= z. (10)
```

For each truncated d, gcd(d,Q)=1. The Chinese remainder theorem gives
|K|/(Qd)+O(1) integers in K that are c mod Q and divisible by d. Every
such d is at most z^(k+1), so each truncation contains at most z^(k+1)
terms. Summing (8), inserting (9) and multiplying by 4 C_z yields

```text
sum_(n in K, n=a mod q) b_z(n)
 = (4 C_z V/Q)|K|
   + O(C_z [ (|K|/Q)(log z)^(k+1)/(k+1)! + z^(k+1) ]).
                                                               (11)
```

All primes dividing Q occur in P_z, including when Q has prime powers.
Consequently C_z V=product_(ell|Q)(1-1/ell)^(-1)=Q/phi(Q).
This proves the exact main coefficient in (4), with no primorial-sized
period enumeration and no uncomputed sieve density.

For completeness, the two errors in (11) fit the required scale. From
(k+1)!>=((k+1)/e)^(k+1), log z=B^theta and k comparable to B^(1/3),

```text
C_z (log z)^(k+1)/(k+1)!
 <= exp(-c3 B^(1/3) log B),
C_z z^(k+1) <= exp((k+2)B^theta)
             = exp(O(B^(theta+1/3))).                  (12)
```

Since theta+1/3<1 and log X>=c4 B, the second quantity is eventually
at most X exp(-c5 B^(1/3)). The first error is bounded by the same
quantity, uniformly for |K|<=H<=X and Q>=1. We have proved

```text
sum_(n in K, n=a mod q) b_z(n)
 = alpha_q(a)|K| + O(X exp(-c6 B^(1/3))).               (13)
```

This uniform discrepancy holds for every partial interval. Weight it
by rho using (1) and Stieltjes partial summation, including the endpoint
terms from restriction to K:

```text
sum_(n in K, n=a mod q) rho(n)b_z(n)
 = alpha_q(a) integral_K rho(t)dt
   + O(X B^(-1) exp(-c6 B^(1/3))).                     (14)
```

## Pay the original normalization and compare thresholds

Subtract (14) from (7). The remaining factor kappa-1 is paid separately.
The crude bounds b_z<=4z, sup rho<<1/B and (1) already suffice:

```text
sum_(n in K, n=a mod q) |(kappa-1)rho(n)b_z(n)|
 << (H+1) exp(B^theta-c0 sqrt(B))
 << H exp(-c7 sqrt(B)).                                (15)
```

There is no need to assume an improved prime-product estimate for this
normalization step. Since H is comparable to exp(-J)X with J fixed,
(7), (14) and (15) prove (2).

If a later argument partitions into at most exp((log L)^D) pieces, or
weights a progression by a function with sup norm plus total variation
at most exp((log L)^D), those costs are also absorbed by (2), for any
fixed D. This follows from partial summation and summing absolute errors.
It does not cover arbitrary oscillatory nilsequences without their own
reduction to such tests. The original mass law and origin prefix have
not changed, and no descendant bin has been renormalized.

## Next check and limits

Subsequent result: [the finite descent assembly](TWO-PRIME-DESCENT.md)
now carries out the bounded check below and obtains the two-supply U3
comparison under Dirichlet GRH and the cited structural inputs. The
progression estimate alone does not imply that conclusion.

The arithmetic estimate now beats the quasipolynomial correlation
thresholds in [the selection ledger](TWO-PRIME-SELECTION.md#matching-the-structural-consumers).
The next task is to assemble selection, geometric correlation transfer
and the abelian terminal case on the same original D, keeping every
source hypothesis and loss explicit. In particular, the abelian Type II
consumer needs its range, high-frequency and same-phase hypotheses
checked; an arithmetic progression estimate alone is not that theorem.
Stop at the first unsupported inequality in that assembly.

Neither actual product U3, two-supply Liouville centering, full arithmetic
RMS, the uniform midpoint moment M nor Chowla is concluded here. Even
a completed two-supply result would leave larger omitted sets and M.

Prepared on 2026-12-02 in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. /root synthesized the
comparison and independently derived the elementary sieve bounds;
/root/derivative_audit derived and checked the Bonferroni brackets and
model density; /root/binary_transfer_audit checked the prime convolution,
residue classes, raw-weight conversion and normalization;
/root/derivative_check checked the uniform GRH source and error budget.
These are preparation contributors, not independent lab reviewers.
Montgomery and Vaughan retain source attribution; their notes credit
Theorem 13.7 and Corollary 13.8 to Titchmarsh (1930).
No experiment, numerical evidence, compiled formal proof, lab admission
or independent scientific assessment is claimed.
