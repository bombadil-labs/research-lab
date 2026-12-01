# Quadratic layer selection with an affordable one-step budget

The finite-region construction gives more than the averaged boundary
bound used in the preceding iteration. Its full distance partition
permits a different choice: lift almost all vertices when the unreached
tail is small, or restrict to one side of a cut with controlled relative
edge loss. Under a positional expansion hypothesis, this gives a
one-step trichotomy at a depth compatible with the centering bins for a
fixed positive density floor. A long tower and arithmetic cancellation
are not established here.

The model is Pilatte's
[arXiv:2604.26564v1, Theorem 2.8 and Lemma A.3](https://arxiv.org/html/2604.26564v1).
We adapt its layer selection to the quadratic region already constructed,
using the modulus-one case of Lemma A.1 for positional edges. The source
states that RH suffices for that case. No quadratic phase estimate or
novelty claim is imported from it.

**Follow-up:** [QUADRATIC-TOWER.md](QUADRATIC-TOWER.md) now proves
iteration to `floor((log Y)^10)` lifts with a fixed positive density
floor, under the stated uniform budgets and expansion input. This
completes the iteration proposed below, not the remaining global phase
or arithmetic estimates.

## Inputs and quantitative conditions

Assume all inputs of [QUADRATIC-REGION-LIFT.md](QUADRATIC-REGION-LIFT.md),
with integer depth `L>=2`, supplied sharp directed graph `Q_0`, symmetric
closure `Q`, retained symmetric graph `R`, and its fixed roots on `V_L`.
Write

```text
N=|A|,       d=|Q_0|/(NM^2),       0<delta<=d<=1,
kappa=3delta^5/200000,             alpha=kappa/2,
|A_0|>=alpha N,                   |Q minus R|<=Delta.
```

Additionally put `A subset [Y/10,10Y]`, with `Y` sufficiently large,
and use **all** primes in `[P,2P]` as the label set, of size `M`.
The normalized positions are 1-separated, so `N<=11Y`.
The prime set condition matters: the expansion normalization below is
not asserted for an arbitrarily sparse chosen subset of primes.

Use the following positional expansion estimate, with fixed absolute
constants `E>=1` and `c>0`. For any subsets `B,C subset A`,

```text
#{(x,y,p,q) in B x C x calP^2: |px-qy|<=P/10}
 <= E [sqrt(|B||C|) P^(2-c)+|B||C| M^2/Y].          (1)
```

Under RH this is the modulus-one specialization of the cited expansion
lemma when `P>=(log Y)^C_exp` for a sufficiently large absolute constant,
retaining its standing setup `P>=1000` and `P^3<=Y` from Definition 2.1.
The fixed unit-interval occupancy of a 1-separated set is absorbed into
`E`. We may enlarge the geometric tolerance to `P` when invoking that
source. Estimate (1) contains no phase condition.

To state one concrete hierarchy, let

```text
q=log Y,       b=q^(-11),       s=q^(-13),
zeta=q^(-20),  chi=1/100.
```

Here `q` is a real scale variable, not a prime label or modulus. Require

```text
b<=min(alpha,1/2),       Delta<=zeta NM^2,
zeta+2s<=chi delta b,    zeta/b<=chi delta/2,
P^(2-c)/(s M^2)<=1,
L-1>=96E/(chi delta).                                (2)
```

The region hypotheses and the exception bound in (2) are supplied, for
example, by the complete sufficient prescription (9) in
[QUADRATIC-LIFT-OR-RESTRICT.md](QUADRATIC-LIFT-OR-RESTRICT.md), with this
`zeta` and depth `L`. Its additional choice (10), which made depth
proportional to inverse lift loss, is **not** required here.

## One-step trichotomy

Under these assumptions at least one of the following holds.

1. There is an exact quadratic lift on a set `B` of size at least
   `(1-b)N`, with preserved sharp `R_1` graph of density at least

   ```text
   d-(zeta+2b)/(1-b).                                (3)
   ```

   The physical centers and precision multiply by the lifting prime;
   normalized positions stay fixed. For fixed positive `delta`, the
   relative density loss is `O_delta((log Y)^(-11))`.
2. There is a proper subset `B` with `N/2<=|B|<N` whose original sharp
   graph has density at least `d`.
3. There is a nonempty subset `B` with `|B|<=N/2` whose original sharp
   graph has density at least `(1-chi)d`.

In alternatives 2 and 3, phases and physical scales are unchanged.
Neither restriction is claimed to be a lift. In particular, a constant
loss on a small side is not counted as an almost lossless lifting step.

## Full layers and loss accounting

Define disjoint layers

```text
A_0=the surviving seed set,
A_i=V_i minus V_(i-1)                  (1<=i<=L),
A_(L+1)=A minus V_L.
```

The last layer includes irregular vertices, unreachable vertices, and
regular vertices at distance greater than `L`. Every edge of `R` has
layer indices differing by at most one. Indeed its endpoints are regular,
and reachable endpoints have graph distances differing by at most one;
an unreachable endpoint cannot neighbor a reachable one. Thus all
nonadjacent-layer edges of `Q_0` lie in `Q minus R`.

For `0<=i<=L`, put `U_i=V_i`, `W_i=A minus V_i`, and let `C_i` be the
number of directed labeled `R`-edges crossing this cut. They join only
`A_i` and `A_(i+1)`, and sharp incoming and outgoing uniqueness gives

```text
C_i <= 2 min(|A_i|,|A_(i+1)|) M^2.                  (4)
```

Sharp uniqueness follows because for fixed `x,p,q` the allowed interval
for `y` has length at most `1/5`, and analogously with `y,p,q` fixed.
Both edge orientations are counted in (4).

Let `F_i=|(Q_0 intersect R)[U_i]|`. Partition original edges into those
internal to each side and those crossing. Exceptional crossing edges
and missing internal-`U_i` edges are disjoint subsets of `Q minus R`.
Consequently

```text
F_i+|Q_0[W_i]| >= dNM^2-Delta-C_i.                  (5)
```

For the restriction argument we use the original graphs on **both**
sides. Replacing `F_i` by the larger `|Q_0[U_i]|` in (5) is valid.
This avoids imposing a lifting conclusion on a side selected merely
for its density.

## Small tail or a thin layer

If `|A_(L+1)|<=bN`, take the existing lift on `B=V_L`. Edges incident
to the tail number at most `2|A_(L+1)|M^2`, while missing preserved
internal edges cost at most `Delta`. Thus

```text
F_L >= dNM^2-Delta-2|A_(L+1)|M^2.
```

Writing `r=|A_(L+1)|/N`, its density is at least
`d-[zeta+(2-d)r]/(1-r)`, which implies (3).

Otherwise the tail is larger than `bN`. Every cut `1<=i<=L` has
both sides of size at least `bN`, using `|A_0|>=alpha N>=bN`.
If some layer `A_i`, `1<=i<=L`, has size at most `sN`, use its cut.
By (2), (4) and (5), the combined original internal edge count is at least

```text
dNM^2-chi delta min(|U_i|,|W_i|) M^2.               (6)
```

For any nonempty cut satisfying (6), label its larger side `B_big` and
smaller side `B_small`, breaking a size tie arbitrarily. If the original
density on `B_big` is at least `d`, alternative 2 holds. Otherwise its
strict deficit in (6) forces the density on `B_small` to be strictly
greater than `d-chi delta >= (1-chi)d`, giving alternative 3.
Both sides are nonempty, so the larger side is also a proper subset.

## Thick layers and positional expansion

It remains to suppose every `A_i`, `1<=i<=L`, has size greater than
`sN`, and the tail is larger than `bN`. Averaging consecutive interior
layer pairs gives an index `1<=i<=L-1` with

```text
a+a'<=2N/(L-1),        a=|A_i|, a'=|A_(i+1)|.
```

Set `m=min(|U_i|,|W_i|)`. The inclusions of these layers in the two
sides, and their lower size bounds, imply

```text
aa' <= 2Nm/(L-1),      sqrt(aa')<=aa'/(sN).
```

Apply (1) in both orientations and use `N/Y<=11`. It follows that

```text
C_i/(mM^2)
 <= 4E/(L-1) [P^(2-c)/(sM^2)+N/Y]
 <= 48E/(L-1) <= chi delta/2.                       (7)
```

Also `Delta/(mM^2)<=zeta/b<=chi delta/2`. Thus (6) holds for this cut,
and the same weighted two-side argument gives alternative 2 or 3.
This completes the trichotomy. No lower bound for `N/Y` was needed.

## The one-step budget fits the fixed-density bin scales

Fix `delta>0`, the covering constant `K`, and the expansion constants.
Suppose

```text
3log P<=log Y,         log P/log log Y -> infinity.
```

Choose an absolute sufficiently small `c_0>0` and

```text
L=floor(c_0 log P/log log Y),
tau=zeta kappa/[16K(L+2)],
eta=delta^4/5000*(tau/2)^L,       eta_star=tau eta/2.
```

Keep every bound in the prior prescription (9). Since
`log(1/tau)=20log log Y+log(L+2)+O_(delta,K)(1)`, its exact formula
for `F_star` gives the upper bound

```text
log M_suff <=105L log log Y
               +O_(delta,K)(L+log log Y).           (8)
```

This includes all four prime-count thresholds, not only `F_star`.
For example `c_0=1/1000` makes (8) less than `(1/2)log P` eventually
in the stated regime. The full prime set has `M~P/log P`, so it pays
these thresholds. Also `P^(2-c)/(sM^2)` tends to zero, since
`log P/log log Y` tends to infinity; the remaining conditions (2) and
the source's lower prime-scale bound hold eventually.

There is a separate physical precision constraint. With initial interval
length `D`, so `h=D/P`, the sufficient requirement is

```text
D >= 1000 (8192 Lambda)^2 P^3 Lambda^(2L),
Lambda=12288.                                      (9)
```

For example take `P=D^(1/10)`. Then the left side divided by `P^3` is
`D^(7/10)`, which dominates the remaining exponential-in-`L` factor
because `L=O(log D/log log Y)`.

In the actual notation of [CENTERING.md](CENTERING.md) and
[PARAMETERS.md](PARAMETERS.md), take normalized `Y=Y_g/D` and write the
large bin parameter as `R_bin`. The recorded bounds are

```text
log Y_g=R_bin^(A_exp)+O(R_bin),       A_exp>=1000,
R_bin^0.995-O(1)<=log D<=2R_bin.
```

Thus `log Y~R_bin^(A_exp)`, and `P=D^(1/10)` satisfies the regime above.
Both the prime count and physical precision prescription are compatible.
This is a feasibility calculation for a **supplied** dense quadratic
configuration. It does not construct such a configuration from Liouville
at this chosen prime scale, or transfer its correlation to longer intervals.
Density floors tending to zero require their own uniform audit; the
asymptotic constants in (8) are for fixed positive `delta`.

## Scope, next step and attribution

The earlier `T log T` obstruction remains valid for its stated direct
iteration prescription. The present selection avoids demanding small
absolute boundary error at every cut: it allows proper restrictions and
uses positional expansion to normalize a suitable cut by its smaller
side. It establishes an affordable one-step alternative under (1), not
an affordable long tower by itself.

The next bounded task is to iterate this trichotomy with a fixed lower
density floor. Lossless restrictions terminate on a finite set, but
halving restrictions lose density and must be controlled by a positional
expansion lower bound on the size of any dense surviving configuration.
Track the floor, lift losses, retained graph and exact nested roots before
claiming a tall tower. Global phase structure, full nilsequence control,
weighted RMS centering and the full twisted moment M remain unproved.

A configuration meeting the stated inputs and (1)-(2) but satisfying
none of the alternatives would refute this deduction. A failure of any
actual prime-count or precision inequality would invalidate its proposed
scale application. This study stops at the one-step trichotomy and its
fixed-density budget; no numerical or formal verification is claimed.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
trichotomy, relative cut estimate and parameter calculation;
`/root/binary_transfer_audit` checked layers, directed losses and the
two-side argument; `/root/triple_obstruction` checked the source mapping
and scale budget. They are preparation contributors, not independent
lab reviewers. The scalar framework is attributed to Pilatte and its
cited work. Requested lab check: verify (4)-(8), all hypotheses of the
positional expansion input, and the physical conversion (9). No canonical
lab state or admission is changed.
