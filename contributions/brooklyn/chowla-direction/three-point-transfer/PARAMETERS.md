# A slower-layer conditional error budget

This follows [CENTERING.md](CENTERING.md) at
`f551353572c1dd1d294bb04dc2e9a227df96677c`. The bounded question is whether
the original number J of prime supplies unnecessarily forces a power-of-L
centering estimate. **The error budget can accommodate a slower rate. No
arithmetic cancellation estimate, twisted moment bound, or Chowla proof is
obtained.**

All source references below are to [B], the immutable OpenAI manuscript
identified and hashed in [FINDINGS.md](FINDINGS.md). We inspected the relevant
parameter uses, not the correctness of the entire source proof. Changing its
definition (2.1) is a proposed adaptation, not an application of its theorem
unchanged.

## Keep the construction, reduce the number of supplies

For fixed kappa>0 and fixed sufficiently large W, set

```text
J=floor(kappa log log L), eta=exp(-J), K=exp(4J).
```

Keep delta=1/200, L=(log X)^(1/A), H0=exp(L^(1-delta)), and choose
A>=1000 with A>C1+20 as required by source Lemma 3.1. Keep the trace
exponent k=floor(L) and the block size from the source. Keep the
padding prime set Q extending up to exp(L); do not truncate Q at the last
selected prime supply. For all sufficiently large L,

```text
J>=1, 6WJ<=delta log L, J=O(log L).
```

The supply endpoints Y_i=L^(1-delta) exp(6Wi) still satisfy Y_J<=L.
Changing J changes d, the bins, the relative-error probability law nu and
the twisted matrices. All proposed arithmetic premises below concern this
**new family**, not the old family's quantities.

## Dependency audit

| Source location | Inspected requirement and effect of smaller J |
| --- | --- |
| (2.1)-(2.3), pp.7-8 | Y_J<=L, W<=V_i<=2W, log d<2L; no need for Y_J to approach L. |
| Lemma 2.2, pp.8-9 | Retained mass uses log d<2L and the unchanged padding law. |
| Lemma 3.1 and corollaries, pp.10-12 | Circuit/coefficient budgets use J=O(log L) and 6WJ<=delta log L. |
| Lemma 4.5, pp.17-18 | Padding anti-concentration uses eta<=1; same-bin divisors differ in logarithm by at most one. Its L^(-1) estimate retains the full Q supply. |
| Lemma 4.6, pp.19-21 | Deletion costs use the preceding upper bounds and polynomially many bins. |
| Lemmas 5.2-5.3 and trace expansion, pp.22-25 | Slot and circuit counts need J=O(log L), not a matching lower bound. |
| Lemma 6.3, p.30 | Witness selection needs L^(3/20)/J>L^(1/12); smaller J helps. |
| Lemmas 6.2, 6.5, pp.28-33 | The large-prime savings use unchanged H0 and fixed powers of L. |
| Lemma 7.2, pp.35-36 | Forest count is exp(Ck) per column, hence exp(CJk); sublinear powers of L are absorbed into Ck, independently of J. |
| Lemma 7.3 and (7.7), pp.37-38 | Padding uses its cutoff. External exp(108L) is absorbed using only J>=1 and k>=L/2; the remaining (2W)^(L^(1/4)/2) is at most exp(k) eventually for fixed W. |
| Lemmas 8.1-8.2 and block transfer, pp.39-42 | Abstract transfer, absolute row estimates and boundary counts remain compatible with J>=1 and polynomial-in-L prefactors, conditional on the new moment input. |
| Final conversion, p.43 | The original equality for J is used to obtain a power of log X. It must be replaced by a power of log log X. |

No conflicting lower bound J comparable to log L was found in this audit.
The table is a dependency check, not a replacement proof of every structural
lemma. The binary high-trace argument in particular does not prove the new
Liouville midpoint-twisted estimate M.

## Explicit conditional calculation

Suppose the audited retained-mass, deletion and block-transfer bounds are
established uniformly for this modified construction. Suppose additionally:

1. The relative-error RMS in [CENTERING.md, (R)](CENTERING.md) is at most
   epsilon(L) for the newly defined groups and weights.
2. The new midpoint-twisted moment input M holds with an absolute constant
   that is independent of W, as required to choose W after that constant.

