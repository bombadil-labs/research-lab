# A rooted quadratic cluster lift

This note gives a written local deduction toward Brooklyn's Chowla direction:
a common quadratic phase can be lifted from a complete compatible cluster,
exactly matching one chosen member and approximating every member with a
constant independent of the prime scale. It does not prove that the extracted
graph supplies such clusters or that a long sequence of lifts retains enough
relations. There is no new Liouville cancellation estimate here.

The model is the scalar cluster lift in Cedric Pilatte,
[arXiv:2604.26564v1, Lemma 6.7](https://arxiv.org/html/2604.26564v1#S6.SS2),
which credits Walsh's Lemmas 2.1 and 2.2. The argument below keeps both
quadratic coefficients, their integer-valued lattice and their local anchors.
It is an elementary adaptation, with no novelty claim. Existing polynomial
local comparison, extraction and CRT machinery should also be retained:
Matomaki, Radziwill, Tao, Teravainen and Ziegler,
[arXiv:2007.15644v3, Definition 3.1, Propositions 3.3-3.5 and Appendix C](https://arxiv.org/html/2007.15644v3).
The missing task is quantitative long propagation, not inventing polynomial CRT.

## Objects and statement

Work modulo constants and integer-valued polynomials, writing

```text
Q(n) = a binom(n,2) + b n,       v=(a,b) in (R/Z)^2.
T_u(a,b) = (a,b+u a),           u an integer,
D_r(a,b) = (r^2 a, r b+binom(r,2)a),   r a positive integer,
rho_(H,u)(a,b) = max(H^2 ||a||, H ||b+u a||).
```

Here `||.||` is distance to the nearest integer, and `H>0` is real.
The maps are well defined on the coefficient torus; `D_r` represents
`Q(n) -> Q(rn)`. They satisfy `D_r D_s=D_(rs)` and
`T_u D_r=D_r T_(ru)`. In particular, affine offsets must be retained.

**Claim.** Fix `P>=2`, an integer `U`, and

```text
L >= 100 P^3,           0 <= C <= L/(10^6 P^3).
```

Let a finite indexed collection have phases `v_i` and prime labels
`r_i in [P,2P]`, with at least two distinct labels. Fix one deterministic
nearest-integer convention, and put

```text
u_i = round(U/r_i),         u_ij = round(U/(r_i r_j)),
E_ij = D_(r_j) v_i - D_(r_i) v_j.
```

Assume, for **every pair of occurrences**, including equal-label pairs,

```text
rho_(L/(r_i r_j),u_ij)(E_ij) <= C.                    (1)
```

Then for any chosen occurrence `a`, with label `p=r_a`, there is a phase
`beta` such that

```text
D_p beta = v_a exactly in (R/Z)^2,
rho_(L/r_i,u_i)(D_(r_i) beta-v_i) <= 36 C   for all i. (2)
```

The number of occurrences is unrestricted. This is a conclusion from all
the supplied comparisons (1), not a way to infer missing comparisons from
the mere density of a graph. Neither RH nor GRH is needed for this lemma.

## Local metric and two-prime rigidity

For integer `d`, the triangle inequality gives

```text
rho_(H,u+d)(z) <= (1+|d|/H) rho_(H,u)(z).              (3)
```

Combining translation and dilation directly, with integer anchors `u,v`,

```text
rho_(H/r,v)(D_r z)
 <= [1+(|rv-u|+(r-1)/2)/H] rho_(H,u)(z).             (4)
```

For example, in the second coefficient write
`r(b+u a)+[r(rv-u)+binom(r,2)]a`. The bracket is an integer,
so nearest representatives give (4) without choosing an invalid torus branch.

We need the following rigidity fact. Let `p!=q` be primes in `[P,2P]`,
`H>=P^2`, `V` an integer, and `0<=B<=H/(128P^2)`. For `s=p,q`, set
`t_s=round(V/s)`. Then

```text
rho_(H/s,t_s)(D_s z) <= B for s=p,q
  implies rho_(H,V)(z) <= 6B.                        (5)
```

Here is a proof, including the branch check. Put
`A=4P^2 B/H^2`, `F=2PB/H`, and `R=max(p,q)`.
For a real representative of the top coefficient `a`, choose integers
`N_s` with `|s^2 a-N_s|<=A`. The integer
`q^2 N_p-p^2 N_q` has absolute value at most `8P^2 A<1`;
it is therefore zero. Coprimality gives `N_p=p^2 N`, `N_q=q^2 N`
for an integer `N`. Thus `a_0=a-N` has `|a_0|<=A/R^2`.

The measured second coordinate can be written

```text
s(b+V a) + [binom(s,2)+s(s t_s-V)]a.
```

The bracket is integral and has absolute value at most `s^2`.
Replacing `a` there by `a_0` shows `||s(b+V a)||<=F+A`.
For any real representative `c` of `b+V a`, choose integers `M_s`
with `|s c-M_s|<=F+A`. Since
`|q M_p-p M_q|<=4P(F+A)<1`, another coprimality argument yields
`||c||<=(F+A)/R`.

The smallness checks are explicit:
`8P^2 A<=1/4` and `4P(F+A)<=1/16+P/(8H)<=1/8`.
Consequently `H^2||a||<=4B` and
`H||b+V a||<=2B+4PB/H<=4B`, which in particular proves (5).
The case `B=0` follows by the same integer arguments.
We retain the conservative constant 6 for subsequent bookkeeping.

## Constructing the common root

Choose an occurrence `b` with prime `q!=p`. The map `D_p` is surjective
on the torus, so choose `beta_0` with `D_p beta_0=v_a`. Define
`W_0=D_q beta_0-v_b`; then `D_p W_0=E_ab`.

First construct a small preimage `W` of `E_ab`. Write `h=L/(pq)`.
Choose real representatives `a_E,c_E` of its top coefficient and its
anchored second coefficient at `u_ab`, with

```text
|a_E| <= C/h^2,            |c_E| <= C/h.
```

Define the top coefficient and the second coefficient centered at `u_b` by

```text
a_W = a_E/p^2,
c_W = c_E/p + [u_b-p u_ab-(p-1)/2] a_E/p^2,
b_W = c_W-u_b a_W.
```

Direct substitution gives `D_p(a_W,b_W)=E_ab` in the torus. Rounding
implies `|u_b-p u_ab-(p-1)/2|<=p`, so

```text
rho_(L/q,u_b)(W) <= C(1+pq/L) <= 2C.                 (6)
```

The finite kernel of `D_p` has size `p^3`. Commutation makes `D_q`
an endomorphism of this kernel. It is injective: if `D_p k=D_q k=0`,
coprimality of `p^2,q^2` first makes the top coefficient zero, and
coprimality of `p,q` then makes the second coefficient zero. Thus it is
bijective. Since `W-W_0` belongs to `ker D_p`, choose `k` in that kernel
with `D_q k=W-W_0`, and set `beta=beta_0+k`. This preserves the exact
`p`-lift and makes `D_q beta-v_b=W` satisfy (6).

For any occurrence `i`, write `r=r_i` and `W_i=D_r beta-v_i`. Then

```text
D_p W_i = E_ai,
D_q W_i = D_r W + E_bi.                             (7)
```

The first expression has norm at most `C` at scale `L/(pr)` and
anchor `u_ai`. For the second, `|r u_bi-u_b|<=(r+1)/2`.
Applying (4) to (6), with `H=L/q`, gives

```text
rho_(L/(qr),u_bi)(D_r W) <= 2C(1+rq/L) <= 4C.
```

Adding (1), the second expression in (7) has norm at most `5C`.

There is a rounding adjustment before applying rigidity. Put `H=L/r`
and `t_s=round(u_i/s)` for `s=p,q`. The anchors `t_p,u_ai` differ by
at most one, as do `t_q,u_bi`; the rounding convention need not make them
equal. Each child scale is at least `L/(4P^2)>=25P>=50`.
By (3), the first bound becomes at most `2C` and the second at most
`6C`. Now `H>=50P^2` and `6C<=H/(128P^2)`, so (5), with `B=6C`,
gives (2). This also covers repeated prime labels: only the selected
occurrence `a` has an error forced to zero.

## Necessary hypotheses and what remains

Two elementary zero-error controls delimit the statement.

- If all labels equal `p`, take phases `(0,0)` and `(0,1/p)`.
  Their pair comparison vanishes under `D_p`, but no exact root of the
  first can also lift the second. Two distinct labels are essential.
- If equal-label comparisons are omitted, take a selected `p` occurrence
  with phase zero, another `p` occurrence with phase `(0,1/q)`, and a
  `q` occurrence with phase zero, where `p!=q`. All distinct-label
  comparisons vanish, but an exact lift of the selected occurrence fails
  at the other `p` occurrence. Hence (1) must cover occurrences, not just
  distinct labels.

The metric cannot silently be moved to the global origin. For even integer
`H`, `z=(H^(-3),0)` and `u=H^3/2`, its value at anchor zero is `H^(-1)`
but its value at anchor `u` is `H/2`. Likewise, replacing the coordinates
by `(a,2b-a)` loses a genuine two-torsion class `(0,1/2)`. The construction
above works in the original binomial lattice and avoids that quotient.

For an application to physical intervals, one must establish their common
root geometry, transport the actual comparison anchors to the `u_ij`,
and compare actual interval lengths with `L/(r_i r_j)`. Formulae (3)-(4)
quantify such a transport once those data are supplied. This note does not
assume that sparse extracted edges already give every comparison (1).

The next bounded question is whether two overlapping clusters force the
required cross-comparisons with controlled anchors and error. After that,
the covering and replication argument must retain nearly all relevant
edges over a long tower. A constant-factor error per step can still become
unusable after many steps. The fixed-power packaging of MRTTZ Proposition
3.6 and its subsequent cycle argument cannot simply be invoked with
subpower primes and growing cycle lengths. Global structure, nilsequence
complexity and final arithmetic cancellation remain separate obligations,
as do the weighted RMS and twisted moment M in the preceding notes.

## Attribution and requested check

Brooklyn supplied the research direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` constructed and
synthesized the anchored lift and corrected the child-anchor rounding;
`/root/binary_transfer_audit` checked the inverse branch, rigidity and
constants; `/root/triple_obstruction` checked kernel branches, necessary
hypotheses and physical scope. They are preparation contributors, not
independent lab reviewers. The scalar mechanism remains attributed to
Pilatte/Walsh and the polynomial comparison/CRT framework to MRTTZ.

Requested lab check: verify (5), the exact kernel correction, (7), and the
rounding adjustment; then assess whether these hypotheses match the
clusters needed in a quantitative local structure theorem. Evidence here
is a written argument with contributor preparation checks. No numerical
experiment, formal proof build, independent lab validation or Chowla proof
is claimed. No canonical lab state or admission is changed.
