# One-step Heisenberg CRT with unchanged left errors

The extracted families admit an explicit CRT gluing that preserves the
representative's orbit at every integer and leaves all left smooth factors
unchanged. A separate common-pair consolidation loses no primes when those
factors are sufficiently small. We specify the density and correlation
handoff from [HEISENBERG-EXTRACTION.md](HEISENBERG-EXTRACTION.md), pinned at
`0e2547f6b6bf9be3f48385822ee8fb1306897eab`.

These algebraic statements do not assume GRH. Their application to the
extracted Liouville families inherits GRH and the earlier quadratic-chain
assumptions. This is a written contributor deduction awaiting assessment,
not a formal proof or independent lab validation. No iterated nonabelian
tower, full nilsequence cancellation, U3 decay, quantitative RMS, full
twisted moment M or Chowla proof is established.

**Follow-up:** [HEISENBERG-DIAMONDS.md](HEISENBERG-DIAMONDS.md) now obtains
compatible common-pair comparisons from two extraction stages. It constructs
one dense graph layer; growing-path witness and error budgets remain open.

The CRT principle and subgroup intersection are existing results of MRTTZ,
[arXiv:2007.15644v3, Lemma 4.13, Proposition 4.14 and Appendix C](https://arxiv.org/html/2007.15644v3#A3).
Their first CRT operation changes a representative by an integral right
factor, retaining its integer orbit values. Their consolidation operation
passes to a positive proportion of the primes. Below we give explicit
coordinates, costs and a small-error specialization for this model. This
is not a new CRT principle or a claim about the source's generality.

## The integral polynomial subgroups are not quotient rings

Use the Heisenberg multiplication
(x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy'), Gamma=Z^3, and the standard
degree-two filtration. Polynomial coordinates have degrees at most (1,1,2).
For a positive integer d define

```text
H_d = {gamma in Poly(R -> G): gamma(n/d) in Gamma for every integer n}.
```

These are groups under pointwise multiplication. Every gamma in H_1
has a unique expression

```text
gamma(t)=(A+Bt, C+Et, F0+Gt+R binom(t,2)),
A,B,C,E,F0,G,R in Z.                                       (1)
```

For ODD d its membership in H_d is exactly

```text
d divides B,E,G,            d^2 divides R.                 (2)
```

Indeed the central coordinate at t=n/d has coefficients, in the integer
binomial basis on n,

```text
F0,   G/d+R(1-d)/(2d^2),   R/d^2.
```

Since (1-d)/2 is integral, these and the horizontal coordinates prove
both directions of (2). We only use odd primes, as permitted by the
extraction's sufficiently large prime scale. Formula (2) is not asserted
for even d.

The groups H_d are generally not normal in H_1. For odd prime p, let
alpha(t)=(t,0,0), beta(t)=(0,pt,0). Then beta belongs to H_p, but
alpha^(-1) beta alpha=(0,pt,-pt^2) does not: its central binomial
coefficient is -2p, not divisible by p^2. Thus the construction below
uses ordered cosets, not an abelian quotient-group shortcut.

## Explicit simultaneous right-coset gluing

Let calP be any nonempty finite set of distinct odd primes, Q=product calP,
and supply gamma_p in H_1 with coefficients as in (1), subscripted by p.
Choose integers B,E,G,R in the following order, using ordinary scalar CRT:

```text
B = B_p (mod p),             E = E_p (mod p),
G = G_p-B C_p (mod p),
R = R_p-2B(E_p-E) (mod p^2),                  for every p in calP. (3)
```

The moduli in each CRT system are pairwise coprime. Representatives can
be chosen with 0<=B,E,G<Q and 0<=R<Q^2. Set

```text
gamma(t)=(Bt,Et,Gt+R binom(t,2)) in H_1.
```

The exact product gamma^(-1)gamma_p has coordinates

```text
A_p+(B_p-B)t,
C_p+(E_p-E)t,
F_p + [G_p-G-B C_p-B(E_p-E)]t
    + [R_p-R-2B(E_p-E)]binom(t,2).                        (4)
```

The horizontal slopes are divisible by p. The linear central coefficient
is divisible by p, since E_p-E is. The last coefficient is divisible by
p^2. Equations (2)--(4) therefore prove gamma^(-1)gamma_p in H_p for
every supplied prime. The cross terms in (4) must be accounted for; (3)
does so with separate congruences modulo p and p^2.

Consequently, suppose on a common real interval J we have polynomial
identities, valid for all real t,

```text
u_p(t)=epsilon_p(t) u_*(t) gamma_p(t),    gamma_p in H_1.    (5)
```

Put u_tilde=u_* gamma and eta_p=gamma^(-1)gamma_p. Then

```text
u_p=epsilon_p u_tilde eta_p,            eta_p in H_p,
u_tilde(n)Gamma=u_*(n)Gamma             for every integer n. (6)
```

All identities are exact, all primes survive, and the epsilon_p are
literally unchanged. Every supplied smoothness norm on every supplied
domain is therefore unchanged. The operation does not conjugate the
epsilon_p by an unbounded orbit. The coefficient bound Q^2 is an algebraic
bound, not a claim that evaluating gamma on a long interval is small.

## Quantitative interface with the extracted families

Use the notation of HEISENBERG-EXTRACTION. Its construction retains at least
theta NM/32 incidences (c,p), assigned to at most 4KY/theta labels
(z, coarse class, coefficient cell). Every label contains at most one c
per prime, hence at most M incidences. Each label has an ACTUAL correlated
representative u_* among its maps u_p(t)=g_c(pt). Comparing any member to
that representative gives (5), with the scaled log-C2 norm of epsilon_p
at most rho on J^+=[z-h,z+2h], and base correlation at least eta h/8 on
J=[z,z+h). These follow from the exact ordered comparison in that note.

Set b=nu theta^2/(256K). Discard labels with fewer than bM incidences.
Their total incidence is at most

```text
(4KY/theta)bM = nu theta YM/64 <= theta NM/64.
```

The remaining labels thus retain at least theta NM/64 incidences. Each
has at least bM DISTINCT primes. Since none has more than M incidences,
there are at least theta N/64 remaining labels. Apply (3)--(6) separately
to each one. Gluing itself costs no further incidence or smoothness.

Labels need not have distinct or separated grid positions. If a separated
family is required, first keep the largest label at each z, costing at
most a factor K in incidence. Next choose the largest incidence class of
grid indices modulo L=ceil(1/theta), costing at most L; its starts are
h-separated. Finally choose one of the origin bands [V/2,V), [V,2V],
where V=X/P, costing at most two. Assign boundaries once. This leaves
at least

```text
theta NM/(128KL) incidences,
theta N/(128KL) separated labels, each with at least bM primes. (7)
```

All these costs are fixed when F,eta,nu,rho are fixed. They are not a
loss estimate uniform over an unbounded number of repetitions.

There is also an explicit physical correlation handoff. Define the finite
constant

```text
L_action=max(1, sup_(x in G/Gamma, 0<|U|_infinity<=1)
                |F(exp(U)x)-F(x)|/|U|_infinity).
```

Finiteness follows from Lipschitz F and the smooth left action on the
compact nilmanifold: the fundamental vector fields have bounded norms.
Choose rho<=min(1/4,eta/(2L_action)) BEFORE performing extraction and
fixing K. For each retained incidence (c,p), evaluate (6) at t=n/p.
For integer n in the ORIGINAL interval [c,c+D), eta_p(n/p) belongs to
Gamma, while n/p lies in J^+. Therefore

```text
g_c(n)Gamma=epsilon_p(n/p) u_tilde(n/p)Gamma,
|F(g_c(n)Gamma)-F(u_tilde(n/p)Gamma)|<=L_action rho.
```

There are exactly D summands, so

```text
|sum_(c<=n<c+D) lambda(n) conjugate(F(u_tilde(n/p)Gamma))|
    >=eta D/2.                                            (8)
```

The base correlation of u_tilde on J remains at least eta h/8 by exact
integer orbit preservation in (6). Dilation also preserves the scaled
smoothness budget: (ph)^j times the jth derivative of
log epsilon_p(s/p) equals h^j times that of log epsilon_p at s/p.
Equations (6) and (8) concern different specified intervals; neither
asserts correlation on arbitrary enlarged intervals. The original g_c
have not been replaced or their input correlations discarded.

## Small-factor consolidation for a common pair

This is a SEPARATE input/output operation, not a conclusion that the
extracted graph has already supplied its inputs. Suppose two polynomial
maps g,g' obey, for every p in calP,

```text
g=epsilon_p g' gamma_p,     gamma_p in H_p,                (9)
```

as identities for all real arguments. Assume on one common interval I
containing at least three distinct integers that
sup_I |log epsilon_p|_infinity<=rho<=1/4. Any derivative bounds may be
carried along, but are not needed for the following rigidity argument.

At an integer n in I,

```text
g'(n)^(-1) epsilon_p(n)^(-1) epsilon_q(n) g'(n)
    =gamma_p(n)gamma_q(n)^(-1) in Gamma.                  (10)
```

Write U_p=log epsilon_p(n). BCH bounds the horizontal coordinates of
W=log(epsilon_p(n)^(-1)epsilon_q(n)) by 2rho, and its central coordinate
by 2rho+rho^2<1. Conjugation in (10) leaves the horizontal coordinates
unchanged. They are integers of magnitude at most 1/2, so both are zero.
The relative factor is now central and is unaffected by conjugation,
regardless of the coefficients of g'. Its central coordinate is an integer
of magnitude less than one, hence zero as well.

Thus epsilon_p and epsilon_q agree at those three integer points.
Their coordinate degrees are at most (1,1,2), so interpolation makes
them identical everywhere. Equation (9) then makes gamma_p identical
everywhere as well. Denote the common factors by epsilon,gamma.
Membership in every H_p and (2) imply

```text
gamma in H_Q,   Q=product calP,     g=epsilon g' gamma.    (11)
```

No prime was lost, and epsilon inherits any original derivative budget.
The explicit three-integer requirement matters: an open interval of length
exactly three need not contain three integers. A half-open interval of
length at least three suffices. The argument first kills horizontals and
only then uses the center; it never bounds a general conjugation by g'.

## What remains before iteration

The next bounded target is GRAPH COMPATIBILITY for one Heisenberg lifting
layer. Determine whether the extracted and glued representatives can be
chosen so that the same pair has the fractional-grid relations (9) for
enough distinct primes, on a common interval with controlled left errors.
Keep the exact order of all factors, the prime multiplicities, geometry
and the fixed costs in (7). A common representative for one local family
does not automatically provide coherent choices across overlapping families.

If the layer needs changing coordinates, conjugation or products of left
errors, calculate those costs rather than assuming (11) applies. Stop at
a checked graph-level one-step lemma or a concrete incompatible obligation.
Only after that would it be meaningful to budget a growing-depth tower.
This note does not establish such a tower, structure at the top, full
nilsequence cancellation, or a quantitative route from U3 to Chowla.

A failure of (2), (4), the incidence selection, or the integer-point
rigidity would refute the corresponding bounded claim. Brooklyn supplied
the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` prepared the interface;
`/root/derivative_audit` derived and checked triangular CRT and density costs;
`/root/derivative_check` checked consolidation and correlation transfer.
They are preparation contributors, not independent lab reviewers. Earlier
notes retain transitive attribution. Requested lab check: (2)--(11), the
odd-modulus restriction, and the distinction between these factorization
operations and graph-level iteration. No canonical lab state is changed.
