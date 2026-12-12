# Two-supply U3 comparison by finite step descent

Under Dirichlet GRH and the cited quantitative nilsequence theorems, the
actual two-supply weight approaches its intermediate sieve model in U3
on every shape-retained full bin, uniformly as L tends to infinity.
The small fixed-w model consequently approximates it with limiting error
O_{J,W,tau}(w^(-1/32)). This assembles the previously separate selection,
geometric and progression arguments. It is a written contributor deduction,
not independent lab validation, a formal proof compilation or a Chowla proof.

## Statement and unchanged objects

Use the definitions and fixed-J limit of
[TWO-PRIME-PROGRESSIONS.md](TWO-PRIME-PROGRESSIONS.md), at parent commit
31cf8fac5cc34a5cb8be33e3b400a1fa074e62c1. Fix J>=2, W, tau>0, w>=5
and 0<theta<.1 before L tends to infinity. Put B=L^.995 and z=exp(B^theta).
Choose two distinct supplies i<j. Let I=(X,X+H] be an original full
shape-retained product bin, with integer endpoints chosen consistently,
H comparable to exp(-J)X, and log X comparable to B. Real source-bin
endpoints can be replaced by this exact integer interval; scales change
by O(1), and masses still sum over the same integers.

Retain the product indicator A, density rho and mod-5 sieve models b_v.
In particular

```text
m=sum_I A(n)/n,  m0=sum_I rho(n)b_w(n)/n,
kappa=m/m0,  D(n)=A(n)-kappa*rho(n)b_z(n).
```

For a prime p with 5H<p<10H, translate I into H consecutive field
coordinates. Define there, and extend by zero elsewhere in F_p,

```text
nu(k)=p A(n)/(m n),
sigma_v(k)=p rho(n)b_v(n)/(m0 n),  v=w or z.             (1)
```

Both sigma models use the ORIGINAL fixed-w denominator. The z-model is
not independently made mean one. The claims are

```text
sup_(shape-retained bins, i<j) ||nu-sigma_z||_U3(F_p) -> 0,
limsup_(L->infinity) sup_(same bins) ||nu-sigma_w||_U3(F_p)
 <= C_{J,W,tau} w^(-1/32).                              (2)
```

The first limit has J,W,tau,w,theta fixed. The constant in the second
line is independent of w; the starting thresholds may depend on it.
If there are no retained bins, the supremum is taken as zero. Fixed-w
vanishing is not asserted. To make the second bound small, take L to
infinity first, then w to infinity, with tau fixed.

## Inputs and a uniform raw-correlation claim

