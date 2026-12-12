# Physical-interval correlation transfers without an amplitude loss

The physical-scale errors left by
[QUADRATIC-GLOBAL-PHASE.md](QUADRATIC-GLOBAL-PHASE.md) need not be uniformly
small. Their derivative is controlled. Partitioning each physical interval
into many equal pieces preserves a fixed correlation strength on a fixed
fraction of the pieces; only the interval length pays a polylogarithmic cost.
After bounded-period Fourier decomposition, an existing multiplicative
function theorem consumes the resulting correlations.

Under GRH, this rules out fixed-strength Liouville correlations on a
positive-density family of intervals ALREADY SUPPLIED with the preceding
phase structure. It does not construct such a correlated sharp configuration
from arbitrary large quadratic sums. That extraction premise, full
nilsequence/RMS control, the full twisted moment M and Chowla remain open
within this contribution.

**Follow-up:** [QUADRATIC-EXTRACTION.md](QUADRATIC-EXTRACTION.md) now derives
the initial sharp graph from a supplied fixed-strength separated family of
quadratic correlations, without changing its phases. The next obligation is
a full composition audit across the extraction, tower and analytic handoff;
no higher-uniformity or Chowla conclusion is imported by that link.

The analytic consumer is Pilatte,
[arXiv:2604.26564v1, Theorem C.14](https://arxiv.org/html/2604.26564v1).
The uniform Liouville check below uses Walsh,
[arXiv:2310.07873v1, Lemma 2.7](https://arxiv.org/html/2310.07873v1),
and Lee--Nosal,
[arXiv:2312.05628v4, Theorem 1.2 and Corollary 1.3](https://arxiv.org/html/2312.05628v4).
We checked these statements and the relevant application, not the full
source proofs. The finite partition and Fourier steps are written out.
No novelty claim is made.

## Inputs at the descended physical scale

Let `D=P h`, `Y>=20`, and let `A subset [Y/10,10Y]` be 1-separated,
with `N=|A|`. Set `c_x=D x` and `I_x=[c_x,c_x+D)`. Thus these physical
intervals have disjoint interiors. Let `f` be any 1-bounded function for
the finite steps below; multiplicativity is needed only for the analytic
consumer. Write `e(t)=exp(2pi i t)` and use sums over integers in intervals.

Supply quadratic phases `Q_x`, rational polynomials `R_x`, and one common
real `T`. Suppose `R_x` has the form

```text
R_x(n)=(A_x n^2+B_x n)/q + constant,
A_x,B_x in Z,                    q>=1 an integer.   (1)
```

The rational phases from the preceding note, including after descent,
have this form with `q=2mr`: in ordinary powers their coefficients are
`L^2 u_x/(2m)` and `L(v_x/(2r)+epsilon_x/2)`, where `L` is the lifting
product. Consequently `e(R_x(n))` is periodic with period dividing `q`.
A general binomial polynomial with coefficient denominator `q` might need
period `2q`; (1) uses the actual special form rather than that false shortcut.

Let `P_(T,c_x)` be the quadratic Taylor polynomial of `T log n` at `c_x`.
Using a real representative of `Q_x` modulo integer-valued polynomials,
assume the quadratic error `Q_x-R_x-P_(T,c_x)` satisfies

```text
|error''|<=A0/h^2,       |error'(c_x)|<=D0/h.         (2)
```

Additive constants are irrelevant. This is exactly the real representative
supplied by the logarithmic model's Box bound in the preceding note.
Define the full, generally non-small, smooth error
`E_x(n)=Q_x(n)-R_x(n)-T log n`.

On `c_x<=n<=c_x+D`, the exact derivative remainder is

```text
(T log n)'-P_(T,c_x)'(n)=T(n-c_x)^2/(c_x^2 n).
```

Since `c_x>=DY/10` and `D<=c_x/2`, (2) gives the common bound

```text
D sup_(I_x)|E_x'| <= W,
W=P D0+P^2 A0+2000|T|/Y^3.                         (3)
```

The factor 2000 is a safe upper bound; the right-sided interval permits
1000. The preceding global estimates give `W=O((log Y)^8)` at fixed
positive configuration density, with constants depending on the displayed
expansion and density parameters. We keep the actual `W` in the finite claim.

The ADDITIONAL arithmetic premise is actual correlation on every supplied
interval:

```text
|sum_(n in I_x) f(n)e(Q_x(n))| >= eta D,
0<eta<=1.                                          (4)
```

The phase-structure theorem alone never asserted (4).

## A common partition preserves correlation and mass

Choose an integer `K` and an integer length `H` by

```text
K=ceil(8(1+pi W)/eta),       H=floor(D/K),
D>=2K.                                             (5)
```

Thus `D/(2K)<=H<=D/K`, `H<=eta D/8`, and
`2pi W H/D<=eta/4`. Tile `I_x` from its left endpoint by
`j_x=floor(D/H)` full half-open intervals of length `H`, followed by a
remainder of length below `H`. Every full interval contains exactly `H`
integers even when its left endpoint is real. The remainder contains at
most `H` integers, so its correlation contribution is at most `eta D/8`.

On a full piece with left endpoint `y`, the mean value theorem gives
`|E_x(n)-E_x(y)|<=W H/D`. Since `|e(s)-e(t)|<=2pi|s-t|`, replacing
`e(E_x(n))` by its own constant changes that piece's correlation sum by
at most `eta H/4`. Applying the triangle inequality to all pieces, (4)
therefore implies

```text
sum_pieces |sum_piece f(n)e(R_x(n)+T log n)|
 >= eta D-H-eta j_x H/4 >= 5eta D/8.                (6)
```

Call a piece good when its inner sum has magnitude at least `eta H/4`.
The bad pieces contribute at most `eta D/4`, while each good piece
contributes at most `H`. Thus at least

```text
eta D/(4H)                                        (7)
```

pieces per original interval are good (the calculation actually gives
`3eta D/(8H)`). Their starts are `H`-separated, including across distinct
original intervals: the final full piece starts at least `H` before the
next original interval can start.

This keeps a fixed fraction of correlation amplitude and physical mass.
With fixed `eta` and polynomial-logarithmic `W`, only `H` shrinks by a
power of `log Y`. Selecting just one favorable prefix via bounded variation
would unnecessarily lose that power in amplitude; keeping many equal pieces
avoids it. No partition into `P` pieces is used.

## Removing the rational polynomial with bounded losses

The normalized finite Fourier expansion of the periodic weight gives

```text
e(R_x(n))=sum_(a=0)^(q-1) w_(x,a)e(an/q),
sum_a |w_(x,a)|^2=1,       sum_a |w_(x,a)|<=sqrt(q).
```

Thus on each good piece some frequency `a/q` has

```text
|sum_piece f(n)n^(2pi iT)e(an/q)|>=eta H/(4sqrt(q)). (8)
```

Across all original intervals there are at least `N eta D/(4H)` good
pieces. Pigeonholing the frequency retains a SINGLE `a/q` on at least
`N eta D/(4qH)` pieces. No common rational polynomial across vertices is
needed. The logarithmic twist `T` was common before this selection and
stays common.

For the analytic application assume `N>=nu Y`, with fixed `nu>0`, and
put `X=D Y`. All selected starts lie in `[X/10,10X+D]`. At most eight
dyadic bands cover this interval. Some band `[Z,2Z]`, with
`X/10<=Z<=16X`, contains a set `S` of selected starts satisfying

```text
|S| >= N eta D/(32qH),
|S|/(Z/H) >= nu eta/(512q).                         (9)
```

The set is `H`-separated. Reduce the common frequency to `a_0/q_0`,
where `q_0<=q`; for zero frequency use `a_0=q_0=1`.

The mass premise is available separately for a retained dense graph under
positional expansion. Namely if its oriented edge count is at least
`rho N M^2`, the modulus-one estimate with constants `E0,c0` and
`E0 P^(2-c0)/M^2<=rho/2` gives `N>=rho Y/(2E0)`. This is an explicit
extra source application, not an inference from connectedness alone.

## Matching the multiplicative-function theorem

Now assume `f` is multiplicative and that `eta,nu,q` and the constants
in the polylogarithmic bound for `W` are fixed as the scale grows. Assume

```text
log D/log log Y -> infinity,       log D/log Y -> 0. (10)
```

These hold at the recorded bins. Equations (5) and (10) imply that `H`
exceeds every fixed power of `log Z`, while `H=Z^(o(1))`.

Apply Pilatte's Theorem C.14 to the 1-bounded multiplicative function

```text
g(n)=f(n)n^(2pi iT),
alpha_y=a_0/q_0,       T_source=0,       kappa=1.
```

Equations (8)-(9) give a fixed positive correlation threshold, for example
`delta=eta/(8sqrt(q))<1/2`, and fixed positive normalized density of starts.
The rational-frequency error is zero. All density/modulus factors in the
source's length condition (78) are fixed; its lower bound is consequently
a fixed power of `log Z`, and its upper bound is a fixed positive power of
`Z`. Both follow from (10). The theorem is uniform over its supplied
1-bounded multiplicative function, so using this scale-dependent twist is
legitimate.

Its conclusion supplies a character `chi` modulo `q_0` and a real `t_0`
such that

```text
|t_0|=O(Z^2/H^2),
sum_(p<=Z) [1-Re(f(p)chi(p)p^(i(2pi T+t_0)))]/p
 << log(delta^(-1)).                                (11)
```

The total twist includes `2pi T`. Directly inserting our possibly much
larger `T` as the source's phase parameter would require an unaffordable
`kappa`; absorbing it into the multiplicative function avoids that error.
Likewise, a polylogarithmically decaying correlation threshold would not
automatically satisfy (78). The fixed-amplitude partition matters.

## Uniform Liouville nonpretentiousness at polynomial twist height

Here is the required separate arithmetic check. Under GRH, for fixed
`q_max` and `B>0`, uniformly for characters modulo `q_0<=q_max` and
`|t|<=Z^B`,

```text
sum_(p<=Z) [1+Re(chi(p)p^(it))]/p
 >= log log Z-log log log Z-O_(q_max,B)(1).          (12)
```

To see this from the cited inputs, put `U=(log Z)^b`, with fixed `b`
large enough to cover Walsh's Lemma 2.7 for every allowed modulus and twist.
After removing prime powers and decreasing the saving exponent if needed,
that lemma bounds the twisted prime-log sum for `v>=U` by

```text
|sum_(p<=v) (log p)chi(p)p^(it)|
 << 1_(chi principal) v/(1+|t|)+v^(1-c),
```

for an absolute `c>0`. Partial summation with weight `1/(v log v)` gives

```text
|sum_(U<p<=Z) chi(p)p^(it)/p|
 << 1_(chi principal) log log Z/(1+|t|)+1.
```

This is `O(1)` for nonprincipal characters and for principal characters
with `|t|>=log log Z`. For the remaining principal case, use the ordinary
RH bound `theta(v)=v+O(sqrt(v)log^2 v)` from Lee--Nosal. Partial summation,
now retaining the main term, gives

```text
sum_(U<p<=Z) p^(it)/p
 = integral_U^Z v^(it)/(v log v) dv
   +O((|t|+2)log U/sqrt(U)).
```

The error tends to zero uniformly for `|t|<=log log Z`. Primes dividing
the fixed modulus contribute only a bounded correction. The real integral
is bounded below by an absolute constant: for `t!=0` substitute
`w=|t|log v`; `cos(w)/w` is nonnegative below 1, and integration by parts
bounds its integral between any two points above 1. For `t=0` the integral
is positive. Finally the small primes can cost at most
`sum_(p<=U)1/p=log log U+O(1)=log log log Z+O_b(1)`.
The prime harmonic sum up to `Z` is `log log Z+O(1)`, proving (12).

For `f=lambda`, its value at a prime is `-1`, so (11) contradicts (12)
whenever `|T|<=Z^B` for some fixed `B`. This size condition holds for the
preceding global formula: its estimates give `|T|=O(Y^3(log Y)^C)` for
a fixed exponent, hence eventually `|2pi T+t_0|<=Z^5`. The implicit
fixed-density constants do not affect that eventual polynomial bound.
The right side of (11) is fixed, while the lower bound (12) diverges.

## What this excludes, and the next missing implication

Under the stated source and structural hypotheses, no asymptotic family
can simultaneously have (4) with `f=lambda`, fixed `eta>0`, fixed positive
normalized vertex density, and the supplied common-logarithm structure with
bounded `q` and polylogarithmic `W`. This closes the conditional transfer
from that structure to the arithmetic contradiction at the recorded scales.

It does not establish that arbitrary large local quadratic Liouville sums
produce the sharp graph required by our tower. The next bounded task is
that INITIAL extraction: use the attributed polynomial large-sieve and CRT
ingredients, retain actual correlation and fixed density, and derive the
complete original `R_1` relation with its SAME lattice representative and
physical anchor at the real bin scales. Track rational resonances, prime
selection, all constants and any loss in correlation. A polynomial phase
argument still does not establish the full nilsequence/U3 input required
by the separate centering route.

This study stops at the finite transfer (5)-(9) and the source-conditional
contradiction (11)-(12). A finite counterexample to (6)-(9) would refute
the partition claim; an unmatched C.14 or GRH hypothesis would invalidate
the claimed application. Evidence is a written argument and contributor
checks, not a finite numerical experiment or formal proof build.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the finite
partition, retained mass and theorem matching; `/root/derivative_audit`
checked variation, rational periodicity and the uniform GRH Liouville bound;
`/root/derivative_check` checked the constant-amplitude partition and exact
analytic-consumer hypotheses. They are preparation contributors, not
independent lab reviewers. Both checked the actual file and found no required
correction. Existing analytic results remain attributed to
their authors. Requested lab check: (3), endpoint counting, (6)-(9), the
twist in (11), and the uniformity in (12). No canonical lab state changes.
