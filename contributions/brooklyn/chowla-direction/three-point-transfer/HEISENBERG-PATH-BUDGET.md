# The growing-path budget: polynomial errors, insufficient witness certificate

The one-layer graph in [HEISENBERG-DIAMONDS.md](HEISENBERG-DIAMONDS.md),
at `e018bc9c4101a6d9d36b658ab1dcfe250250be84`, does not yet support the
required long-cycle argument at the recorded short scales. The published
growing-cycle certificate loses too much in common-prime count and in its
degeneracy bounds. This is a failure of that sufficient budget, not a proof
that the actual common-prime sets are small or empty.

There is also a positive result: Heisenberg left errors can be transported
along such paths with a polynomial, rather than exponential, growth bound.
Once a common witness set is SUPPLIED, exact denominator clearing preserves
its modulus. These statements isolate the remaining selection problem.
No full nonabelian tower, nilsequence/U3 cancellation, quantitative RMS,
twisted moment M or Chowla is proved. This is contributor written work
awaiting assessment, not independent validation or formal verification.

**Follow-up:** [HEISENBERG-ROOTS.md](HEISENBERG-ROOTS.md) supplies explicit
dilation fibers and a two-coprime-dilation compatibility lemma with an
interval-length condition. Finite-family root selection remains open.

## What the source actually provides

