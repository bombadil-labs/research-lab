# The exact local U3 bridge and the first nonabelian obstruction

The cyclic norm used in CENTERING matches the interval inverse theorem
without an endpoint or smoothing loss. Large norm therefore gives
correlation on the FULL original interval with a bounded-complexity two-step
nilsequence. It does not give correlation with an ordinary real quadratic.
This identifies the next arithmetic input precisely, and explains why the
polynomial extraction cannot simply be reused for it.

This is a written normalization argument and primary-source matching, not
a new inverse theorem, nilsequence cancellation estimate or Chowla proof.
The quadratic composition remains conditional on GRH and the earlier
contributor lifting claims. All work here awaits lab assessment.

**Follow-up:** [HEISENBERG-EXCEPTIONS.md](HEISENBERG-EXCEPTIONS.md) gives the
conditional exception-removal argument for the first Heisenberg model,
including the enlarged scale regime and partial-interval bounds. It does
not supply the remaining nonabelian extraction or lifting steps.

## Exact normalization, including the growing prime modulus

Let `D>=1` be an integer, let `5D<p<10D` be prime, and let `u:[1,D]->C`
be 1-bounded. Write `u_Z` for its zero extension to the integers and
`u_p` for its zero extension to `F_p`, using representatives `0,...,p-1`.
Use the normalized finite-group norm from [CENTERING.md](CENTERING.md).
On the integers use the UNNORMALIZED cube sum to define `U3(Z)`.

Every supported modular cube has all eight vertices in `[1,D]`. Each
square-face relation, when its vertices are represented by those integers,
has discrepancy of absolute value at most `2(D-1)<p`. Since this discrepancy
is zero modulo `p`, it is zero over the integers. The square relations imply
that all vertices are `x+omega_1 h_1+omega_2 h_2+omega_3 h_3`, with
`h_i` the integer difference of the corresponding adjacent vertices.
This gives a bijection with supported integer cubes, preserving every
summand. The reverse map is reduction modulo `p`. Thus

```text
||u_p||_U3(F_p)^8 = p^(-4) ||u_Z||_U3(Z)^8,
||u_p||_U3(F_p)   = b_(D,p) ||u||_U3[D],
b_(D,p) = ||1_[1,D]||_U3(F_p) <= 1.                 (1)
```

