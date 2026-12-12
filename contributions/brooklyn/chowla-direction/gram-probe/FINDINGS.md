# Result: the Gram encoding works; its arithmetic index does not force cancellation

We executed the [frozen contributor probe](PROTOCOL.md). It gives an exact
encoding of the ordinary three-point Liouville sum, a general algebraic
obstruction to using this encoding's integrality/index alone, and finite checks
on actual Liouville values. **No RH-compatible construction or proof of Chowla
was obtained. Stop this candidate at the hypothesis-mapping stage.**

This is user-authorized contributor research for PR #41, not an admitted lab
result or independent assessment. The negative conclusion concerns this one
construction and its tensor powers, not all RH-inspired approaches.

## Exact encoding and its limitation

For X positive, let B have columns `u_n=lambda(n)lambda(n+1)` and
`v_n=lambda(n+2)`, for n=1,...,X. Write `S=sum_n u_n*v_n`. More generally,
the following argument applies to any two sign columns u,v in `{−1,+1}^X`.
Let P and Q count the positive and negative products respectively. Then

```text
P+Q=X,  P-Q=S,
B^T B = [[X,S],[S,X]],
det(B^T B) = X^2-S^2 = 4*P*Q.
```

Thus the encoding is exact. But `S=o(X)` is equivalent to
`det(B^T B)/X^2 -> 1`. Assuming that determinant estimate would simply assume
the required cancellation in another form.

Here is the entire integral structure of this two-column matrix. Multiply
row n by u_n, an integer unimodular operation. The rows become `(1,+1)` or
`(1,-1)`. If P,Q are both positive, choose one of each type and subtract these
representatives from their repeated rows. All remaining rows become zero.
The two surviving rows form `[[1,1],[1,-1]]`. Subtracting the first column
from the second and the first row from the second gives Smith factors 1 and 2
(up to sign). Hence

```text
rank(B) = 2 and [saturation(B Z^2) : B Z^2] = 2, if P*Q>0.
```

If either count is zero, the columns are collinear, rank is one, and their
generated lattice is primitive with index one. Here saturation always means
the intersection of the rational column span with the ambient integer lattice;
it is not the index in all of Z^X.

For even X, compare balanced products (P=Q=X/2, S=0) to one negative product
(P=X-1, Q=1, S=X-2). Both have the same column norms, rank two and Smith
factors (1,2). The second has `S/X -> 1`. It is an exact counterfamily to a
universal cancellation inference based only on these invariants. It is not
a Liouville counterexample: the sign vectors were constructed adversarially.
With only noncollinearity and sign-valued entries, the sharp bound is
`|S|<=X-2`, attained by this family. The associated determinant lower bound
`4*(X-1)` is far short of `X^2*(1-o(1))`.

## Tensor powers do not add the missing arithmetic information

For rank-two B, the Smith normal form calculation tensorizes through integer
unimodular changes of basis. The nonzero Smith factors of `B^(tensor m)` are
`2^j`, with multiplicity `binomial(m,j)`, for j=0,...,m. Consequently,

```text
rank(B^(tensor m)) = 2^m,
saturation index = 2^(m*2^(m-1)),
det(Gram(B^(tensor m))) = (X^2-S^2)^(m*2^(m-1)).
```

The last identity follows from the Kronecker-product determinant formula.
The index increases with depth in precisely the same way for balanced and
one-defect sign columns. This growth supplies no distinction between them.

The normalized inner product of the selected columns `u^(tensor m)` and
`v^(tensor m)` is `(S/X)^m`. Its smallness alone is misleading when depth grows:
recovering `|S|/X` requires the m-th root. In the one-defect family with
`m=X^2`, `(1-2/X)^(X^2) <= exp(-2X)` tends to zero while `S/X` tends to one.
There is no tensor amplification shortcut around the missing estimate.
These are elementary written deductions, not claimed novel theorems or Lean
proofs. The finite tensor tests check their implementation separately.

## What actually ran

The standard-library [verifier](verify.py) generates Liouville values using
smallest prime factors and checks them by independent trial division through
4096. It checks prime multiplicativity for five primes and 1000 arguments,
and independently recomputes the small three-point prefixes. All 15 frozen
cutoffs from 16 through 262144 have rank two and saturation index two.

| X | Exact three-point sum S | Positive products P | Negative products Q |
| ---: | ---: | ---: | ---: |
| 16 | 4 | 10 | 6 |
| 256 | 30 | 143 | 113 |
| 4096 | 108 | 2102 | 1994 |
| 65536 | -120 | 32708 | 32828 |
| 262144 | 102 | 131123 | 131021 |

