# Anchoring a positive cycle reduces the signed tenth trace

Written contributor deduction, December 11, 2026; awaiting lab assessment.

Brooklyn Rose Ludlow's objective remains a proof of Chowla using methods
learned from the Alpöge–Claude RH development. The fixed-triple question
under investigation is the ordinary-average cancellation of
`lambda(n)lambda(n+1)lambda(n+2)`. The result here is a reduction inside
the proposed graph approach, not a proof of that cancellation: under the
adopted source inputs below, every sector of the capped ordinary tenth
trace with at most eight distinct atoms costs `O(B^(-.03))` in absolute
mean. Only the nine- and ten-distinct-atom sectors remain. A separately
specified conditional extension covers certain cavity coefficients.

## 1. Inputs and the actual finite consumer

Use the pinned OpenAI source *The joint Dickman law for consecutive integers*,
commit `3344da59991ed94f9ba711217b29c1d760badfa6`:

- [graph.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/graph.tex): weights (17)/(20), conditional means (23), the candidate and mass bounds, and the conditional prime coupling in the proof of (21), before Bernstein's inequality. Its blob is `3fc64698f1ac27dda89aeea8ecde6067fcf49266`.
- [moments.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/moments.tex): integrated row moment (24), including its fixed-parameter hypotheses.
- [SAMPLED-ROOT-TRANSFER.md](SAMPLED-ROOT-TRANSFER.md), Part A, especially (A7)–(A8), for comparison of a fixed number of endpoint-adaptively selected roots with their **actual joint Haar law**; also its smooth-position requirement and endpoint-site coupling.

These are adopted inputs, not an independent verification of the source
proof. Fix its regularity grid/tolerance, sufficiently large `Cstar`, block
constant `C6`, smooth profiles and `eta>0` before taking limits. Set

```text
B=(log X)^theta,  5/8<theta<2/3,
T=floor(B^.32),  M=ceil(C6 T),  P0=B^1000.
```

Only position pairs `eta*T<=|i-j|<=T` are allowed. All matrices vanish
on other pairs and on the diagonal. The moment input is not asserted
uniformly as `eta` tends to zero; deleting shorter lags and the order of
that additional limit remain separate obligations.

Average over an interval `I` of `X` integer origins, with smooth parameter
`s=u/X` in the source's fixed compact range. At positions `i<j`, write
`h=j-i`. An unordered atom is the actual coefficient candidate
`e=(i,j,a,b,c)`, where `a=b+hc`, `exp(B)<=c<=exp(2B)` and
`Tc<=a,b<=2Tc`. The entries are pairwise coprime, rough, squarefree and
regular, with all source endpoint divisibility and quotient gates. Different
triples on the same position pair are distinct parallel atoms. Reversing an
atom does not make a new atom. There are no loops.

Its positive base weight is the source (17), equivalently on squarefree
endpoint data

```text
w_e^0(u)=a_e(s;S_i,S_j) K(m_e),
m_e=(c(u+i)-b)/(ab),
a_e=B^-1 A(a)A(b)A(c) K(S_i\b)K(S_j\a)
          *rho0(log(c)/B)*Psi_s(a/(Tc),b/(Tc)).            (1)
```

Here `S\b` removes the primes dividing `b`; the source defines `A,K`,
regularity and the nonnegative smooth factors. Source (17) defines the
weight also when site squares occur. Its equality with (1) is used only
after their explicit error is paid. Adopt the eventual bounds
`sup K<=B^.16` and `sup w_e^0<=beta<=B^(-.07)`.

Let `0<=w_e(u)<=w_e^0(u)` be any retained original atom weights satisfying
the pointwise unsigned row cap `sum_{e incident to i} w_e(u)<=L`, for a
fixed `L`. Such retention may depend on all the arithmetic data. The cap
is a hypothesis here; this note does not prove a trimming comparison.
For arbitrary real signs `|omega_e(u)|<=1`, identical in both orientations,
define

```text
D_ij(u)=sum_{e on {i,j}} w_e(u) omega_e(u),  D_ii=0,
Tr D(u)^10 = sum_{i0,...,i9} D_i0i1 ... D_i9i0.           (2)
```

This is the unnormalized ordinary tenth trace. Expanding every entry sums
over actual ten-step atom walks. In the proposed Liouville application one
may take

```text
omega_e=lambda(ab)*lambda(c(u+i)+b)*lambda(c(u+i)+b+2hc).
```

Those sign forms are distinct from the auxiliary root `m_e` in the positive
weight. No independence or cancellation of the signs is assumed below.

## 2. Latent simple-cycle bound

For independent endpoint types with law `mu`, let `L_ij(S,T)` be the source
latent kernel obtained by replacing the extra-root factor by `k_B=E K`.
Adopt, uniformly in the fixed smooth position,

```text
sup_(i,S) sum_j E_T L_ij(S,T) <= L0,
sum_j E_(S,T) L_ij(S,T)^2 <= C B^(-.21).                 (3)
```