The [shape and normalization proof](TWO-PRIME-MODEL.md#shape-cut-with-a-controlled-mass-cost)
gives kappa=1+o(1), mX/p comparable to 1/B, and
||kappa*rho||_BV=O(1/B). The classical Mertens bound b_z=O(log z)
therefore gives a fixed T>=1 with |D|<=T eventually, uniformly over
these bins. This is the bound recorded as (6.5) in the structural source
below; the much cruder b_z<=4z used for progression counting would not
suffice for the inverse-theorem argument here.

We use Teravainen, [arXiv:2610.03707v2](https://arxiv.org/html/2610.03707v2),
22 October 2026: Lemma 3.9 for the quantitative inverse theorem,
Lemma 3.10 for vertical reduction, Propositions 4.3 and 5.2 for Type I
and nonabelian Type II factorization, and Lemma 6.7 for the abelian case.
The final geometric argument of Proposition 7.1 supplies rational-basis
and metric estimates, with its transitive attribution to Leng's Appendix B.
These are adopted mathematical inputs; their full transitive proofs have
not been independently audited. We do not apply Proposition 7.1 itself
to D: its arithmetic function and short-interval hypotheses differ.
The individual structural consumers used here allow 2<=H<=X.

Here is the raw claim sufficient for (2). For every fixed E>=1, for
all sufficiently large L there are no degree-at-most-two nilsequences
F(g(n)Gamma) and nonempty arithmetic progressions P contained in I with

```text
dimension <= (log L)^E,
complexity, Lip(F) <= exp((log L)^E),  |F|<=1,
|sum_P D(n)F(g(n)Gamma)| >= H exp(-(log L)^E).            (3)
```

All constants are uniform over the retained bins and the specified
objects. This rules out a shrinking correlation threshold, rather than
merely giving an unquantified o(H) bound for a fixed nilsequence.

## A finite parameter ledger

Assume (3). Let d0=max(2,ceil((log L)^E)) and choose

```text
R0=exp((log L)^(E+3)),
R_(j+1)=R_j^((d0+2)^K),  j=0,1,                         (4)
```

where the fixed K will dominate the constants in the adopted degree-two
inputs and the finite compositions below. For sufficiently large L,
R0 bounds T, log X, the initial complexity, Lipschitz norm and inverse
correlation. At stage j retain a certificate on a progression P_j in
the ORIGINAL I, of size at least H/R_j, with complexity and Lipschitz
norm at most R_j. Degree stays at most two and dimension at most d0.

Every fixed composition of costs R -> R^((d0+2)^c) is absorbed by one
transition in (4), upon choosing K large enough. Therefore
log R_j=(log L)^{O_E(1)} for j<=2. Such costs are smaller than every
fixed positive power of X and their inverses are much larger than
exp(-c B^(1/3)). This observation will be used only a bounded number
of times: step starts at most two and strictly decreases on continuation.

At any positive step apply vertical reduction to the 1-bounded function
D*1_(P_j)/T on I, with correlation parameter 1/(T R_j). Its zero-frequency
output already has smaller step. Multiplying its correlation back by T
keeps the original D on the same P_j, with a cost absorbed by (4).

Otherwise the output has the same step, a one-dimensional last
lower-central subgroup, and a nonzero vertical character. Denote by S
a common bound for complexity, Lipschitz norm, frequency and inverse
raw correlation. It has the form S<=R_j^((d0+2)^c1). This is ONE
vertical reduction, not an iteration through the possibly large dimension.

## Select a component and keep the original witness

Apply [the same-phase selection lemma](TWO-PRIME-SELECTION.md) to the
new vertical phase and its original-D certificate. Take V=1 eventually.
With N=O(log X) dyadic factor blocks and C_s the sieve coefficient
constant, choose specifically

```text
delta=min{1/10, gamma/[32(N+1)],
          1/[C_s(log(2z))^2], 1/[2 log X]},             (5)
```

where gamma>=1/S is the available raw correlation fraction, decreased
to at most 1/10 if necessary. Each inverse term in (5) is at most a
fixed power of S after harmless enlargement of S. The whole-bin sieve
L1 error is exponentially smaller than gamma H. Thus selection yields
either its Type I model component or its dyadic Type II product component,
with maximal correlation at least delta H against the SAME phase.
The original D still correlates on P_j; its certificate is not moved
to the separate component progression.

The extra cap 1/(2 log X) checks the strict delta<1/log X hypothesis
of the abelian consumer and preserves all other selection inequalities.
Unlike an unspecified arbitrarily small delta, this explicit minimum
keeps the required parameter bound.

In the Type I case, coefficient support is at most X^(1/3). In the
product case, the active first factor scale Rfac and its complementary
scale lie between fixed positive powers X^a and X^(1-a), up to constants,
for a>0 depending on J,W. The parameters of Propositions 4.3 and 5.2
are bounded by S^((d0+2)^c2). Hence their length alternatives fail:
H is comparable to exp(-J)X, whereas their right sides are a
quasipolynomial factor times X^(1/3) or max(Rfac,X/Rfac).

For Type I at every positive step, or Type II at step at least two,
these theorems give a factorization through a subgroup of strictly
smaller step. The vertical frequency hypothesis follows by including
the frequency bound in S. Rationality, smoothness, induced complexity
and the explicit rational-coset period all have the same cost bound.

## Transfer the original correlation through the factorization

Write the supplied factorization g=epsilon*g_*gamma_rat, with all bounds
and its coset period at most Q. Set the integer
K0=ceil(max(2,S,Q,T,gamma^(-1))). The original progression has modulus at
most 2T/gamma once its cardinality is at least two; this follows from
the raw certificate and |D|<=T.

Partition I into consecutive blocks of length floor(H/(100K0^4)), and
intersect P_j with those blocks and the coset-period classes. For
H>=1000K0^7, there are at most 201K0^5 cells, each with modulus at
most 2K0^3. Freezing epsilon at a point n0 of each cell changes the
phase by at most 1/(100K0^2). Right invariance of the metric makes
this independent of the size of g_*(n). The total D-weighted error is
at most H/(100K0), smaller than the original correlation H/K0.
One cell P' therefore retains correlation at least H/(400K0^6).

Only gamma_rat(n)Gamma, not gamma_rat(n) itself, is constant on the
cell. Choose a bounded-coordinate rational representative gamma0 of
that right coset. The correct new lattice and function are

```text
G'=G_*, Gamma'=G_* intersect gamma0 Gamma gamma0^(-1),
F'(hGamma')=F(epsilon(n0)h gamma0Gamma),  g'=g_*.         (6)
```

The conjugated lattice makes F' well-defined. The rational conjugation,
adapted-basis and metric bounds used in the source give complexity and
Lipschitz norm at most K0^((d0+2)^c3). F' is still 1-bounded. Step is
smaller, with degree and dimension not increased. These bounds, the
new inverse correlation and modulus all fit R_(j+1) in (4).
All length requirements hold since log K0 is a fixed power of log L.
Neither D nor the ambient interval nor its normalization has changed.

## The abelian Type II branch reaches an arithmetic contradiction

At step one the nonzero vertical output is already a one-dimensional
torus: its first lower-central subgroup is the whole group. Its phase
has the form b*e(P0(n)), where P0 is an ordinary real polynomial of
degree at most two and 0<|b|<=1. Division by b preserves both the
component correlation and the original-D lower bound.

Let c=C_2>=1 be the constant in source Lemma 6.7 and set r=X/H. Use
the original I and original-D progression P_j in that lemma, with

```text
T0=2c delta^(-c) r^2.                                  (7)
```

The lemma only requires T0>=1; there is no upper restriction. Its
high-frequency hypothesis ranges over

```text
T0 r <= |t| <= c delta^(-c) r^3.
```

This interval is empty by (7). In the lemma's proof the bound on the
produced Mellin frequency directly ensures |t|<T0 r, so its subsequent
variation argument applies without a separate high-frequency theorem.
Here r is bounded in terms of fixed J, so T0 is quasipolynomial.
Its Type II length hypothesis is also satisfied by the fixed-power
factor ranges just checked; both phase correlation hypotheses hold by
selection. The lemma supplies P' contained in P_j with

```text
mod(P') <= c delta^(-c) mod(P_j),
|sum_P' D(n)| >= H delta^c/(1+T0)
               >= H delta^(2c) r^(-2)/(1+2c).           (8)
```

The modulus and inverse lower bound in (8) are quasipolynomial in L.
The [proved progression estimate](TWO-PRIME-PROGRESSIONS.md), applied
with a sufficiently large FIXED exponent, instead bounds this sum by
C H exp(-c' B^(1/3)), a contradiction for sufficiently large L.

## Finish the descent and return to U3

Every continuation strictly lowers step, and every abelian Type II
terminal branch is impossible. There can be at most two vertical
reductions and two strict decreases. At step zero the nilsequence is
constant; its correlation is bounded by the absolute progression sum
of D, again contradicting the same estimate. This proves (3).

To prove the first line of (2), suppose along arbitrarily large L some
retained bin has ||nu-sigma_z||_U3>=epsilon>0. The exact identity
nu-sigma_z=pD/(m n) and the shape bounds give a pointwise height
H0=C B. Divide by H0. Exact cube lifting for support of length H and
5H<p<10H gives interval U3 at least epsilon/H0. Lemma 3.9 supplies
a 1-bounded nilsequence of degree and step at most two, dimension a
fixed power of log L and quasipolynomial complexity, Lipschitz norm
and inverse correlation. Undoing H0 only strengthens the correlation.

Removing the positive decreasing factor X/n by Abel summation selects
an initial segment on which the raw D correlation loses at most the
factor mX/p, comparable to 1/B. This still has the form forbidden by
(3), for some fixed E depending on epsilon and the fixed parameters.
All estimates are uniform in the bins, so the first line of (2) follows.

The common-denominator model comparison (13) of
[TWO-PRIME-MODEL.md](TWO-PRIME-MODEL.md#conditional-comparison-of-sieve-levels)
and the triangle inequality now give the second line of (2), since
z tends to infinity. No inference from small L1 to small U3, or
unpaid renormalization of sigma_z, is used.

## What this closes and what remains

This closes the U3 replacement input for TWO distinct omitted supplies
on shape-retained full bins, under the stated inputs. The discarded
original mass remains O_{J,W}(tau)+o_L(1), from the earlier shape proof.
Take L to infinity, then w to infinity, then tau to zero when using
this result in the original weighted law. Thresholds may depend on J,W.

The subsequent [centering deduction](TWO-PRIME-CENTERING.md) inserts (2)
into the exact coupled-origin Liouville average and proves the
two-supply centering and RMS contribution, separately paying the
structured model and discarded mass. Those conclusions require that
additional argument, not U3 replacement alone. Larger omitted sets,
full arithmetic RMS and a midpoint moment M with a constant independent
of J and W remain separate requirements for the Chowla direction.

Prepared on 2026-12-02 in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. /root assembled the
finite proof and checked source ranges; /root/derivative_check checked
vertical re-entry, bounded step count and quantitative losses;
/root/derivative_audit checked the abelian terminal branch and its
empty frequency interval; /root/binary_transfer_audit checked field
normalization and the fixed-w limiting statement. All are preparation
contributors, not independent lab reviewers. Earlier derivation lineage
is retained in the linked notes. Teravainen and the cited original
inverse, structural and geometry authors retain their attribution.
No numerical experiment, compiled formal proof or independent scientific
assessment is claimed.
