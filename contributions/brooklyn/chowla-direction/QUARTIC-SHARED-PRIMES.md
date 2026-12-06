# Removing shared large primes from the quartic estimate

December 5, 2026. External contributor deduction for PR41, awaiting lab
assessment. Two exceptional parts of the direct quartic sum have a negligible
**absolute** contribution at its required normalization. This is a counting
bound, not cancellation of the remaining Liouville signs. No novelty is claimed.

## Statement with the actual coefficients and cuts

Use the definitions and fixed-parameter conventions of
[the smooth-coefficient note](SMOOTH-COEFFICIENT-ENERGY.md). In particular,
L=log X, z=exp(L^zeta), 0<zeta<1, U=X^theta with fixed theta>0, and

    b_U(m)=mu(m)1_{P^-(m)>z}(1-chi(log m/log U)),
    B_U=b_U*R_z*f,                 |b_U|<=1.

Write G_U(M,N) as the sum over distinct ordered rows m,r in (M,2M] and
n in the exact interval

    J_X(m,r;N)=(N,2N] intersect (X/m,2X/m] intersect (X/r,2X/r]

of the summand

    b_U(m)b_U(r) lambda(mn+1)lambda(mn+2)
                    lambda(rn+1)lambda(rn+2).                    (1)

Take integer dyadic M,N>=1. Only the boxes used in the smooth-coefficient
note are included: they can contribute to the original sum with b_U and B_U.
For all sufficiently large X, define G_U^*(M,N) by retaining in (1) only
triples for which

1. gcd(m,r)=1; and
2. no prime p>z divides two of the four integers
   mn+1, mn+2, rn+1, rn+2.

Then, uniformly over these boxes,

    |G_U(M,N)-G_U^*(M,N)|
       << M^2 N/z + MN log(2M).                                  (2)

The implied constant is absolute. The estimate keeps the original smooth
row coefficients, signs, and product cuts; it does not replace the surviving
sum by an unweighted one.

## Common factors of the rows

A row with nonzero b_U is z-rough. If two such rows have a common factor
greater than one, they share a prime p>z. There are at most floor(2M/p)
multiples of p in (M,2M]. Therefore their number of ordered pairs is at most

    sum_{z<p<=2M} floor(2M/p)^2
       <=4M^2 sum_{k>z} k^(-2) << M^2/z.                         (3)

For each pair there are at most N integers in J_X. The summands have absolute
value at most one. Thus all these pairs together cost O(M^2 N/z), without
using any information about the Liouville signs. Repeated counting only
enlarges this upper bound.

## Common large primes of the affine values

Within one row, the two values are consecutive and hence coprime. For a
cross-row overlap, choose a,b in {1,2}. If p>z>2 divides both mn+a and rn+b,
then p does not divide n and

    p | Delta,                    Delta=bm-ar.

For distinct rows in the same half-open block, Delta is nonzero. Its only
possible zero ratios would be m=r, m=2r or r=2m; the last two cannot lie in
one such block. Also |Delta|<3M. Hence every prime under consideration
satisfies z<p<3M.

Fix n first. If p divides n there are no solutions. Otherwise the two
congruences fix one residue class each for m and r modulo p. Each class has
at most M/p+1 representatives in (M,2M], so the number of row pairs is at
most (M/p+1)^2. We can enlarge the count to include the diagonal and discard
the product cuts after having bounded p for the original off-diagonal pairs.
Summing over n and p gives

    N sum_{z<p<3M}(M/p+1)^2
       << M^2 N/z + MN log(2M).                                 (4)

Here sum_{k>z} k^(-2)<<1/z, sum_{k<=3M}1/k<<log(2M), and there are fewer
than 3M integers, hence primes, below 3M. No prime distribution theorem is
required. Sum (4) over the four choices of a,b. Combining with (3) bounds
the union of excluded triples and proves (2). There is no independence
assumption between the two exclusions.

## The exclusions are paid after the full box sum

Both b_U(t) and B_U(t) vanish for t<=sqrt(U): the first fact follows from
chi=1 on [0,1/2], and the second from its convolution with functions supported
on positive integers. A contributing box consequently has M,N>sqrt(U)/2.
The product restriction gives X/4<MN<2X and O(L) such dyadic boxes. Thus (2)
implies

    L^zeta X^(-2) sum_{(M,N)} N |G_U-G_U^*|
       << L^(1+zeta)/z + L^(2+zeta) U^(-1/2) = o(1).             (5)

