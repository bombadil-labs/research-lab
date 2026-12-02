# A global continuous scalar phase cannot remove the central coupling

The weight-one system in [CENTRAL-CHARACTERS](HEISENBERG-CENTRAL-CHARACTERS.md),
pinned at `842558cb84d5e97a9b9ef918e9e9fc28c4a8bf9b`, does not admit a
universal globally continuous scalar-phase realization with its required
right-factor transformation law. This already fails on a three-dimensional
subgroup of the actual polynomial group. A discontinuous chart realizes
that law, but dilation introduces explicit carry terms. These statements
identify a limitation of direct scalarization, not an obstruction to
compatible roots on a finite graph.

The group and integral-polynomial conventions are those of
[ROOTS](HEISENBERG-ROOTS.md). The proof below is a written contributor
deduction using the elementary real lift of a circle-valued map on a
simply connected space. No novelty, experiment or formal-build claim.
The result is finite algebra/topology and needs no GRH. Its proposed use
with the Liouville input retains all previously stated dependencies.

## The actual right-factor character

For a real polynomial map
f(w)=(a+alpha w,c+zeta w,f_0+d w+k w^2), put

```text
L(f)=2(d-alpha*c).
L(fg)=L(f)+L(g)+2(a_f*zeta_g-c_f*alpha_g).                (1)
```

The second identity follows by multiplying coordinates with
(x,y,z)(x',y',z')=(x+x',y+y',z+z'+xy'). In particular L is unchanged
by right multiplication by a constant, and L(D_s f)=sL(f).

Fix the SAME odd prime t used in the horizontal lift. Let K_t be the
subgroup of integral polynomial maps whose two horizontal slopes are
divisible by t. The integer-valued L gives a character

```text
chi_t(eta)=L(eta)/t modulo1,       eta in K_t.             (2)
```

Indeed the cross term in (1) is divisible by t, since the horizontal
constants are integers and the second map's horizontal slopes are in tZ.
For canonical horizontal roots, h_x^0(w)=(B_xw,E_xw,0), the actual factor
eta_e=(D_p h_y^0)^(-1) gamma_e D_q h_x^0 belongs to K_t. Direct expansion
gives L(eta_e)=W_e as an INTEGER, with
W_e=2g-r+2qE_x A-2C(b+qB_x), exactly the offset in CENTRAL-CHARACTERS.
Thus (2) is the character at issue, not a substitute chosen independently
of the edge data.

## No globally continuous scalarization

Consider the real subgroup S consisting of maps (a,bw,dw). In coordinates,

```text
(a,b,d)(a',b',d')=(a+a',b+b',d+d'+a b'),
K_t cap S={(m,tn,k):m,n,k in Z},
chi_t(m,tn,k)=2k/t mod1.                                (3)
```

There is NO continuous F:S->R/Z such that

```text
F(g eta)-F(g)=chi_t(eta) for all g in S, eta in K_t cap S. (4)
```

To prove this, S has underlying space R^3, so lift F continuously to
f:S->R. For fixed eta the difference f(g eta)-f(g) has a fixed value
modulo Z by (4). It is continuous in the connected variable g, hence
constant. Call that real constant h(eta). Composition of right actions
shows that h is a homomorphism K_t cap S -> R lifting chi_t.

Take u=(1,0,0), v=(0,t,0), z=(0,0,1). With commutator convention
[u,v]=uvu^(-1)v^(-1), coordinate multiplication gives [u,v]=z^t.
A homomorphism to R kills commutators, so t h(z)=0 and h(z)=0.
But h(z) mod1 must equal chi_t(z)=2/t, nonzero for odd t>=3.
This contradiction proves (4) impossible.

Consequently no such continuous F exists on the full real polynomial
group either: its restriction to S would contradict this result.
No dilation covariance or quantitative Lipschitz bound was assumed, so
adding those requirements cannot repair this particular construction.
The statement concerns a phase defined for ALL real representatives with
the exact transformation law. It does not prohibit a graph-specific phase,
local or discontinuous charts, or an observable taking values in a bundle.

## An explicit chart and its dilation cost

On S, a measurable chart with the required right transformation law is

```text
F_0(a,b,d)=2d/t-2a floor(b/t) modulo1.                    (5)
```

For eta=(m,tn,k), its increment under right multiplication equals
2k/t-2m floor(b/t)-2mn, which is chi_t(eta) modulo1. It is continuous
inside each strip j<b/t<j+1, but can jump across the strip boundary.

For every positive integer s, D_s(a,b,d)=(a,sb,sd), and

```text
F_0(D_s g)-sF_0(g)=-2a floor(s{b/t}) modulo1.             (6)
```

Here {u}=u-floor(u). Thus satisfying the right-factor law has not supplied
the scalar dilation law. The extra term depends on the real horizontal
constant and the actual carry. Small original left errors do not erase it.

For one label s, the carry floor(su) is constant on s half-open intervals
of u in[0,1). For a set of M distinct prime labels in[P,2P], the joint
exact carry pattern has

```text
1+sum_{s in the label set}(s-1)                           (7)
```

half-open intervals. All internal breakpoints k/s, 1<=k<s, are distinct
across different prime denominators, and each changes a component of the
pattern. The count is of order PM, not merely P. Pigeonholing into these
patterns therefore gives only a vanishing guaranteed vertex fraction as
P grows; it supplies no fixed-density graph-retention theorem. The actual
data might concentrate in fewer patterns. This is a limit of the generic
pigeonhole guarantee, not a lower bound on unavoidable losses.

The sufficient zero-carry strip 0<={b/t}<1/(2P) works for every label
s<=2P, but no positive input mass in that particular strip is supplied.
Neither this choice nor selecting one general chart pays the required
common-graph mass automatically.

## Next bounded target and scope

A viable next step must retain and control the chart-transition and
dilation-carry terms, perhaps through cancellation in actual extraction
incidences, rather than seek the globally continuous F ruled out above.
Even the explicit chart (5) is only for S; extending it to the full
polynomial data and proving the needed error/domain and graph-mass bounds
are additional obligations. No such bounds are established here.

CENTRAL-CHARACTERS' exact scalar congruence systems remain valid. This
note concerns their proposed ANALYTIC scalar-phase input, not their
algebraic decoupling or finite feasibility test. It does not assert a
failed central congruence, a dense counterexample or a failure of Chowla.
The fixed prime and original canonical horizontal roots are unchanged.
No full Heisenberg lift, nilsequence/U3 bound, quantitative RMS, full M
or Chowla proof follows.

Brooklyn supplied the research direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the
subgroup obstruction and explicit chart; `/root/derivative_check` checked
the proof and chart and corrected the simultaneous pattern count;
`/root/derivative_audit` checked the analytic interface and scope.
They are preparation contributors, not independent lab reviewers.
Original/transitive attribution remains in the linked notes. Requested
assessment: (1)--(7), especially the exact global quantifier in (4) and
the distinction between a carry-pattern count and actual graph losses.
