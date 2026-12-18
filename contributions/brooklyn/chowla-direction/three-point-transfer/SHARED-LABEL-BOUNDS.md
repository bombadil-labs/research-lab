# Bounds for cross terms sharing many prime labels

Two parts of the [tested cross sum](TESTED-SECOND-MOMENT.md) can be
bounded without Liouville cancellation. Pairs differing in at most
floor(J/log W) supply columns already fit the required square-root-W
budget. In the exact shared-prime expansion, terms choosing a scalar
p^(-2) at any shared prime are negligible for every fixed J,W.

The remaining signed aggregate involves more differing columns and the
divisibility branch at every shared prime. No bound for that aggregate,
the complete tested moment, or Chowla is proved here.

**Subsequent cutoff construction:**
[SOFT-PADDING-CUTOFF.md](SOFT-PADDING-CUTOFF.md) preserves these row
bounds with a paid change to the retained correlation. Its one-site
shift estimate does not yet control the surviving weighted cross sum.

## Objects and a supported row estimate

The parent is 4c36d358eba5cc2ca4d38feeaf2729af99290977. Retain every
definition, original prefix, bin and cutoff from
[TESTED-SECOND-MOMENT.md](TESTED-SECOND-MOMENT.md), including its source
pin and fixed-count order of limits. Write M=M_block and S=S_pad only
in this note. Fix W>=10 and J>=1 before L tends to infinity. Put
B=L^.995 and H0=exp(B); all supply primes are at least H0.

At an output site x let

```text
c_p(x)=1_(p|x)-1/p, a_d(x)=product_(p|d)|c_p(x)|,
Qcut(x)=1_(omega_Q(x)<=400 log L),
g_t(x)=P_t(x)Qcut(x)sqrt(w(x))lambda(x),
z_(d,t)=P_t A3_(d,t) g_t.
```

For each d, sum the absolute values of its individual padding and
orientation contributions before any cancellation. The weighted row
calculation in source Lemma 8.2, using the output rho cutoff, gives

```text
sum_(q,epsilon) |individual contribution to z_(d,t)(x)|
 <= 2K P_t(x)Qcut(x)sqrt(w(x))a_d(x)
  = 2K |g_t(x)|a_d(x).                                 (1)
```

The endpoint square-root weights have canceled as in the parent kernel.
The output tau cutoff supplies Qcut, and the explicit output projection
supplies P_t. Thus no extra factor of S is introduced. In particular
(1) also bounds the fully expanded absolute contribution of a pair
of tuple labels by 4K^2 |g_t(x)|^2 a_d(x)a_e(x).
No independence of sites or padding choices is used.

The centered factors can also be left outside this calculation. For
each fixed d,e, the product of the two nonnegative padding/orientation
row sums is at most 4K^2 |g_t(x)|^2 after the common centered factors
are removed. This permits the exact shared-square expansion below;
it does not divide by a centered factor or alter the original cutoffs.

## Count the differing columns exactly

Each tuple contains one prime from each disjoint supply P_i. Define

```text
A_i(x)=sum_(p in P_i)|c_p(x)|,
B_i(x)=sum_(p in P_i)|c_p(x)|^2,
r(d,e)=number of columns where d and e choose different primes.
```

We have 0<=B_i<=A_i. At a retained output,

```text
sum_i A_i <= omega_P(x)+sum_i V_i <= 8WJ,
V_i=sum_(p in P_i)1/p,  W<=V_i<=2W.                     (2)
```

For a specified differing set R, the exact ordered tuple-pair weight is

```text
sum_(d,e differing precisely on R) a_d(x)a_e(x)
 = product_(i notin R) B_i(x)
   *product_(i in R)(A_i(x)^2-B_i(x)).                  (3)
```

All tuples are allowed in (3); enlarging from the actual supported pairs
only increases the positive majorant. If |R|=r, use B_i<=A_i and
A_i^2-B_i<=A_i^2. Summing over R gives at most
(product_i A_i)e_r(A_1,...,A_J), where e_r is the elementary symmetric
polynomial. AM--GM and the elementary symmetric mean inequality yield

```text
sum_(r(d,e)=r) a_d(x)a_e(x)
 <= binom(J,r)(8W)^(J+r).                              (4)
```

For clarity, the symmetric mean bound is
e_r(A)<=binom(J,r)((sum_i A_i)/J)^r; it follows by maximizing e_r
at equal coordinates with a fixed nonnegative sum. This is a finite
combinatorial estimate, not a probability independence assertion.

## Pairs with few differing columns fit the target

Let R0=floor(J/log W), with natural logarithms. Combining (1), (4),
and the source bound average_t||g_t||^2<=2MS, the absolute contribution
at distance r is at most

```text
8MS K^2 binom(J,r)(8W)^(J+r).                           (5)
```

