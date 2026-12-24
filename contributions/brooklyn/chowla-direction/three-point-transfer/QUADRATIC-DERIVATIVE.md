# A rational/real split of the full quadratic phase

The derivative coordinate can be rationalized on the actual wide-support
graph. Retaining its parity data then splits the full phase into an exactly
compatible rational part and a real residual satisfying the original sharp
inequalities. This closes the scalarization and lattice-reconstruction step;
it does not give a global formula for the derivative or a Liouville estimate.

**Follow-up:** [QUADRATIC-GLOBAL-PHASE.md](QUADRATIC-GLOBAL-PHASE.md) bounds
the remaining rational denominator and uses a corrected real scalar to give
a coupled phase formula and logarithmic Taylor reduction. Its error bounds
survive descent at the comparison scale; the larger physical interval and
Liouville extraction remain separate obligations.

The scalar path/collision and maximal-denominator method is Pilatte's
[arXiv:2604.26564v1, Lemmas 4.4-4.7](https://arxiv.org/html/2604.26564v1).
We adapt that finite argument directly. We do not invoke Lemma A.5 unchanged:
its configuration has support in `[Y,2Y)`, whereas ours has support in
`[Y/10,10Y]`. No dense single dyadic block is assumed and no novelty claim is
made. The full lattice is that of
[QUADRATIC-RELATIONS.md](QUADRATIC-RELATIONS.md).

## Exact diagonal coordinates and their parity lattice

Write a phase as `a binom(n,2)+bn`, with `(a,b) in (R/Z)^2`, and set
`z=2b-a`. For real representatives this changes coordinates to

```text
(a,z) in R^2/Lambda,
Lambda = {(M,K) in Z^2 : M+K is even}.
```

An integer change `(a,b)->(a+M,b+N)` changes `z` by `2N-M`, and every
element of `Lambda` arises this way. Dilation becomes

```text
D_t(a,z)=(t^2 a,t z).                                (1)
```

It preserves `Lambda`, since `t^2 M+t K` is even when `M+K` is even.
Thus `z mod 1` is a legitimate scalar coordinate. But projection to
`(a mod 1,z mod 1)` has a two-element kernel, represented in the original
coordinates by `(0,0)` and `(0,1/2)`. Recovering `b` requires one parity bit.

Use centers `c_x=P h x`. On an original sharp edge `(x,y,p,q)`, put
`u=c_x/q`. The phase part of `R_1` is exactly the existence of integers
`M,K` with `M+K` even such that

```text
A = q^2 a_x-p^2 a_y-M,                  |A|<=h^(-2),
|q z_x-p z_y-K+2u A| <= 2/h.                         (2)
```

Indeed use the SAME integers `M,N` in the two binomial-lattice inequalities.
Twice the derivative residual is `q z_x-p z_y+M-2N+2u A`, so `K=2N-M`.
Conversely the parity condition makes `N=(M+K)/2` an integer and recovers
the original derivative inequality.

For `x in [Y/10,10Y]`, `q>=P` and `Y>=1`, (2) implies

```text
||q z_x-p z_y||_(R/Z) <= (2+20Y)/h <= 22Y/h.
H = h/(220Y),       ||q z_x-p z_y|| <= 1/(10H).       (3)
```

No modulus-clearing factor is needed. The loss of `Y` comes from the physical
anchor; using precision `h` in a scalar theorem is unjustified. Unlike the
full sharp derivative inequality, (3) survives reversal with labels exchanged.

## Finite scalar rationalization on the same support

Let `P>=1000`, `Y>=P^3`, and let `Aset subset [Y/10,10Y]` be nonempty,
1-separated, of size `N`. Use all primes in `[P,2P]`, of size `Mprime`.
Supply a directed graph `G` of original sharp edges with

```text
|G| >= eta N Mprime^2,      0<eta<=1,
|px-qy|<=P/10.
```

Thus (3) holds. Choose an integer `k>=1`, and define

```text
Q_1=(2P)^(2k),          B_1=2k(2P)^(2k-1).
```

Assume the finite thresholds

```text
Mprime>=4/eta,
k<=eta Mprime/32,
(eta Mprime^2/16)^k > (k!)^2 N,
2 log Q_1/log P <= eta Mprime/16,
H > 2(1+4P B_1) Q_1^2.                              (4)
```

Then a nonempty connected subset `A_3 subset Aset` carries one integer
`1<=r<=Q_1`, integers `v_x` coprime to `r`, and real `gamma_x` with

```text
z_x=v_x/r+gamma_x (mod 1),       |gamma_x|<=B_1/H.    (5)
```

A simple undirected graph on `A_3` has minimum degree at least
`eta Mprime^2/16`. Its traversals satisfy

```text
p!=q,   gcd(pq,r)=1,   q v_x=p v_y (mod r),
|q gamma_x-p gamma_y|<=1/(10H).                      (6)
```

Every undirected edge retains at least one original sharp direction.
Keeping those directions gives `G_3 subset G[A_3]` with

```text
|G_3| >= (eta/32)|A_3| Mprime^2.                    (7)
```

For `r=1`, the unit convention uses the trivial group.

**Proof.** The positional uniqueness, loop removal and pruning argument in
[QUADRATIC-RATIONALIZATION.md](QUADRATIC-RATIONALIZATION.md) uses only this
support, separation and geometry. Remove at most `N Mprime` loops, take the
undirected union and prune vertices below degree `eta Mprime^2/8`. A nonempty
core remains. Distinct endpoints have unique ordered prime labels, and for
fixed `x,p,q` there is at most one neighbor `y`.

A length-`j` path, with products `R=product p_i`, `S=product q_i`, satisfies

```text
||S z_start-R z_end|| <= j(2P)^(j-1)/H.              (8)
```

Multiply edge errors by the preceding `p` products and succeeding `q`
products and telescope; (8) deliberately discards the factor `1/10`.
At a prefix of length `i<k`, at most `2i Mprime` extensions spoil
`gcd(R,S)=1`. Same-side prime repetitions are allowed. By (4), each core
vertex starts at least `(eta Mprime^2/16)^k` such paths. For fixed products
and endpoint at most `(k!)^2` ordered label pairs occur. The strict count
therefore gives two paths to one endpoint with different coprime product
pairs. Their ratios differ. Following one and reversing the other gives a
closed walk of length `2k` with `R!=S`.

The nonzero integer `S-R` has magnitude at most `Q_1`, and (8) gives scalar
error at most `B_1/H`. A nearest integer and reduction of the fraction give
at every core vertex `z_x=v_x/r_x+gamma_x (mod 1)`, with `r_x<=Q_1`, unit
numerator and `|gamma_x|<=B_1/H`.

On a core edge, the rational difference has distance modulo one at most
`(1+4P B_1)/H`. A nonzero distance is at least `1/Q_1^2`, so (4) forces
exact rational compatibility. Also `|q gamma_x-p gamma_y|<=4P B_1/H<1/2`;
the original scalar tolerance (3) consequently unwraps to the real bound (6).

Choose `r=max r_x`, discard edges with a prime label dividing `r`, and take
the component of a vertex attaining that maximum. At most
`2 Mprime log Q_1/log P` neighbors are lost per vertex, leaving minimum
degree `eta Mprime^2/16`. Exact rational compatibility and coprimality force
`r|r_y` at a neighbor of an `r`-vertex; maximality forces equality. Propagate
through the component to obtain (5)-(7). Retained edge density is not a
claim about a fixed retained fraction of all original vertices.

## Recovering parity and the full real residual

Apply this argument on the ball supplied by
[QUADRATIC-REAL-PART.md](QUADRATIC-REAL-PART.md). Its original sharp edge
density is at least `eta=delta/96` in that note's notation. On subsets the
leading representation and comparisons remain

```text
a_x=u_x/m+beta_x (mod 1),
q^2 u_x=p^2 u_y (mod m),
|q^2 beta_x-p^2 beta_y|<=h^(-2).                    (9)
```

The inverse-square formula for `beta_x` is inherited with the same parameter.
Rationalizing `z` restricts this same graph, rather than intersecting two
independently selected subsets.

Choose the real representative `a_x=u_x/m+beta_x`. A unique bit
`epsilon_x in {0,1}` reconstructs the original phase by

```text
b_x=[u_x/m+v_x/r+beta_x+gamma_x+epsilon_x]/2 (mod 1). (10)
```

On an original sharp direction in `G_3`, set

```text
M_xy=(q^2 u_x-p^2 u_y)/m,       K_xy=(q v_x-p v_y)/r,
A_xy=q^2 beta_x-p^2 beta_y,     C_xy=q gamma_x-p gamma_y,
u=c_x/q.
```

Here `M_xy,K_xy` are integers. Assume also `h^2>2` and `h>42Y+2`.
The top lattice integer in (2) equals `M_xy`: both its residual and `A_xy`
are at most `h^(-2)`, so their integer difference has magnitude below one.
For an integer `N`, the original sharp derivative inequality becomes

```text
|J+C_xy+2u A_xy|<=2/h,
J=M_xy+K_xy+q epsilon_x-p epsilon_y-2N in Z.
```

By (3), (6) and (9),

```text
|C_xy+2u A_xy|+2/h <= (42Y+2)/h < 1.
```

Thus `J=0`. Since all prime labels are odd, we obtain both

```text
epsilon_x-epsilon_y=M_xy+K_xy (mod 2),               (11)
|C_xy+2(c_x/q) A_xy|<=2/h.                          (12)
```

Connectedness determines the bits from one root bit; the original phases
certify cycle consistency. That bit cannot be dropped: changing it adds
`1/2` to every `b_x`. Changes of rational representatives change the bit
convention, not the phase.

In particular define the rational and real phase vectors in the ORIGINAL
binomial coordinates by

```text
R_x=(u_x/m, [u_x/m+v_x/r+epsilon_x]/2),
S_x=(beta_x, [beta_x+gamma_x]/2).
```

Then `v_original,x=R_x+S_x (mod Z^2)`, and `R_x` has denominator dividing
`2mr` (its numerator need not be a unit). On each original sharp direction,
`D_q R_x-D_p R_y in Z^2`: its top coordinate is `M_xy`, and its bottom
coordinate is `(M_xy+K_xy+q epsilon_x-p epsilon_y)/2`, an integer by (11).
The real residual `D_q S_x-D_p S_y` has top coordinate `A_xy` and derivative
at `u` equal to `C_xy/2+u A_xy`. Consequently (9) and (12) give the original
sharp bounds WITHOUT further modulo reduction. This is a rational/real split
of the full phase. The sharp derivative assertion concerns original
directions only, not every reversed exploration edge.

## Precision, a failed shortcut, and the next obligation

For fixed positive `eta`, in the recorded regime
`log P/log log Y -> infinity`, `P^3<=Y`, choose
`k=ceil(2 log(11Y)/log Mprime)`. The elementary count in the leading-coordinate
note verifies the combinatorial conditions (4). Using `Mprime~P/log P`
gives the loose bounds `Q_1<=Y^10`, `B_1<=Y^11` eventually. Thus (4) costs
only a fixed power of `Y` in `H`. The tower precision
`h_T>=P^(floor((log Y)^10))h_0` pays that cost even after division by `220Y`,
as well as `h>42Y+2`. This is fixed-density asymptotic compatibility, not
a uniform assertion for vanishing density.

A tempting correction does not improve the present bound. On the
rationalized leading graph set `w_x=z_x+2c_x beta_x (mod 1)`. Exactly,

```text
q w_x-p w_y
 = q z_x-p z_y+2(c_x/q) A_xy
   +2p(p c_x/q-c_y) beta_y                         (mod 1).
```

Equation (2) and sharp geometry give
`||q w_x-p w_y||<=2/h+(2/5)P^2 h |beta_y|`. The current real-part bound
only controls the second term by `O(E rho^(-1)Y (log Y)^3/h)`, generally
worse than (3). We do not claim that this correction removes the anchor loss.

Next bound `r` under scalar congruence expansion, then derive a controlled
`gamma_x=t_1/x+error` on a ball retaining original edges. Check interval,
occupancy and tolerance hypotheses directly, then compare that formula with
the REAL coupling (12); `t_1,t_2` are not automatically compatible. Tower
descent, Liouville extraction, full nilsequence control, weighted RMS centering
and the full twisted moment M remain separate unresolved obligations.

A finite input meeting (4) but lacking (5)-(7), or original sharp phases
meeting the reconstruction hypotheses but violating (11)-(12), would refute
this claim. This study stops at the full rational/real split. Evidence is a
written argument with contributor checks, not a numerical experiment, formal
build or lab validation.

Brooklyn supplied the research direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the finite
rationalization and precision argument; `/root/derivative_audit` checked the
lattice, scalarization, rationalization constants, parity gauge and failed
anchor correction; `/root/derivative_check` checked the actual finite graph
argument, real unwrapping and full binomial phase split. Both actual-file
checks found no required mathematical correction. They are preparation
contributors, not independent lab reviewers. The scalar framework remains
attributed to Pilatte, Walsh and their
cited work. Requested lab check: audit (2)-(12), especially the shared lattice
representative, original-edge retention and parity forcing. No canonical lab
state or admission is changed.
