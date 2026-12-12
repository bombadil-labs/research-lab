# Composition audit: from averaged quadratic sums to the conditional contradiction

The written extraction, tower, structure and correlation-transfer claims
have compatible inputs at the recorded bin scales. This note states their
quadratic consequence and checks the interfaces on one set of parameters.
In particular, correlation is needed only at the ORIGINAL scale: exact
tower descent restores the original phases on the final surviving vertices.

**Evidence and scope:** this is a source-relative composition of the earlier
contributor arguments, conditional on GRH and the validity of their local
lifting and structural lemmas. The present audit checks their interfaces;
it is not a fresh proof audit of every earlier lemma, independent lab
validation, or a formal proof. The composed claim is submitted for assessment.
It supplies neither a quantitative decay rate nor full nilsequence/U3
control, weighted-RMS centering, the full twisted moment M, or Chowla.
No novelty claim is made.

**Follow-up:** [LOCAL-U3-BRIDGE.md](LOCAL-U3-BRIDGE.md) matches the exact
cyclic/interval inverse theorem and isolates a short-scale nilsequence
exception-removal target. It does not turn this quadratic consequence into
full U3 control.

## Precise composed claim

For positive integers `X,D`, with `D<=X`, define

```text
A_2(X,D) = (1/(DX)) sum_(X<=c<2X, c integer)
             sup_(Q real polynomial, deg Q<=2)
             |sum_(c<=n<c+D) lambda(n)e(Q(n))|.
```

Here `e(t)=exp(2pi i t)` and all inner sums are over integers. Consider
any sequence of these scales, with an auxiliary `R -> infinity` and a
FIXED exponent `A_exp>=1000`, satisfying the recorded bin conditions

```text
log X = R^(A_exp)+O(R),
R^0.995-O(1) <= log D <= 2R.                         (1)
```

The consequence of the supplied chain is `A_2(X,D) -> 0`, under the
conditions stated above. The integer formulation avoids endpoint ambiguity;
it is an averaged ordinary-quadratic statement, not an assertion about each
individual interval or all degree-two nilsequences. Constants and onset
thresholds may depend on a fixed correlation threshold and `A_exp`.

The chain being composed is EXTRACTION at
`9d4aea1bff87e6b42845a2f788e127ea244db6e7` and its dependencies through CORRELATION-TRANSFER at
`bbc457a82bf5094f8ffff909e090ec60e751fc3a`, in this directory. Their links
below specify the claims, including finite hypotheses, rather than silently
assuming a general-purpose quadratic structure theorem.

## A high average gives the extraction input

Suppose along a subsequence `A_2(X,D)>=eps`, for fixed `0<eps<=1`.
Each inner supremum is at most `D`. Hence at least `eps X/2` integer
starts have supremum at least `eps D/2`. The supremum is attained:
in the binomial basis its nonconstant coefficients range over the compact
torus `(R/Z)^2`, and the finite correlation sum is continuous.

Partition those starts by their residue modulo integer `D`. One class
contains at least `eps X/(2D)` starts and is `D`-separated. Supply its
maximizing phases to [QUADRATIC-EXTRACTION.md](QUADRATIC-EXTRACTION.md) with

```text
eta=eps/2,      nu=eps/2,      Y=X/D,
theta=eta/100,  a=(1/10)exp(-128/eta^2).
```

That note selects `D^a<=P<=D^(1/10)` and retains the original phases,
with initial sharp graph density

```text
sigma=nu theta^3/(2048 Kcov)>0,       h_0=D/P.        (2)
```

The full set of primes in `[P,2P]` has cardinality `M`. The scale `P` is
selected by extraction; it is NOT forced to equal `D^(1/10)`.
The tiny positive exponent `a` and the cover constant are fixed before
the subsequence tends to infinity. All original retained correlations
have strength at least `eta D`.

## One parameter regime pays the tower and both rationalizations

Uniformly over the selected prime range, (1) implies

```text
log P/log log Y -> infinity,       P^3/Y -> 0,
log D/log log Y -> infinity,       log D/log Y -> 0. (3)
```

Fix expansion/covering constants before taking large scales. For
[QUADRATIC-TOWER.md](QUADRATIC-TOWER.md), use

```text
mu=(99/100)/(176E) * sigma^2,
T_height=floor((log Y)^10),
L_depth=floor((1/1000)log P/log log Y).
```