The second bound is integrated, not a bound conditional on every type.
There are finitely many primes at each `B`. On the finite space of pairs
`(i,S)`, form the symmetric matrix
`mathcal L[(i,S),(j,T)]=sqrt(mu(S))*L_ij(S,T)*sqrt(mu(T))`.
Weighted Schur with vector `sqrt(mu(S))` gives operator norm at most `L0`;
its squared Hilbert–Schmidt norm is at most `C M B^(-.21)`. Thus for every
fixed integer `ell>=2`,

```text
0<=Tr mathcal L^ell <= L0^(ell-2)||mathcal L||HS^2
                    <= C_ell M B^(-.21).                (4)
```

Entrywise nonnegativity proves the left inequality, and absolute eigenvalue
powers prove the right one. Positive semidefiniteness is unnecessary.

For `ell>=3`, let `Z_ell(u)` sum products of base weights over ordered
rooted cycles of `ell` distinct positions and their selected atoms. For
`ell=2`, use ordered pairs of distinct parallel atoms between two distinct
positions. In the independent-extra-root model, conditional on the sites,
the former expectations are products of latent entries; the latter is

```text
sum_(i!=j) [L_ij^2 - k_B^2 sum_(e on ij) a_e^2]
<=sum_(i!=j) L_ij^2.                                    (5)
```

For distinct positions, endpoint types really are independent. Their cycle
sum is a nonnegative subset of (4). Repeated position labels elsewhere in
the operator trace use separate integration variables; they are not being
identified with an actual repeatedly visited site. Only the distinct-position
subset and the explicit two-atom case (5) are used.

## 3. Transfer these positive cycles to ordinary origins

The endpoint-determined unordered catalogue has `N<=C B^4` candidates and
`A=sum_e a_e<=C B^10`. Sample `ell` candidates independently with
probabilities `a_e/A`, returning zero if `A=0`. For each tuple sum its
`2^ell` orientations, retaining just the required cycles and distinct atoms.
The estimator `A^ell product K(m_e)` times this orientation count has mean
exactly `Z_ell` and magnitude at most `C_ell B^(10.16ell)<=C B^102` for
`ell<=10`. Once its random seed is fixed, all selected root queries depend
only on endpoint types. Part A of the sampled-root transfer applies with
fixed `r=ell`, giving error at most

```text
C B^102 [exp(-c M log B)+X^-1 exp(C_ell B M log B)].      (6)
```

It compares actual joint root laws; it does not introduce independent roots
or multiply by the number of adaptive branches. The range
`theta<25/33` suffices for (6), so the stated range does also.

Now invoke the source's raw conditional coupling, before its concentration
step. Here is an explicit crude failure-probability ledger. Write `N=O(B^4)`
and `M=O(B^.32)`. Coefficient-prime tests cost `O(NB/P0)`; occupied-prime
tests cost `O(NM/P0)` in expectation; forced third-site hits cost
`O(NMB/P0)`. Each root-pair or root-site collision numerator has logarithmic
height `O(B)`. Summing its reciprocal prime divisors costs `O(B/P0)`;
there are at most `O(N^2+NM)` pairs. Even charging at most `N` discarded
tests per defective pair gives `O((N^2+NM)NB/P0)`, which would be too
crude for the exponent below. Instead discard the two involved root tests
(or the one root test for a root-site pair), as in the source construction:
their total cost is `O((N^2+NM)B/P0)=O(B^9/P0)`. The remaining
disjoint-choice coupling costs `O((M+N)^2/P0)`. Endpoint-site coupling
costs `O(M^2/P0)`. Coincident rational roots require a prescribed third
coefficient of size at least `T exp(B)`; the same polynomial candidate and
position counts bound this by `O(B^12 exp(-B))`. Consequently the raw
failure probability is bounded safely by

```text
C B^12 (P0^-1+exp(-B)).                                 (7)
```

Multiplication by the `B^102` observable, and the smaller site costs, are
covered by `C B^200(P0^-1+exp(-B))`. The source's final cut-norm error is
**not** used as a failure probability or as a moment bound.

Actual site squares have probability `O(M/P0+M exp(4B)/X)`; the extended
Haar prime-square model costs `O(M/P0)`. Pay these times the observable
amplitude before using complementary endpoint sets in (1). They are covered
by the preceding polynomial allowance and `X^(-1+o(1))`.

To handle varying `s`, use one fixed catalogue on the closed coefficient
windows. The five truncated weights in `a_e` are independent of `s`, and
`Psi_s(x,y)=psi(x)psi(y)phi(s/x)phi(s/y)`, `1<=x,y<=2`. Hence

```text
|partial_s Psi_s|<=2||psi||inf^2 ||phi||inf ||phi'||inf,
sum_e |partial_s a_e|<=C B^(4+5*.16-1)<=C B^10.           (8)
```

There is no division by a possibly zero smooth factor. Differentiating the
finite positive cycle polynomial bounds its Lipschitz constant by
`C_ell B^102`. Freeze it on `B^130` common bins, before defining the sampler,
at error `O(B^-28)`. Bin lengths `X/B^130` still pay (6), uniformly in their
starts, with their polynomial interval cost. Additional consumer gates are
not differentiated: they were discarded only in this positive upper bound.
Since `P0=B^1000`, we obtain for every fixed `2<=ell<=10`

