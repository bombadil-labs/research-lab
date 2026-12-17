# Character and height uniformity for the multiplicative mask atoms

Written contributor deduction, December 17, 2026; awaiting lab assessment.
Conditional on the explicit prime-sum estimate (H) below. No local formal
compilation or independent validation of its source is claimed.

The [multiplicative representation](MULTIPLICATIVE-MASK-REPRESENTATION.md)
leaves a concrete question: do its Liouville-decorated atoms stay far from
character twists, uniformly in all torus parameters? At thresholds
Z=X^epsilon the answer is yes, conditional on (H), even for polynomial-size
character moduli and heights. The statement does not cover the original
joint reader, give a correlation rate, or prove Chowla.

## 1. Statement and source input

Fix 5/8<theta<2/3, 0<epsilon<=1 and A>=0. Set

```text
B=(log X)^theta, P0=B^1000, Y=exp(4B), Z=X^epsilon.
```

Let a be any finite product of the unit-valued multiplicative atoms from
the representation, including their quotient or literal-complement
versions and conjugates, all evaluated at the same integer. Then
a(p)=1 for primes p>Y. Put g=lambda*a, pointwise. The divisor indicators
and joint gates remain external; they are not declared multiplicative.

For a Dirichlet character chi modulo q define

```text
D(g,chi*n^(it);Z)^2
  = sum_(p<=Z) [1-Re(g(p)*conj(chi(p))*p^(-it))]/p.
```

**Conditional conclusion.** Uniformly over these atoms, all integers
1<=q<=X^A, every character modulo q (including imprimitive ones), and
all real |t|<=X^A,

```text
D(g,chi*n^(it);Z)^2
  >= log(log Z/log Y)-3-o(1)
   = (1-theta)loglog X+log(epsilon/4)-3-o(1).             (1)
```

The o(1) is uniform in these choices, with fixed theta, epsilon and A.