Use the FULL prescription (9) of QUADRATIC-LIFT-OR-RESTRICT at density
`mu`, with the layer/tower values of `b,s,zeta,tau`. Its sufficient
prime count is `exp(105 L_depth log log Y + O_mu(L_depth+log log Y))`,
which is below `P^(1/2)` eventually, whereas `M~P/log P`.
Its initial physical precision cost is a fixed constant times
`P^3 Lambda^(2 L_depth)`, `Lambda=12288`. This is paid because
`D/P^3>=D^(7/10)` and `Lambda^(2 L_depth)=D^(o(1))`.

All fixed-density absorption errors have the form a fixed constant
times a power of `log Y` times `P^(2-c)/M^2`; they vanish by (3).
This includes the layer cutoff and the multiset occupancy squared in
the two real-part arguments. The wider-support conditions `Y>=200P^3`,
the prime lower bounds for moduli up to `Y^20`, the tolerance floor
`200/Y`, and the corresponding strict size thresholds hold eventually.
No source estimate at a smaller tolerance is used.

At the full tower top, `h_top>=P^(T_height)h_0>Y^100` eventually.
For [QUADRATIC-RATIONALIZATION.md](QUADRATIC-RATIONALIZATION.md), choose
`k=ceil(2log(11Y)/log M)` and use its loose bounds `Q<=Y^20`, `B<=Y^21`.
Its precision right side is at most `18Y^(185/3)`, since `P<=Y^(1/3)`,
so `h_top^2>2(1+8P^2B)Q^2`.

For [QUADRATIC-DERIVATIVE.md](QUADRATIC-DERIVATIVE.md), its corresponding
`Q_1<=Y^10`, `B_1<=Y^11` give

```text
2(1+4P B_1)Q_1^2 <=10Y^(94/3)
                    < h_top/(220Y).
```

The parity requirements `h_top>42Y+2` and `h_top^2>2` follow too.
Both sets of path/count/bad-label conditions hold at fixed positive
density by (3), with this same `k`. No intermediate tower level is
needed. None of these configuration lemmas imposes an upper bound on
`h_top`; the expansion estimates concern unchanged normalized positions.

## Retained graph, coefficients and original correlations

Use original sharp directions throughout the following density ledger.
Undirected exploration does not make every reversed edge sharp.

| Stage | Edge counts divided by `N M^2`; minimum degrees divided by `M^2`, with `N` the current vertex count |
| --- | --- |
| Tower top | Original directed density at least `mu` |
| Leading rationalization | Undirected minimum degree at least `mu/16` |
| Leading real-part ball | Oriented undirected density at least `mu/48`, original directed density at least `mu/96` |
| Derivative rationalization on that SAME ball | Undirected minimum degree at least `mu/1536` |
| Coupled global-phase ball | Oriented undirected density at least `mu/4608`, original directed density at least `mu/9216` |

The leading formula is inherited under subsequent restrictions with the
same parameter; this is not the intersection of independently selected
sets. Let `rho_final=mu/9216`. Modulus-one expansion on the final graph,
with `E0 P^(2-c0)/M^2<=rho_final/2`, yields

```text
N_final >= nu_final Y,       nu_final=rho_final/(2E0)>0. (4)
```

Thus positive density is recovered from the final edge count, even
though arbitrary connected-component selection need not preserve a
specified fraction of the original vertices on its own.

The squared-congruence and scalar-congruence bounds give uniformly
bounded denominators `m` and `r`. The full rational phase has the special
ordinary-power form with common period dividing `q=2mr` used in
CORRELATION-TRANSFER. The integer `q` may vary with the scale; fix a
uniform upper bound `q_max`, rather than assuming equal denominators.

Let `Jlift` be the product of the tower's lifting primes. Nesting and
exact root equations give, on every surviving vertex,

```text
D_(Jlift) v_top = v_original  (mod Z^2).
```

In [QUADRATIC-GLOBAL-PHASE.md](QUADRATIC-GLOBAL-PHASE.md), apply this same
dilation to the rational polynomial, logarithmic Taylor model and chosen
REAL error representative. Both Box budgets survive descent exactly,
and the common logarithmic parameter `Tlog` is invariant. Integer-valued
polynomials and constant phases do not change the absolute correlation
on integer arguments. The original `eta D` correlation therefore remains
on EVERY final original interval. No multiplicative-function correlation
on any enlarged tower interval has been assumed or used.

## Analytic handoff at the original physical scale

Writing `ell=O(log Y)`, the descended estimates give, uniformly in tower
height,

