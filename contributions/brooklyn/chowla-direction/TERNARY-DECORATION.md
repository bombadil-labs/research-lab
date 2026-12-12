# The ternary decoration: a channel obstruction and controlled overlaps

Written contributor deductions, December 10, 2026; awaiting lab assessment.
The single-sign channel cannot be extended to arbitrary inputs that observe
its random split, even if those inputs are conditionally centered. For the
actual three-point amplification, we identify the extra signs, prove their
fixed-residue mean vanishes conditional on the cited binary theorem, and
bound the diagonal and shared-root part of their same-edge second moment.
The disjoint-root and adaptive cut estimates remain unproved.

## Setup and sources

Use the coefficients, nonnegative weights and fixed-parameter order of
[SIGNED-AMPLIFICATION-TRANSFER.md](SIGNED-AMPLIFICATION-TRANSFER.md):
T=floor(B^.32), P0=B^1000, X tends to infinity before B, and all regularity
parameters are fixed. A candidate e=(a,b,c) on an oriented edge h>0 satisfies
a-b=hc, pairwise coprimality, b|u, a|u+h, and the original size and quotient
gates. Let W_e(u,s) be its complete nonnegative summand in graph equation
(17), including 1/B. Set W_e=0 off its valid domain, so K_h=sum_e W_e.
The smooth supports give Tc<=a,b<=2Tc and exp(B)<=c<=exp(2B).

We adopt the following explicitly identified source statements; their
complete proofs are not independently re-audited or compiled here:

- OpenAI, *The joint Dickman law for consecutive integers*, at commit
  [3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections).
  graph.tex, blob 3fc64698f1ac27dda89aeea8ecde6067fcf49266, equations
  (17)-(18), supplies the candidate and mean mass E K_h << Sigma(h)/T,
  with bounded ordinary averages of Sigma. arithmetic.tex, blob
  5e063702f402648aaf6a954f75212e6d29bea338, equation (8), bounds each
  truncated factor by B^(h0+tau log2+o(1)), h0=(1-log2)/2.
- The same source's channels.tex, blob
  4c25fa61df062f91da0b334e49a4344120245c0d, equation (30), defines the
  fair-split channel used below. Our preceding signed-channel deduction
  has domain L2 functions of the site S alone.
- OpenAI, *Ordinary two-point correlations of multiplicative functions*,
  September 24 edition at the same commit,
  [Theorem 1.1](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf),
  gives ordinary cancellation for every fixed nonproportional pair of
  positive-slope integer affine forms. Constants can depend on the forms;
  no growing-coefficient uniformity is asserted or used here.

## 1. Exact sign routing for the triple

Take g(n)=lambda(n) and F(v)=lambda(v)lambda(v+1) in the bounded-label
amplification. Its target is lambda(n)lambda(n+1)lambda(n+2). The positive
profile/Cauchy steps retain their stated unsigned premises. With
l_a=(am+1)/c, l_b=(bm+1)/c, the cross term after removing the common
lambda(c) is

    lambda(ab)lambda(l_a*l_b)lambda(am+2)lambda(bm+2).

Under u=b*l_a, u+h=a*l_b, its first two factors become
lambda(u)lambda(u+h): the numerical lambda(ab) cancels. Thus define

    omega_e(u)=lambda(cu/b+1)lambda(c(u+h)/a+1),
    K_h^dec(u,s)=sum_e W_e(u,s)omega_e(u).                 (1)

This is defined at positive INTEGER origins on the candidate domains.
No Haar extension of these Liouville signs is presumed. All gates and
weights remain, and |K_h^dec|<=K_h pointwise. The off-diagonal ternary
energy has vertex labels lambda(u),lambda(u+h) and kernel K^dec.

The extra signs depend on the candidate. Moving them into arbitrary lifted
endpoint labels does not establish the old single-site channel hypothesis.
Nor does the old lambda(ab)-signed kernel estimate apply directly to (1).

## 2. Conditional centering does not permit arbitrary split readers

In the source site model each prime p in (P0,exp(4B)] belongs to S
independently with probability 1/p. A fair subset of S has product b.
Let I=[1/2,3], Delta the fine cell width, and R_d the unit residues with
uniform probability measure. The previous signed channel accepts g(S).
Consider instead the proposed larger-domain operator

    V_d f(x,r)=(phi(d)/Delta)
       E[f(S,b)lambda(b)1_(log b/B in cell(x), b=r mod d)]. (2)

The input norm now uses the joint site-and-split law. The bounded input

    f(S,b)=lambda(b)-1_(S is empty)

satisfies E_split[f|S]=0: the fair-split parity has expectation zero for
every nonempty S and equals one for empty S. Also |f|<=1. On the output
interval I, b cannot equal one, so S is nonempty and

    V_d f = U_d 1.                                      (3)

The right side does not tend to zero in norm. Here is a direct lower
bound, requiring only the standard reciprocal-prime Mertens estimates.
Unconditionally b includes each prime with probability 1/(2p), independently.
Choose a sufficiently small fixed t0>0. The expected sum of log(p)/B
over selected primes with log(p)/B<=t0 tends to t0/2. Markov gives a
positive lower bound for this sum being <=.1. Independently, the event
of exactly one selected prime in [exp(B),exp(1.1B)] and no other selected
prime above exp(t0 B) has probability tending to

    (t0/4)^(1/2) * (log(1.1)/2) > 0.