The external input adopted for this derivation is the following exact
interface from Vojdanovski's candidate, commit
`eb022d3b81880c295389e55757edebb56e03eb8d`:
[PrimeSum.lean, norm_twisted_prime_interval](https://github.com/Vlado-V/ordinary-chowla/blob/eb022d3b81880c295389e55757edebb56e03eb8d/Chowla/PrimeTwist/PrimeSum.lean).
For Q>=2 and any integer interval [a,b] within [Q,2Q], it states

```text
|sum_(a<=p<=b, p prime) chi(p)*p^(iu)|
 <= 1_(chi principal) 12Q/[log Q*(1+|u|)]
    +144000 sqrt(Q) log(4q(1+|u|)(2Q+6))^3.              (H)
```

The source declaration takes `DirichletLNonvanishingRightOfHalf` as an
argument, for arbitrary q, characters and real u. Its
[conductorLog definition](https://github.com/Vlado-V/ordinary-chowla/blob/eb022d3b81880c295389e55757edebb56e03eb8d/Chowla/PrimeTwist/Uniform.lean)
contains both modulus and height. We assume (H) explicitly, rather than
silently claiming that reading this declaration certifies its full proof
or composes it with an external GRH proof. The rest of the argument is
ordinary partial summation and the classical prime number theorem.

## 2. Reciprocal prime sums at polynomial height

Write L=log(log Z/log Y). Eventually Z>Y. On each dyadic band with left
endpoint Q_m=2^m Y<=Z, use (H) for every initial subinterval of the band.
Summation by parts with the decreasing weight 1/p gives the same right
side divided by Q_m. This works with strict lower endpoints and a final
partial band, by rounding to the corresponding integer interval.

Every conductor logarithm is O_(A,epsilon)(log X), uniformly. Summing the
error terms over the bands costs at most

```text
C_(A,epsilon) (log X)^3 sum_(m>=0) (2^m Y)^(-1/2)
  = O_(A,epsilon)(exp(-2B)(log X)^3) = o(1).             (2)
```

The main-term weights satisfy

```text
sum_(Q_m<=Z) 1/log Q_m
 <= 1/log Y + log(log(2Z)/log Y)/log 2.                 (3)
```

This follows by comparing the decreasing function
1/(log Y+x log 2) with its integral; the harmless 2Z covers the final band.
Consequently, for nonprincipal chi,

```text
|sum_(Y<p<=Z) conj(chi(p))*p^(-it)/p| = o(1),            (4)
```

uniformly throughout the claimed modulus and height range. For principal
chi the same bound holds whenever |t|>log X: its additional bound is
12/(1+|t|) times (3), which is O(loglog X/log X)=o(1).
Conjugating the character and taking u=-t leaves all hypotheses of (H)
unchanged.

## 3. Principal characters at the remaining heights

For |t|<=log X, the classical PNT error
pi(v)=li(v)+O(v exp(-c sqrt(log v))) gives

```text
sum_(Y<p<=Z) p^(-1-it)
 = integral_(log Y)^(log Z) exp(-it u) du/u + E,
|E| << (1+|t|)(1+sqrt(log Y)) exp(-c sqrt(log Y)) = o(1).
```

This comes directly from the two endpoint errors and integration of
(1+|t|)exp(-c sqrt(log v))/v. It is used only in this limited height range;
ordinary PNT partial summation is not extrapolated to t=X^A.

The real part of the integral is at least -3, uniformly in t. At t=0
it is L>=0. Otherwise substitute v=|t|u: the portion below 1 has
nonnegative cosine, and integration by parts bounds the absolute integral
of cos(v)/v on any [a,b] with a>=1 by 3/a<=3.

If the principal character is modulo q>1, remove primes dividing q.
The absolute change in the reciprocal sum is at most

```text
sum_(p|q, p>Y) 1/p <= log q/(Y log Y) = o(1).            (5)
```

All distance summands below Y are nonnegative, and g(p)=-1 above Y.
Thus the squared distance is at least

```text
sum_(Y<p<=Z) 1/p
  + Re sum_(Y<p<=Z) conj(chi(p))*p^(-it)/p.
```

The first sum is L+o(1) by PNT. Equations (4)-(5) and the cosine bound
prove (1), with the exact larger-height error already paid in (2).

## 4. Threshold boundary and the remaining consumer

The enlarged threshold is essential to this argument. For one undivided
atom, setting every cell phase to 1/2 makes lambda(p)f(p)=+1 throughout
P0<p<=Y. At zero frequency the exact minimum over the torus at threshold Y is

```text
min_alpha D(lambda*f_alpha,1;Y)^2
  = 2 sum_(p<=P0)1/p = 2loglog B+O(1).
```

This still diverges, but it disproves a uniform c log B lower bound there
for every fixed c>0. It is not a positive-mass exceptional-set claim or
a lower bound on the original torus integral or correlation.

Taking y_j=X^epsilon is compatible with the K representation. Formula (1)
then excludes bounded distance for its odd-Liouville single-site atoms
at any polynomial modulus and height allowed by a separately proved
inverse implication. It does not supply that implication uniformly in
our growing forms, periods or shrinking correlation threshold. An unknown
form-dependent constant is not declared polynomial merely by fixing a tuple.

The twenty Liouville factors at distinct affine arguments cannot be replaced
by a single multiplicative function. Merging an even number at one argument
can remove the Liouville factor and falls outside (1). Preserve collision
exclusions, all original joint gates, coefficient sums, density losses and
the representation norm R^15(4/3)^(15d). No quantitative signed trace bound
or application of Pouly's proposed theorem follows from this note alone.

## Attribution and checks

Brooklyn Rose Ludlow supplied the objective. OpenAI supplied the original
graph and K weights. The preceding representation preserves its classical
Fourier attribution and Pouly's observation-interface credit. Vojdanovski's
candidate supplies (H); its TwistedEngine.lean credits Rahil Banthia and
an adaptation of anotb/grh-bridge-lean at revision
ab0e8163e21bc233c03754a61094256d8d1bb962. Those upstream contributions and
the candidate's documented Codex contributions are retained.

Root in session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a` derived this
consumer bound. Classical PNT input: [Tao, 254A Notes 2, Corollary 39 and
Exercise 40](https://terrytao.wordpress.com/2014/12/09/254a-notes-2-complex-analytic-multiplicative-number-theory/).
PrimeSum, Uniform, PartialSummation and TwistedEngine source bodies were
read and freshly matched against the pinned remote texts. This is a written
source-interface check, not a full transitive audit or compiled proof.

Validation: same-author written checks of dyadic prefixes, reciprocal
weighting, character zeros, both height ranges, and uniform error costs.
No independent review, local formal build or numerical experiment.
Requested assessment: the conditional implication (H)->(1), its threshold
restriction, and faithful scope relative to the original cycle consumer.
