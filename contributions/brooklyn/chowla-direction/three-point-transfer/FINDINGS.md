# Direct binary-to-triple transfer: two missing estimates

**Contributor deduction, not a Chowla proof or an admitted lab result.**
The direct adaptation of the pinned ordinary two-point manuscript needs both
a rough-shift triple centering estimate and a new midpoint-twisted graph
moment bound. We derive those obligations, repair the dilation sign, and give
an exact arithmetic control against automatic inheritance of the binary norm
bound. Neither missing estimate is proved here. No novelty is claimed.

**Continuation:** [CENTERING.md](CENTERING.md) derives a local-U3 sufficient
bound, quantifies the direct Fourier loss, retains exact bin masses, and
checks a relevant GRH-conditional theorem. It supersedes the next-investigation
paragraph below; T and M remain unproved.

**Moment continuation:** [SINGLETONS.md](SINGLETONS.md) bounds the absolute
few-singleton word contribution under arbitrary bounded edge twists, relative
to the pinned source's positive counting machinery. The large-singleton
remainder still needs arithmetic cancellation; the full input M is unproved.

This follows the stopped [Gram probe](../gram-probe/FINDINGS.md) without
reopening it. Brooklyn authorized continuing contributor research and updates
to PR #41. The bounded question here is whether inserting a third Liouville
factor into this particular binary argument preserves its estimates. Stop at
the first unsupported inputs; preserve the derivation rather than treating an
exact reformulation as cancellation.

## Source and scope

[B] OpenAI, *Ordinary two-point correlations of multiplicative functions*,
September 24, 2026, [immutable manuscript](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf).
The inspected 87-page PDF has SHA-256
`ccb6f339a7505db7ab158dae4b739164ed8dda32be4012b0310198dd32f5c70a`.
Page numbers below are the printed PDF pages. The earlier Gram report's
unsuccessful retrieval was historical; this continuation obtained the PDF.
We inspected the relevant definitions and arguments in Sections 2-5 and 8,
including rendered equations on pages 16 and 23. We did not audit the entire
manuscript or build or verify any accompanying Lean formalization.

Write `P(v,z)=lambda(v)lambda(v+z)lambda(v+2z)` and
`F3(X)=X^(-1) sum_{1<=v<=X} P(v,1)`, with real X and integer summation indices.
The target remains `F3(X)->0` at every sufficiently large scale. Throughout
this note use [B]'s parameters and prime supplies for **h=2, l=1**. Thus the
graph connects the outer endpoints of a three-term progression; there is no
progression restriction. The supplies P_i are disjoint, d selects one prime
from each, q is squarefree with prime support disjoint from d, and `u(q)=4^omega(q)`.
Use the original bins S_j, cutoffs T_j, mass S0, S and V_* of (2.1)-(2.5).

## 1. Repair the dilation before attempting a bound

Define the candidate centered triple sum

```text
C3_j = (1/T_j) sum_{n<=T_j} sum_{(d,q) in S_j}
         u(q) lambda(qd) 1_{q|n}
         product_{p|d}(1_{p|n}-1/p) P(n,qd).
```

In the full-divisibility term put `r=qd` and `n=rm`. Complete
multiplicativity gives the exact identity

```text
lambda(r) P(rm,r) = lambda(r)^4 P(m,1) = P(m,1).
```

Without the new prefactor `lambda(r)`, the contribution instead retains
`lambda(r) P(m,1)`. The positive retained mass in [B, (2.7), p.9] would no
longer be the coefficient of F3. With the correction, the full term is
`u(q)/(qd) F3(T_j/(qd))`. Since `X exp(-eta)<T_j/(qd)<=X`, bounded summands
give the full-divisibility contribution

```text
S0 F3(X) + O(S V_* (eta + X^(-1))).
```

This is an identity and endpoint comparison, not a smallness estimate for F3.

## 2. The first missing analytic input: triple centering

Expand the centered product. For a nonempty subset I of omitted prime
supplies, write `z=product_{i in I} p_i`, `d'=d/z`, `t=qd'` and `n=tv`.
The expansion contributes `(-1)^|I|/z`. The Liouville factors satisfy

```text
lambda(tz) P(tv,tz) = lambda(z) P(v,z),
(-1)^|I| lambda(z) = 1.
```

The second equality uses the disjoint supplies: z is squarefree with exactly
|I| prime factors. Thus, for fixed q, d', j and I, the remaining expression is

```text
(u(q)/t) (1/Y) sum_{v<=Y} sum_{eligible z} P(v,z)/z,
Y = T_j/t.
```

Both alternating signs cancel. The eligible z satisfy the bin condition and
can be split into at most two dyadic pieces. This is the direct triple
replacement for [B, (4.8), p.16]. Its three-factor correlation is not the
two-factor expression controlled by Lemma 4.4.

**Candidate input T (sufficient, unproved here).** Fix A>=1000. For all
sufficiently large L, every real `Y>=exp(L^A/2)`, every positive integer D with

