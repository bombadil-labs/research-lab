# Removing repeated shifts at a fixed origin and coefficient pair

This note simplifies the actual weighted Chowla candidate sum: after deleting
an explicitly negligible amount of mass, each fixed triple `(u,b,c)` supports
at most one shift `h`. It does not prove signed cancellation. In particular,
averaging over `h` while holding those three variables fixed cannot produce
a long Liouville average in the retained sum.

The underlying candidates and weights are from OpenAI's
[joint Dickman source, graph.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/graph.tex),
equation (17), blob `3fc64698f1ac27dda89aeea8ecde6067fcf49266`.
The Liouville decoration is our higher-order transfer proposal. The elementary
count below requires only the stated supports, roughness and coprimality;
it does not adopt a higher-order Chowla theorem.

## Statement and normalization

Let `I` be any interval of `X` consecutive integer origins, with positive
arguments below. Put `T=floor(B^.32)` and `P0=B^1000`, for sufficiently large
`B`. Consider positive shifts `1<=h<=T` and integer candidates satisfying

```
exp(B) <= c <= exp(2B),
a = b+h*c,       a,b comparable to T*c,
gcd(a,b)=gcd(a,c)=gcd(b,c)=1,
b divides u,    a divides u+h,
every prime factor of a exceeds P0.
```

The comparison constants for `a,b` are fixed and positive. All the original
additional coefficient gates, smooth factors, and any retained individual
trimming factors remain in the nonnegative weight `w_(h,b,c)(u)`. Zero-weight
candidates may be omitted. Assume the actual atom bound `w<=W_B`. Let

```
r(u,b,c) = number of retained shifts on that fiber,
delta(u) = total weight of all atoms in fibers with r(u,b,c)>=2.
```

Delete every such atom, retaining `w'=w` on the other fibers and zero elsewhere.
Then each remaining `(u,b,c)` supports at most one `h`, and

```
(1/X) sum_(u in I) delta(u)
    << W_B [ exp(-B) + T^3 exp(4B)/X ].                 (1)
```

The implied constant depends only on the fixed support constants. Neither
independence of gates nor statistical independence of Liouville signs is
assumed. This is an average-mass statement, not a claim that the exceptional
set is empty at every origin.

## Proof of the deletion bound

Fix `b,c` and distinct admissible shifts `h,h'`. Write `a_h=b+h*c`.
Any prime dividing both `a_h` and `a_h'` divides `c(h-h')`. It cannot divide
`c` by primitivity. It would therefore divide the nonzero integer `h-h'`,
whose absolute value is below `P0`. This contradicts roughness of `a_h`.
Thus `a_h,a_h'` are coprime; both are also coprime to `b`.

The three conditions

```
u = 0 (mod b),    u = -h (mod a_h),    u = -h' (mod a_h')
```

specify exactly one residue class modulo `b*a_h*a_h'`. Hence their proportion
among the `X` origins is at most

```
1/(b*a_h*a_h') + 1/X.
```

For fixed `c`, there are `O(T*c)` possible `b`, at most `T^2` ordered shift
pairs, and each reciprocal modulus is `O(1/(T^3*c^3))`. Summing gives
`O(c^-2)` for this part. Summing over `c>=exp(B)` gives `O(exp(-B))`.
The interval-boundary terms contribute at most

```
(1/X) sum_(c<=exp(2B)) O(T^3*c) << T^3 exp(4B)/X.
```

Additional gates only decrease the count. A fiber with integer multiplicity
`r>=2` has `r<=r(r-1)`. Its deleted mass is therefore at most `W_B` times
its ordered distinct-shift count. This proves (1), including deletion of
all atoms rather than just one chosen pair.

## The same-origin quadratic consumer is preserved

For any signs `|sigma_(h,b,c)(u)|<=1`, define

```
D_h(u) = sum_(b,c) w_(h,b,c)(u) sigma_(h,b,c)(u),
R_h(u) = sum_(b,c) w_(h,b,c)(u).
```

Use primes for the retained quantities. If the already-trimmed original
unsigned row obeys `sum_h R_h(u)<=L_B` pointwise, then

```
sum_h abs( abs(D_h(u))^2 - abs(D'_h(u))^2 )
    <= 2 L_B delta(u).
```

Indeed, `|D_h-D'_h|` is at most the deleted mass in that shift and
`|D_h|+|D'_h|<=2R_h<=2L_B`. Thus the original energy

```
E = (1/(T*X)) sum_(u,h) abs(D_h(u))^2
```

changes by at most

```
O((L_B W_B/T) [exp(-B)+T^3 exp(4B)/X]).               (2)
```

Without the `1/T` normalization, omit that factor in (2). The same
absolute bound applies to a fixed pair-selected quadratic sum with selector
of modulus at most one, by expanding the removed ordered pair products.
The selector is kept fixed; recomputing a heavy-window rule is not licensed.
The row bound is an explicit assumption from prior trimming, not a consequence
of the CRT count.

For `B=(log X)^theta` with fixed `0<theta<1`, both errors vanish faster
than every inverse power of `B` when `W_B,L_B` grow at most polynomially in
`B`. The atom cap `beta=B^(-.07)` and constant row cap used in the current
proposal are stronger than necessary. This deduction also works in the
iterated limit `X` first, then `B`, under polynomial caps.

## What happens to the hoped-for shift average

At a fixed actual `(u,b,c)`, set `D=cu-b`. Since `gcd(a,c)=1`,

```
a divides u+h  <=>  a divides D,       a=b+h*c.
```

Thus the possible shifts were already selected by divisors of `D`, rather
than forming a free interval. For the actual sign one has exactly

```
lambda(a*b) lambda(c*u+b) lambda(c*u+b+2*h*c)
  = lambda(b) lambda(c*u+b) lambda(D/a+2),
```

because `cu+b+2hc=D+2a=a(D/a+2)` and `lambda(a)^2=1`.
After the paid deletion there is at most one such divisor-selected shift
on a fixed fiber. An interval theorem in the affine variable `h` therefore
does not apply to that fiber without a new averaging argument. There are
still many distinct `(b,c)` fibers at the same origin and shift, and their
cross terms remain in the same-origin quadratic expression. The result neither
bounds their signed cancellation
nor rules out methods that average over those other variables.

## Attribution and requested assessment

Brooklyn Rose Ludlow supplied the research objective. OpenAI supplied the
source candidate kernel and arithmetic weights. In preparation session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root/codec_design_review`
derived the repeated-shift CRT deletion; `/root` derived the divisor-selected
sign identity, checked the count and quadratic transfer, and prepared this
note. `/root/derivative_audit` checked the arithmetic and normalization as
author-side preparation. These checks are not independent lab assessment.

Please assess the precise deletion estimate and its transfer to the fixed
same-origin quadratic expression. No formal proof build, numerical cancellation
experiment, theorem of literature novelty, or higher-order Chowla solution is
claimed. The remaining target is cancellation among distinct coefficient
fibers, with the original weights and common-origin constraint retained.