Combining the exact mass identity with those hypotheses gives

```text
|F3(X)| << eta + 2^J epsilon(L)
          + 2^J (K^(-1)+L^(-100)+exp(-2WJ))
          + (K/eta)(C3/sqrt(W))^J
          + exp(-L^0.9)+X^(-1).                              (P)
```

This replaces the old uniform-per-bin centering term; it does not add that
old term back. The full-divisibility cutoff error is included in eta+X^(-1),
using S0>=S V_*/2. Choose W so large that
`exp(5) C3/sqrt(W)<=exp(-1)`. For fixed W and kappa, all terms in (P)
except the RMS contribution are eventually O(exp(-J)). Hence

```text
|F3(X)| << exp(-J)+2^J epsilon(L).
```

If an arithmetic estimate supplies `epsilon(L) << (log L)^(-a)` for some
fixed a>0, the right side is

```text
O((log L)^(-kappa) + (log L)^(kappa log 2-a)).
```

It tends to zero for 0<kappa<a/log 2. Balancing the two exponents gives

```text
kappa=a/(1+log 2),
|F3(X)| << (log log X)^(-a/(1+log 2)).                       (C)
```

Here log L=(log log X)/A with fixed A. Floors change only constants.
For a=1/2 the conditional exponent is `1/(2(1+log 2))`. This comparison
matches the *rate* of the GRH-conditional Fourier lead in CENTERING.md;
it does not turn that Fourier theorem into the arithmetic RMS premise.
The premise must be proved at the chosen kappa, or uniformly over a range
that includes it; a bound for a different J cannot simply be reused.

## Fixed-count order of limits

**Later fixed-count audit (2026-12-02).** The following order of limits
removes a rate requirement in the conditional implication. It does not
supply its arithmetic premises. Fix A and W once, then an integer J>=1,
and let L tend to infinity with

```text
eta=exp(-J), K=exp(4J), k=floor(L), M=ceil(exp(103L)).
```

The prime supplies, bins, padding, trace exponent and matrices still
depend on L: fixing their count does not freeze the graph or the shifts.
The upper requirements 6WJ<=delta log L, J=O(log L), and
J<L^(1/15) eventually hold for each fixed J. There is no new lower
requirement that J grow in the inspected structural calculations.

The relevant constant audit is more specific than just substituting
fixed J into (P):

| Interface in [B] | Dependence retained in the adapted implication |
| --- | --- |
| (2.3), Lemma 2.2 | V_i in [W,2W] and S0>=S V_*/2 retain absolute mass factors. |
| Lemmas 3.1, 4.5, 4.6 | Slot/circuit counts use the upper bounds on J; padding uses eta<=1. Deletion losses keep their explicit 2^J(K^(-1)+L^(-100)+exp(-2WJ)). |
| Lemma 8.2 | The midpoint signs preserve absolute entries: row bounds are 2K and 4K^2(8W)^J, with no additional J-dependent prefactor. |
| Lemma 8.1 and Proposition 8.3 | Assuming M with a single absolute constant C_M, Markov gives exceptional fraction exp(-2k), and C3=3 max{2,2 sqrt(8),e C_M} works for every J>=1, W>=10. |
| Proposition 8.4 | Each retained bin is bounded by O(SK(C3 sqrt(W))^J/L+exp(-L)). The exceptional-block and endpoint factors are polynomial in L and are absorbed by exponential savings. |
| (8.14)--(8.15) | At most 1+100L/eta bins and S0>=S V_*/2 yield (K/eta)(C3/sqrt(W))^J. The declared outer constant depends on fixed h,l,W, not J. |

The binary trace bookkeeping absorbs exp(CJk) into C^J after the 2k-th
root. Absorbing exp(108L) uses J>=1 and k>=L/2; absorbing
(2W)^(L^(1/4)/2) enlarges the threshold for fixed W, not the absolute
trace constant. These checks explain the source's uniformity. They do
**not** prove the new midpoint-twisted M. That premise must have C_M
independent of both J and W; uncontrolled constants C_M(J) would not
justify the outer limit or the fixed choice of W.

