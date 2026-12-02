# Freezing the padding gates with a weighted error bound

A positive smoothing kernel with bounded relative derivative permits
freezing the tuple-label dependence of both padding gates. The error is
bounded directly in the original two-row integer cross sum, retaining
all arithmetic weights. This improves on the one-site tilted estimate
in [SOFT-PADDING-CUTOFF.md](SOFT-PADDING-CUTOFF.md).

The arithmetic cancellation and its aggregation remain unproved. In
particular, the finite partition used here has a cost that cannot be
discarded when seeking a constant independent of J,W. No Chowla proof
or complete tested-moment bound is claimed.

**Subsequent bound:** [PADDING-MODULUS-SPLIT.md](PADDING-MODULUS-SPLIT.md)
pays the small residual-padding-modulus sector in an aggregate over
bins. The large-modulus arithmetic cancellation remains unproved.

## A strictly positive kernel

The parent is 578ba3f5db11bad40151075d75c8cacfba46de44. Retain its
source pin, parameters, probability law mu_n, definitions of rho_b,
and all original restrictions. In particular eta=exp(-J), K=exp(4J),
M=M_block, S=S_pad, and J,W are fixed before L tends to infinity.
The source remains OpenAI [B] at
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf),
with the PDF hash and inspected statements recorded in the parent.

Write kappa(y)=(sin(y)/y)^2, with its removable value at zero, and put

```text
a=pi/2,
H(y)=kappa(y)+(kappa(y+a)+kappa(y-a))/2.                (1)
```

There are absolute constants c,C,D>0 such that

```text
c/(1+y^2) <= H(y) <= C/(1+y^2),
0<H(y)<=2,  |H'(y)|<=D H(y).                          (2)
```

Here is an elementary proof sufficient to specify these constants.
For |y|>=pi, use sin(y+a)^2=sin(y-a)^2=cos(y)^2 and
|y|/2<=|y+-a|<=3|y|/2. The three summands then bound H above
and below by positive absolute multiples of 1/y^2. Differentiating
them bounds |H'| by C/y^2 on this region. On [-pi,pi] the three
nonnegative smooth summands have no common zero. Thus H has a
strictly positive minimum and H' a finite maximum on this compact
interval. Their ratio, combined with the exterior estimate, supplies
one absolute D. No parameter of the research construction enters D.
The Fourier support remains [-2,2], though only positivity and (2)
are needed for the relative estimates below.

Restart the soft construction with

```text
R_H,b(n,d)=2 integral H(log(qd)-b eta-eta/2)dmu_n(q),
psi_H,b(n,d)=K/(K+L R_H,b(n,d)),
tau_H,b(n,d)=Qcut(n) sigma_b(n) psi_H,b(n,d).          (3)
```

Because H>=kappa, rho_b<=R_H,b<=4, and L rho_b psi_H,b<=K.
The parent mixed-density proof applies unchanged: replace its kernel
envelope by H(Z+u)<=C/(1+Z^2), |u|<=1/2. Hence

```text
E_* sum_b rho_b R_H,b <= C/L,
E_* sum_b rho_b(1-psi_H,b) <= C/K.                     (4)
```

The same finite low-Q state expansion transfers the fractional deletion
cost to integers. The normalized correlation loss is O(2^J/K), with
the other deletion terms unchanged. Row, diagonal, near-label and
shared-scalar bounds are retained. This is a newly specified kernel,
not an estimate comparing its tested moment to that of the parent's
sinc-square kernel. The full old high-trace argument is not invoked.

## Relative variation has no L loss

Differentiate in u=log d, keeping n,b fixed. Positivity and (2) give
|partial_u R_H,b|<=D R_H,b. Therefore

```text
|partial_u log psi_H,b|
 = L |partial_u R_H,b|/(K+L R_H,b) <= D.              (5)
```

In particular, for ANY positive real d,d_ref and every integer site n,

```text
exp(-D |log(d/d_ref)|)
 <= psi_H,b(n,d_ref)/psi_H,b(n,d)
 <= exp(D |log(d/d_ref)|).                            (6)
```

This is pointwise, with no origin averaging, conditioning or finite-state
comparison. It holds even at sites where the original rho is large.
The reference label is a numerical argument of the gate; it need not
be an integer or a prime tuple. It never replaces d in the arithmetic
coefficients, shifts, Liouville factors or original bin restriction.

## A finite partition inside each actual bin

Fix a tolerance 0<epsilon<=1, independently of L. For a fixed padding
q and bin b, every eligible tuple satisfies

```text
b eta-log q <= log d < (b+1)eta-log q.
```

Take m=ceil(eta/epsilon) and ell=eta/m. Partition this interval into
m half-open cells of width ell. For cell j in {0,...,m-1}, set

```text
d_ref(q,b,j)=exp(b eta-log q+(j+1/2)ell).               (7)
```