On the intersection, log b/B lies in [1,1.2], inside I. Hence
P(log b/B in I)>=c0>0 for all large B. Since
integral_(I x R_d) U_d1 = P(log b/B in I), Cauchy--Schwarz gives

    ||V_d f||_2 = ||U_d1||_2 >= c0/sqrt(|I|).             (4)

This disproves a vanishing operator bound on unrestricted split-aware
inputs, INCLUDING the conditionally centered subspace. It does not show
that the actual restricted decoration class contains this witness, or
that no other channel argument can work. A successful extension needs a
restriction that excludes parity-reading inputs and covers the actual signs.

## 3. Fixed-residue means are already controlled

For each fixed B and candidate, complete multiplicativity gives the useful
integer-numerator identity

    omega_e(u)=lambda(ab)lambda(cu+b)lambda(cu+b+2hc).      (5)

On any fixed residue progression u=r+Qt, the two affine forms in (5)
have determinant 2hc^2 Q, which is nonzero. Choose r in [1,Q] so their
intercepts are positive. The adopted binary theorem therefore gives a
vanishing ordinary mean against any bounded fixed-period test in u.
Bounded-variation smooth weights in u/X follow by partial summation.

For fixed B, all original divisibility and truncated quotient weights
depend on finitely many residue classes. Expand these classes and apply
the preceding statement. There are finitely many candidates and classes,
so the result is uniform over bounded values assigned to those classes,
even if those values vary with X. Constants may depend on B and the period.
Consequently every fixed finite-residue test of K^dec has mean o_X(1).

This is a WEAK mean statement. It does not permit multiplying by arbitrary
outer labels such as lambda(u)lambda(u+h), or taking a fully adaptive cut
supremum before averaging. It supplies no joint independent-sign law.

## 4. Exact shared-root classification and its paid mass

Since gcd(b,c)=1, both numerator forms in (5) are primitive and have
root parameters {b/c,b/c+2h}. For a second candidate e'=(a',b',c') on
the SAME oriented edge, their root sets intersect only if

    b'/c'=b/c,  or  b'/c'=b/c+2h,  or  b'/c'=b/c-2h.

The first equality forces e'=e. In either other case reduced denominators
give c'=c, b'=b+-2hc and a'=a+-2hc. Thus each candidate has at most two
distinct overlap partners, and the overlap graph is a union of paths.
Because T<=b/c<=2T-h, each path has O(1/delta) vertices when h>=delta T.

For example, when b'=b+2hc, the common middle sign cancels exactly:

    omega_e omega_e'
       =lambda(ab a'b')lambda(cu+b)lambda(cu+b+4hc).      (6)

This is another nonproportional binary pair, so its mean against the
original fixed-residue/smooth weights vanishes at each fixed B. The minus
case has the same conclusion. Distinct disjoint-root pairs instead retain
FOUR nonproportional affine signs; the binary theorem does not control them.

There is also an absolute bound requiring no signed theorem. Each W_e has
six truncated factors and 1/B. The adopted pointwise bound and the source's
choice 1-6(h0+tau log2)>.07 give

    0<=W_e<=beta_B,  beta_B=O(B^(-.07)).

The diagonal plus all ordered shared-root terms in (K_h^dec)^2 have total
absolute weight at most

    sum_e W_e (W_e+sum_(e' overlap partner)W_e')
       <=3 beta_B K_h.                                  (7)

Mean edge mass and the bounded average of Sigma then bound this sector's
integrated row contribution by O(beta_B), retaining every original gate.
Only the weights in this step are finite-residue/Haar objects. No claim of
a Haar law for the decorations is used.

## What remains and what to try next

The first moments and the shared-root sector do not establish small
adaptive cut norm. Disjoint-root covariances require additional arithmetic
control; even their control alone would not supply the independent-root
Bernstein argument. The crude Frobenius bound from row-square mass r_B
costs sqrt(M r_B), M~B^.32, so merely r_B=O(B^(-.07)) would not suffice.

A useful next target is a signed-root conditional exponential-moment or
comparable tail estimate for the ACTUAL restricted decorations, with all
candidate weights and dependence retained. Independent unbiased signs at
vertices of a forest would make its edge products independent, but an
arithmetic transfer to that model has not been proved. Same-edge paths
above are proved; cross-edge collision removal and the joint signed law
remain separate obligations. Finite-prime divisibility coupling does not
by itself supply signs of the complete shifted integers.

These deductions do not prove three-point Chowla, improve the existing
growing-parameter quartic bound, or independently certify the upstream
binary theorem. No numerical experiment or formal proof build was used.

Brooklyn Rose Ludlow supplied the direction. Root derived the numerator
identity and assembled this note; /root/binary_transfer_audit checked the
fixed-residue means, overlap classification and mass bound;
/root/recent_methods supplied the split-aware channel counterexample and
checked the path structure. All are preparation contributors from session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, not independent lab reviewers.
