# Short-scale exception removal in the Heisenberg model

The two extra alternatives in the nilsequence large sieve can be removed
in the standard three-dimensional Heisenberg model, conditional on GRH
and the earlier quadratic lifting/structure claims. This note supplies the
required enlarged scale range, partial-interval bound and explicit handling
of unbounded rational factors. It closes the bounded target identified in
[LOCAL-U3-BRIDGE.md](LOCAL-U3-BRIDGE.md).

This is a written contributor deduction awaiting assessment. It does not
prove a nonabelian lifting theorem, full nilsequence cancellation, local U3
decay, weighted RMS, the full twisted moment M, or Chowla. In particular,
removing the bad alternatives is not the whole nilsequence argument.

**Follow-up:** [HEISENBERG-EXTRACTION.md](HEISENBERG-EXTRACTION.md) now
uses this conditional exception estimate to construct an initial graph on
the original orbits, with the ordered relation and fixed-tolerance smooth
bounds. It does not yet prove a lifting theorem.

The source model is MRTTZ,
[arXiv:2007.15644v3, Propositions 4.4--4.8 and 4.11](https://arxiv.org/html/2007.15644v3).
We replace its fixed-power auxiliary interval with a short sliding-window
argument and specialize the subgroup/rational reductions explicitly.
Existing inverse, nilsequence and quadratic methods retain their attribution.
No novelty claim or fresh audit of every earlier lifting lemma is made.

## The quadratic consequence extends to the needed scale family

Assume the earlier chain as in
[QUADRATIC-COMPOSITION.md](QUADRATIC-COMPOSITION.md), retaining GRH.
Its same averaged ordinary-quadratic conclusion holds for integer `X,D`
in the broader regime

```text
log D/log log X -> infinity,       log D/log X -> 0. (1)
```

Here is the parameter audit, rather than an invocation of the literal bin
bounds. Put `d=log D`, `x=log X`, `Y=X/D`. At each fixed contradiction
threshold, extraction gives fixed `a>0` and `a d<=log P<=d/10`. Then
`log Y=x-d~x`, `log P/log log Y -> infinity`, and
`P^3/Y<=exp(1.3d-x)->0`, uniformly over that prime range.

The layer depth `L=floor(.001log P/log log Y)` tends to infinity. The full
sufficient prime count is `exp(.105log P+o(log P))<P^(.5)`, while
`M~P/log P`. The physical factor `Lambda^(2L)=exp(o(d))` is paid by
`D/P^3>=exp(.7d)`. Every fixed logarithmic factor times a fixed negative
power of `P` tends to zero. Thus the expansion absorptions, including
multiset occupancy, and the fixed-density tower budgets hold.

The full top precision still exceeds `Y^100`. The two rationalization
bounds, parity requirements and polynomial denominator bounds therefore
hold exactly as in COMPOSITION. For the path counts,
`k=ceil(2log(11Y)/log M)` has `log k=o(log M)`; no fixed-power bin assumption
was hidden there. Final interval length `H=D/log^(O(1))Y` satisfies
`log H~d`, giving the analytic consumer's superpolylogarithmic lower and
subpower upper length conditions. Its twist remains polynomial in the
origin scale. These exhaust the scale uses in that composition.

Consequently, if

```text
A_H(m)=sup_(deg Q<=2) |sum_(m<=n<m+H) lambda(n)e(Q(n))|,
```

then `sum_(V<=m<2V) A_H(m)=o(VH)` whenever integer `H` and the origin
scale `V` satisfy (1) with `D` replaced by `H`. Fixed-factor changes of
origin are harmless; floors change only bounded endpoint errors.

In particular let `V=X/P`, `L0=D/P`, and `D^a<=P<=D^(1/10)`.
Since `log L0>=.9d` and `log V~x`, this new pair satisfies (1).
For every fixed `epsilon>0`, so does `H=floor(epsilon L0)`.
This proves the closure needed below without asserting that the original
literal lower bin bound survives division by `P`.

## Uniform maximal sums on arbitrary separated intervals

Let `I` range over any family `calI` of half-open intervals of length `L0`
whose left endpoints are `L0`-separated and belong to `[V,2V]`. Let `500I`
denote the interval with the same center and 500 times the length. For a
fixed integer `q0>=1`, define

```text
B(I)=sup_(J subset 500I, J an interval)
      sup_(deg Q<=2, w periodic with period q<=q0, |w|<=1)
      |sum_(n in J) lambda(n)e(Q(n))w(n)|.
```

We claim, uniformly over such families,

```text
sum_(I in calI) B(I) = o(V).                         (2)
```

Fix `epsilon>0` and `H=floor(epsilon L0)>=1`. For any 1-bounded sequence
`a(n)`, the sum on an integer interval changes by at most `2j` when its
index set is translated by `j`. Averaging `j=0,...,H-1` therefore gives

```text
|sum_(n in J) a(n)|
 <= (1/H) sum_(m in J) |sum_(m<=n<m+H) a(n)| + H-1. (3)
```

The argument applies to real endpoints because `J cap Z` is still a
contiguous integer interval. A normalized Fourier expansion of `w` has
coefficient l1 norm at most `sqrt(q)<=sqrt(q0)`. Each frequency merely
adds a linear term to `Q`. Thus (3) implies

```text
B(I) <= (sqrt(q0)/H) sum_(m in 500I cap Z) A_H(m)+H-1.
```

The intervals `500I` have overlap at most 502. Eventually they lie in
`[V/2,4V]`, since `L0/V=D/X -> 0`. The quadratic estimate, applied on
finitely many dyadic origin ranges, now yields

```text
sum_I B(I) <= (502sqrt(q0)/H) sum_(V/2<=m<=4V) A_H(m)
              + H(V/L0+2)
           = o(V)+O(epsilon V).                     (4)
```

First take the scale limit with `epsilon` fixed, then send `epsilon`
to zero. This proves (2), including the suprema over weights, polynomials
and subintervals. It does not discard cancellation by replacing a full
sum with the sum of absolute values of its individual terms.

## Rational factors have a uniform finite period in this model

Use the group law

```text
(x,y,z)*(x',y',z')=(x+x',y+y',z+z'+x y'),
Gamma=Z^3,       G_2={(0,0,z)}.
```

For the standard degree-two filtration, a polynomial map has coordinate
degrees at most `(1,1,2)`. If `gamma in Poly(qZ -> Gamma)`, integrality
at every `qk` implies that for integers `A,B,C,E,F0,G0,H0`,

```text
gamma(n)=(A+Bn/q, C+En/q, F0+G0 n/q+H0 binom(n/q,2)). (5)
```

The last assertion uses the integer-valued quadratic basis on `k`.
Set `Qper=2q^2`. Then

```text
Delta x=2Bq,       Delta y=2Eq,
Delta z=2G0q+H0(2n+2q^2-q),
x(n)Delta y=2AEq+2BEn.
```

Thus `gamma(n)^(-1)gamma(n+Qper)` has integer coordinates, proving
`Qper`-periodicity of the RIGHT coset `gamma(n)Gamma`. This is uniform
over all the unbounded coefficients in (5).

All these values lie in the subgroup

```text
Gamma'_q={ (x,y,z): x,y in q^(-1)Z, z in (2q^2)^(-1)Z }.
```

Reducing coordinates into a fundamental cube gives at most `2q^4`
right cosets modulo `Gamma`: reducing `y` also changes `z` by a multiple
of `x`, which remains on the stated rational grid. Fix one representative
of each such coset. Every rational factor is therefore a sequence of
fixed representatives, one per residue class modulo `Qper`. No bound
on its polynomial coefficients is needed.

## The two exceptional classes reduce to torus characters

Fix a Lipschitz function `F` on `G/Gamma`. Let `K` be a fixed proper
connected rational subgroup. It is abelian: two independent horizontal
directions and their nonzero bracket would span all three dimensions.
For a fixed `q`, put

```text
Gamma(q)={(qk,qell,m): k,ell,m in Z}.
```

This has finite index in `Gamma`. Every representative `r in Gamma'_q`
normalizes `Gamma(q)`, since conjugation changes the central coordinate
by `r_x qell-r_y qk`, an integer. Hence

```text
F_(epsilon,r)(h)=F(epsilon h r Gamma)
```

is well-defined on the COMMON compact torus `K/(K cap Gamma(q))`.
Rationality of `K` makes its intersection with this finite-index lattice
cocompact. For `epsilon` in any fixed compact set and the finite list
of `r`, these functions form a uniformly Lipschitz family on that torus.

For any fixed accuracy `tau>0`, compactness and finite Fourier approximation
give a finite collection of torus trigonometric polynomials approximating
all these functions uniformly within `tau`. Their total coefficient
l1 norms have a common finite bound depending on `tau` and the fixed data.
A torus character along any degree-two polynomial map into `K` is an
ordinary real polynomial phase of degree at most two. Splitting (5) by
its fixed residue classes therefore expresses the major-arc alternative,
up to uniform error `tau`, as a bounded finite sum of such phases with
bounded-period weights. The supremum over orbit coefficients is retained.

For the invariant alternative, let `N_1,...,N_s` be a fixed finite list
of nontrivial connected normal rational subgroups, and let `E_N` denote
the invariant projection used by MRTTZ. Every such `N` contains the
center: a noncentral Lie algebra element brackets onto that center;
a nonzero central ideal already contains it. Expanding the commuting
projections shows that

```text
F - product_(j=1)^s (I-E_(N_j)) F
```

is center-invariant. It is Lipschitz by the source's projection properties
and factors through the horizontal torus `G/(G_2 Gamma)=T^2`. Finite Fourier
approximation again applies. Horizontal coordinates of the polynomial
orbits are affine, so in this alternative even linear phases suffice.

These reductions preserve the source's rational factors and invariant
components; merely declaring a subgroup abelian would not have done so.
For a fixed finite catalog of the source data and any `tau>0`, they give
the following bound for the maximum `C(I)` of its exceptional correlation
suprema, including all subintervals of `500I`:

```text
C(I) <= A_tau B(I) + tau(500L0+1).                  (6)
```

Here `q0` in `B` is fixed large enough for the catalog, and `A_tau` is
finite and independent of scale, interval and orbit parameters. Approximation
accuracies can be divided among the finitely many terms to obtain precisely
the last term displayed. This is a qualitative finite-catalog statement.

## Conditional exception-removal conclusion

Sum (6), apply (2), and then send `tau` to zero after the scale limit.
This gives `sum_I C(I)=o(V)`. Markov's inequality yields a set `E` such that

```text
|E|=o(V/L0)=o(X/D),
sup_(I outside E) C(I)=o(L0)=o(D/P).                 (7)
```

For example, if a uniform bound for the normalized total is `r_V -> 0`,
use threshold `(sqrt(r_V)+L0^(-1/2))L0`. This makes both assertions in (7)
explicit consequences of the total bound. All finite catalogs are fixed
before the limit. No rate uniform over growing complexity is claimed.

This establishes the proposed short-scale analogue of the exceptional
removal needed for the Heisenberg case of MRTTZ Proposition 4.11, subject
to the stated quadratic-chain assumptions. For a fixed correlation
threshold, it rules out alternatives (iii) and (iv) on the remaining
intervals. It does not prove all subsequent local-relation or lifting steps.

The next bounded task is initial Heisenberg relation extraction: combine
the restricted Elliott/prime-selection argument with this finite-cover
consequence, preserving the ORIGINAL correlated polynomial orbits. Derive
the exact ordered relation `g_1(t)=epsilon(t)g_2(t)gamma(t)`, its real
interval/derivative bounds, prime scale and retained density. Preserve
left smooth factors and right lattice factors in their correct order.
If only a coarse relation is obtained, state that explicitly and identify
the finite refinement needed before attempting a sharp lifting theorem.
Do not assume the existing binomial quadratic lattice proof applies to
noncommuting coordinates.

A failure of the scale audit, the maximal inequality, rational period or
uniform torus reduction would invalidate this deduction. The study stops
at (7); full U3/RMS, M and Chowla remain unproved. Evidence is a written
argument, not a numerical experiment, formal build or lab validation.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
exception lemma; `/root/derivative_audit` checked the enlarged scale regime
and derived the sliding maximal bound; `/root/derivative_check` derived
the uniform rational period and torus reductions. These are preparation
contributors, not independent lab reviewers. Both agents checked the actual
file and found no required corrections. Earlier notes retain the transitive
contributors and analytic source pins. Requested lab check:
the conditional use of the quadratic chain, (3)--(7), and the distinction
between exception removal and a nonabelian structure theorem. No canonical
lab state is changed.