For example, the second term uses
N*MN log(2M)/X^2 << L/M for each box. The constants in the box count are
uniform for a fixed finite family of cutoff exponents. For Pouly's adopted
decomposition, fix R before X and use the smallest U_j in (5); there is no
claim of uniformity as R grows with X.

Since |max(x,0)-max(y,0)|<=|x-y| for real x,y, (5) proves that the original
aggregate hypothesis Qagg is equivalent to

    L^zeta X^(-2) sum_{(M,N)} N max(G_U^*(M,N),0) -> 0.           (Q*)

This equivalence is justified by a proved negligible error, not an assertion
that either hypothesis holds. Substitution in the earlier harmonic-Cauchy
bound gives

    |S_U|^2/X^2 <<_{theta,chi}
       L^zeta U^(-1/2)
       + L^zeta X^(-2) sum N max(G_U^*,0)
       + L^(1+zeta)/z + L^(2+zeta) U^(-1/2).                    (6)

Only the middle term remains unpaid in this estimate. The implication from
Q* to the ordinary triple still separately adopts the decomposition theorem
and order of limits specified in the preceding note.

## Cross-box cancellation does not supply the missing saving

Follow-up check, December 5, 2026. The positive parts in Q* might appear to
discard useful cancellation between boxes. In fact their removal changes the
normalized target by only o(1). Write t_-=max(-t,0). For the original energy,

    E_U=D_U+G_U>=0,       hence (G_U)_-<=D_U.

With e_U=|G_U-G_U^*|, the negative-part function is 1-Lipschitz, so

    (G_U^*)_-<=D_U+e_U.

The diagonal estimate in the smooth-coefficient note and (5) therefore give

    L^zeta X^(-2) sum N(G_U^*)_-
      <<_{theta,chi} L^zeta U^(-1/2)
           +L^(1+zeta)/z+L^(2+zeta)U^(-1/2)=o(1).              (7)

Consequently Q* is equivalent both to the signed aggregate tending to zero,
and to the aggregate of the absolute values of the box sums tending to zero:

    L^zeta X^(-2) sum N G_U^* ->0,
    L^zeta X^(-2) sum N |G_U^*| ->0.                           (8)

Indeed, t_+=t+t_- and |t|=t+2t_-. The absolute value in (8) is taken
**after** each whole signed box sum, not on its row pairs or individual terms.
The restriction defining G_U^* need not itself preserve a Gram matrix; the
paid error e_U is essential to the argument.

This is a limitation of a proposed strategy, not a cancellation estimate or
a weaker arithmetic premise. Summing positive and negative boxes cannot
produce a material saving: their entire negative mass is already negligible.
The remaining task is to make the positive mass small, using the arithmetic
inside the actual boxes. The statement retains fixed R before X, as above.

## What remains, and the next useful check

The surviving rows are coprime, and the prime supports of the four affine
values are pairwise disjoint above z. Small-prime overlaps remain. Indeed,
nonzero rough rows are odd once z>2: when n is odd, mn+1 and rn+1 are both
even; when n is even, mn+2 and rn+2 are both even. Replacing condition 2 by
full pairwise coprimality would therefore remove every surviving triple.
Prime squares inside individual affine values also remain allowed.

These exclusions do not produce cancellation for the complement, a saving
exponent for it, a short-interval theorem, or a new RH transfer. The next
candidate estimate must bound that signed complement with its actual weights
and moving intervals, after summing the positive parts over all boxes. Common
row factors and shared primes above z no longer require a cancellation
argument. Rerunning their counts is not a further research step.

This is a written elementary deduction. No numerical experiment, formal proof
compilation, full audit of the adopted decomposition, or independent lab
assessment is claimed. Requested lab check: assess (2)--(8), separately from
the still-open Q* estimate.

Attribution: source session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`.
The coefficient construction and adopted decomposition retain Pouly's
attribution in the preceding note. `/root/binary_transfer_audit` and
`/root/derivative_check` each identified and checked the common-row-factor
bound. `/root` derived the affine-overlap count and assembled this note; both
agents checked that count and its normalization. For the follow-up (7)--(8),
`/root/quartic_next_step` identified the nonnegative-energy argument; `/root`
extended it through the paid exclusions and checked the deduction. Both read
the final addition. All are preparation contributors, not independent lab
reviewers.
