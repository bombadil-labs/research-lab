# The real leading coefficient has an inverse-square formula

After rationalization, the leading quadratic coefficients have real
residuals satisfying squared-prime comparisons. On a graph ball retaining
edge density, these residuals follow one inverse-square formula. A
positional RH expansion estimate then bounds its real parameter, with
the multiset occupancy and allowed tolerance range accounted for.
This does not settle the coupled derivative coordinate or yield a
Liouville correlation bound.

**Follow-up:** [QUADRATIC-DERIVATIVE.md](QUADRATIC-DERIVATIVE.md) now
rationalizes the scalar derivative coordinate, retains its parity data,
and obtains a rational/real split of the full phase with the original
sharp real derivative tolerance. A global derivative formula and descent
remain unresolved.

The scalar models are Pilatte's
[arXiv:2604.26564v1, Lemma 4.8 and its use in Lemmas 5.6/A.5](https://arxiv.org/html/2604.26564v1).
We derive the squared transport and the changed powers of precision
directly. The fixed wider support below is reduced to the source's
modulus-one expansion by a finite interval decomposition. No novelty
claim is made.

## Graph inputs and a ball retaining density

Let `A subset [Y/10,10Y]` be nonempty and 1-separated, with `P>=1000`
and `Y>=P^3`. Let `calP` be all primes in `[P,2P]`, of size `M`.
Assume a simple undirected graph on `A` has minimum degree at least
`dM^2>=1`, where `0<d<=1`. Each traversal has unique prime labels
`p!=q`, reversing by exchanging the labels, and satisfies

```text
|px-qy|<=P/10,
|q^2 beta_x-p^2 beta_y|<=h^(-2),                    (1)
```

where `h>0` and every `beta_x` is a specified real number. These are real
inequalities, not merely distances modulo one. The graph and real
residuals in [QUADRATIC-RATIONALIZATION.md](QUADRATIC-RATIONALIZATION.md)
supply these inputs with `d=delta/16`.

Set

```text
ell=ceil(log(11Y)/log 3)+1,       rho=d/3,
W=402000 ell,                   K=32000100,
```

and require `2^ell<=Y/2`, which holds for all sufficiently large `Y`.
Fix any vertex `x_0` and take its graph balls `B_j`. Since `|A|<=11Y`,
some `1<=j<=ell` has `|B_j|<=3|B_(j-1)|`; otherwise successive growth
would exceed the size of `A`. Put `B=B_j`, `n=|B|`, and
`beta_0=beta_(x_0)`.

Every neighbor of an inner-ball vertex lies in `B`. Thus the number
of oriented internal edges is at least

```text
dM^2 |B_(j-1)| >= rho n M^2.                        (2)
```

If each undirected edge witnesses at least one direction of an original
sharp quadratic graph, at least `(rho/2)nM^2` such original directed
edges remain inside `B`. This is the case for the rationalization graph;
reverse traversal is used only for the real leading-coordinate argument.

## Real path transport with the correct precision

Choose a path of length at most `ell` from `x_0` to each `x in B`.
Let `R_x,S_x` be its products of `p` and `q`, respectively, and use
empty products at `x_0`. On any subpath of length `t<=ell`, elementary
iteration of the positional inequality gives

```text
|x_end-(R/S)x_start| <= 2^t/10 <=Y/20.
```

Both endpoints lie in `[Y/10,10Y]`. Consequently every subpath ratio
`R/S`, and its reciprocal, lies in `[1/200,200]`.
Using these bounds for suffix ratios sharpens the positional error
to `20t`. Apply this also to the reversed path. Then

```text
|S_x/R_x-x_0/x| <= 200ell/Y.                        (3)
```

The real edge relation in (1) can be written
`beta_y=(q/p)^2 beta_x+error`, with error at most `1/(P^2 h^2)`.
Iterating it along the selected path multiplies each error by the square
of a suffix ratio, at most `200^2`. It follows that

```text
|beta_x-(S_x/R_x)^2 beta_0| <=40000ell/(P^2h^2).    (4)
```

No modulo-one unwrapping is used here; it has already been supplied by
rationalization. Since `x_0/x<=100`, (3)-(4) give

```text
|beta_x-(x_0/x)^2 beta_0|
 <=60000|beta_0|ell/Y+40000ell/(P^2h^2).             (5)
```

In particular, the precision term is of order `1/(P^2 h^2)`, not the
scalar problem's `1/(Ph)`.

## A multiset that tests the real parameter

For each `x in B`, define the occurrence

```text
v_x=Y S_x/R_x.
```

The multiset `V=(v_x)_(x in B)` has `n` occurrences, lies in
`[Y/200,200Y]`, and obeys

```text
|v_x-Y x_0/x|<=200ell.
```

The derivative of `x -> Yx_0/x` has absolute value at least `1/1000`
throughout the original interval. Therefore

```text
|v_x-v_y| >= |x-y|/1000-400ell.
```

Occurrences in any one unit interval come from original points in an
interval of length at most `1000(1+400ell)`. Separation shows that their
number is at most `W=402000ell`. Repeated transformed values are counted
as separate occurrences throughout.

For an internal labeled edge, (1) and (4) imply

```text
(|beta_0|/Y^2)|q^2v_x^2-p^2v_y^2|
 <=(1+320000ell)/h^2 <=320001ell/h^2.
```

All `v_x` are positive, and `qv_x+pv_y>=PY/100`. Factoring the
difference of squares consequently yields

```text
|beta_0| |qv_x-pv_y| <= K Yell/(Ph^2),
K=32000100.                                        (6)
```

The original labels are exchanged when this is read as a positional
edge on `V`. Both remain in the full prime set. The occurrence labels
retain the identity of `x,y`, so (2) supplies at least `rho nM^2`
counted quadruples even if some transformed values coincide.

## Positional expansion on the wider interval

We need the following estimate for multisets in `[Y/200,200Y]`, with
unit-interval occupancy at most `W`:

```text
#{(v,w,p,q): |pv-qw|<=epsilon P}
 <= E W^2 [n P^(2-c)+epsilon n^2 M^2/Y],             (7)
200/Y<=epsilon<=1.
```

Here `E>=1,c>0` are fixed absolute constants. Under RH, it follows
from the modulus-one case of the cited Lemma A.1, provided

```text
Y>=200P^3,          P>=(log(200Y))^C                 (8)
```

for a sufficiently large absolute `C`. The stronger first condition is
an additional hypothesis for this application, not part of every earlier
finite tower statement.

To verify the support and tolerance conversion, partition the wider
interval into a fixed number of dyadic bands. A counted pair has ratio
at most `2+1/min(v,w)<=3`, so the band indices differ by at most two.
If `Z` is the smaller band's lower endpoint, both bands lie inside
`[Z/10,10Z]`, since the larger upper endpoint is at most `8Z`.
Moreover `Y/200<=Z<=200Y`, `P^3<=Z`, and
`epsilon>=200/Y>=1/Z`. These are the source's required ranges at
ambient scale `Z`. The occupancy bound stays `W`.
Apply the source estimate to each relevant ordered band pair and sum.
There are only an absolute number of pairs; Cauchy-Schwarz bounds the
sum of the square-root cardinality terms by an absolute multiple of
`n`, while the product terms sum to at most an absolute multiple of
`n^2/Y`. Enlarging `E` gives (7). No theorem for a wider support has
been assumed without this reduction.

## Bounding beta_0, including the tolerance endpoints

Assume (7), and impose its error-absorption and lower-tolerance conditions

```text
E W^2 P^(2-c)/M^2 <=rho/2,
Y>4400 E W^2/rho.                                  (9)
```

Then

```text
|beta_0| <=22K E W^2 Yell/(rho P^2h^2).             (10)
```

If `beta_0=0`, this is immediate. Otherwise set

```text
epsilon_0=K Yell/(|beta_0|P^2h^2),
t=rho/(22E W^2).
```

If `epsilon_0>=1`, (10) already follows since `t<=1`. If
`epsilon_0<1`, apply (7) with `epsilon=max(epsilon_0,200/Y)`.
This lies in the allowed interval and counts all edges from (6).
After dividing by `nM^2`, absorbing the first term using (9), and
using `n<=11Y`, we obtain

```text
rho/2 <= E W^2 epsilon n/Y <=11E W^2 epsilon,
epsilon>=t.
```

The second condition in (9) says `200/Y<t`. The artificial floor
therefore cannot be the value furnishing this lower bound; it follows
that `epsilon_0>=t`. This is exactly (10).

Thus neither an impermissibly tiny tolerance nor an omitted multiplicity
factor is used to bound the parameter.

## Consequence for the leading coefficient and its scope

Put `t_2=x_0^2 beta_0`. Equations (5) and (10), with
`W=402000ell`, imply, with an absolute implied constant,

```text
|t_2| << E rho^(-1) Y^3 ell^3/(P^2h^2),
beta_x=t_2/x^2+O(E rho^(-1)ell^4/(P^2h^2))         (x in B). (11)
```

Combining this with the previous common-denominator result gives

```text
a_x=u_x/m+t_2/x^2+O(E rho^(-1)ell^4/(P^2h^2)) (mod 1).
```

The numerator units, common modulus and coprime-label conditions remain
valid on the ball. If starting from that note's graph with density
parameter `delta`, then `rho=delta/48`; the original sharp directed
graph on the ball has density at least `delta/96`. This is a
leading-coefficient formula, not a formula for the full quadratic phase.

For fixed positive density at the recorded bin scales,
`P=D^(1/10)`, `Y=Y_g/D`, and the top tower precision, (8)-(9) hold
eventually: `log P/log log Y` tends to infinity, `P^3/Y` tends to zero,
`W=O(log Y)`, and the full prime count is asymptotic to `P/log P`.
The estimate is conditional on positional expansion; the bounded modulus
from the preceding note uses its separate GRH hypothesis. No uniform
claim for a density tending to zero is made here.

The next bounded task is the derivative coordinate. Audit its coupling
to the leading coefficient and real anchor, preserving the full binomial
lattice and any finite torsion. Determine the actual precision of a
possible linear comparison before invoking a scalar global theorem.
Descent through the tower and Liouville extraction remain separate.

A supplied graph violating (5) would refute the finite path argument;
one meeting (7)-(9) but violating (10) would refute the expansion step.
This study stops at the leading-coefficient formula. Full quadratic
structure, nilsequence control, weighted RMS centering, the twisted
moment M and Chowla cancellation remain unproved.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
path constants, wider-support reduction and parameter estimate;
`/root/binary_transfer_audit` checked the ball, squared transport and
occupancy; `/root/triple_obstruction` checked source-range conversion,
error absorption and tolerance endpoints. They are preparation
contributors, not independent lab reviewers. The scalar framework and
analytic source inputs remain attributed to Pilatte, Walsh and their
cited work. Requested lab check: audit (3)-(11), original-edge retention,
multiset occurrence counting and the added hypotheses (8)-(9). Evidence
is a written argument with contributor checks, not a numerical experiment
or formal build. No canonical lab state or admission is changed.
