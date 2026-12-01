# Exact tolerance preservation for two quadratic comparisons

This follow-up to [QUADRATIC-CLUSTERS.md](QUADRATIC-CLUSTERS.md) addresses
one obstruction to preserving relations through a lift. The earlier metric
can enlarge a sharp tolerance even when there is no rounding error. A
derivative-based quotient norm gives an exact asymmetric two-prime lemma.
The result is conditional on two supplied comparisons; it does not produce
the auxiliary comparisons or a graph with nearly all edges retained.

The scalar model is the last step of Section 8.4, using Lemma 6.1, in
Cedric Pilatte, [arXiv:2604.26564v1](https://arxiv.org/html/2604.26564v1).
That step uses one sharp comparison and a second, weaker comparison to
preserve the original tolerance. This elementary quadratic adaptation has
no novelty claim and contains no new Liouville cancellation estimate.

## A quotient norm retaining the integer-valued lattice

Continue to represent phases modulo constants by
`Q(n)=a binom(n,2)+bn`, with `v=(a,b)` in `(R/Z)^2` and
`D_s(a,b)=(s^2 a,s b+binom(s,2)a)`. For `H>0` and **real** `u`, define

```text
N_(H,u)(v) = min over integers m,n of
  max(H^2 |a-m|, H |b-n+(u-1/2)(a-m)|).              (10)
```

This is a quotient norm: subtract an integer-valued polynomial first,
then measure its quadratic coefficient and derivative at `u`. The minimum
exists because the associated invertible shear maps `Z^2` to a discrete
lattice. It is independent of the chosen representatives of `a,b`.
The derivative coordinate is **not** reduced modulo one separately; that
would change the lattice and can lose torsion information.

Translation gives

```text
N_(H,u+d)(v) <= (1+|d|/H) N_(H,u)(v),   d real.      (11)
```

For each representative after lattice subtraction, dilation multiplies
the quadratic coefficient by `s^2` and the derivative at `u/s` by `s`.
Since `D_s` maps the integer lattice into itself, this gives

```text
N_(H/s,u/s)(D_s v) <= N_(H,u)(v).                    (12)
```

Equality in (12) need not hold for arbitrary `v`, because dilation has a
kernel. The second prime below removes the wrong inverse branches.

## Asymmetric rigidity with no tolerance enlargement

**Lemma.** Let `p!=q` be primes in `[P,2P]`, with `P>=2`, and let `u`
be real. Suppose

```text
H >= P^2,        0 <= epsilon <= B <= H/(1000P^2),
N_(H/p,u/p)(D_p v) <= epsilon,
N_(H/q,u/q)(D_q v) <= B.
```

Then

```text
N_(H,u)(v) <= epsilon.                              (13)
```

Proof. Put `delta_p=epsilon`, `delta_q=B`. For `s=p,q`, choose integers
`k_s,l_s` attaining the corresponding minimum in (10). The top coordinates
satisfy

```text
|s^2 a-k_s| <= s^2 delta_s/H^2.
```

Consequently the integer `q^2 k_p-p^2 k_q` has absolute value at most

```text
p^2 q^2 (epsilon+B)/H^2 <= 32P^4 B/H^2 <= 0.032 < 1.
```

It vanishes. Coprimality yields a single integer `k` with `k_s=s^2 k`.
Write `a_0=a-k`. The measured derivative residual for the `s` comparison
is exactly

```text
s b+binom(s,2)a-l_s+(u/s-1/2)(s^2 a-k_s)
 = s[b+(u-1/2)a_0]-j_s,
j_s = l_s-binom(s,2)k,   an integer.
```

Its absolute value is at most `s delta_s/H`. Thus the integer
`q j_p-p j_q` has absolute value at most

```text
pq(epsilon+B)/H <= 8P^2 B/H <= 0.008 < 1.
```

It too vanishes, giving `j_s=s j` for one integer `j`. With `b_0=b-j`,
the **sharp** `p` comparison now says

```text
H^2 |a_0| <= epsilon,
H |b_0+(u-1/2)a_0| <= epsilon.
```

The same pair of lattice representatives therefore proves (13).
No integrality condition on `u` and no odd-prime restriction is needed.

## Why the earlier metric does not give the same conclusion

Recall `rho_(H,u)(a,b)=max(H^2||a||,H||b+ua||)` for integer `u`.
Take odd primes `p<q` in `[P,2P]`, `H>=100P^2`, `0<epsilon<=1/100`,
and

```text
a = epsilon/H^2,
b = -epsilon/H-(p-1)epsilon/(2H^2).
```

At anchor zero the top term in each child norm is `epsilon`. The bottom
term is `epsilon` for `p` and
`epsilon | -1+(q-p)/(2H) | <= epsilon` for `q`. All residues here are
small enough that these are their nearest representatives. Nevertheless,

```text
rho_(H,0)(v) = epsilon [1+(p-1)/(2H)] > epsilon.
```

Thus even two sharp child bounds do not imply the same sharp root bound
for `rho`. This does not invalidate the earlier constant-factor lemmas;
it prevents using them unchanged to assert exact tolerance preservation.

## A conditional one-edge consequence and the physical scales

Suppose `D_s beta_x=v_x`, `D_s beta_y=v_y` for a lifting prime `s`,
and put `z=D_q beta_x-D_p beta_y` for an edge labelled `p,q`.
Then `D_s z=D_q v_x-D_p v_y`. If the old edge has
`N_(h,w)(D_s z)<=epsilon` and a distinct witness prime `r` supplies

```text
N_(s h/r,s w/r)(D_r z) <= B,
epsilon <= B <= s h/(1000P^2),     s h >= P^2,
```

where `s,r` are primes in `[P,2P]`, (13) gives
`N_(s h,s w)(z)<=epsilon`. This preserves the old tolerance with the
correctly dilated comparison interval. **Producing the witness bound for
enough edges is still required.** It does not follow merely from (13).

[QUADRATIC-EDGE-LIFT.md](QUADRATIC-EDGE-LIFT.md) derives the auxiliary
comparison from an explicit transported member pair with a distinct
prime label. It preserves separate coefficient budgets at real physical
anchors. Supplying compatible roots and witnesses throughout the graph
remains a separate obligation.

The source's normalization matters. In Pilatte Section 2.5 an original
physical interval of length `ell` gives normalized positions
`x=c_x/ell` and configuration precision `h=ell/P`. During the source's
tower, normalized positions stay fixed while precision is multiplied by
the lifting prime. For quadratic phases, consistent auxiliary bookkeeping
is `c_x=kappa x`, initially `kappa=ell`, with both `kappa` and `ell`
multiplied by `s` at a lift. These auxiliary longer intervals do not by
themselves carry new multiplicative-function correlations.

For occurrence labels `r,t`, the comparison `D_t v_x-D_r v_y` is based
near `c_x/t` and `c_y/r`. The preceding cluster note's root length is
`L` comparable to `P ell=P^2 h`; its pair length `L/(rt)` is comparable
to `h`. These are different parameters, despite reused letters in sources.

Two geometric issues remain. A source cluster of diameter `C` allows
root spread of order `C P kappa`, hence `C L` when `kappa=ell`. Transport
to one root by (11) can cost `1+O(C)`, so it is not automatically a
constant independent of the growing diameter. Also, source replication
along fixed labels `p,q` moves a root approximately from `U_A` to
`U_B=(p/q)U_A`; their additive distance can be much larger than `L`.
Its phase comparison is `D_q beta_A-D_p beta_B` near `U_A/q` and
`U_B/p`, not the unscaled difference of roots in the overlap lemma.

Next establish a target-cluster closure/selection estimate with those
scaled anchors and a tolerable dependence on diameter, or exhibit a
configuration refuting the required bound. The covering and replication
counts, near-all edge retention and long propagation remain unproved.
This norm change is not a completed replacement of the source's local
structure theorem. Global structure, nilsequence complexity and the
arithmetic estimates T and M also remain separate obligations.

Follow-up: [QUADRATIC-PATTERNS.md](QUADRATIC-PATTERNS.md) handles one
supplied parallelogram using top-coefficient budget `C` and derivative
budget `C^2`, with output parameter `12C` and an explicit smallness
condition. Selecting enough such patterns and retaining edges remain open.

## Attribution and requested check

Brooklyn supplied the Chowla direction. In session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed (10),
derived the common lattice representatives and synthesized this note;
`/root/binary_transfer_audit` checked (13) and supplied the counterexample
for `rho`; `/root/triple_obstruction` audited source normalization and
identified the growing-diameter and replication geometry gaps. These are
preparation contributors, not independent lab reviewers. The scalar source
mechanism remains attributed to Pilatte and the works credited there.

Requested lab check: verify the two integer bounds, the preserved lattice,
the counterexample and the conditional edge implication, then assess the
remaining geometric closure requirement. Evidence is a written deduction
with contributor preparation checks, without numerical experiments or a
formal build. No admission, canonical lab record or Chowla proof is claimed.
