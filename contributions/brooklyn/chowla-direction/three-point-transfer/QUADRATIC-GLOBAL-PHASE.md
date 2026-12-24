# A coupled global phase formula at the comparison scale

Under the stated expansion hypotheses, the rational/real split in
[QUADRATIC-DERIVATIVE.md](QUADRATIC-DERIVATIVE.md) yields a bounded common
rational denominator and a two-parameter inverse-power formula. A corrected
REAL scalar coordinate cancels the anchor-amplified error. The resulting full
phase error is small at the comparison scale and its bounds survive exact
tower descent. At that scale a further controlled Taylor reduction gives
one common logarithmic phase, with interval-dependent rational parts and
constants. Small error on the larger original correlation interval and
Liouville extraction are not established.

**Follow-up:** [QUADRATIC-CORRELATION-TRANSFER.md](QUADRATIC-CORRELATION-TRANSFER.md)
uses the physical-scale derivative bound to partition correlated intervals
without losing a power of the logarithm in correlation strength. It closes
the conditional arithmetic handoff for supplied correlated configurations;
initial sharp-graph extraction remains unresolved.

The scalar models are Pilatte,
[arXiv:2604.26564v1, Lemmas 4.8 and A.1/A.5](https://arxiv.org/html/2604.26564v1).
We use A.1 on its stated support and adapt the finite path argument directly;
we do not import A.5 with a changed configuration domain. The wider-support
positional reduction is already proved in
[QUADRATIC-REAL-PART.md](QUADRATIC-REAL-PART.md). No novelty claim is made.

## Inputs and the rational denominator

Take the connected graph `A_3` of QUADRATIC-DERIVATIVE, with `N=|A_3|`,
minimum undirected degree `d M^2>=1`, `d=eta/16`, and all prime labels drawn
from the full set of `M` primes in `[P,2P]`. Each edge has unique labels,
`|px-qy|<=P/10`, and at least one original sharp direction. Keep
`A_3 subset [Y/10,10Y]` 1-separated, `P>=1000`, `Y>=P^3`. At centers
`c_x=P h x`, the existing rational/real split supplies

```text
a_x=u_x/m+beta_x,
z_x=v_x/r+gamma_x+epsilon_x (mod 2),       z=2b-a,
R_x=(u_x/m, [u_x/m+v_x/r+epsilon_x]/2),
S_x=(beta_x, [beta_x+gamma_x]/2).
```

The congruences, units, parity bits and real inequalities are those of that
note. In particular the rational edge difference is integer-valued, and on
each ORIGINAL direction

```text
A_xy=q^2 beta_x-p^2 beta_y,             |A_xy|<=h^(-2),
C_xy=q gamma_x-p gamma_y,
|C_xy+2(c_x/q)A_xy|<=2/h.                             (1)
```

Assume GRH and `r<=Y^B0` for a fixed exponent `B0`, with
`P>=(log Y)^C` sufficiently large for that exponent. The preceding finite
result supplies `B0=10` eventually at fixed positive density. Lemma A.1,
with tolerance 1 and fixed unit-interval occupancy absorbed, gives constants
`E_r>=1,c_r>0` such that the scalar-congruence count is at most

```text
E_r [N P^(2-c_r)+N^2 M^2/(Y phi(r))].
```

Every traversal of the undirected graph is counted: its labels are coprime
to `r` and `q v_x=p v_y (mod r)`. If
`E_r P^(2-c_r)/M^2<=d/2`, then `N<=11Y` implies

```text
phi(r)<=22E_r/d,       r<=2(22E_r/d)^2.               (2)
```

For the last bound, `phi(r)>=sqrt(r/2)`: each odd prime-power factor of
`phi(r)/sqrt(r)` is at least one; the only possible loss is `1/sqrt(2)`
at the factor `2^1`. This also covers `r=1`. No square-class factor appears
in this degree-one congruence count. Together with the preceding conditional
bound for `m`, the full rational phase has denominator dividing `2mr`,
bounded in terms of fixed density and the expansion constants.

## A corrected scalar coordinate removes the anchor loss

On all of `A_3` retain the SAME leading parameter `t_2` from the previous
real-part ball. Supply a bound `B_2>=0` with

```text
beta_x=t_2/x^2+e_(2,x),       |e_(2,x)|<=B_2.         (3)
```

Define real numbers, not coordinates reduced separately modulo one,

```text
Xi_x=gamma_x+2P h x beta_x+2P h t_2/x,
J=2+20P^2 h^2 |t_2|/Y^3+(2/5)P^2 h^2 B_2,
H_star=h/(10J).                                     (4)
```

For an original edge set `Delta=px-qy`. Direct expansion gives

```text
q Xi_x-p Xi_y
 = C_xy+2(c_x/q)A_xy
   +2P h t_2 Delta^2/(q x y^2)
   +2pP h Delta e_(2,y)/q.                          (5)
```

To verify the cancellation, subtract the first two terms from the left:
the remainder is `2P h Delta [(p/q)beta_y-t_2/(xy)]`. Substituting (3)
produces the last two terms of (5). Since `x,y>=Y/10`, `q>=P`, `p/q<=2`
and `|Delta|<=P/10`, those terms have magnitude at most
`20P^2h|t_2|/Y^3` and `(2/5)P^2h B_2`. Hence

```text
|q Xi_x-p Xi_y|<=J/h=1/(10H_star).                   (6)
```

Though derived on original directions, this REAL scalar bound survives
reversal by antisymmetry. This does not assert sharpness of the reversed
full derivative predicate. The extra term `2P h t_2/x` in (4) is essential:
the earlier correction `gamma_x+2c_x beta_x` alone left an unhelpful factor
`Y` in the available bound.

## A real scalar formula with all tolerance endpoints retained

Put

```text
ell=ceil(log(11Y)/log 3)+1,       rho=d/3,
W=402000 ell,
```

and assume `2^ell<=Y/2`. Fix a root `x_0`. As in the previous real-part
note, a ball `B=B_j`, `j<=ell`, has outer/inner size ratio at most 3.
It retains at least `rho |B| M^2` oriented undirected edges and at least
`(rho/2)|B|M^2` original sharp directions. In the derivative note's
notation the latter density is `eta/96`.

Choose paths from the root, with products `Rprod_x=product p_i`,
`Sprod_x=product q_i`. The geometric argument in QUADRATIC-REAL-PART applies
unchanged: all subpath ratios and their reciprocals lie in `[1/200,200]`,
and `|Sprod_x/Rprod_x-x_0/x|<=200ell/Y`. Real transport in (6) therefore gives

```text
|Xi_x-(Sprod_x/Rprod_x)Xi_0|<=20ell/(P H_star),
|Xi_x-(x_0/x)Xi_0|
 <=200|Xi_0|ell/Y+20ell/(P H_star).                  (7)
```

The first bound sums at most `ell` errors of size `1/(10P H_star)`,
each multiplied by a suffix ratio at most 200. No unwrapping is used.

For the multiset of OCCURRENCES `V_x=Y Sprod_x/Rprod_x`, the same geometric proof
gives support `[Y/200,200Y]` and at most `W` occurrences per unit interval.
Using (6)-(7) on an internal edge yields

```text
|Xi_0| |q V_x-p V_y|<=81Yell/H_star.                 (8)
```

Indeed the two transport errors contribute at most `80ell/H_star`,
and the edge error contributes `1/(10H_star)`. Occurrence identities
retain the original edge count even if transformed values coincide.

Use the positional expansion estimate

```text
count(|p V_x-q V_y|<=epsilon P)
 <= E W^2 [n P^(2-c)+epsilon n^2 M^2/Y],
200/Y<=epsilon<=1,          n=|B|.                   (9)
```

Under RH this is the finite band-pair consequence of modulus-one A.1
proved in QUADRATIC-REAL-PART, provided

```text
Y>=200P^3,       P>=(log(200Y))^C.
```

In that reduction each counted pair has ratio at most 3; its bands fit
`[Z/10,10Z]` with `Z>=Y/200>=P^3`. The floor `200/Y` ensures
`epsilon>=1/Z`. These hypotheses must not be omitted. Assume also

```text
E W^2 P^(2-c)/M^2<=rho/2,       Y>4400 E W^2/rho.    (10)
```

Then define explicit bounds

```text
G=22*81 E W^2 Yell/(rho P H_star),
F=200Gell/Y+20ell/(P H_star).
```

We have `|Xi_0|<=G`. If it is nonzero put
`epsilon_0=81Yell/(|Xi_0|P H_star)`. The case `epsilon_0>=1` already
implies the bound. Otherwise apply (9) with
`epsilon=max(epsilon_0,200/Y)`. Equations (8)-(10) and `n<=11Y` give
`epsilon>=rho/(22EW^2)`. The strict second condition (10) excludes the
artificial floor, proving the bound on `Xi_0`. The zero case is immediate.
Consequently, with `tau=x_0 Xi_0`,

```text
Xi_x=tau/x+e_(Xi,x),       |tau|<=10Y G,
|e_(Xi,x)|<=F                  (x in B).             (11)
```

This is a direct finite real-scalar argument using positional expansion.
No scalar theorem requiring a different support or an extra lower bound
on `H_star` has been invoked.

## The full phase error is coupled, not two independent errors

Set `t_1=tau-4P h t_2`. Combining (3)-(4) and (11) gives

```text
gamma_x=t_1/x+e_(Xi,x)-2c_x e_(2,x).
```

Define the real model in binomial coordinates by

```text
T_x=(t_2/x^2, [t_2/x^2+t_1/x]/2).
```

Thus the original phase is `R_x+T_x+error (mod Z^2)`. The real error has
top coordinate `e_(2,x)` and bottom coordinate
`[e_(2,x)+e_(Xi,x)-2c_x e_(2,x)]/2`. Its derivative at `c_x` is EXACTLY
`e_(Xi,x)/2`. With the full-lattice Box definition this proves

```text
v_x-R_x-T_x in Box_(h,c_x)(h^2 B_2, h F/2).         (12)
```

The same real representative supplies both bounds. Bounding the two
coefficient errors separately would lose this cancellation.

To spell out the regime, let a fixed constant `K_2>=1` bound the inherited
leading estimates by

```text
|t_2|<=K_2 Y^3 ell^3/(P^2h^2),
B_2<=K_2 ell^4/(P^2h^2).
```

The prior real-part claim supplies such a constant at fixed density under
its hypotheses. Then `J=O(1+K_2 ell^4)`, and (11)-(12) imply

```text
|t_1+4P h t_2| << E rho^(-1) J Y^2 ell^3/(P h),
h^2 B_2 <= K_2 ell^4/P^2,
h F/2 << E rho^(-1) J ell^4/P.                      (13)
```

Both Box budgets tend to zero in the recorded fixed-density bin regime,
where `P` grows faster than every fixed power of `log Y`. The result is
an approximate coupling bound, not the equality `t_1=-4P h t_2`.

## A common logarithmic phase on comparison windows

An exact proportionality of the two model parameters is unnecessary. Set

```text
s=t_2-tau/(2P h),              Tlog=-(P h)^2 s,
Tlog_x=(s/x^2, [s/x^2-4P h s/x]/2).
```

The derivative of this new polynomial at `c_x=P h x` equals
`-P h s/x=(tau/2-P h t_2)/x`, exactly the derivative of `T_x`.
Changing models therefore costs no derivative error. Its top error is
`e_(2,x)+tau/(2P h x^2)`, so (12) becomes

```text
v_x-R_x-Tlog_x in Box_(h,c_x)(Alog,h F/2),
Alog=h^2 [B_2+50|tau|/(P h Y^2)].                   (14)
```

By (13), `Alog=O((K_2 ell^4+E rho^(-1)J ell^3)/P^2)`, still small.
Modulo its constant coefficient, `Tlog_x` is the quadratic Taylor
polynomial of the SINGLE function `Tlog log n` at `c_x`: its second
derivative is `-Tlog/c_x^2=s/x^2`, and its ordinary linear coefficient
is `2Tlog/c_x=-2P h s/x`.

For `|n-c_x|<=h`, we have `h<=c_x/2`. Taylor's theorem, using
`|(Tlog log n)'''|=2|Tlog|/n^3`, bounds the remainder by

```text
8|Tlog|h^3/(3c_x^3) <= (8000/3)|s|h^2/(P Y^3).     (15)
```

Using the same real representative modulo integer-valued polynomials, and
subtracting a constant specific to the interval, the original phase minus
its rational polynomial and `Tlog log n` has absolute value at most
`hF/2+Alog/2` plus (15) throughout that comparison window. Equivalently this
controls phase distance modulo one for integer `n` there. The bounds
on `t_2,tau` make this tend to zero in the fixed-density regime. This is
phase approximation for supplied configurations, not a claim that such
windows carry Liouville correlation. The rational polynomial and discarded
constant may depend on `x`; only `Tlog` is common.

## Exact descent and the remaining scale distinction

At a tower top write `h=h_T=L h_0`, where `L` is the product of its lifting
primes; normalized positions are unchanged, and `c_(T,x)=L c_(0,x)`.
Exact descent applies `D_L` to the phase, rational part, model and real
error. The descended model parameters are

```text
t_(2,0)=L^2 t_2,          t_(1,0)=L t_1,
R_(0,x)=D_L R_x.
```

Its rational denominator still divides `2mr`; no assertion that its
numerators remain units is needed. The top-coordinate error multiplies
by `L^2`; its derivative at `c_(0,x)` multiplies by `L` from the derivative
at `c_(T,x)`. Therefore (12) descends with EXACTLY the same budgets to
`Box_(h_0,c_(0,x))(h_T^2 B_2,h_T F/2)`. The surviving original edges are
also edges of the initial graph by tower nesting.

The logarithmic reduction descends too: `tau_0=L tau`, `s_0=L^2s`, and
`-(P h_0)^2s_0=Tlog`. Its logarithmic parameter, the budgets (14) and the
remainder bound (15) at the corresponding comparison windows are preserved.

This is control at the comparison length `h_0`. The original physical
interval has length `ell_0=P h_0`. At that length the two budgets multiply
by `P^2` and `P`, respectively. For the two-parameter model (12), the estimates
are then `O(K_2 ell^4)` and `O(E rho^(-1)J ell^4)`; the logarithmic model
(14) has top budget `O(K_2 ell^4+E rho^(-1)J ell^3)`. These are not quantities
proved to tend to zero. They are upper bounds, not lower bounds or
impossibility results.
Neither merely adding tower height nor discarding the coupled error proves
negligible phase variation on the full physical interval.

The next bounded question is whether this precise descended phase family
and its physical-scale complexity can be used in the actual multiplicative
function extraction step. In particular, correlation on an interval of
length `P h_0` does not ensure correlation on its particular comparison
window of length `h_0`. Audit partition or recentering losses, source
hypotheses, and the required matching of rational phases and parameters
before claiming such an implication.
Polynomial phase control is not full nilsequence control; arithmetic RMS
centering, the full twisted moment M and Chowla remain unresolved.

This study stops at (2), (11)-(15) and comparison-scale descent. A graph
meeting the hypotheses but violating those bounds would refute the claim;
failure of a source-range or absorption condition invalidates that application.
Evidence is a written deduction, not a numerical experiment or formal build.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the coupled
model and descent; `/root/derivative_audit` derived the corrected scalar,
checked expansion/path constants, derived the logarithmic Taylor reduction
and identified the physical-scale limit;
`/root/derivative_check` checked coupling and its distinction from exact
parameter proportionality. They are preparation contributors, not independent
lab reviewers. Both checked the actual file; the final text clarifies the
lattice representative and the logarithmic model's physical-scale budget
following their checks. Scalar methods and analytic inputs remain attributed to
Pilatte, Walsh and cited work. Requested lab check: the identity (5), real
scalar bound, shared error representative in (12), source-range conversion
and comparison/physical-scale distinction. No canonical lab state is changed.