This includes all ordered pairs, padding choices and orientations; it
therefore bounds both the absolute expanded kernel and the weaker sum
of absolute inner products. For W>=10, R0<=J and

```text
sum_(r=1)^R0 binom(J,r)(8W)^r
 <= 2^J(8W)^R0 <= (2e^2)^J,
```

because log(8W)<=2 log W. If R0=0 the sum is empty. Hence the entire
near contribution obeys

```text
|X_near| <= absolute expanded near contribution
 <= 8MS K^2(16e^2 W)^J
 <= 2MS K^2(64e^2 W)^J.                                (6)
```

Here e in constants is Euler's number, not a tuple label. Thus the
near class has an allowed absolute constant C_near=8e, independent
of J,W. This is an actual bound, not a new arithmetic premise. It is
valid even for arbitrary bounded symmetric edge multipliers and input
vectors whose absolute values are bounded by the displayed |g_t|.

For general r, (5) retains an extra W^r. We have not removed that loss
for pairs differing in more than R0 columns.

## Shared scalar branches are negligible

For a prime shared by d,e, its centered factors have the exact expansion

```text
c_p(x)^2=(1-2/p)1_(p|x)+1/p^2.                         (7)
```

Both coefficients are nonnegative. Calling the second term a scalar
branch does NOT mean the event p does not divide x; it contributes at
every x. Let U_i=sum_(p in P_i)1/p^2<=V_i/H0. The full positive
tuple-pair weight in a column is A_i^2; its portion choosing the scalar
branch at an equal-prime pair is U_i. Thus the majorant for pairs
choosing at least one such branch is exactly

```text
product_i A_i^2 - product_i(A_i^2-U_i).
```

For sufficiently large L all supply primes exceed two, and
A_i=V_i+sum_(p|x,p in P_i)(1-2/p)>=V_i>=W. Therefore

```text
product_i A_i^2-product_i(A_i^2-U_i)
 <= (sum_i U_i/A_i^2) product_i A_i^2
 <= [J/(W H0)](8W)^(2J)                               (8)
```

on P_t(x)=1. In (8) we enlarged to all tuple pairs, including d=e;
that is harmless for this positive error bound. Apply the centered-factor
version of (1) to every expanded term. After origin averaging, the total
absolute scalar-branch sector is at most

```text
E_scalar <= 8MS K^2 J(8W)^(2J)/(W H0)
         = o_(L->infinity)(MS K^2 W^J)                 (9)
```

for every fixed J,W, uniformly over the actual bins. All original
weights and cuts are retained until the row inequality is applied.
No new prime equidistribution estimate is needed here.

## The surviving signed target

Partition the original cross sum first into near and far pairs,
where far means r(d,e)>R0. Expand (7) only within the far part. Then

```text
X_b = X_near + X_far,all-lit + E_far,scalar,
|E_far,scalar| <= E_scalar.                            (10)
```

This avoids double-counting the near terms. In X_far,all-lit every
shared prime divides x, with coefficient product_(p|gcd(d,e))(1-2/p).
Pairs with no shared primes are included vacuously. Write d=h a,e=h b
with h=gcd(d,e). On this sector x=h v, and complete multiplicativity
cancels the four common lambda(h) factors. The Liouville product becomes

```text
lambda(v+epsilon q a)lambda(v+2epsilon q a)
 *lambda(v+epsilon' q' b)lambda(v+2epsilon' q' b).
```

Every other factor is still evaluated at the original x and endpoints;
the prefix and block coverage are transformed exactly, not replaced
by an independent v-average. This substitution alone gives no saving.

A signed upper bound of the parent's (X2) size for X_far,all-lit would,
with (6) and (9), suffice for the tested-moment route after increasing
its absolute constant. The negligible term may be absorbed for sufficiently
large L depending on fixed J,W. The diagonal remains separately bounded
in the parent note. The full four-factor cross estimate remains open.

The next bounded question is whether the two actual rho cutoffs on a
varying tuple label can be controlled in this surviving aggregate.
Vertex-only cuts can sometimes be absorbed into bounded functions of
individual forms; rho_b(x,d) and rho_b(x+2qd,d) depend jointly on vertex
and tuple label. Existing Fourier uniformity does not permit dropping
that dependence. Check any proposed approximation in the original
row-weighted sum before invoking a product-uniformity theorem.

Prepared on 2026-12-02 in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. /root synthesized the
two bounds and disjoint partition; /root/derivative_check derived the
symmetric-mean near bound and supported row normalization;
/root/binary_transfer_audit derived the shared scalar-branch estimate
and shared-label substitutions; /root/derivative_audit checked the
absolute constants and remaining source interface. These are preparation
contributors, not independent lab reviewers. The source row estimates
remain attributed to OpenAI [B], pinned in the parent; linked notes
preserve earlier lineage. No numerical experiment, compiled formal proof
or independent lab assessment is claimed.