Here the interval norm is the ratio of the integer norm of `u_Z` to that
of `1_[1,D]`. This agrees with the interval norm in Green--Tao--Ziegler
(GTZ), [arXiv:1009.3998v5, Section 1, (1.1) and the definition following it](https://arxiv.org/html/1009.3998v5).
Their definition uses a cyclic ambient modulus at least `8D`. We are not
assuming our `p` meets that sufficient bound: the cube bijection proves
the equality to the same integer-cube ratio directly, also when `p<8D`.

In particular, `||u_p||_U3(F_p)>=delta` implies
`||u||_U3[D]>=delta`. No factor depending on the growing prime is lost.
For `u(t)=lambda(v+t)` this applies uniformly in `v,D,p`. The finite-field
inverse theorem for a fixed characteristic and growing vector-space
dimension is not the theorem being used.

## The applicable inverse theorem

Use the established interval `GI(2)` statement in GTZ v5, Conjecture 1.2,
with its immediately following known-results item (iii), which attributes
the degree-two case to Green--Tao. For each fixed `delta>0`, it supplies
a finite family of two-step nilmanifolds, a Lipschitz bound `L_delta`, and
a correlation bound `c_delta>0`, all independent of interval length.
The test functions are 1-bounded. The orbit is `g^t x`, with `g` unrestricted.
Theorem 1.3 of that paper is stated for `s>=3`; it is NOT our citation
for the already-established `s=2` case.

The direct cyclic counterpart is Green--Tao (GT),
[arXiv:math/0503014v4, Theorem 12.8](https://arxiv.org/html/math/0503014v4).
Its explicit statement includes a translate of the function and centered
representatives for a truncated nilsequence. Formula (1) and the interval
formulation avoid silently dropping either feature.

The [GT v4 version notice](https://arxiv.org/abs/math/0503014v4) records
a correction concerning Proposition 3.2 and its uses. In particular its
discussion retains the proper-progression, trivial-subgroup application
in Proposition 10.8 used by the cyclic argument. We do not use the deleted
extension to arbitrary groups or revalidate the full proof here.

The nilmanifolds in the interval statement are connected and simply
connected before quotienting by a lattice. Equip them with their supplied
metrics and a filtration of degree at most two. A linear orbit `g^t x`
is a polynomial orbit of degree at most two in the sense used by MRTTZ.
Choosing a representative of `x` does not change the test-function norm.

## A finite collection of fixed test functions suffices

On each compact nilmanifold from `GI(2)`, take a finite uniform
`c_delta/2`-net in the family of 1-bounded functions with Lipschitz
constant at most `L_delta`. Arzela--Ascoli gives such a net; choose its
centers from that family. Let the resulting pairs of manifolds and test
functions be `(G_j/Gamma_j,F_j)`, `1<=j<=J_delta`.

These pairs depend only on `delta`. If
`||1_[1,D](t)lambda(v+t)||_U3(F_p)>=delta`, the inverse theorem and the
net give some `j`, orbit parameters `g_v,x_v`, and

```text
|sum_(t=1)^D lambda(v+t) conjugate(F_j(g_v^t x_v))|
 >= (c_delta/2)D.                                   (2)
```

The approximation costs at most `c_delta D/2`. The interval support
already appears in the inverse input; no cutoff has been absorbed into
`F_j`. Put `n=v+t`. If `x_v=b_v Gamma_j`, the orbit becomes
`n -> g_v^(n-v)b_v`, a degree-two polynomial map on the absolute integer
variable `n`. The actual multiplicative function remains `lambda(n)`.
Do not apply a multiplicative-function theorem to `t -> lambda(v+t)`.
All translation dependence is in the orbit parameters, not the fixed
test function or its Lipschitz bound.

For integer `X>=D`, define

```text
U(X,D,p) = (1/X) sum_(X<=v<2X) ||1_[1,D]lambda(v+.)||_U3(F_p),

B_j(X,D) = (1/(DX)) sum_(X<=v<2X)
             sup_(g in Poly(R -> G_j))
             |sum_(t=1)^D lambda(v+t) conjugate(F_j(g(v+t)Gamma_j))|.
```

The orbit supremum stays INSIDE the average. From (2), and since each
cyclic norm is at most one, the finite implication is

```text
U(X,D,p) <= delta + (2/c_delta) sum_(j=1)^(J_delta) B_j(X,D). (3)
```

Indeed, the contribution below threshold is at most `delta`; each
above-threshold start has at least one test correlation of size
`c_delta/2` after normalization. Formula (3) is uniform over the allowed
primes. If the left side stays above `kappa>0`, choose `delta<kappa/2`.
Then, along a subsequence, one fixed pair `(G_j/Gamma_j,F_j)` has
correlated starts of positive density.
One residue class of starts modulo `D` then gives a separated family;
the constant loss depends on the fixed threshold, not `D,X,p`.

## The missing arithmetic estimate and its exact scope

For every fixed degree-two filtered nilmanifold `G/Gamma` and fixed
1-bounded Lipschitz `F`, the needed qualitative input is

```text
(1/(DX)) sum_(X<=v<2X) sup_(g in Poly(R -> G))
 |sum_(t=1)^D lambda(v+t) conjugate(F(g(v+t)Gamma))| -> 0.  (N2)
```

Here retain the recorded scales
`log X=R^A+O(R)`, fixed `A>=1000`, and
`R^0.995-O(1)<=log D<=2R`. GRH may be assumed for the proposed extension.
If (N2) holds for the finitely many pairs in (3), first take the scale
limit at fixed `delta`, then let `delta` tend to zero. This gives the
qualitative averaged local U3 conclusion.

MRTTZ, [arXiv:2007.15644v3, Theorem 4.3](https://arxiv.org/html/2007.15644v3),
provides its nilsequence consumer at fixed-power interval lengths.
Our `D=X^(o(1))` is outside that range. Its Section 1 discussion after
(8) also explicitly distinguishes ordinary polynomial correlation from
full Gowers uniformity. The preceding quadratic composition proves only
its stated ordinary-polynomial implication; it does not establish (N2).
This is a limitation of that phase class, not an arithmetic counterexample
involving Liouville.

## The first missing extraction step is exception removal

The source already has a nilsequence large sieve and CRT. The obstruction
is not their absence. MRTTZ Proposition 4.11 has FOUR alternatives:
besides a bounded cover or a related pair, it permits correlation with a
proper rational-subgroup sequence or an invariant-quotient component.
Proposition 4.8 removes these extra alternatives using lower-dimensional
decay. Its proof chooses a fixed-power auxiliary interval, which is not
automatically available in our short regime. Thus replacing polynomial
Proposition 3.3 by nilsequence Proposition 4.11 in QUADRATIC-EXTRACTION
does not by itself produce the required finite cover.

The next bounded lemma to investigate is a SHORT-SCALE version of that
exception removal for the standard three-dimensional Heisenberg group
with its standard lattice and degree-two filtration. Write its law as

```text
(x,y,z)*(x',y',z')=(x+x', y+y', z+z'+x y'),
Gamma=Z^3,       G_2={(0,0,z)}.
```

This is the first model case; it does not cover every nilmanifold or
product in the inverse family by itself.

Every proper connected Lie subgroup is abelian: two independent horizontal
directions would generate the central direction as well and hence all three
dimensions. Every quotient by a nontrivial connected normal subgroup is
also abelian: a nonzero ideal contains the center (a noncentral vector has
a nonzero bracket with some horizontal vector). This suggests using the
ordinary-quadratic result for the lower-dimensional alternatives, but does
not yet prove the required uniform estimates.

The proposed lemma should say: at scales `(X/P,D/P)`, with
`D^a<=P<=D^(1/10)` for fixed `0<a<=1/10`, for any separated
interval family, outside `o(X/D)` intervals, BOTH bad alternatives (iii)
and (iv) of Proposition 4.11 have correlation `o(D/P)`, uniformly over
subintervals of `500I`, for any fixed finite list of the source's subgroup,
compact-parameter and rational-period data. Keep the full rational factors
and invariant components from that proposition. Establish this by an
explicit reduction to bounded-period/residue-class weights and abelian
degree-two polynomial orbits, or identify the exact term that prevents it.
Do not declare a nonabelian lifting theorem proved by this reduction.

Two checks are essential. First, the supremum over subintervals and compact
parameters must be paid; a full-interval unweighted estimate is not itself
that statement. Second, dividing `D` by a power of `D` can leave the literal
lower bound in the recorded bin convention. Prove closure of the required
scale family, or explicitly verify the earlier quadratic composition in
the broader regime `log D/log log X -> infinity`, `log D/log X -> 0`,
before invoking it there. Neither extension is assumed in this note.

## Rates, prefix averages and stopping boundary

Qualitative dyadic U3 decay would give qualitative prefix decay: discard
origins below `epsilon Y`, whose normalized contribution is at most
`epsilon`, then use finitely many dyadic blocks above that cutoff, for
fixed `epsilon`. Multiplying the origin scale by fixed constants preserves
the recorded bin conditions. Take the scale limit before sending
`epsilon` to zero. This is not a uniform quantitative estimate.

Formula (3) displays the dependence required for a rate: cancellation
must be uniform over the inverse family at a shrinking threshold, paying
`J_delta/c_delta` and the associated complexity bounds. A qualitative
estimate for each fixed test function does not supply the weighted RMS
decay in PARAMETERS. The harmonic-mass normalization in CENTERING and
the full midpoint-twisted moment M remain additional obligations.

This bounded study stops at (1)-(3), the source-range check, and the
specified Heisenberg exception-removal target. A supported modular cube
without an integer lift, or an inverse theorem whose constants depend on
the growing modulus, would refute the corresponding bridge. A failure
of the proposed exception lemma would stop that extraction route, not
disprove Chowla. No new arithmetic cancellation is asserted here.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
normalization, finite-test inequality and source obstruction;
`/root/derivative_check` checked the interval inverse formulation,
translation and averaging; `/root/derivative_audit` checked the cyclic
source, its correction, and the structured phase class. These are
preparation contributions, not independent lab review. The actual file
and source matching were checked by both agents;
the fixed-threshold/subsequence selection after (3) was clarified following
that check. The inverse and
nilsequence methods retain attribution to Green, Tao, Ziegler and MRTTZ.
Requested lab check: (1)-(3), the exact inverse-theorem scope, and the
distinction between the existing large-sieve alternatives and the proposed
short-scale exception removal. No canonical lab state is changed.