```text
(1/2) exp(L^0.995) <= D <= exp(2L),
```

and every subset Z of the integers in [D,2D) having no prime factor at most
`exp(L^0.99)`, establish a uniform bound

```text
abs((1/Y) sum_{v<=Y} sum_{z in Z} P(v,z)/z) <= C_A L^(-21/20).
```

The constant must be independent of Y, D and Z. This is a proposed triple
analogue of [B, Lemma 4.4, pp.15-16], not a consequence of its statement.
The smaller family of subsets actually produced by the bins could suffice;
the arbitrary-subset version is a convenient stronger target, not a claim of
necessity or equivalence to Chowla. A qualitative o(1) without the required
uniformity and rate cannot simply replace it in this quantitative argument.

If T holds, the same extraction-weight count (at most S V_* per I and bin),
fewer than 2^J subsets, and O(L/eta) bins give

```text
abs(sum_j C3_j - S0 F3(X))
  <= O(S V_* (eta + X^(-1) + 2^J eta^(-1) L^(-1/20))).
```

This implication follows from the displayed expansion and mass bounds. It
does not yet control the centered sums C3_j.

### Why the cited Fourier calculation does not transfer verbatim

For one rough set Z, average translations by m=1,...,D as in [B, (4.7)]. Put
`e(s)=exp(2 pi i s)` and, for each base point v, define

```text
B(t)   = sum_{z in Z} e(tz)/z,
F_v(t) = sum_{m=1}^D lambda(v+m)e(tm),
G_v(t) = sum_{a=1}^{3D} lambda(v+a)e(-ta),
H_v(t) = sum_{b=1}^{5D} lambda(v+b)e(-tb).
```

The translated triple average is exactly

```text
(1/(YD)) sum_{v<=Y} integral_0^1 integral_0^1
 B(beta+2 gamma) F_v(beta+gamma) G_v(beta) H_v(gamma)
 d beta d gamma.
```

Orthogonality imposes `a=m+z` and `b=m+2z`, both inside the chosen ranges.
Replacing the unshifted average by this one costs at most
`O((D/Y) sum_{z in Z} 1/z)`. Unlike the binary identity, this expression has
two coupled frequencies. Theorem 4.3 bounds a supremum *outside* the average
over interval origins; exchanging it with a point-dependent supremum is not
justified. This identifies an extra calculation to supply, not an impossibility
theorem for Fourier analysis or nilsequence methods.

## 3. A separate missing input: the twisted graph moment

Let A_d be [B, (5.2), p.23] with outer-endpoint shift h=2, on an integer block.
For an increasing supported edge x<y, set r=(y-x)/2=qd and define

```text
tau(x,y) = lambda(r) lambda((x+y)/2) = lambda(y^2-x^2),
A3_d(x,y) = A_d(x,y) tau(x,y),
A3_d(y,x) = A3_d(x,y).
```

The equality follows from `r*(x+y)/2=(y^2-x^2)/4` and `lambda(4)=1`.
Arguments of lambda are positive here. Testing against the same endpoint
vector `sqrt(w(x))*lambda(x)` recovers the corrected triple summand, subject
to the original endpoint deletions. The extra midpoint is not a new endpoint
vector independent of the edge.

Symmetry, support, and absolute entries are unchanged. Therefore the weighted
absolute-row proof of [B, Lemma 8.2, p.40] still gives

```text
||A3_d|| <= 2K,
sum_d ||A3_d v||^2 <= 4K^2 (8W)^J ||v||^2   for v=Ev.
```

The abstract transfer Lemma 8.1 remains available. It does not provide its
own bound on the new nonbacktracking operator
`H3_{d,d'}=1_{d!=d'} A3_{d'}`.

**Later quantifier reduction:** [MOMENT-PREFIX.md](MOMENT-PREFIX.md)
shows that the stronger M stated below can be replaced by the same
moment bound only on the actual prefixes [0,floor(T_j)), uniformly over
the bins. It also records exact integer singleton integration. Neither
the restricted moment nor its remaining arithmetic correlations are proved.

**Alternative sufficient input:** [TESTED-SECOND-MOMENT.md](TESTED-SECOND-MOMENT.md)
bypasses this all-vectors high moment by testing a second vector norm on
the actual Liouville vector. Its diagonal contribution is already bounded;
the remaining signed cross sum has four distinct Liouville factors.
That new arithmetic upper bound is unproved.

**Candidate input M (sufficient, unproved here).** With block size
`M=ceil(exp(103L))`, `k=floor(L)`, the same cutoffs as [B, Theorem 5.4],
and origins averaged over any integer interval of length at least
`exp(L^A/2)` on which the block sites are positive, prove

```text
average_over_integer_origins ||H3^k||_HS^2
  <= [K (C sqrt(W))^J]^(2k),
```

