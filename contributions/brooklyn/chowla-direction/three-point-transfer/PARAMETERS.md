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

## Stop planning the rate; address the arithmetic input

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
