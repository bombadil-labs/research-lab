# A quadratic parallelogram with different coefficient budgets

The geometric issue identified in [QUADRATIC-RELATIONS.md](QUADRATIC-RELATIONS.md)
can be handled for one local parallelogram. Give the quadratic coefficient
an error budget proportional to `C`, and the derivative a budget proportional
to `C^2`. Then changing anchors across a distance proportional to `C`
fits those budgets, and the output relation has parameter at most `12C`.
This is a local written deduction, not a replication selection theorem,
a retained-edge estimate, or a Chowla proof.

The scalar pattern is Cedric Pilatte,
[arXiv:2604.26564v1, Lemma 6.3](https://arxiv.org/html/2604.26564v1#S6.SS1),
credited there to Walsh. The related replication argument is Lemma 8.4.
Our claim below assumes the six input relations; it does not assert that
enough such patterns occur. No novelty claim is made.

## Definitions and claim

As before, `v=(a,b)` represents `a binom(n,2)+bn` modulo constants and
integer-valued polynomials, and
`D_k(a,b)=(k^2 a,k b+binom(k,2)a)`.
For real `u`, `H>0` and nonnegative budgets `A,D`, write

```text
v in Box_(H,u)(A,D)
```

when there are integers `m,n` such that

```text
H^2 |a-m| <= A,
H |b-n+(u-1/2)(a-m)| <= D.                           (1)
```

The same lattice representative must satisfy both inequalities. This is
the full lattice used in the preceding derivative norm, not two separately
reduced coefficients. Write `Grade_(H,u)(C)=Box_(H,u)(C,C^2)`.

Each point `x` in the pattern has a real physical center `c_x` and a phase
`v_x`. Fix a prime scale `P>=2`, a comparison length `h`, and `ell=P h`.
For prime labels `r,s in [P,2P]`, define the **ordered** relation
`R_C(r,s;x,y)` by

```text
|r c_x-s c_y| <= C P ell,
D_s v_x-D_r v_y in Grade_(h,c_x/s)(C).               (2)
```

The anchor belongs to the actual dilated physical interval. In particular,
`|c_x/s-c_y/r|<=C h`; replacing it by an unrelated global origin is not
permitted. Ordered relations avoid assuming symmetry with identical
constants. Reversing a relation changes the derivative budget by at most
`C^2`, and therefore gives `R_(2C)(s,r;y,x)`.

**Claim.** Suppose

```text
C >= 1,       h >= P^2,       C^2 <= h/(1000P^2).
```

Let all `p_i,q_i,r,s` be primes in `[P,2P]`, with `p_1!=p_2`. If, for
each `i=1,2`,

```text
R_C(p_i,q_i;x_i,y),
R_C(p_i,q_i;x_i',y'),
R_C(r,s;x_i,x_i')                                   (3)
```

hold, then `R_(12C)(r,s;y,y')` holds. More precisely, its phase difference
is in `Box_(h,c_y/s)(12C,22C^2)` and its positional error is at most
`6C P ell`. There is no bound on the absolute sizes of the centers.

## Two-prime inversion with separate budgets

For distinct primes `p,q`, suppose

```text
D_p v in Box_(H/p,u/p)(A,D),
D_q v in Box_(H/q,u/q)(A,D),
2p^2q^2 A/H^2 < 1,          2pq D/H < 1.             (4)
```

Then `v in Box_(H,u)(A,D)`. This is the two-integer argument from the
preceding note, retaining the two coordinate budgets separately. Indeed,
write the output lattice corrections as `(k_t,l_t)` for `t=p,q`.
The first integer discrepancy has magnitude

```text
|q^2 k_p-p^2 k_q| <= 2p^2q^2 A/H^2 < 1.
```

Thus `k_t=t^2 k` for one integer `k`. Put `a_0=a-k` and
`j_t=l_t-binom(t,2)k`. The measured derivative residual is
`t[b+(u-1/2)a_0]-j_t`; hence

```text
|q j_p-p j_q| <= 2pq D/H < 1.
```

This gives `j_t=t j` for one integer `j`. The representative `(a-k,b-j)`
has both desired root budgets. This proof works at real anchors and
preserves the original integer-valued lattice.

## Transporting the parallelogram

Put `G=C P ell=C P^2 h` and define

```text
e_i  = D_(q_i) v_(x_i)  - D_(p_i) v_y,
e_i' = D_(q_i) v_(x_i') - D_(p_i) v_(y'),
f_i  = D_s v_(x_i)     - D_r v_(x_i'),
E    = D_s v_y         - D_r v_(y').
```

Commutation gives the exact identity

```text
D_(p_i) E = D_(q_i) f_i - D_s e_i + D_r e_i'.        (5)
```

The target anchor is `u=c_y/s`. For each `i`, compare the three terms
at child length `h/p_i` and anchor `w_i=c_y/(s p_i)`.
The natural anchors after dilation are

```text
D_(q_i) f_i: c_(x_i)/(s q_i),
D_s e_i:    c_(x_i)/(s q_i),
D_r e_i':   c_(x_i')/(r q_i).
```

The first two differ from `w_i` by at most `C h/P`, using
`|p_i c_(x_i)-q_i c_y|<=G`. For the third, use

```text
c_(x_i')/(r q_i)-c_y/(s p_i)
 = [s c_(x_i')-r c_(x_i)]/(r s q_i)
   + [p_i c_(x_i)-q_i c_y]/(s p_i q_i),
```

which has absolute value at most `2C h/P`.

Choose a representative satisfying the input budgets `(C,C^2)` for each
term in (3). Under `D_k`, its top residual is at most `k^2 C/h^2`,
and its derivative residual at the natural dilated anchor is at most
`k C^2/h`. Translating that anchor by `d` adds `d` times the top residual
to the derivative. At the desired length `h/p_i` this gives the bounds

| Term | Top budget | Derivative budget |
| --- | ---: | ---: |
| `D_(q_i) f_i` | `4C` | `6C^2` |
| `D_s e_i` | `4C` | `6C^2` |
| `D_r e_i'` | `4C` | `10C^2` |

For example, with `|d|<=C h/P`, the derivative bound is at most
`2C^2+4C^2=6C^2`; doubling the displacement gives `10C^2`.
Adding these actual lattice representatives in (5) proves

```text
D_(p_i) E in Box_(h/p_i,u/p_i)(12C,22C^2).
```

Apply (4) to the distinct primes `p_1,p_2`. Its integer bounds are at most

```text
384P^4 C/h^2 <= 0.384 < 1,
176P^2 C^2/h <= 0.176 < 1,
```

using the stated hypotheses and `C>=1`. Hence
`E in Box_(h,u)(12C,22C^2)`, contained in `Grade_(h,u)(12C)`.

Finally,

```text
q_i(r c_y-s c_(y'))
 = p_i(r c_(x_i)-s c_(x_i'))
   -r(p_i c_(x_i)-q_i c_y)
   +s(p_i c_(x_i')-q_i c_(y')).
```

Each parenthesis has magnitude at most `G`, and
`(p_i+r+s)/q_i<=6`. This proves the target positional bound and completes
the claim. No small additive distance between different cluster roots
was assumed; the scaled anchors were compared directly.

## Counting failed patterns in a separated configuration

Now let `A` be a finite 1-separated subset of `R`, with physical centers
`c_x=ell x` for `x in A`. Let `calP` be a set of `M` primes in `[P,2P]`,
and fix `pstar in calP`. Retain the same hypotheses on `C,h,P` as above.
Thus centers are `ell`-separated, and the geometry in (2) is equivalent
to `|r x-s y|<=CP`. No density assumption on `A` is needed.

This is an adaptation of the two counts in
[Pilatte, Definition 8.2 and Lemma 8.3](https://arxiv.org/html/2604.26564v1#S8.SS2),
using the ordered quadratic relation and the failed-target threshold `12C`.
The combinatorial mechanism is retained with attribution.

Let `Q` be any subset of `A^2 times calP^2` whose quadruples `(x,y,p,q)` satisfy
`R_C(p,q;x,y)`. For `e=(x,y,p,q) in Q`, let `N_1(e;pstar)` count
triples `(x',y',s) in A^2 times calP` satisfying

```text
R_C(p,q;x',y'),      R_C(pstar,s;x,x'),
NOT R_(12C)(pstar,s;y,y').                           (6)
```

Then

```text
sum_(e in Q) N_1(e;pstar)
 <= (12C+1)(2C+1)^2 |A| M^2
 <= 117 C^3 |A| M^2.                                (7)
```

Proof. Enlarge the sum to all tuples having the three input relations
and the failed target. Fix `(y,y',s)`. There can be **at most one prime
`p`** occurring in a witness `(x,x',p,q)`: two distinct such primes,
even with different `q` values, instantiate (3) and force the forbidden
target relation. This does not bound the number of witnesses with that
same `p`; those are counted next.

The geometry of any one witness gives `|pstar y-s y'|<=6CP`, by the
positional calculation above. For each fixed `(y,s)`, there are at most
`12C+1` choices of `y'`, since `s>=P` and `A` is 1-separated.
After fixing the unique possible `p` and one of `M` choices of `q`,
`|p x-q y|<=CP` and `|p x'-q y'|<=CP` allow at most `2C+1` choices
of each of `x,x'`. There are `|A|M` choices of `(y,s)`. Multiplying
these bounds proves the first inequality in (7); `C>=1` gives the second.
All orientations are the ones displayed in (2)-(3), so no reversal loss
is used in this count. Other prime labels may coincide; only the two
hypothetical witness primes in the contradiction must be distinct.

For the companion count, define `N_2(x,p,q;pstar)` to count tuples
`(x_1,x_2,y_1,y_2,s_1,s_2) in A^4 times calP^2` satisfying

```text
R_C(p,q;x_1,y_1),          R_C(p,q;x_2,y_2),
R_C(pstar,s_1;x,x_1),      R_C(s_1,s_2;x_1,x_2),
NOT R_(12C)(s_1,s_2;y_1,y_2).                        (8)
```

Then

```text
sum_((x,y,p,q) in Q) N_2(x,p,q;pstar)
 <= (12C+1)(2C+1)^4 |A| M^3
 <= 1053 C^5 |A| M^3.                               (9)
```

To see this, fix `s_1`. The tuple
`(x_1,x_2,y_1,y_2,p,q,s_2)` is a first-count failed pattern with fixed
root label `s_1`. Bound all such tuples by the first inequality in (7).
For each tuple, the incoming geometry
`|pstar x-s_1 x_1|<=CP` allows at most `2C+1` external choices of `x`.
The base edge's geometry then allows at most `2C+1` choices of `y`.
Finally sum over the `M` possible `s_1`. This proves (9). In particular,
the suppressed `y` argument of `N_2` does not remove its multiplicity
in the outer sum. No new prime factor or application at diameter `12C`
is needed; the original smallness condition suffices for both counts.

These are **sum** bounds. An average over nonempty `Q` divides the
right-hand side by `|Q|`. For example, if `delta>0`, `tau>0` and
`|Q|>=delta |A| M^2`, (7)-(9) give

```text
fraction of e in Q with N_1(e;pstar)>tau M
 <= 117 C^3/(delta tau M),
fraction of (x,y,p,q) in Q with N_2(x,p,q;pstar)>tau M^2
 <= 1053 C^5/(delta tau M).                          (10)
```

These become useful only when the right-hand sides are small; no choice
of `delta,tau,C,M` ensuring that is implicit. The first count and its
companion are now available for this relation system. Constructing a
large target cluster still requires a separate selection argument.

## What this changes and what it does not

The squared derivative budget absorbs the product of a displacement of
order `C` and a top-coefficient error of order `C`. This gives linear
growth of the parameter in this single implication. It does not replace
the sharp-edge predicate from the preceding norm lemma: a loose pattern
bound and a sharp retained-edge bound remain different requirements.

Any iteration must recheck `C^2<=h/(1000P^2)` after diameter growth.
If a later application used `12^k C`, it would need that enlarged value
to satisfy the hypothesis. More fundamentally, the six relations (3)
are supplied to the local implication. The two counts above bound its
failed patterns in a separated configuration, but do not select a large
replicated cluster. Source covering, selection and retention
estimates must be established for this ordered relation system before
invoking a local structure theorem. No arithmetic cancellation follows
from this finite configuration lemma alone.

The next bounded task is the selection step of the replication argument
using (7)-(9), including reverse-orientation costs and the new diameter
budget, rather than assuming all source combinatorics transfer.

Follow-up: [QUADRATIC-REPLICATION.md](QUADRATIC-REPLICATION.md) proves
two-path closure and a conditional replication selection step, with output
diameter `192C`. It specifies the stronger smallness, sharp positional
transport and pointwise failure-count hypotheses needed for that step.

## Attribution and requested check

Brooklyn supplied the research direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the
different coefficient budgets and synthesized this note;
`/root/binary_transfer_audit` derived and checked the separate-budget
inversion and displayed constants; `/root/triple_obstruction` checked the
physical geometry and independently derived tighter intermediate bounds.
The conservative bounds above suffice. These are preparation contributors,
not independent lab reviewers. The scalar pattern remains attributed to
Pilatte/Walsh.

For the counting extension, `/root` derived (7)-(10) and synthesized the
argument; `/root/binary_transfer_audit` checked both counts and the
sum/average distinction; `/root/triple_obstruction` checked the first
count against the source definition and its Markov consequence. These
roles use the same source session and preparation status.

Requested lab check: verify the quotient representatives in (4)-(5), the
three anchor displacements, the positional conclusion and the counting
order in (7)-(9); then assess the
relation to the source's pattern-selection hypotheses. Evidence is a written
deduction with preparation checks, not a numerical experiment or a formal
build. No canonical lab record or admission is changed.
