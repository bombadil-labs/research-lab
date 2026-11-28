# Centering follow-up: local uniformity and the exact bin-mass budget

This continues [the transfer audit](FINDINGS.md) at source commit
`85f543d9f0ec1e8e08008ab642dc61a79391d37a`. It supplies written deductions
and a bounded primary-source check. **T and M remain unproved.** We obtain
a precise local-uniformity sufficient input and retain exact bin masses
instead of charging every bin the same absolute error. No novelty is claimed.

**Follow-up:** [PARAMETERS.md](PARAMETERS.md) audits a smaller number of
prime supplies and gives its conditional error budget. The rate can be
weakened, but the arithmetic RMS and midpoint moment inputs remain unproved.

## A finite local U3 bound

For integers D,Y>=1 and any set Z of integers in [D,2D), put

```text
S(Y,Z) = (1/Y) sum_{n=1}^Y sum_{d in Z} P(n,d)/d,
H_Z = sum_{d in Z} 1/d <= 1.
```

P is the triple Liouville product in the parent note. Choose an odd prime p
with `5D<p<10D` by Bertrand's postulate. On F_p, represented by 0,...,p-1, set

```text
f_v(t) = 1_{1<=t<=D} lambda(v+t),
g_v(t) = 1_{1<=t<=5D} lambda(v+t),
w(d)   = (D/d) 1_{d in Z}, with w(0)=0.
```

All functions are bounded by one. Use normalized field averages for the norm:

```text
||f||_U3^8 = E_{x,h1,h2,h3} product_{e in {0,1}^3}
              conjugate^|e| f(x+e1*h1+e2*h2+e3*h3).
```

The following finite bound holds:

```text
|S(Y,Z)| <= (p/D)^2 (1/Y) sum_{v=1}^Y ||f_v||_U3
             + (D+1) H_Z/Y
          <= 100 (1/Y) sum_{v=1}^Y ||f_v||_U3 + (D+1)/Y.       (U)
```

Translate n by m=1,...,D. The prefix shift costs at most 2m H_Z/Y;
averaging m gives the boundary term. The translated expression is

```text
(p/D)^2 (1/Y) sum_{v=1}^Y
 E_{m,d in F_p} f_v(m) g_v(m+d) g_v(m+2d) w(d).
```

No supported term wraps around: `m+2d<5D<p`. The factor (p/D)^2 accounts
for the normalized field average and the D/d weight.

Here is the generalized von Neumann bound used in this expression. For
arbitrary one-bounded f0,f1,f2,w, lift uniform (m,d) to uniform (a,b,c) by
`m=a+b+c, d=-a-b/2`. This rank-two map is onto since p is odd. The other
three factors become `f1(b/2+c)`, `f2(-a+c)` and `w(-a-b/2)`, each omitting
one variable. Cauchy-Schwarz eliminates w, then f2, then f1, duplicating c,
b, then a. Hence

```text
|E_{m,d} f0(m)f1(m+d)f2(m+2d)w(d)|^8
 <= E_{a,a',b,b',c,c'} product_{e in {0,1}^3}
       conjugate^|e| f0(a_e1+b_e2+c_e3)
 = ||f0||_U3^8.
```

