# An exact multiplicative representation of the regularity weights

Written contributor deduction, December 17, 2026 (UTC); awaiting lab assessment.

Brooklyn Rose Ludlow's objective remains ordinary-average Liouville Chowla.
For the signed simple-ten-cycle target in
[EDGE-TRIM-REDUCTION.md](EDGE-TRIM-REDUCTION.md), this note pays one
representation step: each actual regularity weight K is an exact integral
of unit-valued multiplicative functions, with a polynomial-in-B total
variation bound. Divided endpoint arguments and shared prime factors are
allowed. This is elementary Fourier orthogonality on count vectors, not a
signed-cancellation theorem or a claim of a new general Fourier method.

The point of this basis is compatibility with observations on the smooth
part of an integer at threshold y >= exp(4B). The large additive Fourier
norm in [PRIME-CYLINDER-MASKS.md](PRIME-CYLINDER-MASKS.md) concerns different
atoms and is not contradicted. The joint masks, changing affine forms,
growing moduli, quantitative savings and original trace normalization
still require estimates.

## 1. Exact source and count cells

Adopt the definitions, not a new correctness assessment of the full source,
from OpenAI, *The joint Dickman law for consecutive integers*, commit
`3344da59991ed94f9ba711217b29c1d760badfa6`:
[arithmetic.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/arithmetic.tex),
blob `5e063702f402648aaf6a954f75212e6d29bea338`, definitions of K0 and
regular prime sets. Candidate weights are in
[graph.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/graph.tex),
blob `3fc64698f1ac27dda89aeea8ecde6067fcf49266`, equation (17).

Fix the source's regularity parameters L, tau and Cstar before B tends to
infinity. For sufficiently large B set

```text
P0=B^1000, P={primes p:P0<p<=exp(4B)},
R=B/log(P0), ell=log(R), m=floor((1/2+tau)ell).
```

For a prime set S subset P, its regularity constraints are

```text
(g/2-tau)ell <= N_g(S) <= (g/2+tau)ell,  g=i/L, 1<=i<=L;
#{p in S:log p>Y_i} >= .4 log(B/Y_i)-Cstar,
Y_i=2^i log(P0), 0<=i<=imax, imax=ceil(log_2(4R)).
```

For g<1, N_g counts log(p)<=B^g; N_1 counts all of S. Multiplicity is
not counted. In particular |S|<=m. Partition P into nonempty disjoint
cells using all prefix and tail thresholds, respecting their displayed
weak/strict inequalities. Write c_j(S) for the count in cell j, and d
for the number of cells. Every constraint is now an integer linear
inequality in c(S), and the safe bound

```text
d <= L+imax+1
```

holds: there are at most L-1 prefix thresholds and imax+1 tail thresholds,
and a partition by t ordered thresholds has at most t+1 cells. Repeated
or out-of-range thresholds only reduce d.

Let C_reg be the finite set of nonnegative integer vectors satisfying
these exact inequalities. Including vectors larger than the number of
primes in a cell is harmless; such vectors are never realized. Every
vector in C_reg has total count at most m.

## 2. The representation and its mass

Let theta range over the d-dimensional unit torus with normalized Haar
measure, and put e(t)=exp(2*pi*i*t). Define the finite polynomial

```text
H_B(theta)=sum_(c in C_reg) 2^(-|c|) e(-c dot theta).
```

Define f_theta(1)=1 by its prime-power values, for k>=1:

```text
f_theta(p^k)=e(theta_j) if p belongs to cell j;
f_theta(p^k)=1         if p is outside P.
```

Extend by multiplication over distinct primes. This is unit-valued and
multiplicative; it is generally NOT completely multiplicative. For every
positive integer n, with S(n)={p in P:p divides n},

```text
K(n)/sqrt(R) = integral H_B(theta) f_theta(n) dtheta.       (1)
```

Indeed f_theta(n)=e(c(S(n)) dot theta). Integrating the finite sum picks
exactly c(S(n)), with coefficient 2^(-|S(n)|), if it is regular, and
otherwise picks no term. This also handles |S(n)|>m without truncating
n or introducing an aliasing error. The integral is continuous; no finite
quadrature rule is being substituted.

Cauchy-Schwarz and orthogonality give

```text
integral |H_B| <= (integral |H_B|^2)^(1/2)
 = (sum_(c in C_reg) 4^(-|c|))^(1/2)
 <= (sum_(c in N_0^d) 4^(-|c|))^(1/2)
 = (4/3)^(d/2) = O_L(R^eta),
eta=log(4/3)/(2 log(2)).                                  (2)
```

The last bound follows from imax<=log_2(4R)+1; eta is approximately
0.20752. The unnormalized K has mass at most sqrt(R)*(4/3)^(d/2).
This is an upper bound, not an optimal representation norm or an efficient
algorithm for enumerating C_reg. The mixing measure is complex, not a
positive probability law.

For S_y(n)=product_(p<=y) p^v_p(n), if y>=exp(4B), then
f_theta(n)=f_theta(S_y(n)). Thus the atoms in (1) use only a multiplicative
observation of the smooth part; their rough-cofactor weight is 1.