Each eligible pair (d,q) lies in exactly one cell. In its edge matrix,
replace both endpoint factors psi_H,b(n,d) by psi_H,b(n,d_ref(q,b,j)).
Call the resulting matrices frozen. Leave every other factor unchanged.
In particular retain the original padding-degree restriction and bin.
The cells and references depend on q,b; they do not depend on the origin
or edge orientation. Thus reversing an edge uses the same two gates,
and symmetry is preserved.

Equation (6), with |log(d/d_ref)|<=ell/2<=epsilon, shows that each
nonzero labeled edge contribution is multiplied by a positive number
in [exp(-2D epsilon),exp(2D epsilon)]. Zero contributions stay zero.
Consequently every frozen supported row is bounded by
exp(2D epsilon) times the corresponding original absolute row. This
does NOT assume that a frozen gate by itself obeys L rho_d psi_ref<=K.
The termwise comparison supplies the bound after summing q.

## The full integer cross error is paid

Let X_H,b be the ordered signed cross sum of
[TESTED-SECOND-MOMENT.md](TESTED-SECOND-MOMENT.md), using (3), and
let X_fr,b use the frozen gates. The input vector g and every degree
projection, block indicator and averaging prefix are identical.

At a retained output x write a_d(x)=product_(p|d)|1_(p|x)-1/p|.
The supported row and the degree cutoff give

```text
sum_(d,q,orientation) |individual z_H contribution at x|
 <= 2K |g_t(x)| sum_d a_d(x)
 <= 2K |g_t(x)|(8W)^J.                               (8)
```

Squaring (8) bounds the sum of all absolute ordered pair contributions,
including the diagonal; enlarging to include it is harmless. Average
over t and use average_t||g_t||^2<=2MS. Every cross pair multiplier
lies in [exp(-4D epsilon),exp(4D epsilon)], so

```text
|X_fr,b-X_H,b|
 <= 8MS K^2(8W)^(2J)(exp(4D epsilon)-1).              (9)
```

This is uniform in every actual bin for sufficiently large L. It is
already an integer-origin statement and retains both endpoint weights,
both padding choices, all divisibility and centered factors, signs,
and exact block coverage. There is no bin-count or L loss. The same
comparison holds for any subcollection of the unexpanded labeled pair
sum; no Liouville cancellation was used in its proof.

For any fixed J,W and theta>0, epsilon can be chosen before L so that
the right side of (9) is at most theta MS K^2 W^J. Explicitly, it
suffices that exp(4D epsilon)-1<=theta/(8*64^J*W^J).
The number m of cells is then finite and independent of L, but may
grow rapidly with J,W and theta^(-1). This dependence matters below.

## What becomes separable, and what is still missing

Apply the nonempty-omission substitution of the parent after fixing
q,b,j, the other edge, and the retained label product d0. For d=d0 z,
k=q d0 and x=k v, the two frozen gates are now

```text
psi_H,b(kv,d_ref(q,b,j)),
psi_H,b(k(v+2 orientation*z),d_ref(q,b,j)).             (10)
```

The first is a bounded function of v; the second is a bounded function
of v+2 orientation*z. The additional cell condition is only an interval
restriction on log(d0 z), hence a fragment of the original product bin.
It does not impose a new origin-dependent restriction. The fixed other
edge's frozen gates likewise depend only on v in that group.
Thus the specific joint gate dependence identified in the parent is
removed with the weighted error (9). Exact block indicators can be
retained in the bounded endpoint functions for each fixed block origin.
Replacing their coverage by M would still require a separate estimate.

Two substantive gaps remain:

- Arithmetic cancellation must retain the padding and other-label
  divisibility mass and the two 1/L row savings when groups are summed.
  A bounded-function per-group o(1) does not establish that estimate.
- The m cells per edge, their pairings, and the choice of epsilon must
  fit a final bound with one constant independent of J,W. Finiteness
  at fixed J,W does not justify multiplying the target by m or m^2.

The fully lit (omitted-set-empty) terms also remain in the signed target.
Neither this partition nor gate separation bounds their contribution.
The next bounded check is a normalized aggregation argument on the
frozen cells that preserves the original arithmetic mass and charges
the cell count. If those costs cannot be paid, record the first failed
inequality instead of treating pointwise gate separation as a proof.

Prepared on 2026-12-02 in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. /root proposed the
symmetrically shifted kernel, cell construction and cross-error bound;
/root/binary_transfer_audit checked kernel positivity and relative
variation; /root/derivative_check checked the pointwise two-row error
and deletion transfer; /root/derivative_audit checked the surviving
arithmetic interface and normalization. These are preparation
contributors, not independent lab reviewers. The parent preserves
OpenAI's adopted source attribution and earlier transitive lineage.
This is a written source-relative deduction, with no numerical experiment,
compiled formal proof, independent lab assessment or new GRH assumption.
