# Sharp edge preservation from a replicated witness

This note supplies the local phase comparison left open by
[QUADRATIC-EXCEPTIONS.md](QUADRATIC-EXCEPTIONS.md). If two roots are exact
at the same lifting prime and a distinct prime supplies an appropriate
transported member pair, the old edge's separate coefficient budgets
are preserved exactly. The proof derives the auxiliary comparison at
the actual physical anchor; it does not assume that comparison outright.

The scalar model is the final paragraph of Cedric Pilatte,
[arXiv:2604.26564v1, Section 8.4](https://arxiv.org/html/2604.26564v1#S8.SS4).
We use the full integer-valued polynomial lattice and componentwise
asymmetric inversion from [QUADRATIC-LIFT.md](QUADRATIC-LIFT.md).
This elementary adaptation makes no novelty claim. It is conditional
on the specified roots and witness, not a theorem selecting compatible
roots and witnesses for an entire graph.

## Definitions and statement

Represent a quadratic phase modulo constants and integer-valued
polynomials by `v=(a,b) in (R/Z)^2`, corresponding to
`a binom(n,2)+bn`. Write
`D_s(a,b)=(s^2 a,s b+binom(s,2)a)`.
For real `u`, membership in `Box_(H,u)(A,D)` means that one pair of
integers `m,n` satisfies

```text
H^2 |a-m|<=A,
H |b-n+(u-1/2)(a-m)|<=D.
```

Use the physical relation `R_C` from QUADRATIC-PATTERNS.md, with
comparison length `h`, interval length `ell=P h`, and real centers `c_i`.
Thus its phase condition is `Box_(h,c_i/s)(C,C^2)` for a comparison
`D_s v_i-D_r v_j`, and its geometry is `|r c_i-s c_j|<=C P^2 h`.

Let `p,q,r,t` be primes in `[P,2P]`, with `r!=t`, and assume

```text
P>=2,       h>=P^2,       B>=2,
B^2<=h/(1000P^2),        H=t h.
```

Suppose roots `beta_x,beta_y` and a base edge satisfy

```text
D_t beta_x=v_x,          D_t beta_y=v_y,
|p c_x-q c_y|<=P^2 h/10,
E_xy=D_q v_x-D_p v_y in Box_(h,c_x/q)(A_0,D_0),
0<=A_0<=2,               0<=D_0<=4.                  (1)
```

Suppose a supplied member pair `a,b`, with the common label `r`, obeys

```text
R_2(p,q;a,b),
|t c_x-r c_a|<=B P^2 h,
e_a=D_r beta_x-v_a in Box_(H,t c_x/r)(B,B^2),
e_b=D_r beta_y-v_b in Box_(H,t c_y/r)(B,B^2).         (2)
```

Then the lifted edge has exactly the old phase budgets:

```text
D_q beta_x-D_p beta_y in Box_(t h,t c_x/q)(A_0,D_0). (3)
```

No separation hypothesis on the centers and no RH/GRH assumption are
needed. The only required distinctness of the prime labels is `r!=t`.
In particular `p,q` may coincide with each other or with either of them.

## Computing the auxiliary comparison

Put `W=D_q beta_x-D_p beta_y` and `E_ab=D_q v_a-D_p v_b`.
Commutation of the dilation maps gives

```text
D_t W=E_xy,
D_r W=D_q e_a-D_p e_b+E_ab.                          (4)
```

Measure the second expression at length `H/r` and anchor
`u_r=t c_x/(qr)`. Dilation sends a representative at `(L,u)` to one at
`(L/s,u/s)` with the same weighted budgets. Resizing a length by a
factor `k` multiplies the top budget by `k^2` and the derivative budget
by `k`. Moving the anchor by `d` adds at most `|d|/L` times the top
budget to the derivative budget. All operations retain one lattice
representative; no derivative coordinate is reduced separately.

For `D_q e_a`, the natural length is `H/q` and the anchor already is
`u_r`. Resizing by `q/r<=2` gives budgets `(4B,2B^2)`.

For `D_p e_b`, the natural anchor is `t c_y/(rp)` and length `H/p`.
The relative displacement to `u_r` satisfies

```text
|t c_y/(rp)-t c_x/(rq)|/(H/p)
 = |p c_x-q c_y|/(rq h) <= 1/10.
```

Transport followed by resizing by `p/r<=2` therefore gives budgets
`(4B,2B^2+B/5)`.

The witness comparison `E_ab` has budgets `(2,4)` at `(h,c_a/q)`.
Its displacement to `u_r` is

```text
|c_a/q-t c_x/(qr)| = |r c_a-t c_x|/(qr) <= B h.
```

After transport its budgets are `(2,4+2B)`. Resizing by `t/r<=2`
gives `(8,8+4B)`. Summing the three representatives in (4), including
the minus sign on the second term, yields

```text
D_r W in Box_(H/r,t c_x/(qr))
             (8B+8, 4B^2+21B/5+8)
       subset Box_(H/r,t c_x/(qr))(16B,20B^2).        (5)
```

The last inclusion follows from `B>=2`. Only the source member's
positional bound in (2) was needed: the target-member term was moved
using the sharp base-edge geometry in (1).

## Retaining the sharp budgets

Apply componentwise asymmetric inversion with primes `t,r`, root length
`H=t h` and anchor `u=t c_x/q`. The `t` comparison is (1), with budgets
`(A_0,D_0)`, and the `r` comparison is (5). The integer compatibility
conditions are satisfied because

```text
t^2 r^2 (A_0+16B)/H^2
 = r^2(A_0+16B)/h^2
 <= 72P^2 B/h^2 <= 72/(1000h) < 1,
tr(D_0+20B^2)/H
 = r(D_0+20B^2)/h
 <= 48P B^2/h <= 48/(1000P) < 1.                    (6)
```

Here `B>=2`, `A_0<=2`, `D_0<=4` and the smallness hypothesis were used.
The top and bottom integer discrepancies therefore vanish. Both child
comparisons select the same integer-lattice representative of `W`, which
satisfies the smaller budgets in each coordinate. These are exactly
`(A_0,D_0)`, proving (3), including when either sharp budget is zero.

In a lifted configuration the physical centers are `c_i'=t c_i`,
the interval length is `ell'=t ell`, and the comparison length is
`h'=t h`. Thus the anchor and length in (3) are precisely
`(h',c_x'/q)`. The normalized positions `c_i/ell` do not change.
Also `|p c_x'-q c_y'|<=P^2 h'/10`, so the sharp positional condition
is preserved. For `(A_0,D_0)=(1,1)` this preserves the original `R_1`
edge, and for `(2,4)` it preserves the symmetrized `R_2` edge.
The member-error length `t h` is not the physical interval length
`t ell`; no Liouville correlation on that longer interval is asserted.

## Control and remaining compatibility problem

The distinct witness label is essential. If one allowed `r=t`, choose
distinct primes `p,t` in the permitted range, put all centers and all
input phases equal to zero, and take
`beta_x=0`, `beta_y=(0,1/t)`. Both exact `t`-root conditions hold, and
with `r=t` both member errors vanish. Every input comparison in (1)-(2)
can have zero error. Nevertheless `W=(0,-p/t)` is nonzero, contradicting
(3) with `(A_0,D_0)=(0,0)`. Choose `h` sufficiently large to meet the
other hypotheses. This is a failure control for the omitted distinctness
condition, not a counterexample to the stated lemma.

The existing replication lemma supplies paired source/target occurrences.
It does not alone show that roots chosen separately at all vertices have
the member-error bounds in (2) for those particular occurrences.
Finite propagation and regular unions must make those root choices
compatible while retaining two labels and satisfying the enlarged
smallness conditions. [QUADRATIC-REGION-LIFT.md](QUADRATIC-REGION-LIFT.md)
now does this on a finite reachable region using common terminal unions.
It preserves internal retained edges with fixed roots, but leaves
quantitative depth, boundary and iteration losses to be assessed.

A counterexample satisfying all displayed assumptions but violating (3)
would refute this implication. The bounded investigation stops at this
written local argument and its contributor checks. Long towers, global
structure, full nilsequence control, weighted RMS centering and the full
twisted moment M remain separate unproved obligations. No new arithmetic
cancellation estimate is obtained.

## Attribution and requested check

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` constructed the
anchored witness comparison and synthesized the proof;
`/root/binary_transfer_audit` checked the dilation, shear and integer
budgets; `/root/triple_obstruction` checked the physical interpretation,
distinct-prime control and scope. They are preparation contributors,
not independent lab reviewers. The scalar mechanism remains attributed
to Pilatte and the works credited there.

Requested lab check: verify (4)-(6), the actual lifted anchor and the
zero-error control. Evidence is a written deduction with contributor
checks, not a numerical experiment, formal build or independent lab
validation. No canonical lab state, admission or Chowla proof is claimed.
