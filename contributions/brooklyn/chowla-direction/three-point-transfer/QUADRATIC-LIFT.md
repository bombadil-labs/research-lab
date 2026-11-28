# A common root for graded physical clusters

This note supplies the common-root lift for the actual graded relation in
[QUADRATIC-PATTERNS.md](QUADRATIC-PATTERNS.md), used by the covering and
replication notes. It preserves the sharp separate coefficient budgets.
The earlier canonical-anchor `rho` lift in
[QUADRATIC-CLUSTERS.md](QUADRATIC-CLUSTERS.md) remains a separate result.
This is a written local deduction, not a local structure theorem or a
Liouville cancellation estimate.

The scalar model is Cedric Pilatte,
[arXiv:2604.26564v1, Lemma 6.7](https://arxiv.org/html/2604.26564v1#S6.SS2),
which credits Walsh's Lemmas 2.1 and 2.2. The full polynomial comparison
and CRT framework is already present in Matomaki, Radziwill, Tao,
Teravainen and Ziegler,
[arXiv:2007.15644v3, Definition 3.1, Propositions 3.3-3.5 and Appendix C](https://arxiv.org/html/2007.15644v3).
This is an elementary adaptation with no novelty claim.

## Definitions and claim

Work modulo constants and integer-valued polynomials, with
`Q(n)=a binom(n,2)+bn`, `v=(a,b)` in `(R/Z)^2`, and
`D_s(a,b)=(s^2 a,s b+binom(s,2)a)`. For real `u`, write
`v in Box_(H,u)(A,B)` if one pair of integers `m,n` satisfies

```text
H^2 |a-m| <= A,
H |b-n+(u-1/2)(a-m)| <= B.
```

Put `Grade_(H,u)(C)=Box_(H,u)(C,C^2)`. Let each point `x` have physical
center `c_x` and phase `v_x`, and let `ell=P h`. The ordered relation
`R_C(r,s;x,y)` means

```text
|r c_x-s c_y| <= C P ell,
D_s v_x-D_r v_y in Grade_(h,c_x/s)(C).                (1)
```

**Graded lift.** Assume `P>=2`, `C>=1`, `h>=P^2` and
`C^2<=h/(1000P^2)`. Let `S` be a finite collection of occurrences `(i,r)`
with prime labels in `[P,2P]`, at least two distinct labels, and (1) for
every ordered pair of occurrences, including equal-label pairs. Choose
`(a,p)` in `S` and put `U=p c_a`, `H=p h`. There is a unique phase `beta`
with

```text
D_p beta = v_a,
D_r beta-v_i in Box_(H,U/r)(C,C^2) for every (i,r).   (2)
```

It also satisfies

```text
D_r beta-v_i in Box_(H,c_i)(C,2C^2).                 (3)
```

Here `H` is the member-error comparison length, comparable to `ell`.
The lifted physical interval has center `U` and length `p ell=P H`;
that is a different scale. The lemma supplies phase comparisons, not
Liouville correlation on this longer interval. No separation assumption
on the centers, or RH/GRH assumption, is needed.

## Componentwise asymmetric inversion

For distinct primes `p,q`, suppose

```text
D_p z in Box_(H/p,u/p)(A_p,B_p),
D_q z in Box_(H/q,u/q)(A_q,B_q),
p^2 q^2 (A_p+A_q)/H^2 < 1,
pq (B_p+B_q)/H < 1.                                 (4)
```

Then `z in Box_(H,u)(min(A_p,A_q),min(B_p,B_q))`. To see this, choose
integer corrections `(k_t,l_t)` for each child, `t=p,q`. The first
integer discrepancy `q^2 k_p-p^2 k_q` is bounded by the first strict
bound in (4), so vanishes. Thus `k_t=t^2 k` for an integer `k`.
Writing `a_0=a-k` and `j_t=l_t-binom(t,2)k`, the derivative residual is
`t[b+(u-1/2)a_0]-j_t`. The second integer discrepancy `q j_p-p j_q`
is bounded by the second strict bound in (4), so also vanishes.
Hence `j_t=t j` for an integer `j`. The common representative
`(a-k,b-j)` now satisfies both original budgets, proving the claim.
Replacing these budgets by a scalar maximum would lose the sharp top
coefficient bound in (2).

## Constructing the common root

Choose `(b,q)` in `S` with `q!=p`. Put
`E_ab=D_q v_a-D_p v_b` and `t=c_a/q`. Choose one real representative
`(a_E,b_E)` of `E_ab` after its witnessing integer-lattice subtraction,
and set `d_E=b_E+(t-1/2)a_E`. Then

```text
|a_E| <= C/h^2,            |d_E| <= C^2/h.
a_W = a_E/p^2,
d_W = d_E/p,
b_W = d_W-(U/q-1/2)a_W.
```

For `W=(a_W,b_W)`, direct substitution gives `D_p W=(a_E,b_E)` as
real vectors, and `W in Box_(H,U/q)(C,C^2)`. In particular the
derivative was not independently reduced modulo one.

Choose any `beta_0` with `D_p beta_0=v_a`. The map `D_p` is surjective
on the torus and its kernel is finite, of size `p^3`. Commutation makes
`D_q` an endomorphism of this kernel. It is injective: the common kernel
of `D_p,D_q` is zero by coprimality, first of `p^2,q^2` in the top
coefficient, then of `p,q` in the bottom coefficient. It is therefore
bijective. Since `W-(D_q beta_0-v_b)` lies in `ker D_p`, correct
`beta_0` within that kernel to obtain `beta` with `D_q beta-v_b=W`,
while keeping `D_p beta=v_a`.

For `(i,r)` in `S`, put `W_i=D_r beta-v_i` and
`E_ji=D_r v_j-D_(r_j) v_i`, where `r_j` is the label of occurrence `j`.
Then

```text
D_p W_i = E_ai,
D_q W_i = D_r W+E_bi.                                (5)
```

At `(H/p,U/(pr))=(h,c_a/r)`, the first comparison has sharp budgets
`(C,C^2)` by (1). For the second comparison use `(H/q,U/(rq))`.
Dilation puts `D_r W` at length `H/r` and anchor `U/(qr)`, with
budgets `(C,C^2)`; resizing by `r/q<=2` gives `(4C,2C^2)`.
The other term `E_bi` initially has budgets `(C,C^2)` at `(h,c_b/r)`.
By the positional relation between `(a,p)` and `(b,q)`,

```text
|c_b/r-U/(rq)| = |q c_b-U|/(rq) <= C h.
```

This anchor shift increases its derivative budget by at most `C^2`.
Resizing by `p/q<=2` then gives `(4C,4C^2)`. Summing the two
representatives gives the loose budgets `(8C,6C^2)` for `D_q W_i`.

Apply (4) with root anchor `u=U/r`. Its two strict bounds are

```text
9p^2 q^2 C/H^2 = 9q^2 C/h^2
  <= 36P^2 C/h^2 <= 36/(1000h) < 1,
7pq C^2/H = 7q C^2/h <= 14P C^2/h
  <= 14/(1000P) < 1.
```

Here `C>=1` and `C^2<=h/(1000P^2)` were used. The sharp comparison
therefore supplies (2) with no enlargement of either coordinate budget.
The positional part of (1) also gives

```text
|U/r-c_i|/H <= C P^2/(rp) <= C.
```

Transporting the same representative adds at most `C^2` to its weighted
derivative, proving (3). No anchor rounding is used. Repeated labels
cause no difficulty because all occurrence-pair comparisons are supplied;
only the chosen occurrence is required to lift exactly.

## Uniqueness, controls and scope

If `beta,beta'` both satisfy (2), let `Delta=beta-beta'` and
`z=D_q Delta`. Then `z in ker D_p`, and subtracting the two `q` errors
puts it in `Box_(H,U/q)(2C,2C^2)`. Its top coefficient is `p^2`-torsion.
Since `2C/H^2<1/p^2`, the representative selected by this box must have
top coefficient zero. Its remaining coefficient is then `p`-torsion;
the bound `2C^2/H<1/p` forces it to vanish too. Thus `D_q Delta=0`.
Together with `D_p Delta=0`, coprimality gives `Delta=0`.
Both strict inequalities follow from the stated smallness hypothesis.

The zero-error controls in QUADRATIC-CLUSTERS.md still show why two
distinct labels and comparisons between equal-label occurrences cannot
be dropped. They can be placed at identical centers here, so geometry
does not repair those failures. A possible falsifier of this claim would
be a complete cluster satisfying the displayed hypotheses for which no
root meets (2), or two such roots; the coupled branch construction and
kernel argument address these alternatives. This bounded investigation
stops at the written lift and its contributor checks.

This supplies the lift for the same graded relation used in
[QUADRATIC-COVERING.md](QUADRATIC-COVERING.md). When applying it to an
expanded cluster, its actual parameter must satisfy the smallness bound;
the original cluster's bound does not automatically suffice.
[QUADRATIC-INITIAL-CLUSTERS.md](QUADRATIC-INITIAL-CLUSTERS.md) now supplies
initial clusters under explicit graph hypotheses. Simultaneous
exceptional-edge estimates remain before a local structure theorem.
Near-all retention, long propagation,
global structure, full nilsequence control, weighted RMS centering and
the full twisted moment M remain unproved.

## Attribution and requested check

Brooklyn supplied the research direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` constructed and
synthesized this graded lift; `/root/binary_transfer_audit` checked the
small inverse branch, componentwise inversion and constants;
`/root/triple_obstruction` checked physical scales, repeated labels and
uniqueness. They are preparation contributors, not independent lab
reviewers. The scalar mechanism remains attributed to Pilatte/Walsh
and polynomial comparison/CRT to MRTTZ.

Requested lab check: verify (4), the kernel correction, both budgets in
(5), transport to (3), and uniqueness at real anchors. Evidence is a
written argument with contributor preparation checks, not a numerical
experiment, formal build, independent lab validation or Chowla proof.
No canonical lab state or admission is changed.