The equality uses x=a+b+c and independent increments a'-a,b'-b,c'-c.
This standard box Cauchy-Schwarz argument also appears in Tao's
[*Higher order Fourier analysis*, Exercises 1.3.22-1.3.23, printed p.71](https://terrytao.wordpress.com/wp-content/uploads/2011/03/higher-book.pdf).
It proves (U) without any pseudorandomness assumption on lambda.

An averaged local U3 bound of order `L^(-21/20)` in these normalizations,
uniform over all D,Y in T with a constant independent of D,Y and a chosen
prime 5D<p<10D, would suffice for T. It is **not proved here**. This bound discards
rough-set sparsity and may be stronger than the bins need. Replacing real Y
by floor(Y) introduces a normalization error at most H_Z/Y, negligible for
the proposed rate.

## Quantifying the direct Fourier loss

For the parent note's two-frequency integral, retain the source bounds
`||B||_4^4 << D^(-1)L^(-3.96)`, `||B||_infinity << L^(-0.99)` and
`E_v |F_v(s)| << D L^(-0.8)` for each fixed s. Do not move the supremum
inside the last average.

Split at `|B|=a>0`. Cauchy-Schwarz gives
`integral |F(beta+gamma)G(beta)H(gamma)| <= ||F||_2||G||_2||H||_2
=sqrt(15) D^(3/2)`. The normalized low part is at most
`sqrt(15) a sqrt(D)`. For the high part, use `|GH|<=15D^2`,
`integral_{|B|>a}|B| <= a^(-3)||B||_4^4`, and the determinant-one change
`s=beta+gamma, t=beta+2gamma`. The combined estimate, excluding the prefix
boundary, is

```text
O(a sqrt(D) + D L^(-4.76) a^(-3)).
```

The binary threshold a=L^(-1.05) gives
`O(sqrt(D)L^(-1.05)+D L^(-1.61))`, useless at these exponential D.
The trivial H_Z<<L^(-0.99) is better but misses T. This rejects the
particular calculation, not every possible Fourier argument.

Generic U2 control also cannot replace U3 in (U) for arbitrary weights.
On odd F_p set f0(t)=f2(t)=e_p(t^2), f1(t)=e_p(-2t^2) and w(d)=e_p(-2d^2).
The four-factor product equals one, since
`m^2-2(m+d)^2+(m+2d)^2-2d^2=0`. Every factor has U2=p^(-1/4): its
second multiplicative difference averages `e_p(2a h1 h2)` for a nonzero a,
with average 1/p. This control uses complex phases and a complex shift
weight, not Liouville or a nonnegative rough-set weight. It does not show
that this arithmetic-specific problem necessarily requires full U3 control.

## Preserve the exact bin masses

Use the parent note's unsplit groups `g=(I,j,q,d')`, I nonempty, and define

```text
t_g=q d',  Y_g=T_j/t_g,
Z_g={eligible omitted products z in this bin},
m_g=sum_{z in Z_g}1/z,  a_g=u(q)/t_g,
R_g=(1/m_g)(1/Y_g) sum_{v<=Y_g} sum_{z in Z_g} P(v,z)/z.
```

Omit empty groups and take J>=1. For the **undeleted** centered sums, the
partial-expansion remainder is exactly `E=sum_g a_g m_g R_g`. Its total
weight satisfies

```text
sum_g a_g m_g = (2^J-1) S0.                                (W)
```

For each nonempty I, every retained (d,q) occurs once in its unique bin,
with d'=d/z. Its contribution is `a_g/z=u(q)/(q d'z)=u(q)/(qd)`. Sum
these retained pairs to get S0, then sum the 2^J-1 choices of I.

With probability weights `nu(g)=a_g m_g/((2^J-1)S0)`, the **unproved**
sufficient input `E_nu |R_g|^2 <= epsilon(L)^2` would give

```text
|E|/S0 <= (2^J-1) epsilon(L)                               (R)
```

by Cauchy-Schwarz. This avoids an additional O(L/eta) bin-count factor.
It does not remove a loss for free: the new hypothesis is relative to each
group's harmonic mass, in a specified weighted aggregate. Neither T nor an
individual Fourier bound automatically supplies it. E excludes the
full-divisibility cutoff comparison; passing to
`sum_j C3_j-S0 F3(X)` still adds `O(S V_* (eta+X^(-1)))`.

## A concrete GRH bridge and its limits

Cedric Pilatte's [*Improved bounds for the Fourier uniformity conjecture*,
arXiv:2604.26564v1, Corollary A.7](https://arxiv.org/html/2604.26564v1#A1)
states, under GRH for Dirichlet L-functions, an inside-supremum averaged
Fourier bound of size `HX/sqrt(log psi(X))` when
`H=(log X)^psi(X)`, psi tends to infinity and
`psi(X)<=(log X)^(1-c)` for some fixed c>0. We read the statement and its
parameter setup, not the full proof. This remains an attributed conditional
source result, not a newly proved theorem or a checked Lean deduction.

For actual nonempty groups, write X0=exp(L^A). The bin definition gives

```text
X0 exp(-eta) z < Y_g <= X0 z,
log Y_g = L^A + O(L).
```

For the centering dyadic D, `L^0.995-O(1)<=log D<=2L`. Consequently
`psi=log D/log log Y_g` tends to infinity, is below
`(log Y_g)^(1-c)` for fixed c=1/2, and `log psi` is comparable to log L.
The corollary reaches these actual scales, but gives only a normalized
`O((log L)^(-1/2))` bound. This calculation does not cover the unrestricted
Y in stronger T automatically. Passing from dyadic origins to prefix sums
would also require an explicit dyadic decomposition and initial-range error.

Even accepting its GRH hypothesis, this rate is not T's power of L, and
linear Fourier uniformity is not the local U3 or weighted RMS estimate
above. Matching its exact Dirichlet-GRH hypothesis to the November 20
formal theorem is also distinct from compiling that development, which we
have not done. Nevertheless, this is a concrete source-level GRH connection;
the blanket assertion that RH supplies no relevant short-interval input is
too strong.

## Decision and checkpoint

**Later continuation:** [QUADRATIC-EXPANSION.md](QUADRATIC-EXPANSION.md)
extends one GRH expansion step to squared congruences, with an explicit
square-class factor. It leaves quadratic local-relation extraction, lifting,
local U3, and the arithmetic RMS estimate unproved. The historical next-step
paragraph below is superseded by the subsequent contribution notes.

Do not repeat the unmodified binary split. The next bounded investigation
should examine arithmetic-sensitive bounds for (R) or the smaller
bin-generated shift families, and audit whether a smaller J can pay a weaker
rate while preserving **all** source hypotheses. With the current
`J=floor(delta log L/(6W))`, even `2^J/sqrt(log L)` grows, so the stated
GRH saving cannot simply be inserted. Choosing J of order log log L is a
possible redesign, not an inference from the existing theorems. No such
redesign has been checked here. The local-U3 formulation (U) is a stronger
alternative; the midpoint moment obligation M remains separate.

Verification consists of the written finite-field, endpoint and exact
mass-counting arguments above, with contributor preparation cross-checks.
No new asymptotic computation or formal proof was run. At this cycle's
feedback check PR #41 was open/draft at 85f543d9 with no comments, reviews
or inline threads. Contributors in session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`: `/root` supplied the bin-mass
identity, GRH range check and synthesis; `/root/binary_transfer_audit` checked
Fourier losses and mass grouping; `/root/triple_obstruction` supplied the
local-U3 proof and quadratic control. These are preparation contributors,
not independent lab reviewers. Original source authors retain attribution.