MRTTZ [arXiv:2007.15644v3, Section 6, Proposition 6.2](https://arxiv.org/html/2007.15644v3#S6)
already tracks growing cycle lengths for POLYNOMIAL phases. Its proof
records a c^m loss in middle-edge density, a common-prime cutoff
(log X)^(-10m), and a sufficient degeneracy-removal requirement of the
form P>(c m log P)^(C m), with fixed positive constants. Its nilsequence
Proposition 4.16 instead uses bounded lengths and length-dependent constants.
We do not assert a growing-length nilsequence extension of Section 6.

The underlying selection in MRT
[arXiv:1812.01224v1, Proposition 4.1, equations (48), (52)--(53)](https://arxiv.org/html/1812.01224v1#S4)
samples ONE auxiliary prime, retains its edges, counts joined cycles and
excludes small-intersection tuples by expectation. It does not assume that
different edges' witness sets are independent. We retain this distinction.

There is a source notation mismatch: the displayed witness lower bound in
MRTTZ Proposition 6.2 uses the P'-prime count, although the witness window
is at P''. The earlier MRT display has the same mismatch. We do not silently
repair it. The calculation below applies to either available prime count.
No novelty or current literature-status claim is made.

## The recorded scales do not pay that certificate

Write T=log Y and L=log D, retaining the diamond notation for prime scales
P,R and counts M_1,M_2. Both log P and log R are comparable to L, with
fixed constants depending on the input thresholds. Also log M_i=O(L).
The source cycle-count condition (M_1^2)^m>=N^2(M_1^2)^10, with N
comparable to Y, requires m at least a fixed multiple of T/L. Choose
the minimal comparable even length, so m is comparable to T/L.

In our enlarged regime L=o(log X), log Y is asymptotic to log X. The
displayed source witness cutoff times either prime supply consequently has
logarithm bounded above by

```text
O(L)-10m log log X = O(L)-Omega((T/L)log T).                (1)
```

Thus if L^2/(T log T)->0, the cutoff times either prime supply tends
to zero; its logarithm tends to minus infinity. The
degeneracy-removal certificate fails in the same subregime: for any fixed
C>0 and c>0,

```text
log P / [m log(c m log P)] -> 0,                          (2)
```

so P cannot dominate (c m log P)^(C m). This diagnosis is NOT a claim
that the source's estimate applies outside its hypotheses and becomes false.
It shows why those stated sufficient estimates cannot justify this extension.

In particular the recorded centering bins have, for a parameter B->infinity,

```text
log X=B^A+O(B),   A>=1000 fixed,
B^(.995)-O(1)<=L<=2B.
```

They satisfy L^2/(T log T)->0 by a wide margin. Merely replacing the
logarithmic cutoff by a fixed exponential loss exp(-c m), c>0, would
still leave log of the certified witness scale at most O(L)-c' T/L,
which tends to minus infinity at these bins. That observation concerns
this hypothetical certificate, not an assumed distribution of actual sets.

Integer cardinalities require care. A positive lower bound tending below
one can still certify ONE witness after rounding. It does not certify a
growing number. If k distinct witnesses are all at most 2R, their product
Q satisfies log Q<=k log(2R). Thus obtaining Q>Y^B0, for fixed B0>0,
requires

```text
k > B0 T/log(2R),                                         (3)
```

which grows on the order of T/L. The certificate in (1) cannot establish
that target. Nor does its failure upper-bound the actual k. Requiring such
a polynomial-size modulus is a stated diagnostic target for later integer
rigidity, not an assertion that every possible approach must require it.

The source's c^m middle-edge fraction also tends to zero; it cannot simply
be treated as the fixed graph-density floor of our earlier contributions.
Any route using it would need to carry that loss through its own later
arguments. This note does not claim the published method fails in its
stated, longer-interval regime.

## A polynomial bound for the Heisenberg left errors

Consider a directed path w_0,...,w_m from the diamond graph, with
1<=m<=Y, vertices in [Yd/2,4Yd], and identities

```text
u_j(q_j t)=epsilon_j(t)u_(j+1)(p_j t)gamma_j(t),
|p_j w_j-q_j w_(j+1)|<Pd/20,
P<=p_j,q_j<=1.02P.                                       (4)
```

Each log epsilon_j has scaled C2 norm at most b=9rho on
[w_j/q_j,w_j/q_j+d/P]. Set A_0=1 and A_(j+1)=p_j A_j/q_j.
Writing

```text
p_j/q_j=(w_(j+1)/w_j)(1+e_j),       |e_j|<=1/(10Y),
```

shows that every subpath product of these ratios lies between 1/10 and 9.
Indeed vertex ratios lie between 1/8 and 8, and products of at most Y
factors 1+e_j lie between (1-1/(10Y))^Y and exp(1/10).
Also

```text
|A_j w_0-w_j|<=4Yd(exp(j/(10Y))-1)<=jd/2.                 (5)
```

For the negative-error side, use
1-(1-1/(10Y))^j<=j/(10Y)<=exp(j/(10Y))-1.
On the common physical interval s=w_0+dv, 0<=v<=1, the argument of
epsilon_j becomes A_j s/q_j. In the edge's normalized coordinate it is

```text
(P/q_j)[(A_j w_0-w_j)/d+A_j v].                           (6)
```

Its slope is at most 9 and its constant term at most m/2 in magnitude.
The coordinates of log epsilon_j are polynomials of degrees (1,1,2).
Taylor's formula at the original normalized endpoint, using its value,
first derivative and second derivative bounds, therefore gives the safe
pulled-back bound

```text
B_m=100b(m+11)^2                                         (7)
```

for the normalized C2 norm of every log epsilon_j(A_j s/q_j) on this
common interval. This uses polynomial extrapolation, not an assumption
that every transported point stays in its original short domain.

For m Heisenberg factors with log C2 norms at most B_m, the exact
step-two BCH formula and the bracket bound ||[U,V]||_C2<=8||U||||V|| give

```text
||log(product_(j=0)^(m-1) epsilon_j(A_j s/q_j))||_C2
    <=mB_m+2m(m-1)B_m^2
    =O(rho m^3+rho^2 m^6).                               (8)
```

No exponential recurrence in m is necessary for this bound. At the required
m=O(T/L), its logarithm is O(log T), for fixed rho. It is nevertheless
not uniformly small: the fixed rho used in extraction does not make (8)
less than 1/4 for arbitrarily large m. Shrinking rho with the scales would
also change extraction constants, for which no uniform theorem was supplied.

## Clear denominators after consolidating individual edges

Suppose a common auxiliary-prime set calR has been SUPPLIED for all path
edges, and let Q be its product. The already consolidated edge factors
then belong to H_Q. Define integers

```text
L_j=(product_(k<j) p_k)(product_(j<=k<m) q_k),  0<=j<=m,
C_j=L_j/q_j,                   0<=j<m.
```

They obey L_(j+1)=p_j C_j and L_j=q_j C_j. Substitution in (4) and
exact composition yield

```text
u_0(L_0 t)= [epsilon_0(C_0t)...epsilon_(m-1)(C_(m-1)t)]
            u_m(L_m t)
            [gamma_(m-1)(C_(m-1)t)...gamma_0(C_0t)].       (9)
```

The left factors are in forward order, the right factors in reverse order.
Each right factor remains in H_Q because every C_j is an integer. Their
product remains in H_Q, even if some primes in Q occur among the p_j,q_j.
No unbounded orbit is conjugated.

The common physical interval pulls back to length d/L_0. The normalized
C2 bound (8) is unchanged by that rescaling. The pulled-back interval can
contain fewer than three integers, so one must not invoke a NEW
three-integer consolidation there. Formula (9) needs no such invocation:
individual edges were already consolidated, and all identities are exact
for every real argument. Supplying the common witness set remains essential.

## Next approach and stopping boundary

The direct use of the published growing-cycle certificate is stopped at
these bins. Preserve the one-layer graph and the polynomial transport
lemma; neither is refuted by the failed budget. A stronger correlated
witness-selection argument remains possible, but is not supplied here.

The next bounded alternative is the Heisenberg dilation-fiber and two-prime
compatibility problem underlying finite-region lifting. Specify the RIGHT
coset space of polynomial maps, the exact integer-orbit notion of a dilation
root, its fiber, and the two distinct-prime conditions that could retain a
sharp left-error budget. First test the nonnormal lattice and conjugation
issues in that local lemma. Do not assume the commuting quadratic root
proof applies, and do not build a tower before that local interface exists.
This targets the recorded witness-intersection cost without claiming to
have avoided it yet.

The bounded result consists of the certificate audit (1)--(3), the
conditional transport bound (4)--(8), and exact composition (9). A failure
of the scale substitutions, domain extrapolation or ordered identity would
invalidate the corresponding conclusion. Brooklyn supplied the direction.
In source session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root`
prepared the audit; `/root/derivative_audit` inspected the source's witness
selection and quantitative losses; `/root/derivative_check` derived the
smoothness and denominator-clearing bounds. They are preparation contributors,
not independent lab reviewers. Earlier notes retain transitive attribution.
Requested lab check: the failed sufficient budget versus actual witness
cardinality distinction, and (5)--(9). No canonical lab state is changed.