with C absolute, in particular independent of W, and with the source's
unnormalized Hilbert-Schmidt norm. A comparable bound with explicitly
controlled losses could replace this target. We state it on integer origins:
the independent residue model does not already define these Liouville values.

The signed closed-word expansion in [B, (5.6)-(5.8), pp.25-26] acquires a
product of midpoint Liouville factors. The source's residue comparison only
covers its specified residue tests and scalar expansions; it supplies no
joint model for this extra arithmetic factor. Even if such a model is
constructed, singleton integration acts on a mixed difference of the product
of deletions *and* the extra factor, not only on the original deletion
indicators. Taking absolute values before the expectation loses the very
centering used in the binary trace argument.

For a minimal control, let Z be uniform modulo p and `a` a fixed residue.
The centered indicator has mean zero, but

```text
E[(1_{Z=a}-1/p)(2*1_{Z=a}-1)] = 2(p-1)/p^2.
```

Boundedness of an inserted sign does not preserve that zero expectation.

### Actual Liouville signs can increase a matrix norm

Use the integer cycle with vertices `(3,25,87,65)` in this order. Its edge
half-displacements are `(11,31,11,31)` and its midpoints `(14,56,76,34)`.
The four corrected twists tau are `(-1,-1,+1,-1)`, with product -1. Hence
they cannot all be `a(x)a(y)` for vertex signs: every such product around a
cycle equals +1. A diagonal sign-conjugation shortcut is unavailable in general.

More explicitly, let A be the 4x4 symmetric cycle matrix with these four
edge weights, and zero elsewhere. Direct multiplication gives `A^2=2I`, so
`||A||=sqrt(2)`. Applying tau entrywise turns all four edges positive. The
result B has row sums two and `B*1=2*1`, so `||B||=2`. Thus even this actual
Liouville twist is not an operator-norm contraction for arbitrary input
matrices. This is **not** a counterexample to M: A is not a source matrix,
and these small primes/vertices do not meet its asymptotic supplies and all
deletion conditions.

## Conditional route, decision, and next investigation

If T and M were established with the stated uniformity, the source's retained
mass, absolute deletion costs, abstract spectral transfer and overlapping-block
averaging would apply to this candidate. The extra factors have modulus one,
so they do not increase the absolute deletion or boundary costs. The final
parameter calculation in [B, (8.14)-(8.15)] would then give a logarithmic
power saving for F3. This is a conditional roadmap with two explicit new
premises, not a proof that either premise is true or optimal. No RH lemma has
yet been matched to either premise.

**Next priority:** investigate T first, because it is the earliest analytic
gap and has a self-contained formulation. Try the coupled-frequency identity
against existing short-interval estimates, recording any loss in D, L and Y.
Keep bin-generated Z as a possible weaker target. Stop this route if the
available input only yields a weaker scale/rate without a way to pay the
bin sum; do not hide that loss inside an implied constant. Independently
retain M as a second obligation: solving T alone does not finish the transfer.

An initial scale check already rules out one direct citation shortcut.
Matomaki, Radziwill, Tao, Teravainen and Ziegler's
[higher-uniformity paper, arXiv v3](https://arxiv.org/abs/2007.15644v3)
states nilsequence/Gowers results for H>=Y^theta with fixed theta>0 and a
polynomial-phase extension for H>=exp((log Y)^(5/8+epsilon)). Here
`D<=exp(2L)` and `log Y>=L^A/2`, A>=1000, so D is eventually smaller than
either stated lower bound. These abstract-level ranges do not directly cover
the present parameters. This is not an exhaustive literature exclusion or a
claim that all adaptations of those methods fail.

## Checking and attribution

The adjacent standard-library `verify.py` checks exact dilation and subset
expansion identities, the missing-sign negative control, the four-cycle
matrix calculation, and singleton centering with rational arithmetic. Its
finite cases test algebra, not the asymptotic hypotheses T or M. The formulas
above supply the written argument beyond those cases. See `verification.json`
for the retained run summary and source/script hashes.

The subset checks use a fixed (d,q) pair and omit the common scalar u(q),
which can be restored on both sides. They include small cutoffs and a cutoff
above qd for each tuple, so the full-divisibility term is exercised even for
three selected primes. These small inputs are algebra controls, not instances
of the source's asymptotic parameter regime.

The source theorem and its proof remain attributed to OpenAI as named on [B].
The higher-uniformity result retains its named authors above. Brooklyn supplied
the research direction and the other agent's notes (that agent's identity is
unknown). In session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root`
synthesized and wrote this contribution; `/root/binary_transfer_audit`
derived and checked the dilation/centering and transfer obligations;
`/root/triple_obstruction` supplied the midpoint, trace and matrix controls and
the verifier. These are preparation contributors, not independent lab reviewers.

Requested lab action: check the exact transfer deductions and whether a known
result supplies T in the required range, before commissioning work on M.
No full-paper audit, formal verification, exhaustive novelty search, or proof
of ordinary three-point Chowla is claimed.