The later [prefix-only moment reduction](MOMENT-PREFIX.md) shows that
the new moment is needed only on [0,floor(T_j)), uniformly over the
actual bins, with log T_j=L^A+O(L). These prefixes exceed exp(L^A/2).
The much smaller block size exp(103L) cannot replace their origin scale.
The existing untwisted weight comparison still covers its own translated
intervals. Absolute residue/deletion comparisons remain valid for their
stated tests; they do not turn midpoint Liouville factors into residue tests.

Accordingly, conditional on the attributed mass/deletion bounds and M
with the above uniform constant, (P) has an outer constant C_W independent
of J, for all sufficiently large L depending on J,W. Choose W once so
exp(5)C3/sqrt(W)<=exp(-1). If epsilon_J(L) is the actual relative RMS
for this fixed-J family, then

```text
limsup_{L->infinity} |F3(exp(L^A))|
 <= C_W [exp(-J)+2^J limsup_{L->infinity} epsilon_J(L)].    (FJ)
```

Thus proving epsilon_J(L)->0 for **every fixed J**, together with the
uniform moment premise, would allow J->infinity and prove the target.
The convergence rate and threshold for each J may depend on J. The
inequalities must hold at all sufficiently large scales, not merely on
a selected subsequence. More generally (FJ) suffices if the amplified
limsup RMS tends to zero in the outer J limit.

The [exact-weight single-prime refinement](SINGLE-PRIME-CENTERING.md#fixed-count-refinement-with-exact-harmonic-weights)
does give vanishing singleton centering for each fixed J under its GRH
and source assumptions. It removes the earlier O(eta) freezing error;
eta is constant in the inner limit. The subsequent
[two-supply deduction](TWO-PRIME-CENTERING.md) also proves vanishing
centering and RMS-square contribution for omitted pairs, under its
stated GRH and source inputs. The later
[fixed-subset extension](FIXED-SUBSET-CENTERING.md) covers all nonempty
omitted subsets, proving epsilon_J(L)->0 for every fixed J under those
assumptions. Thus the RMS term in (FJ) vanishes in the inner limit.
M with a constant independent of J and W remains unproved; the conditional
outer-limit implication is not a Chowla proof.

An alternative [tested second-moment route](TESTED-SECOND-MOMENT.md)
now reaches the same bin bound and (FJ) without the all-vectors moment M.
It needs (X2), an upper bound on a signed weighted four-factor cross sum,
with one constant independent of J,W. The diagonal part is already paid.
Neither (X2) nor M is proved; they are alternative sufficient inputs.
The later [shared-label bounds](SHARED-LABEL-BOUNDS.md) pay part of (X2)
with an absolute constant and a fixed-J negligible error. Its remaining
far, all-shared-divisible aggregate is still an arithmetic obligation.

This audit was prepared in session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`: /root synthesized the
quantifiers; /root/binary_transfer_audit checked the actual moment-to-block
transfer and constants; /root/derivative_audit checked source mass,
deletion, slot and trace bookkeeping. These are preparation checks,
not independent lab review or a full source-proof audit.

## Earlier next-step decision

The historical next-step discussion below is superseded by (FJ) and the
single-prime pilot; the remaining work is arithmetic, not another choice
of kappa.

The original power-of-L centering rate is no longer the first obstacle in
this conditional budget. The next bounded task should expand the weighted
RMS into its actual correlation sums and look for a valid arithmetic estimate
that respects the bin weights and coupled cutoffs. Check any use of ordinary
two-point results for growing shifts and extra factors; they are not generic
weighted-correlation bounds. If no suitable estimate is found, record the
specific missing statement without another parameter-only relabeling.

M remains an independent obstruction. No computational experiment was needed
for this dependency audit and elementary exponent calculation. The written
checks do not constitute a full proof audit or formal verification.

PR #41 was open/draft at f5513535 with no comments, reviews or inline threads
at this cycle's initial check. Contributors in session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`: `/root` synthesized the
conditional budget and scope; `/root/binary_transfer_audit` inspected
Sections 2-4 and 8 and derived the balanced exponent;
`/root/triple_obstruction` inspected the high-trace and forest counts in
Sections 5-7. These are preparation contributors, not independent lab
reviewers. Original source arguments remain attributed to OpenAI [B].
