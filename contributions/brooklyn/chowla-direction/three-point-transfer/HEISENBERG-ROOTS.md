# Heisenberg dilation fibers and sharp two-prime compatibility

Integer dilation has exactly s^5 roots of each integer orbit in the standard
Heisenberg polynomial space. Comparisons at two coprime dilations recover
an undilated comparison with the sharper error UNCHANGED, provided the
errors are small on a sufficiently long common interval. Selecting compatible
roots across a graph remains open at this stage.

**Follow-up:** [HEISENBERG-FAMILY-LIFT.md](HEISENBERG-FAMILY-LIFT.md)
selects roots for finite families without a p^5 loss and supplies many
initial clusters. Retention between lifted clusters remains unresolved.

This begins the alternative identified in
[HEISENBERG-PATH-BUDGET.md](HEISENBERG-PATH-BUDGET.md), at
`3e1ba8a620352aa3f0dd8c52edcc355c2f0c4482`. It does not revive the stopped
direct growing-cycle certificate. These local algebraic results need no GRH.
Their use with the earlier Liouville graph would inherit its conditional
dependencies. No full lifting tower, nilsequence/U3 cancellation, quantitative
RMS, twisted moment M or Chowla is established.

The polynomial comparison framework is MRTTZ,
[arXiv:2007.15644v3, Definition 4.9, Proposition 4.10 and Appendix C](https://arxiv.org/html/2007.15644v3).
We specialize its group and integral-polynomial conventions. The small-error
rigidity mechanism of [HEISENBERG-CRT.md](HEISENBERG-CRT.md) is now sampled
on a common coarser grid. The explicit fibers, parity bookkeeping and
interval control are contributor deductions awaiting assessment, not
independent lab review or formal verification. No novelty claim is made.

## The polynomial space and two integral subgroups

Use (x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy'), Gamma=Z^3, and the standard
degree-two filtration. Let calP be the group of polynomial maps R->G under
pointwise multiplication; its coordinate degrees are at most (1,1,2).
Lambda=Poly(Z->Gamma) consists exactly of

```text
gamma(t)=(A+Bt,C+Et,F+Gt+R binom(t,2)),
A,B,C,E,F,G,R in Z.                                       (1)
```

For positive integer s, distinguish

```text
H_s=Poly((1/s)Z -> Gamma),    H_s subset Lambda,
K_s=Poly(sZ -> Gamma),        Lambda subset K_s.            (2)
```

The right-action quotient calP/Lambda has points g Lambda, formed by
right multiplication by Lambda. These are conventionally called left
cosets; the formula fixes the orientation. Two maps define the same point
exactly when g(n)Gamma=g'(n)Gamma for every integer n. This is a coset
space, not a quotient group: Lambda is generally not normal in calP.

D_s g(t)=g(st) is an automorphism of calP, inverse D_(1/s). It sends
Lambda into Lambda and induces a map of this coset space. In (1),

```text
D_s:(A,B,C,E,F,G,R)
  ->(A,sB,C,sE,F,sG+binom(s,2)R,s^2R),
D_s Lambda=H_s,                   D_(1/s) Lambda=K_s.      (3)
```

Consequently H_s has integer constants and

```text
B=sb,  E=se,  R=s^2r,  G=sg+binom(s,2)r,
b,e,r,g in Z.                                            (4)
```

For odd s this reduces to s|B,E,G and s^2|R. For even s retain the
coupling in (4); s|G alone is not the right condition.

## Explicit root fibers, including even dilations

Fix g Lambda. Every beta Lambda with D_s(beta Lambda)=g Lambda is

```text
beta_h(t)=g(t/s)h(t/s),              h in Lambda,
beta_(h1) Lambda=beta_(h2) Lambda iff h1^(-1)h2 in H_s.     (5)
```

The first assertion is equivalent to D_s beta=g h; applying D_s to the
quotient of two beta maps proves the second. Thus the fiber is indexed by
cosets hH_s inside Lambda. We count them explicitly.

Right multiplication of gamma by gamma(0)^(-1), a constant member of H_s,
removes its constants and gives (Bt,Et,(G-BC)t+R binom(t,2)). For a
normalized map, right multiplication by a normalized element of H_s gives

```text
B'=B+sb,                      E'=E+se,
R'=R+s^2r+2Bse,
G'=G+sg+binom(s,2)r+Bse.                                  (6)
```

Reduce B modulo s, then E modulo s, using the CURRENT B in cross terms.
Next reduce R modulo s^2, allowing its accompanying change to G, and
finally reduce G modulo s. These right multiplications preserve hH_s.
They yield representatives

```text
h(t)=(Bt,Et,Gt+R binom(t,2)),
0<=B,E,G<s,                       0<=R<s^2.               (7)
```

They are distinct: if h1^(-1)h2 is in H_s, the range of B,E forces
equal horizontal slopes. The quotient cross terms then vanish, and the
range of R forces equality modulo s^2, hence equality. The range of G
likewise forces equality modulo s. There are exactly s^5 representatives,
proving the fiber count for ALL positive integers s.

The fiber is a finite coset set, not a canonical additive error group.
H_s is not generally normal in Lambda. Replacing the base representative
g by g lambda relabels hH_s as lambda^(-1)hH_s. No orbit is conjugated
in (5)--(6). The root identity preserves beta(sn)Gamma=g(n)Gamma; it
does not assert correlation of beta on an enlarged interval.

## Two coprime dilations retain the sharper error exactly

Let p,q be coprime positive integers, U,V in calP, and I a real interval
containing three distinct multiples of pq. A half-open interval of length
at least 3pq suffices. Suppose, for every real t,

```text
U(pt)=epsilon_p(t)V(pt)gamma_p(t),       gamma_p in Lambda,
U(qt)=epsilon_q(t)V(qt)gamma_q(t),       gamma_q in Lambda. (8)
```

Pull back to one physical variable x: e_p(x)=epsilon_p(x/p),
eta_p(x)=gamma_p(x/p), and similarly for q. Then eta_p is in K_p,
eta_q is in K_q, and U=e_p V eta_p=e_q V eta_q. Assume each pulled-back
error has sup_I |log e|_infinity<=1/4. We claim e_p=e_q and eta_p=eta_q
identically, with the common eta in Lambda. Hence

```text
U=e_p V eta,                     eta in Lambda.           (9)
```

The p-error is retained LITERALLY, so every derivative, asymmetric,
anchored or zero-error budget on it is preserved. If H is I's length,
a scaled derivative bound for epsilon_p on I/p at scale H/p is exactly
the corresponding bound for e_p on I at scale H. Derivative bounds are
not needed for the following rigidity argument.

At x in I cap pqZ, eta_p(x),eta_q(x) lie in Gamma. Therefore

```text
V(x)^(-1)e_p(x)^(-1)e_q(x)V(x)=eta_p(x)eta_q(x)^(-1) in Gamma. (10)
```

In Lie coordinates log(x,y,z)=(x,y,z-xy/2), BCH bounds the horizontal
coordinates of log(e_p^(-1)e_q) by 1/2 and its central coordinate by
1/2+1/16<1. Conjugation preserves horizontals, so (10) makes them
integers of magnitude at most 1/2, hence zero. The relative factor is
now central and unaffected by conjugation, however large V(x) is. Its
central coordinate is an integer of magnitude less than one, also zero.
Equality at three points makes the degree-(1,1,2) polynomial maps e_p,e_q
identical everywhere. Cancellation then gives eta_p=eta_q everywhere.

Finally K_p cap K_q=Lambda. A scalar quadratic f(x)=a x^2+b x+c
integral on both pZ and qZ has c integral and 2ap^2,2aq^2 integral
by second differences. Bezout gives 2a integral. Subtracting
(2a)binom(x,2) leaves (a+b)x+c integral on both grids, so p(a+b),q(a+b)
and then a+b are integral. Thus f is integer-valued on Z. The horizontal
affine coordinates follow by linear Bezout. This proves (9), without
oddness and without bounding conjugation of a noncentral factor.

## Controls and length cost

The relative length condition cannot simply be omitted. Choose coprime
p,q>1 and integers a,b with aq-bp=1. Let

```text
V(x)=1, U(x)=(ax/p,0,0),
eta_p=U, eta_q(x)=(bx/q,0,0),
e_p=1, e_q(x)=(x/(pq),0,0).                               (11)
```

The pulled-back identities hold exactly, with eta_p in K_p and eta_q
in K_q. On I=[0,H), H<=rho pq and 0<rho<=1/4, both scaled log-C2
budgets are at most rho. Yet U is not in Lambda because a/p is not
integral. Inheriting the zero p-error would falsely force U into Lambda.
The interval may tend to infinity as p,q grow while this example persists.
It refutes omitting the length hypothesis, not the stated sufficient
constant 3 or all sharper possible thresholds.

Coprimality matters too: with both dilation labels equal to p>1,
U(x)=(x/p,0,0), V=1 gives zero errors and integral child maps, but U
is not in Lambda, regardless of interval length.

For p,q in [P,2P], H>=12P^2 is sufficient. It is affordable on length
D when P<=D^(.1). The earlier diamond comparison length is also at least
a constant times D^(.71), so this numerical length cost is affordable
there. This does not itself align future root comparisons on one physical
interval; that remains an input obligation.

## Next bounded task and scope

Construct or refute a finite-family root-selection lemma at a prescribed
small left-error tolerance. Given a cluster of dilation comparisons, can
one choose one of the s^5 root cosets so that enough members compare to
it on the SAME interval, with left errors at most 1/4 and two coprime
labels available for (9)? Track retained count, domain length and factor
order. Merely counting the fiber does not supply these comparisons.

Propagated coarse errors can exceed 1/4, which this lemma does not handle
by itself. Finite refinement at separate vertices need not retain compatible
choices across edges. Stop at a checked local selection lemma or concrete
obstruction before finite-region propagation and iteration.

A failure of the count, parity coupling, common-grid rigidity or intersection
would invalidate the corresponding claim. Brooklyn supplied the direction.
In source session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root`
prepared the note; `/root/derivative_audit` checked fibers and parity;
`/root/derivative_check` derived common-grid compatibility and its controls.
These are preparation contributors, not independent lab reviewers. Earlier
notes retain transitive attribution. Requested lab check: (3)--(11), the
right-action convention, and local compatibility versus graph-wide selection.
No canonical lab state is changed.
