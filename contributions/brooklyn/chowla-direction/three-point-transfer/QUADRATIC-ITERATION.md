# Finite quadratic iteration and the centering-scale obstruction

The sharp lift-or-restrict alternative can be iterated a prescribed
finite number of times under one uniform parameter budget. This note
proves termination, records vertex loss, and compares the resulting cost
with the scales in our centering problem. **The current sufficient
prescription does not reach those scales by direct propagation.** This
is a limitation of the construction, not a disproof of Chowla or of every
possible quadratic method.

The scalar iteration model is Cedric Pilatte,
[arXiv:2604.26564v1, Proposition 3.3 and Appendix A.2](https://arxiv.org/html/2604.26564v1).
The source's introduction also discusses the factorial-type propagation
barrier. The finite result here uses our quadratic lemmas with their
actual costs; it does not import the source's improved scalar estimates.
No novelty claim is made.

**Follow-up:** [QUADRATIC-LAYERS.md](QUADRATIC-LAYERS.md) now supplies
the one-step layered alternative proposed below. Its different selection
rule has a compatible fixed-density budget under positional RH expansion;
iteration of that alternative remains pending. The obstruction in this
note continues to apply to this note's direct iteration prescription.

## One uniform prescription

Start with a finite nonempty 1-separated normalized configuration `A_0`,
phases `v_0`, physical centers `c_(0,x)=ell_0 x`, `ell_0=P h_0`, and a
supplied sharp directed graph `G_0` satisfying `R_1` and
`|p x-q y|<=P/10`. Its labels lie in a fixed set of `M` primes in
`[P,2P]`, where `P>=2`. Let

```text
d_0=|G_0|/(|A_0|M^2),     0<delta<=1/2,     d_0>=2delta.
```

For a desired integer number of lifts `T>=1`, fix

```text
epsilon=delta/(2T),
kappa=3delta^5/200000,          alpha=kappa/2,
L=ceil(4/(epsilon alpha)),     zeta=epsilon alpha/4,
tau=zeta kappa/[16K(L+2)].                           (1)
```

Here `K>=1` is the fixed absolute constant from
[QUADRATIC-LIFT-OR-RESTRICT.md](QUADRATIC-LIFT-OR-RESTRICT.md). Define its
`C_k,C_star,eta,eta_star,F,J,H_budget` using (1), and require its full
sufficient prescription (9) for the actual `M` and initial `h_0`.
The choices in (1) have `0<epsilon<delta` and `0<tau<=1`.

The resulting alternative is uniform over the current vertex count and
phases. At each application construct fresh covers and regularity data;
the fixed parameter bounds supply the needed estimates. They do not
require reusing clusters from an earlier configuration.

## Finite tower and retained size

Under these assumptions, there are nested nonempty sets
`A_0 superset A_1 superset ... superset A_T`, sharp graphs `G_j` on
`A_j`, phases `v_j`, and primes `t_j in [P,2P]` such that

```text
D_(t_j) v_(j,x)=v_(j-1,x)       for x in A_j,
G_j subset G_(j-1)[A_j],
|G_j|/(|A_j|M^2) >= d_0-j epsilon >= 3delta/2,
h_j=h_0 product_(i=1)^j t_i,
ell_j=ell_0 product_(i=1)^j t_i.                     (2)
```

All graphs in (2) satisfy the original sharp `R_1` predicate at their
current physical centers `c_(j,x)=ell_j x` and precision `h_j`.
The primes `t_j` need not be distinct.

Define

```text
gamma=epsilon alpha/[2(1-alpha)],
R_max=floor((1-d_0+T epsilon)/gamma).
```

At most `R_max` restriction steps are needed before obtaining the `T`
lifts, and a conservative size bound is

```text
|A_T| >= alpha^T (epsilon/3)^R_max |A_0|.             (3)
```

This bound can be very small; it is not a positive proportion independent
of the number of lifts.

## Proof of termination and compatibility

At each stage, apply the alternative at the fixed density floor `delta`.
If its lift conclusion holds, take that lift and its preserved sharp
graph. This loses at most `epsilon` in density and retains at least
an `alpha` fraction of the current vertices. If it fails, take the
nonempty complement from the restriction conclusion. Its density
increases by more than `gamma`, and its graph is the induced original
sharp graph on that subset.

After `k<=T` lifts and `r` restrictions, the current density satisfies

```text
d >= d_0-k epsilon+r gamma,
```

with a strict inequality if `r>0`. In particular it is at least
`d_0-T epsilon>=3delta/2`, so every new application has the required
density floor. Sharp target uniqueness always gives `d<=1`; therefore
`r<=R_max`. Infinite restriction without another lift is impossible.
The procedure consequently reaches `T` lifts after finitely many steps.

For the lower size bound on a restriction, write the current set as
`S union U`, where `S` is the discarded lift candidate and `U` the chosen
complement. The strict density increment proved in the preceding note,
combined with `d_U<=1`, implies

```text
(1-d)|U| > epsilon |S|/2.
```

Since `1-d<=1` and `|S|=N-|U|`, this gives
`|U|>epsilon N/(2+epsilon)>=epsilon N/3`.
Here `epsilon<=1` follows from (1). Multiplying these bounds over all
restrictions and lifts proves (3). If `d=1`, restriction is impossible;
the same argument forces the lift branch.

Restriction leaves phases, centers and precision unchanged on its
domain. Lifting multiplies centers, interval length and precision by
`t_j>=P`, so the lower smallness requirement on `h` only becomes easier.
Normalized positions remain the same and stay 1-separated after taking
subsets. The prime label set and its size stay fixed. Every new graph
consists of preserved edges of the original sharp graph of that stage,
so there is no accumulated `R_1` to `R_2` reversal loss.

Record configurations immediately after each lift. Restrictions before
the next lift keep the same phases on a smaller set, so its exact root
relation is also an exact relation to the previous recorded configuration.
This gives the nested domains, edge inclusions and equations (2).
In particular `P^T h_0<=h_T<=(2P)^T h_0`.

## Actual cost of this prescription

Fix positive `delta` and the absolute covering constant `K`. Put
`a=8/(delta alpha)`. As the desired lift count `T` grows, (1) gives

```text
L=aT+O(1),        zeta=Theta_delta(T^(-1)),
tau=Theta_(delta,K)(T^(-2)).
```

Insert these into the exact terminal-factor formula in
QUADRATIC-LIFT-OR-RESTRICT.md. It yields

```text
log F_star=10a T log T+O_(delta,K)(T).                (4)
```

The prescribed sufficient prime-count threshold, namely the maximum of the four
lower bounds in that note's (9), therefore satisfies

```text
log M_suff=10a T log T+O_(delta,K)(T).                (5)
```

Indeed `F_star<=F<2F_star`; the prefactors multiplying `F` have at most
polynomial dependence on `T`, and the terminal size bound is smaller
at this logarithmic scale. Separately, the precision prescription has

```text
log(h_(0,suff)/P^2)=2a(log Lambda)T+O_(delta,K)(1).   (6)
```

These are thresholds for the initial data, not equalities for larger
actual choices of `M,h_0`; the final precision also includes the product
of lifting primes in (2). The restriction count is `O_delta(T)`, so the
guaranteed vertex fraction
in (3) can be as small as `exp(-O_delta(T log T))`. These are costs of
this sufficient construction, not lower bounds for every possible method.

There are at most `P+1` integers, hence at most `P+1` prime labels, in
`[P,2P]`. Thus satisfying (5) requires, for fixed `delta`,

```text
T log T <<_(delta,K) log P,
T = O_(delta,K)(log P/log log P)                     (7)
```

for growing `P,T`. This is a necessary constraint for *meeting the stated
sufficient prescription*. It does not prove that taller configurations
cannot exist or that different estimates cannot construct them.

## Comparison with the propagation and centering scales

Under their respective hypotheses, the tower branch of Pilatte's
[Proposition 3.3 and the RH-conditional Lemma A.4](https://arxiv.org/html/2604.26564v1)
have height `k >> (log Y)^10`. Proposition 3.3 also permits a small-subset
alternative. Lemmas 5.6/A.5 require
top precision `H_k >= P^(3 log Y)`. Since each lift multiplies precision
by a prime at least `P`, a sufficient height for that precision is
`ceil(max(0,3 log Y-log H_0/log P))`, typically of order `log Y`.
This precision condition alone does not supply their other hypotheses.

For a deliberately weaker, hypothetical polynomial-precision benchmark,
ask instead for `T_target` comparable to `log Y/log P`. This is not the
source's stated tower height or a proved quadratic structure requirement.
Even this weaker benchmark, combined with (7), requires

```text
(log P)^2 >>_(delta,K) log Y * log(log Y/log P)       (8)
```

in the regime where that ratio tends to infinity. For example, if
`log Y` is comparable to `log X` and
`P=exp((log X)^theta)` for fixed `0<theta<1`, the prescription fails
for `theta<=1/2`; at equality the logarithmic factor still obstructs it.
For `theta>1/2`, this particular comparison alone does not rule it out.
It also does not supply the other prerequisites of a global theorem.

For our actual bins, avoid confusing the finite propagation depth `L`
above with the source's large centering parameter. Denote the latter
by `R_bin`. [CENTERING.md](CENTERING.md) and [PARAMETERS.md](PARAMETERS.md)
record, for a fixed `A_exp>=1000`,

```text
log Y_g=R_bin^(A_exp)+O(R_bin),
R_bin^0.995-O(1)<=log D<=2R_bin.
```

Here `D` is the short-interval length and `Y_g` the ambient scale.
In the physical normalization `ell_0=D`, `h_0=D/P`, even the basic
requirement `h_0>=P^2` forces `P^3<=D`. Thus `log P=O(R_bin)`, whereas
the hypothetical comparison
height `log(Y_g/D)/log P` is at least of order
`R_bin^(A_exp-1)`. Even with a fixed positive density floor, the
prescription (7) supports at most order `R_bin/log R_bin` lifts.
The source's larger tower benchmark is further out of reach. Slowing the
number of prime supplies in the
centering budget does not remove it: that modification retains these
ambient and interval-scale bounds.

This is a scoped obstruction to the **direct iteration prescription**
at the stated prime range. It is not an obstruction to the source's
GRH-conditional scalar method, to other prime-scale choices with their
own extraction proof, or to higher-order methods in general. The existing
scalar Fourier estimate reaches these bin scales but does not supply
our required quadratic/nilsequence or weighted RMS estimate.

## Decision, controls and next investigation

The finite construction is now recorded, including the price of repeated
restriction. Repeating the same local lemmas will not close the scale
gap just identified. Merely removing the factor `L+2` from the transport
budget would change `tau` from order `T^(-2)` to order `T^(-1)` and the
leading coefficient in (4) from `10a` to `5a`. It leaves the `T log T`
barrier: the final error tolerance still tends to zero.

The next bounded task is a quadratic analogue of the layered selection
in [Pilatte's Lemma A.3](https://arxiv.org/html/2604.26564v1#A1.SS2):
its scalar argument combines nearly lossless lifts with restrictions,
using expansion between adjacent layers. We must check whether our
retained graph gives a full layer partition with a small exceptional
edge budget, and whether a small unreached tail gives a nearly lossless
sharp lift without requiring depth proportional to the inverse loss.
For the initial layer-edge count, the modulus-one positional expansion
is the relevant input; it does not require a quadratic congruence or
global phase representation. Later phase-structure steps remain separate.
The target is to decouple propagation depth from the final lift error,
not to omit the eventual tall tower. No such improvement is proved here.

Possible falsifiers of the positive claim are a qualifying iteration
that cannot continue, or failure of the exact nested root relations (2).
The negative conclusion would need revisiting if a sharper uniform
budget replaces (5), or a valid extraction/structure mechanism requires
a different height or prime range. This bounded study stops at the
conditional finite tower and the scale comparison. Full nilsequence
control, global structure, weighted RMS centering and the full twisted
moment M remain unproved; no Chowla cancellation estimate is obtained.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
iteration and bin-scale comparison; `/root/binary_transfer_audit`
checked termination, vertex loss and uniform costs;
`/root/triple_obstruction` checked the source comparison, physical
scales and scope. They are preparation contributors, not independent
lab reviewers. The scalar framework remains attributed to Pilatte
and its cited works.

Requested lab check: verify the restriction count, persistence of the
sharp predicate, nested domains, (4)-(8), and the bin-parameter mapping.
Evidence is a written argument with contributor checks, not a numerical
experiment, formal build or independent validation. No canonical lab
state or admission is changed.
