# Extracting a sharp quadratic graph without changing correlated phases

A fixed-strength family of local quadratic correlations gives a graph with
the complete sharp `R_1` relation at a prime scale between two fixed powers
of the physical interval length. The phases and their original correlations
are retained. Rational resonances are separated by a finite polynomial
large-spectrum cover; no multiplication of a phase is used to clear them.

This supplies the initial extraction premise identified in
[QUADRATIC-CORRELATION-TRANSFER.md](QUADRATIC-CORRELATION-TRANSFER.md), for the
fixed-density regime and completely multiplicative functions below. A full
composition audit of the earlier structural claims is still required before
promoting the chain to a quadratic-uniformity theorem. Full nilsequence/U3
control, weighted RMS, the full twisted moment M and Chowla are not proved.

**Follow-up:** [QUADRATIC-COMPOSITION.md](QUADRATIC-COMPOSITION.md) checks the
interfaces on one set of parameters and states the resulting conditional
averaged quadratic consequence. The composition remains a contributor claim
for lab assessment, with the earlier lifting lemmas as dependencies.

The scalar layout is Pilatte,
[arXiv:2604.26564v1, Appendix B](https://arxiv.org/html/2604.26564v1).
The polynomial input is Matomaki--Radziwill--Tao--Teravainen--Ziegler,
[arXiv:2007.15644v3, Definition 3.1 and Proposition 3.3](https://arxiv.org/html/2007.15644v3).
We refine its existing cover, rather than inventing polynomial extraction or
CRT. Only the restricted prime range needed here is used in the elementary
Elliott argument below. No novelty claim is made.

## Claim and conventions

Fix `0<eta,nu<=1`. Let `D` be a sufficiently large positive integer,
`X>=D`, and `Y=X/D`. Let `S subset [X,2X]` be `D`-separated, with
`N=|S|>=nu Y`. Let `f` be 1-bounded and completely multiplicative, and
for every `c in S` supply a real quadratic polynomial `Q_c` satisfying

```text
|sum_(c<=n<c+D) f(n)e(Q_c(n))|>=eta D.               (1)
```

All sums are over integers, and `e(t)=exp(2pi i t)`. The Liouville function
meets the complete-multiplicativity assumption. Define

```text
theta=eta/100,       epsilon=1/8,
a=(1/10)exp(-128/eta^2).
```

For sufficiently large `D`, a prime scale exists with

```text
D^a<=P<=D^(1/10),       h=D/P.                      (2)
```

Let `M` count ALL primes in `[P,2P]`. There is a constant
`Kcov=Kcov(eta/8,epsilon)<infinity`, independent of `D,X,P` and the real
centers, such that, provided `Y>=P^3` and `P>=1000`, the normalized points
`A={c/D:c in S}` with their ORIGINAL phases carry at least

```text
sigma N M^2 original directed sharp edges,
sigma=nu theta^3/(2048 Kcov)>0.                     (3)
```

Here `D` is also large enough that `h>=100/eta` and `M>=2/sigma_0`,
where `sigma_0=2sigma`. Constants may depend on the fixed `eta,nu`.
For each output edge, written `(x,y,r,s)`, the labels are distinct primes
in `[P,2P]`, the vertices are distinct, and

```text
|r x-s y|<=P/10,
D_s v_x-D_r v_y in Box_(h,c_x/s)(1,1),
c_x=D x=P h x.                                    (4)
```

The vector `v_x=(a_x,b_x)` denotes the nonconstant coefficients of `Q_c`
in the binomial basis. Dilation is
`D_t(a,b)=(t^2a,tb+binom(t,2)a)`. The Box definition requires ONE integer
pair `(M0,N0)` with

```text
h^2|a-M0|<=A0,
h|b-N0+(u-1/2)(a-M0)|<=D0.
```

Thus (4) includes the exact derivative anchor and the full integer-valued
polynomial lattice. Original correlations (1) are unchanged.

## A restricted Elliott estimate with an explicit prime range

Let `I=[c,c+D) cap Z`; it contains exactly `D` integers. For any
1-bounded `g` on `I`, put

```text
Delta_p=(1/D)sum_I g(n)-(p/D)sum_(n in I, p|n)g(n),
R=D^(1/10).
```

We have

```text
sum_(p<=R) |Delta_p|^2/p <= 4.                     (5)
```

Indeed set `v_p(n)=sqrt(p)(1_(p|n)-1/p)`. Counting multiples in an
integer interval gives diagonal Gram entries at most `D+p<=2D`, and
off-diagonal entries of magnitude at most `2sqrt(pq)`. For any coefficient
vector, Cauchy--Schwarz bounds the off-diagonal form by
`2(sum_(p<=R)p)sum_p|z_p|^2<=2R^2 sum_p|z_p|^2`. Since `R^2<=D`, the
Gram operator norm is at most `4D`. Also
`Delta_p=-(sqrt(p)/D)sum_I g(n)v_p(n)` and `sum_I|g|^2<=D`.
The operator bound and duality give (5).

Therefore primes with `|Delta_p|>eta/2` have reciprocal sum at most
`16/eta^2`. Apply this separately to
`g_c(n)=f(n)e(Q_c(n))`. For every nonexceptional prime `p<=R`, (1) and
complete multiplicativity imply

```text
|sum_(c/p<=n<(c+D)/p) f(n)e(Q_c(pn))|>=eta D/(2p).  (6)
```

We used `|f(p)|<=1`; a zero value cannot occur for a good pair. This proof
does not require extending the Gram estimate to all primes `p<=D`.

## Selecting a short prime window

Partition `[D^a,R]` into full successive multiplicative windows
`[P_j,(1+theta)P_j)`, discarding the final incomplete window. Mertens'
prime harmonic estimate gives total reciprocal mass tending to
`log((1/10)/a)=128/eta^2`; the discarded window has mass `o(1)`.
For sufficiently large `D` the retained mass is at least `64/eta^2`.

Summing the exceptional bound over `c in S`, at least half the retained
weighted pair mass is good. Some full window therefore has at least half
its weighted pairs good. Since prime weights within a window differ by a
factor at most `1+theta`, its unweighted number of good pairs is at least
`N Mshort/4`, where `Mshort` is its prime count.

For this fixed `theta`, the prime number theorem gives uniformly as the
window's lower endpoint tends to infinity
`Mshort>=theta M/4`, where `M` counts the full dyadic set `[P,2P]`.
Thus the selected window supplies a set of good pairs with

```text
|Wgood|>=theta N M/16.                             (7)
```

Every window used has lower endpoint at least `D^a` and upper endpoint at
most `R`, proving (2). We do not force `P=D^(1/10)`.

## Refining the polynomial large-spectrum cover

The following finite cover is the only polynomial large-sieve input.
For `J=[z,z+h)`, real `z`, `h>=1`, and 1-bounded `F` on its integer
points, the quadratics with
`|sum_(n in J)F(n)e(Q(n))|>=eta' h` have a cover by at most
`Kcov(eta',epsilon)` actual correlated phases such that each member differs
from its assigned center by `Box_(h,z)(epsilon,epsilon)`.

Here is the refinement of the cited source. Proposition 3.3 and greedy
selection give finitely many coarse centers `P_j`, say `K0(eta')`, and
decompositions

```text
Q=P_j+Gamma_Q+E_Q,
Gamma_Q integer-valued on Z,       sup_J|E_Q|<=B0(eta'),
```

where the polynomials have degree at most two. Three-point interpolation
at the endpoints and midpoint (or their limiting values) gives

```text
h^2 |E_Q''|<=16B0,       h|E_Q'(z)|<=8B0.
```

Mesh these two scaled real derivatives in cells of side `epsilon`,
choosing one ACTUAL correlated phase from each occupied cell. There are
at most

```text
K0(2+32B0/epsilon)(2+16B0/epsilon)                  (8)
```

chosen phases. A member and the chosen phase in its cell differ, after
subtracting `Gamma_Q-Gamma_chosen`, by a polynomial with both required
small derivatives. Expressing that ONE integer-valued polynomial in the
binomial basis gives the same lattice pair for both bounds. Constants may
be ignored. The anchor is real but belongs to the interval; the integer
lattice is never translated by `z`. Rational resonances stay in separate
cover classes. No integer multiple of a correlated phase is substituted.

Only existence of constants for fixed `eta',epsilon` is needed; this is
not a uniform estimate as the correlation threshold tends to zero.

## Aligning scaled intervals and constructing the graph

For every good `(c,p)`, assign deterministically

```text
z=theta h floor(c/(p theta h)),       J_z=[z,z+h).
```

Then `0<=c/p-z<theta h`. Since `p in [P,(1+theta)P]`, replacing the
scaled interval in (6) by `J_z` changes at most `3theta h+2` integer terms.
The sum in (6) has magnitude at least `eta h/4`, whereas this change is
at most `eta h/8` for the stated `theta,h`. Therefore

```text
|sum_(n in J_z)f(n)e(Q_c(pn))|>=eta h/8.             (9)
```

At each occupied `z`, use the fine cover with `eta'=eta/8`, and assign
each good pair to one center by a fixed rule. This makes `(z,color)` a
single-valued label of `(c,p)`. The range of `c/p` shows that at most
`4Y/theta` grid points occur; thus there are at most
`4Kcov Y/theta` labels.

Whenever `(c,p)` and `(d,q)` have the same label, subtract their two
cover relations. The phase difference is in
`Box_(h,z)(2epsilon,2epsilon)`. Moving its anchor to `c/p` changes the
derivative budget by at most `2epsilon theta`, so it is in
`Box_(h,c/p)(1,1)`. Moreover

```text
|q c-p d|<=2(1+theta)^2 theta P D<=P D/10.           (10)
```

Rename `x=c/D`, `y=d/D`, `r=q`, `s=p`; this is exactly (4).

By Cauchy--Schwarz and (7), the number of ordered same-label pairs is
at least

```text
(theta N M/16)^2/(4Kcov Y/theta)
 =theta^3 N^2 M^2/(1024Kcov Y)
 >=sigma_0 N M^2.                                 (11)
```

Each resulting quadruple is counted once: its two good pairs have unique
labels. At most `N M` identical pairs occur. Since `M>=2/sigma_0`, their
removal leaves (3). All remaining pairs have distinct vertices and distinct
prime labels.
Indeed `p=q` in (10) would force `|c-d|<=D/10`, contrary to separation;
and `c=d`, `p!=q` would give `|q c-p c|>=X=DY>PD/10`, contrary to
(10). No other witnesses or multiplicity divisors are hidden in (11).

The vertices and phases are the original ones throughout. Nothing in this
construction needs their correlations to survive a phase adjustment.

## Parameter handoff and remaining work

The existing tower and subsequent claims allow the SELECTED scale (2).
At fixed `eta,nu`, its positive exponent `a` is fixed before the scale
grows. At the recorded bins, uniformly for `D^a<=P<=D^(1/10)`,

```text
log P/log log Y -> infinity,
P^3/Y -> 0,
D/P^3 >= D^(7/10).
```

The tower's initial precision cost is a fixed constant times
`P^3 Lambda^(2L)` in physical length `D`, with
`L=O(log P/log log Y)` and fixed `Lambda`; the last factor is `P^(o(1))`.
Thus this cost and the full-prime-count requirements remain affordable.
The graph density `sigma` in (3) is a fixed positive constant; use it as
the initial tower floor input before choosing the downstream constants.
There is no circular choice requiring `sigma` to exceed an absolute bound.

Restricting this claim to integer `D` causes no asymptotic loss for real
physical lengths: replace a large real length by its floor, discard at
most one integer term, and if necessary halve both the fixed correlation
and density thresholds. The normalized density becomes `nu floor(D)/D`.
Separation is preserved and all scale ratios change by `1+o(1)`.

The next bounded task is a WHOLE-CHAIN composition audit, from an averaged
quadratic correlation hypothesis through this extraction, the exact tower,
phase structure and the conditional contradiction. Check every input and
retained-correlation statement on one set of parameters, particularly the
selected prime range and full-lattice/anchor conventions. Do not assert a
new quadratic-uniformity theorem merely because these separately written
pieces appear to compose. Do not treat ordinary quadratic phases as all
degree-two nilsequences or as the unresolved RMS centering estimate.

A qualifying input without the edge count (3) or full sharp relation (4)
would refute this claim. This study stops at extraction and the parameter
handoff; evidence is a written source-relative argument, not a numerical
experiment, formal build or independent lab validation.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
restricted Elliott bound, prime selection and graph count;
`/root/derivative_audit` checked the polynomial cover and real-anchor lattice;
`/root/derivative_check` checked alignment, deterministic assignments, prime
range and downstream budgets. They are preparation contributors, not
independent lab reviewers. Existing polynomial methods remain attributed to
MRTTZ and the scalar framework to Pilatte and Walsh. Requested lab check:
(5), cover refinement, (9)-(11), and the selected-prime parameter handoff.
No canonical lab state is changed.
