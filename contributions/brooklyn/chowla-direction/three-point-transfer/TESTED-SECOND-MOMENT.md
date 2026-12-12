# A four-factor alternative to the high midpoint moment

The Chowla transfer does not need an operator bound for every vector if
the actual Liouville test vector has a suitable second moment. Its
diagonal tuple-label contribution is already controlled by the source's
absolute row bound. The remaining sufficient input is an upper bound on
a signed aggregate of FOUR distinct Liouville factors, with the original
weights and deletions retained.

This is an alternative conditional route to the
[high midpoint moment](MOMENT-PREFIX.md), not an estimate for that
four-factor aggregate. It avoids a number of Liouville factors growing
with floor(L), and the Hilbert--Schmidt dimension factor. The arithmetic
bound, and Chowla, remain unproved. No implication from the existing
three-factor RMS to this new input is asserted.

**Subsequent bounds:** [SHARED-LABEL-BOUNDS.md](SHARED-LABEL-BOUNDS.md)
pays the cross terms with at most floor(J/log W) differing columns by
absolute row estimates. Shared scalar branches are negligible at fixed
J,W. The far, all-shared-divisible signed aggregate remains unproved.
The later [soft cutoff](SOFT-PADDING-CUTOFF.md) gives an alternative
construction with the same row bounds and a paid correlation loss;
its tested cross bound is also unproved.
A [relative-kernel refinement](RELATIVE-PADDING-CUTOFF.md) now pays
freezing the gates within log-label cells in the full weighted cross sum.
Cancellation and aggregation of the resulting pieces remain unproved.
The later [padding-modulus split](PADDING-MODULUS-SPLIT.md) shows that
an aggregate over the actual bins suffices, and pays the small residual
padding-modulus sector at that aggregate scale. It does not prove the
remaining aggregate or the uniform per-bin estimate stated below.
The later [fully lit vector reduction](FULLY-LIT-VECTOR.md), under
Dirichlet GRH and the adopted product-uniformity inputs, makes the
centered and fully lit tested vectors asymptotically equal in aggregate
L2. It leaves the fully lit aggregate moment unproved.

## Source, parameters and the actual test vector

