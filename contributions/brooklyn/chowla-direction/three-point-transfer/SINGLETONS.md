# The few-singleton part of the twisted moment

**Source-relative written deduction, awaiting lab assessment.** The absolute
sum of closed-word contributions with at most L^(1/4) singleton prime labels
obeys the square-root-W budget even with arbitrary bounded real symmetric
edge multipliers. This narrows the missing moment input M; it does not prove
M, the separate centering estimate, or Chowla. No novelty is claimed.

This continues [FINDINGS.md](FINDINGS.md) at
`f0ce9d15aa9bb218e62c40da1dd694906791dcef`. References [B] below mean OpenAI's
September 24, 2026 manuscript at
[the pinned source commit](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf),
PDF SHA-256 `ccb6f339a7505db7ab158dae4b739164ed8dda32be4012b0310198dd32f5c70a`.
We use its construction and positive counting lemmas, not a joint residue
model for Liouville. Printed pages 24-29 and 33-38 supply the dependencies
checked here. The whole manuscript and any Lean formalization were not checked.

## Precise partial estimate

Use [B]'s original parameters, supplies, bin j, matrices A_d and deletions,
with h=2, l=1, k=floor(L), and block size M=ceil(exp(103L)). Fix W first;
L must be sufficiently large depending on the fixed source data. For every
supported unoriented edge, multiply A_d(x,y) by a real symmetric factor
theta_d(x,y) of absolute value at most one. It may depend arbitrarily on the
integer endpoints and d. Write H_theta for the resulting nonbacktracking
operator, defined as in [B, p.24]. The intended special case is
theta_d(x,y)=lambda(|y-x|/2)lambda((x+y)/2).

Expand ||H_theta^k||_HS^2 as in [B, p.24], keeping the initial block site,
external copy indices and their multiplicities. Each summand is a numerical
closed word w of 2k steps; whole tuple labels must differ at adjacent steps
within each half, but not necessarily across the joins. Let S1(w) count
selected P-prime labels appearing exactly once among the 2kJ occurrences.
Let a_w(t) be the corresponding untwisted word contribution at block origin
t, with every original weight, cutoff and deletion, and let Theta_w(t) be
the product of its edge multipliers.

For an integer interval I of origins of cardinality at least exp(L^A/2),
with all block sites positive, define

```text
G_theta = (1/|I|) sum_{t in I}
            sum_{w: S1(w)<=L^(1/4)} |a_w(t) Theta_w(t)|.
```

The deduction below gives, with an absolute C independent of W,

```text
G_theta <= [K (C sqrt(W))^J]^(2k).                         (G)
```

This is a statement about a subset of word contributions, not the norm of
a separately defined submatrix. It uses the unnormalized Hilbert-Schmidt
expansion and includes its external dimension factors. The independent-C
claim allows the lower threshold for L to depend on fixed W, as in [B].
The slower-J family in [PARAMETERS.md](PARAMETERS.md) still needs its stated
structural adaptation; we do not silently substitute it in this assertion.

## Positive domination before residue comparison

For a fixed numerical word, [B, (5.6)-(5.7)] writes its untwisted contribution
as R G times the centered prime factors. Here R>=0 is independent of the
P-residue draws, and G is the product of the vertex deletion indicators.
Thus, pointwise on integer origins,

```text
|a_w(t) Theta_w(t)|
 <= R(t) G(t) product_{prime occurrences (p,i)}
                      (1_{p divides t+xi_i} + 1/p).        (D)
```

Here xi_i includes the initial block-site index as well as the path-prefix
offset, so t+xi_i is the actual departure integer. The order matters:
discard the bounded twist first. The right side contains
only the source's residue tests and scalar weights. Expand it positively
into lit (indicator) and unlit (1/p) choices at every occurrence, including
singletons. The exact truncated Q-state enumeration, circuit-depth bound,
and total absolute coefficient budget on [B, pp.24-25] still apply. Selecting
words by S1 only removes numerical indices. There are at most 2^(2kJ)
designations and no new residue tests. Corollary 3.2 therefore compares this
positive majorant with the product residue law with total error at most
exp(-L^9). It is never applied to a Liouville-weighted expression.

In the product law, lit occurrences of one prime must force the same
residue; incompatible choices give zero. If a prime has u unlit occurrences,
its scalar/probability factor is p^(-u-1) when at least one occurrence is
lit, and p^(-u) otherwise. The remaining expectation evaluates R G with
the lit coordinates forced. Every distinct prime supplies at least 1/p.
For a singleton both choices supply 1/p; summing its two choices costs at
most two. This is already covered by the designation count above.

Keep U as the number of unlit **nonsingleton** occurrences. A nonsingleton
with a lit occurrence supplies one extra reciprocal per unlit occurrence;
an all-unlit prime of multiplicity m>=2 supplies at least m/2 extra powers.
The positive proof of [B, Lemma 5.6] therefore discards U>L^(1/50) with
the same negligible bound. Its crude enumeration already accommodates
2^S1. Likewise the proof of Lemma 6.2 retains just basic reciprocals and
lit consistency; its high-rank saving applies unchanged to this positive
majorant. Neither argument needs a mixed difference of deletion indicators.

