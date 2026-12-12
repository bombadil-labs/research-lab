# A tall quadratic tower from layered selection

The layered trichotomy can be repeated without losing the density floor.
Positional expansion prevents a dense surviving configuration from being
too small, whereas many halving restrictions would make it smaller than
that bound. This gives a tower of `floor((log Y)^10)` exact quadratic
lifts with a fixed positive density floor, under the supplied-configuration
and expansion hypotheses below. Its uniform budget fits the previously
recorded bin scales for a fixed positive initial density.

This is a conditional configuration theorem. It does not extract such a
configuration from Liouville, identify a global quadratic phase, control
nilsequences, or prove a Chowla correlation estimate.

The scalar model is Pilatte's
[arXiv:2604.26564v1, Lemma A.4](https://arxiv.org/html/2604.26564v1).
We use our quadratic layer trichotomy and its actual budgets. The argument
below tracks density by a lower bound even when restrictions increase it;
no equality between density and accumulated loss factors is assumed.
No novelty claim is made.

**Follow-up:** [QUADRATIC-RATIONALIZATION.md](QUADRATIC-RATIONALIZATION.md)
now proves the common-denominator consequence for leading coefficients,
including its retained-edge and precision bounds. The coupled derivative
coordinate and complete global phase structure remain unresolved.

## Fixed inputs and one uniform budget

Let `A^(0)` be a finite nonempty 1-separated subset of `[Y/10,10Y]`.
Let `calP` be all primes in `[P,2P]`, of size `M`. Supply quadratic
phases `v_(0,x)`, physical centers `c_(0,x)=ell_0 x`, `ell_0=P h_0`,
and a directed graph `G_0 subset (A^(0))^2 times calP^2` whose edges
satisfy the original sharp `R_1` predicate and `|px-qy|<=P/10`.
Assume

```text
|G_0|/(|A^(0)|M^2) >= sigma,       0<sigma<=1.
```

Assume the positional expansion estimate (1) of
[QUADRATIC-LAYERS.md](QUADRATIC-LAYERS.md), with constants `E>=1,c>0`,
for all subsets of this ambient set. Under RH it is available in the
stated source range, including `P>=1000`, `P^3<=Y` and the sufficiently
large lower bound on `P` in terms of `log Y`.

Define

```text
r=99/100,        a_star=r/(176E),        mu=a_star sigma^2,
q=log Y,        T=floor(q^10),
b=q^(-11),      s=q^(-13),              zeta=q^(-20),
u=(zeta+2b)/(1-b),                      e=u/mu.       (1)
```

Use `delta=mu` for every application of the layer theorem. Choose one
depth `L`, transport fraction `tau`, and all other parameters satisfying
its conditions (2) and the full uniform sufficient prescription (9) of
[QUADRATIC-LIFT-OR-RESTRICT.md](QUADRATIC-LIFT-OR-RESTRICT.md), evaluated
at `mu,L,zeta` and initial precision `h_0`. In particular, keep the same
full prime set and the same lower density floor at every step. Require
additionally

```text
T>=1,       e<=1-r,       Te<=1/2,
E P^(2-c)/M^2 <= r mu/2.                            (2)
```

These are conditions on actual inputs. They are not an assertion that
`M`, the prime scale, and the physical interval can be chosen independently.

## Tower and retained mass

There are nested nonempty domains
`A^(0) superset A^(1) superset ... superset A^(T)`, phases `v_(j,x)`,
graphs `G_j`, and lifting primes `t_j in calP` such that

```text
D_(t_j) v_(j,x)=v_(j-1,x)                (x in A^(j)),
G_j subset G_(j-1)[A^(j)],
|G_j|/(|A^(j)|M^2) >= mu,
h_j=h_0 product_(i=1)^j t_i,
ell_j=ell_0 product_(i=1)^j t_i.                     (3)
```

Every `G_j` has the original sharp `R_1` tolerance at centers
`c_(j,x)=ell_j x` and precision `h_j`. The primes may repeat.
At every recorded level,

```text
|A^(j)| >= mu Y/(2E) >= mu |A^(0)|/(22E).           (4)
```

Thus the guaranteed retained fraction is independent of the desired
height, with a constant depending on the initial density and expansion
constant. It is not a near-total final vertex-retention claim.

## Expansion gives a size lower bound

Let `S` be any nonempty surviving domain, and let `G` be any supplied
sharp graph on it. Its edges are a subset of the positional edges counted
by expansion, regardless of the current phases or precision. If
`d=|G|/(|S|M^2)`, then

```text
d <= E [P^(2-c)/M^2+|S|/Y].                         (5)
```

When `d>=r mu`, (2) bounds the first term by `d/2`, so

```text
|S| >= dY/(2E).                                     (6)
```

This applies even to the hypothetical first step falling below `mu`,
provided its density remains at least `r mu`. It does not require that
the graph contains every allowed phase relation.

## Iteration and exclusion of a first density failure

Apply the layer trichotomy as long as the current density is at least
`mu` and fewer than `T` lifts have occurred. Choose any available branch,
recording whether it is a lift, a lossless proper restriction, or a
halving restriction. For a lift, the new density is at least `d-u`.
Since `d>=mu`, it is also at least `(1-e)d`. A lossless restriction
does not decrease density. A halving restriction retains density at
least `rd` and at most half the vertices.

After `k<=T` lifts and `m` halving restrictions, induction gives

```text
d >= sigma r^m(1-e)^k >= (sigma/2)r^m.              (7)
```

The second inequality uses Bernoulli's inequality and `ke<=Te<=1/2`.
Density increases do not invalidate this lower bound.

Suppose a first step produces `d<mu`. Its preceding density was at
least `mu`. That step cannot be lossless, and either possible loss factor
is at least `r`, by `e<=1-r`. Thus

```text
r mu<=d<mu.
```

By (6), the resulting domain has size at least `r mu Y/(2E)`.
On the other hand, (7) and `d<mu` force `r^m<2mu/sigma`.
Since `1/2<r^2`, and all steps leave the domain unchanged or reduce it,

```text
|S| <=2^(-m)|A^(0)|
     <=11Y r^(2m)
     <44Y mu^2/sigma^2
     =44 a_star^2 sigma^2 Y.                        (8)
```

But its lower bound is

```text
|S| >= r a_star sigma^2 Y/(2E)
     =88 a_star^2 sigma^2 Y,                        (9)
```

contradicting (8). Therefore no first crossing below `mu` occurs,
including on the final lifting step.

All domains are nonempty. Every restriction strictly decreases their
finite cardinality, and lifts never increase it. There can be at most
`|A^(0)|-1` restriction steps in total. The trichotomy remains applicable,
so the procedure must reach `T` lifts after finitely many steps.
In addition, (6) and `|S|<=11Y 2^(-m)` give the uniform halving bound
`m<=log_2(22E/mu)`. No such bound is needed for density increases.

## Uniformity and exact roots across restrictions

Each new application constructs fresh covers, regular vertices and
exception sets. Their uniform numerical estimates use the fixed floor
`mu`, not the changing actual density or vertex count. Restriction keeps
phases and physical scales unchanged on the selected subset. A lift
keeps a supplied sharp graph, multiplies centers, `ell` and `h` by its
prime, and leaves normalized positions fixed.

Consequently the ambient interval `[Y/10,10Y]`, separation, prime label
set and positional expansion estimate remain the same. The lower bound
on initial `h_0` continues to hold as `h` increases. No accumulated
reversal cost changes `R_1` to a weaker predicate. These observations
justify every reapplication used in (7).

Record the configurations immediately after each lift. Restrictions
between two recorded levels only remove vertices and keep their phases;
the next exact root equation is therefore also exact relative to the
previous recorded level. This proves (3), including graph inclusions.
Equation (6), now with density at least `mu`, proves (4).
In particular `P^T h_0<=h_T<=(2P)^T h_0`.

## Compatibility with the fixed-density centering scales

Fix `sigma>0` and the constants `E,c,K`, so `mu>0` is fixed. Use the
layer note's feasible regime and prescription:

```text
3log P<=log Y,        log P/log log Y -> infinity,
L=floor((1/1000)log P/log log Y),
tau=zeta kappa/[16K(L+2)],       kappa=3mu^5/200000.
```

That note verifies all one-step prime-count conditions at any fixed
positive floor. The additional requirements here also hold eventually:
`e=O_mu(q^(-11))`, `Te=O_mu(q^(-1))`, and
`E P^(2-c)/M^2` tends to zero for the full prime set.
There is no multiplication of the prime-count budget by `T`: at each
application the same estimates are reconstructed on a subset, using the
same labels, and the physical smallness requirement becomes easier.

For the actual bins, take initial interval `D`, `P=D^(1/10)`,
`h_0=D/P`, and normalized `Y=Y_g/D`. The recorded inequalities
`log Y_g=R_bin^(A_exp)+O(R_bin)`, `A_exp>=1000`, and
`R_bin^0.995-O(1)<=log D<=2R_bin` imply the displayed regime.
The initial sufficient physical condition

```text
D >=1000(8192 Lambda)^2 P^3 Lambda^(2L),
Lambda=12288,
```

holds eventually, as shown in QUADRATIC-LAYERS.md. Hence the tower
prescription is compatible with those scales for a supplied configuration
of fixed positive initial density. Constants and starting thresholds may
depend on that density; no uniform result for a shrinking density is
claimed here. No Liouville correlation on the longer lifted intervals
is inferred from these configuration lifts.

## Remaining question, controls and attribution

This replaces the unaffordable direct iteration with a different
conditional tower mechanism. It does not invalidate the earlier cost
calculation for its own prescription. A tall tower supplies precision
and compatible relations, not a global representation of the phases.
The next bounded task is leading-coefficient rationalization: audit
whether path collisions in a dense core give a controlled common
denominator on a subset retaining enough sharp edges. Squared-prime
transport introduces differences of squares of path products, so scalar
denominator bounds cannot simply be copied. The derivative coordinate
and its coupling to the top coefficient remain additional obligations;
a scalar global theorem cannot be applied unchanged to the quadratic
relation.

A qualifying input for which iteration first crosses `mu`, cannot reach
`T` lifts, or loses the exact root relation would refute this argument.
The explicit numerical requirements (1)-(2) and the inherited uniform
budgets are part of the claim. This study stops at the conditional tower
and its scale check. Global phase structure, full nilsequence control,
weighted RMS centering, the full twisted moment M and a Chowla proof
remain absent. Evidence is a written argument with contributor checks,
not a numerical experiment, formal build or independent lab validation.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` formulated the
explicit floor and first-crossing proof; `/root/binary_transfer_audit`
checked density, cardinality and termination; `/root/triple_obstruction`
checked source scope, uniform reapplication and the physical regime.
They are preparation contributors, not independent lab reviewers.
The scalar framework remains attributed to Pilatte and its cited work.
Requested lab check: audit (5)-(9), the use of supplied sharp graphs at
each step, exact nested roots, and compatibility of the uniform budgets.
No canonical lab state, admission or scientific approval is changed.