```text
E_I Z_ell <= C_ell M B^(-.21)+O(B^-20).                  (9)
```

The constants depend on the fixed source parameters and `ell`; this is not
a growing-order moment statement. No Liouville sign enters (9).

## 4. Anchor before summing the rest of a walk

Fix an abstract rooted ten-step atom-walk pattern, including vertex and atom
identifications and orientations. Let `k` be its number of distinct atoms,
with multiplicities `m_e` summing to ten. Its odd-multiplicity atom graph is
Eulerian. If nonempty it contains a simple cycle, possibly a two-edge
parallel cycle. Choose one such abstract cycle with `ell` distinct atoms.
First extract

```text
product_e w_e^m_e <= beta^(10-k) product_e w_e.           (10)
```

Hold the cycle's vertices and atoms fixed. The full walk graph is connected,
even when its odd core is disconnected. Every component left after deleting
the anchored cycle edges meets an anchored vertex: those deleted edges have
both endpoints anchored. Choose a forest rooted at the anchored vertices.
Expose its free labels along its edges, then sum the remaining atom choices.
Each edge costs at most the original row cap `L`. Distinctness and closure
constraints may be dropped in this positive upper bound. This gives

```text
absolute pattern contribution <= beta^(10-k) L^(k-ell) Z_ell(u). (11)
```

Only after this capped forest sum is the retained cycle enlarged to the
base positive cycle in (9). The proof neither splits a repeated site into
independent copies nor drops the connectors of a disconnected odd core.

Patterns with `k<=5` have the elementary first-use bound
`C_L M beta^(10-k)<=C_L M beta^5=O(B^(-.03))`.
For `k>=6` the odd core is nonempty, since an all-even walk would have
`k<=5`. Equations (9)–(11) pay every `k<=8` pattern by

```text
C_L M beta^2 B^(-.21)+O(B^-20)=O(B^(-.03)).              (12)
```

There are finitely many abstract patterns. Thus the ordinary trace (2)
equals its exact nine- and ten-distinct-atom sums plus a remainder with
mean absolute value `O(B^(-.03))`. For `k=9` there are eight odd atoms
and one doubled atom; for `k=10` all atoms occur once. In particular the
two-, four- and six-odd-atom sectors cost respectively `O(B^(-.17))`,
`O(B^(-.10))`, `O(B^(-.03))`. The same positive argument gives only
`O(B^.04)` for `k=9` and `O(B^.11)` for `k=10`: failed upper budgets,
not lower bounds or growth claims. Their signed aggregate remains open.

## 5. Conditional extension for cavity coefficients

This paragraph is a separate finite-consumer statement, not an assertion
that a cavity construction or approximation has been established here.
Suppose a specified order-`j` walk coefficient, for fixed `0<=j<=4`, obeys
`|G_(walk,j)|<=C_L beta^j` and vanishes unless every visited **original**
unsigned row degree is at most `2L+10beta`. It may otherwise depend on all
arithmetic data. Restrict to the induced matrix on such vertices; its row
cap is bounded by a constant independent of `B`. Applying the same forest
argument gives `C_L beta^(10-k+j) L_*^(k-ell) Z_ell`.

First-use summation pays `k<=5+j`; anchoring pays the remaining
`k<=8+j`, with total error `O(B^(-.03))`. Therefore all `j>=2` terms
are paid. Only `(j,k)=(0,9),(0,10),(1,10)` can remain. The last keeps
its exact first-order coefficient. These conditional sums are not asserted
to approximate the ordinary trace or any other consumer. No unpublished
cavity lemma is an input to the ordinary result of Section 4.

## Scope, attribution and requested check

The source positive graph is not a model assigning independent Liouville
signs. This deduction also does not bound a realized squared matrix entry
by its latent square: the same-atom term remains and must be paid separately.
It does not establish the directional `o(1/M)` energy target, a small full
tenth trace, or Chowla. The next signed obligation is precisely the remaining
ordinary nine-/ten-atom aggregate (and only if the conditional cavity consumer
is used, its stated first-order ten-atom sum).

OpenAI supplied the source architecture, weights, conditional means, moment
and coupling estimates. Brooklyn Rose Ludlow supplied the research objective.
In source/preparation session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`,
`/root` proposed the latent operator/Hilbert–Schmidt cycle bound;
`/root/derivative_audit` derived the full-walk cycle anchor and sector cutoff;
`/root/codec_design_review` supplied the fixed-root sampling and smooth-freezing
template; `/root/continuation` assembled this public specification and its
explicit ordinary/conditional-consumer separation. These session-qualified
roles are contributor declarations, not lab registration or independent lab
validation. Predecessor attribution is retained in the linked sampled-root
note. No novelty claim is made for Schur, Hilbert–Schmidt or forest bounds.

We ask the lab to check the adopted source scope, finite-root transfer and
raw coupling ledger, then the anchored forest bound and exact remainder.
The source proof and these written deductions remain distinct assessment
objects; no experiment or formal proof execution is claimed here.