## 3. Quotients and literal prime-set complements

For any fixed positive integer D, define f_(theta,D)(1)=1, and for k>=1

```text
f_(theta,D)(p^k)=e(theta_j * 1_(k>v_p(D))) if p is in cell j;
f_(theta,D)(p^k)=1                       if p is outside P.
```

It is again unit-valued and multiplicative. On D|n it counts exactly the
P-prime support of n/D. Consequently, defining the left side to be zero
off D|n, one has for all positive n and y>=exp(4B)

```text
1_(D|n) K(n/D)/sqrt(R)
 = 1_(D|n) integral H_B(theta) f_(theta,D)(S_y(n)) dtheta.  (3)
```

The divisor indicator stays outside the multiplicative atom. Absorbing it
by declaring f(1)=0 would violate the multiplicative convention being used.
No squarefreeness of n is needed for (3).

The source also writes endpoint factors as K(S(n)\P(D)). For this literal
set complement, use instead f_theta with prime-power value 1 at p|D.
Then (1) applies to the count vector of S(n)\P(D), for every n. This is
distinct from the quotient formula when a prime divides n to a higher
power than it divides D. On the source's squarefree endpoint event the
two agree; the two identities do not silently enlarge that event.

For two incident choices D,E, multiply two such integrals using independent
torus variables. Shared primes cause no difficulty: both factors are
evaluated on the same integer n, and
1_(D|n)1_(E|n)=1_(lcm(D,E)|n). No independence of prime divisibilities,
endpoints, auxiliary roots or origins is assumed.

## 4. What this pays in the actual cycle

Fix a compatible coefficient record of the simple ten-cycle. Each edge
contains two endpoint K factors and one auxiliary-root K factor. Applying
(1) and (3), or their literal set-complement version as appropriate, to
all thirty factors gives an exact product-torus representation. Its total
variation bound is

```text
R^15 (4/3)^(15d) = O_L(R^(15+30eta)).                     (4)
```

This is only the cost of these K factors. It does not include or discard
the A(a)A(b)A(c) coefficients, B^-1 edge factors, coefficient sums, or
the normalized origin/trace average. All twenty Liouville sign factors
stay at their original affine arguments. All original retention decisions,
row caps, divisibility constraints, smooth profiles and the added edge gate
stay in the integrand. A cap or gate depending jointly on several sites is
not thereby converted into a function of one cofactor.

For fixed B and the finite original sums, exchanging sum and integral is
legitimate. A uniform bound for the resulting masked signed integrands can
be multiplied by (4), with the remaining coefficient/normalization costs
still charged. A merely qualitative o(1) cannot automatically absorb this
growing polynomial. Nor does the identity supply the uniform bound.

## 5. Fit to a recent method and the remaining decision

Brice Pouly's [version 1 manuscript, hexagon:2612.02793v1](https://hexagonmath.org/pdf/2612.02793v1),
section 1.1, equation (1.3), permits a disk-valued multiplicative function
of S_y(n), with arbitrary prime-power values and a separate cofactor weight.
That DEFINITION contains the atoms above, with trivial cofactor weight.
This observation does not use or certify the proposed GRH-conditional
inverse theorem. The inspected source fixes the affine forms and the
period of its extra periodic factor; our family and divisor moduli grow.

In particular, the representation leaves the following real obligations:

- Control the original joint reader and distinct/coincident affine-root
  cases, rather than replace it by freely chosen single-site weights.
- Obtain estimates uniform in the growing coefficient forms and modulus,
  with a rate paying (4) and the original coefficient sum. Rescaling sparse
  progressions to a common slope still requires a density-relative estimate.
- Check multiplicative phase changes under dilation. Our prime-power atoms
  are not completely multiplicative, so f(an)=f(a)f(n) cannot be assumed.
- Establish the required nonpretentiousness or cancellation for the actual
  Liouville-decorated atoms. Unit modulus alone says nothing about it.

The next useful source check is whether a quantitative, growing-form version
can pay these exact costs while preserving the reader. If it cannot, this
representation remains a useful exact identity but does not activate that
theorem as a Chowla proof. Repeating the orthogonality calculation or merely
changing the Fourier basis again would not discharge those obligations.

## Attribution and validation

Brooklyn supplied the research objective. OpenAI supplied the adopted graph
and weights. Pouly, with the OpenAI assistance disclosed in his manuscript,
supplied the candidate observation class. Fourier orthogonality, Parseval
and the geometric-series estimate are classical. The root assistant in
session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a` derived and checked this
source-specific representation and cost. Linked predecessor notes retain
their original and transitive contributors, including the earlier additive
mask analysis; their helper reviews do not cover this addition.

Validation is a same-author written check against the exact regularity
definition, with quotient multiplicities and shared-prime cases treated
explicitly. No independent review, formal compilation, finite numerical
experiment or full proof audit of the recent manuscript is claimed.
Requested lab assessment: the cell count, total variation, endpoint
identities and faithful retention of the original cycle consumer.