The parent is 10829763a4b683f40973137b614d17c7269d88cb.
Source [B] is OpenAI's September 24, 2026 manuscript at
[commit 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf),
PDF SHA-256 ccb6f339a7505db7ab158dae4b739164ed8dda32be4012b0310198dd32f5c70a.
The inspected inputs are matrix formula (5.2), the proof of Lemma 8.2,
and (8.9)--(8.13). We retain the structural adaptation in
[PARAMETERS.md](PARAMETERS.md#fixed-count-order-of-limits).

Fix A>=1000, W>=10 and an integer J>=1, then let L tend to infinity.
Use h=2,l=1, eta=exp(-J), K=exp(4J), X0=exp(L^A), and

```text
M_block=ceil(exp(103L)), T_b=X0 exp(b eta), N_b=floor(T_b),
0<=b eta<=100L, I_t={t+1,...,t+M_block}, 0<=t<N_b.
```

S_pad denotes the original padding mass called S in the source; it is
not the number of omitted subsets. All norms and inner products below
are the unnormalized Euclidean ones on I_t. Average over t means the
uniform average on the displayed prefix, separately for each actual bin b.

Let P_t be the coordinate projection onto sites of P-degree at most
6WJ. With the source weight w and Q-degree cutoff, define

```text
f_t(n)=sqrt(w(n))lambda(n)1_(omega_Q(n)<=400 log L),
g_t=P_t f_t,
B_t=sum_d A3_(d,t),  A_t=P_t B_t P_t.                    (1)
```

A3 is the symmetric source edge matrix with the corrected midpoint twist
from [FINDINGS.md](FINDINGS.md#3-a-separate-missing-input-the-twisted-graph-moment).
Its absolute entries equal those of the original matrix. We never commute
P_t through an edge matrix. Source (8.9), applied to these same vectors,
gives

```text
average_t ||g_t||^2 <= 2 M_block S_pad.                  (2)
```

The Liouville sign disappears from this squared norm. The original
untwisted weight comparison supplies (2) on its required translated
intervals; no new joint residue/Liouville model is used.

## Conditional transfer using only a tested second moment

The proposed sufficient input is

```text
average_t ||A_t g_t||^2
 <= 2 M_block S_pad K^2 (C_T sqrt(W))^(2J),              (T2)
```

with ONE C_T independent of J,W, uniformly in the actual bins for all
sufficiently large L. Thresholds may depend on the fixed parameters.
This concerns only the actual g_t, not all unit vectors. It is the
SQUARED VECTOR NORM, not the square of the scalar quadratic form;
the latter would generally introduce six Liouville factors.

Cauchy--Schwarz first on each block and then over t gives

```text
average_t |<g_t,A_t g_t>|
 <= sqrt((average ||g_t||^2)(average ||A_t g_t||^2))
 <= 2 M_block S_pad K(C_T sqrt(W))^J.                   (3)
```

Since g_t=P_t g_t, its quadratic form with A_t equals its form with
B_t exactly. Divide (3) by 2 L M_block and use the same overlapping-block
identity (8.12) and deterministic boundary estimate (8.13). Their absolute
row estimates survive the midpoint signs. The retained triple correlation
in bin b therefore satisfies

```text
|C_b^(3,circ)| <= S_pad K(C_T sqrt(W))^J/L + O(exp(-L)). (4)
```

This replaces the use of Proposition 8.3 in that transfer. There is no
exceptional-block argument, nonbacktracking moment, or factor counting
all copy indices in (3). Summing bins and using the original mass bounds
gives (FJ) with C_T as the spectral-scale constant. Choose W once so
exp(5) C_T/sqrt(W)<=exp(-1). Together with the proved conditional
[fixed-J RMS](FIXED-SUBSET-CENTERING.md), this would give the same outer
J-limit conclusion. The word "would" depends on the unproved (T2).

## The diagonal part is already controlled

Put z_(d,t)=P_t A3_(d,t) g_t. Then A_t g_t=sum_d z_(d,t), and define

```text
D_b=average_t sum_d ||z_(d,t)||^2,
X_b=average_t sum_(d!=e) Re <z_(d,t),z_(e,t)>.
average_t ||A_t g_t||^2 = D_b+X_b.                      (5)
```

The cross pairs are ORDERED, so each unordered pair occurs twice.
X_b may be negative. An upper bound for X_b is sufficient; neither
|X_b| nor the sum of absolute cross terms is required.

The proof of source Lemma 8.2 depends on symmetry, absolute entries and
invariance of
a_d(x)=product_(p|d)|1_(p|x)-1/p| along a d-edge. All three survive the
midpoint twist. Its weighted Schur argument thus gives, for v=P_t v,

```text
sum_d ||A3_(d,t) v||^2 <= 4K^2(8W)^J ||v||^2.
```

Contract the outer projection in each DIAGONAL norm and use (2):

```text
D_b <= 8 M_block S_pad K^2(8W)^J
    <= 2 M_block S_pad K^2(32W)^J.                      (6)
```

Consequently it suffices to prove the arithmetic upper bound

```text
X_b <= 2 M_block S_pad K^2(C_X sqrt(W))^(2J),            (X2)
```

with C_X independent of J,W and uniform in b. Equations (5)--(6)
give (T2) with C_T=sqrt(32+C_X^2), using
32^J+(C_X^2)^J<=(32+C_X^2)^J for J>=1.

Projection contraction does NOT compare individual projected and
unprojected cross terms. Bounding the entire unprojected norm
||B_t g_t||^2 would be a stronger sufficient route, but is unnecessary
for the exact projected target (X2). P_t remains inside g_t throughout.

## Exact four-factor arithmetic kernel

Here is (X2) with its weights visible. On I_t write P(x) for the degree
indicator and tau_b(x,d) for the source cutoff in (4.15): it includes
the Q-degree, rho_b and prohibited-path deletion cuts, but not P(x).
Let S_b be the original bin set of pairs (d,q). For signed shifts
r=epsilon qd and s=epsilon' q'e, with epsilon,epsilon' in {-1,1}, put

```text
c_d(x)=product_(p|d)(1_(p|x)-1/p),
Omega(d,q,epsilon;x)
 = u(q)1_((d,q) in S_b)1_(q|x)c_d(x)
   *tau_b(x,d)tau_b(x+2r,d)P(x+2r)1_(x+2r in I_t).
```

Only x in I_t is summed. Terms with zero Omega are omitted BEFORE any
Liouville value is evaluated, so unsupported negative-orientation edges
never require lambda at a nonpositive argument. The progression cutoff
is trivial for l=1.
Centered prime factors and padding divisibility can be read at x for
either orientation, because the edge displacement is 2qd. The input
square-root weight cancels against g_t, while its Q-degree cutoff is
already present in tau_b. Thus

```text
z_(d,t)(x)=P(x)L/sqrt(w(x)) sum_(q,epsilon)
  Omega(d,q,epsilon;x)lambda(qd)lambda(x+r)lambda(x+2r).
```

In particular there is no remaining lambda(x). Substituting into (5),

```text
X_b=(L^2/N_b) sum_(t=0)^(N_b-1) sum_(x in I_t) P(x)/w(x)
  *sum_(d!=e,q,q',epsilon,epsilon')
    Omega(d,q,epsilon;x) Omega(e,q',epsilon';x)
    *lambda(qd q'e)
    *lambda(x+r)lambda(x+2r)lambda(x+s)lambda(x+2s).      (7)
```

This retains both rho cuts at the common output x, every endpoint cut,
both padding factors, repeated padding possibilities, and both bin/block
restrictions. Omega is SIGNED through c_d; it is not a probability weight.
The single output factor P(x) comes from P(x)^2=P(x), not from commuting
a projection. Each labeled edge determines its padding and orientation
uniquely, so the expansion adds no multiplicity beyond the ordered pairs.

All four Liouville arguments in a nonzero cross term are positive and
distinct. Positivity follows because each midpoint lies between its
two block endpoints. Since r,s are nonzero, a collision among
r,2r,s,2s requires r=s, r=2s or s=2r. The selected P-prime part of
|r|=qd is exactly d, and that of |s|=q'e is e. Padding primes are
disjoint from P and 2 is not in P, so any such equality would force
d=e, contrary to the cross condition. No parity reduction to two factors
is therefore available for these cross terms.

## Scope and next arithmetic check

The gain is the replacement of a growing-order sufficient moment by
the fixed four-factor signed target (7), with its diagonal already paid.
The price is the actual test-vector weights and an output degree cutoff.
Shifts, padding and source deletion circuits still depend on L. This is
not a fixed-shift, unweighted four-point theorem, nor a statement that
arbitrary bounded twists preserve cancellation.

The next bounded check is to organize (7) by shared and differing prime
labels in d,e and inspect the resulting four-form averages with these
weights. Do not exchange the prefix average and a square with the
previous RMS definition: that result squares a group-averaged triple,
whereas (7) is a same-origin second moment of the shift sum. Keep its
signed aggregation until an inequality justifies discarding cancellation.
Stop at the first unsupported arithmetic estimate. The old high moment
remains an alternative sufficient route, not an obligation of this one.

Prepared on 2026-12-02 in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. /root synthesized the
alternative and constant audit; /root/derivative_audit proposed the
tested-moment route and derived its transfer and diagonal/cross budget;
/root/binary_transfer_audit derived the exact kernel, projections and
distinct-factor check; /root/derivative_check verified the absolute-row
argument and arithmetic scope. These are preparation contributors, not
independent lab reviewers. The matrix construction and source estimates
remain attributed to OpenAI [B]; linked notes retain transitive lineage.
No new experiment, compiled formal proof or full transitive source-proof
audit was performed. This note proves a conditional reduction, not (X2),
(T2), the high midpoint moment, or Chowla.