```text
A0=O(ell^7/P^2),       D0=O(ell^8/P),
|Tlog|=O(Y^3 ell^3+Y^2 ell^7),
W=P D0+P^2 A0+2000|Tlog|/Y^3 = O(ell^8).            (5)
```

Constants depend only on the fixed thresholds and source constants.
[QUADRATIC-CORRELATION-TRANSFER.md](QUADRATIC-CORRELATION-TRANSFER.md)
then partitions into pieces of length `H=floor(D/K)`,
`K=ceil(8(1+pi W)/eta)`. Consequently
`D/log^(O(1))Y << H <= D`; neither correlation amplitude nor normalized
density pays a logarithmic loss. Fourier decomposition and selection
give one rational additive frequency on an `H`-separated set in `[Z,2Z]`,
where `X/10<=Z<=16X`, with amplitude at least `eta/(4sqrt(q_max))` and
normalized density at least `nu_final eta/(512q_max)`.

Use the fixed threshold `delta=eta/(8sqrt(q_max))`. By (3), `H` exceeds
every fixed power of `log Z` and is `Z^(o(1))`. Thus the modulus/density
and length conditions of Pilatte v1, Theorem C.14, hold uniformly. Apply
it to `g(n)=lambda(n)n^(2pi i Tlog)`, with its phase parameter ZERO and
`kappa=1`. The theorem permits a different 1-bounded multiplicative
function at each scale. Its conclusion is bounded pretentious distance
for a bounded-modulus character and total twist `2pi Tlog+t_0`, where
`|t_0|=O(Z^2/H^2)`.

By (5), that total twist is eventually at most `Z^5`. The separate
uniform GRH Liouville estimate in CORRELATION-TRANSFER bounds the same
distance below by `log log Z-log log log Z-O(1)`, which diverges.
This contradicts the fixed-strength subsequence and proves the stated
IMPLICATION from the supplied chain to the averaged quadratic consequence.

## What remains and the next bounded task

This audit found no unmatched interface at these fixed-density scales.
It does not replace checking the local lifting/covering/replication proofs
on which the tower rests. The full composition is a new claim for lab
assessment; checking its constituent interfaces is not that assessment.

Even accepting the composed quadratic consequence does not supply the
local `U3` input in [CENTERING.md](CENTERING.md). That note uses functions
supported on a short interval inside a cyclic group with prime modulus
comparable to `D`. Ordinary real quadratic polynomials are only the phase
class addressed here; no inverse theorem reducing that exact model to
this class with uniform constants has been supplied. Nor does a qualitative
`o(1)` statement establish the explicit RMS decay needed by PARAMETERS.
The midpoint-twisted graph moment M remains an independent obligation.

The next bounded task is to match the inverse theorem for that EXACT
cyclic/interval model, with all complexity and threshold dependence.
Use MRTTZ's degree-two nilsequence framework and its inverse-theorem
references. Determine the precise additional phase family and which
extraction/lifting input would handle it. Do not silently replace bracket
or nilsequence phases by ordinary quadratics. Return one checkable missing
lemma (or a valid reduction with its costs) before attempting an entire
nonabelian tower. Separately, any claimed RMS rate needs quantitative
dependence; choosing a slowly growing parameter without uniform estimates
does not supply it. This is the next approach toward the original triple,
not a claim that the triple now follows.

A mismatched finite threshold, a lost original correlation, or an analytic
consumer requiring a stronger premise would invalidate this composition.
The bounded study stops at this ledger and the conditional consequence.
No numerical experiment or formal build is claimed.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` wrote the averaging
reduction and composition ledger; `/root/derivative_audit` checked extraction,
tower precision and nested structural retention; `/root/derivative_check`
checked descent, physical-scale transfer and the analytic hypotheses.
They are preparation contributors, not independent lab reviewers.
Both checked the actual file; the density-table heading was clarified to
distinguish edge density from minimum degree following that check.
Existing ingredients retain their attribution to Pilatte
([arXiv:2604.26564v1](https://arxiv.org/html/2604.26564v1)), Walsh
([arXiv:2310.07873v1](https://arxiv.org/html/2310.07873v1)), MRTTZ
([arXiv:2007.15644v3](https://arxiv.org/html/2007.15644v3)), and Lee--Nosal
([arXiv:2312.05628v4](https://arxiv.org/html/2312.05628v4)). Earlier notes
retain all transitive contributors. Requested lab check: the entire composed
claim, particularly the inherited local lifting premises, (2)-(5), and
the distinction between polynomial cancellation and the missing U3/RMS input.
No canonical lab state is changed.