At the largest cutoff, the observed normalized sum is `102/262144`, about
0.0003891. This is one finite observation, not a fitted decay rate or evidence
that all sufficiently large cutoffs satisfy a bound. All cutoffs and the
contextual one-/two-point sums are retained in [results.json](results.json).

Additional checks passed: all 5456 pairs of sign columns for X=2,...,6;
17 tensor cases using actual Gram determinants and gcds of maximal minors
(seven nonconstant length-four vectors among the eight with first coordinate
+1, at depths one and two, plus three square-matrix depths);
the alternating-sign, pairwise-independent-sign and repeated-shift controls;
and an independent permutation-formula check of integer elimination on small
matrices, including pivot and singular cases. Large-X lattice indices use the
proved sign-column formula, not exhaustive large-matrix minor enumeration.

Run from the repository root:

```sh
python contributions/brooklyn/chowla-direction/gram-probe/verify.py
```

`--write` generates the fixture. The default command reruns the checks and
compares with that existing fixture. [verification.json](verification.json)
records a separate successful default comparison, environment, protocol commit
and hashes; [verification-output.txt](verification-output.txt) preserves stdout.
Checks use explicit exceptions and remain active under Python optimization.
No external package, floating-point determinant, randomness or large tensor
allocation is required.

## Source comparison: the exact missing bridge

All RH paths below are under `grh/src/` at
[`72fead102f663d5c7a407964a13dc0cf9d977207`](https://github.com/lsernau/grh-lean/tree/72fead102f663d5c7a407964a13dc0cf9d977207).
The three source files were inspected, not compiled or fully proof-audited.

| Source declaration | Requirement missing from B |
| --- | --- |
| [`New.star_inequality`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/MainInequality.lean) | A specialized `Data P` instance with its scale constraints, plus the two signed comparisons relating S to its prime-sum remainder and an o(X) total error budget. |
| [`span_short_integralRamified_eq_top`, `indexLe_normalizedPoincare`, `enough_forms`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Reduction/ShortAndEnough.lean) | Integral ramified source forms; translated/lifted norm bounds involving the remainder at every conjugate; membership in the normalized-Poincare images; and near-full target coverage within the specified index/translate budget. |
| [`integral_forms_long`](https://github.com/lsernau/grh-lean/blob/72fead102f663d5c7a407964a13dc0cf9d977207/grh/src/New/Determinant/Twist/LongForms.lean) | Independent forms in the source-defined target lattice, sufficient dimension coverage, and its index and lifted-covolume hypotheses. Ordinary integer coordinates do not establish these conditions. |

The computed index two is an ordinary saturation index; it is not identified
with the source's twist-dependent lattice index. Likewise the elementary Gram
determinant is not identified with its lifted covolume. No map from this B to
admissible RH data was found. This absence is inconclusive about other maps;
the sign-column counterfamily separately disproves the narrower universal
inference from the listed invariants.

## Bounded literature check and next decision

The four-source check retained the proposal's distinctions:
[Tao v4](https://arxiv.org/abs/1509.05422v4) is logarithmic two-point;
[Tao–Teräväinen v1](https://arxiv.org/abs/1710.02112v1) covers odd-order
logarithmic averages; [OpenAI result 007 at the pinned release](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/overview.tex)
claims ordinary Liouville two-point cancellation; and
[Lichtman v1](https://arxiv.org/abs/2611.28392v1) states an ordinary Möbius
two-point bound. The pinned OpenAI manuscript was not successfully retrieved,
so its scope was read from the publisher's overview, not its proof.
Abstract-level reading and one targeted search located no settlement of the
exact ordinary Liouville triple target. This is not an exhaustive openness or
novelty claim, and none of those proofs was independently validated here.

**Decision:** do not scale up this Gram/tensor experiment or present it as
arithmetic multiplicity of the RH kind. Any continuation needs genuinely
additional shifted-arithmetic structure and a source-compatible norm/index
estimate. The parent proposal's larger goal remains intact. There is no
justified next proof lemma supplied by this failed candidate alone.

Brooklyn authorized this investigation. Contributor
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root` chose the candidate, wrote
the deduction and verifier and executed it. The same session's
`/root/ca_embedding` audited the three RH source files, `/root/rhythm` checked
literature scope, and `/root/continuation` provided preparation QA. They are
contributors, not independent lab reviewers. Original RH and literature
authors retain their attribution as recorded in the [parent proposal](../README.md).