## Surviving configurations supply the forest geometry

For the remaining terms take S1<=L^(1/4), U<=L^(1/50), and fewer than
r=floor(L^(1/50)) jointly independent pairs of [B, (6.4)] in every column.
Declare a step perfect only if every occurrence there is a lit nonsingleton.
Every singleton position is imperfect, even when its indicator is lit.
The number of imperfect steps is at most S1+U.

A nonzero positive term has an actual residue configuration with G=1;
R>0 supplies the padding divisibilities. Every perfect step is therefore
positive, and its vertices survive the prohibited-path deletion. These are
exactly the geometric facts used in the proof of Lemma 7.1. Split perfect
steps within each half into blocks of length at most floor(L^(1/10)). The
same interval-of-occurrences and nonzero-subinterval conclusions follow.

Now use the **proof** of Lemma 7.2: quotient by the span of a maximal
collection of independent lit pairs, encode regular runs in an incidence
forest, and record imperfect positions separately. Its counts depend on
the geometry just established, S1, U and r; they do not subsequently use
the mixed difference. This gives exp(C0 k) patterns per column, uniformly
over numerical labels and padding, hence exp(C0 Jk) combined patterns.
This is an adapted-proof invocation. The lemma's stated nonzero R|Delta G|
hypothesis is not asserted for our positive terms.

Retain one reciprocal per distinct P label. Only after the geometry and
pattern count are obtained, drop closure, arrival and other surplus cuts,
keeping the departure weights, bin conditions, padding divisibilities and
departure rho_j cuts. Lemma 7.3 bounds the padding sum uniformly by K^(2k),
in one shared non-P residue environment. No independence between sites is
used. If m_P is the total number of distinct column labels, then

```text
m_P <= Jk + S1/2,
product_i V_i^(m_i) <= (2W)^(Jk+L^(1/4)/2).
```

Including orientations, designations, external copies/sites, and the
negligible high-U, high-rank and comparison errors gives

```text
G_theta <= K^(2k) exp(C1 Jk) (2W)^(Jk+L^(1/4)/2) + o(1).
```

As on [B, p.38], the external exp(108L) cost is absorbed using J>=1 and
k>=L/2. For fixed W, (2W)^(L^(1/4)/2)<=exp(k) eventually. Increasing an
absolute constant absorbs that factor and the errors, proving (G) relative
to the cited source machinery.

## What still needs arithmetic

The origin-averaged full twisted moment is at most G_theta plus

```text
sum_{w: S1(w)>L^(1/4)} |average_{t in I} a_w(t) Theta_w(t)|. (B)
```

This follows by the triangle inequality; individual word contributions
need not be positive. Positive high-U and high-rank exclusions can also be
applied to this remainder after domination. What remains lacks the source's
large-singleton cancellation: Lemmas 6.3 and 6.5 extract deletion witnesses
from Delta G being nonzero. A positive term with G=1 does not supply those
witnesses. Bounding |Theta| by one throughout does not establish M.

There is an exact special case: if every midpoint offset of a fixed word
occurs an even number of times, its midpoint Liouville product is one.
The remaining twist is the origin-independent sign product_i lambda(q_i d_i).
It is one when every q_i=1, but need not be one with general padding.
Either constant sign preserves the absolute word expectation, so the
source's centering applies to that word. No estimate for the complement
is obtained by this observation.

**Next bounded task:** seek a replacement for singleton centering in the
large-singleton, low-U, low-rank remainder, retaining deletion conditions.
At a singleton midpoint m the exact identity

```text
(1_{p divides m}-1/p) lambda(m)
  = -1_{p divides m} lambda(m/p) - lambda(m)/p
```

uses lambda(m/p) only on the indicated divisibility event (the term is
defined as zero otherwise). It does not give zero. It converts the lit term
into another correlation on
a progression. Any proposed use of complete multiplicativity must control
that correlation with the other factors and cutoffs still present. Stop a
candidate if it only renames the missing estimate. The weighted-RMS
centering obligation in CENTERING.md remains separate and unproved.

## Check specification and attribution

The decisive requested lab check is the positive-majorant adaptation above:
audit the finite-law coefficient budget, high-rank argument and exact
hypotheses used by the forest proof. A dependence on singleton cancellation
in any of these steps, or a loss requiring C to grow with W, would invalidate
or narrow (G). This is a written deduction, not an asymptotic numerical test,
a compiled formal proof, or independent lab validation.

The underlying construction and counting arguments are attributed to OpenAI
as named on [B]. Brooklyn supplied the research direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the positive
majorant, synthesized the deduction and prepared the import;
`/root/binary_transfer_audit` and `/root/triple_obstruction` checked and
refined the source-dependent argument and cancellation scope. All are
preparation contributors, not independent reviewers of this contribution.
