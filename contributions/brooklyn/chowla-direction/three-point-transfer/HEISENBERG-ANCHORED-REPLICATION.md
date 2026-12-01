# Anchored replication with separate fine and coarse errors

A single replication step can retain a finer outgoing comparison from
the designated target while using coarser comparisons between other
members. At least nineteen twentieths of the transported family survive
under the displayed pattern bounds. Sharp transport geometry also improves
the designated-star failure count. The new star error includes a transport
term, however: exact controls rule out unchanged-star propagation and a
geometry-independent transport bound for the proposed local input class.

This tests the repair proposed in
[HEISENBERG-LIFT-OR-RESTRICT.md](HEISENBERG-LIFT-OR-RESTRICT.md), at
`2f413083a227bf4e68320ecea7e1f4c9482c75ec`. It uses the ordered identities
and common-grid rigidity of [REPLICATION](HEISENBERG-REPLICATION.md),
[ROOTS](HEISENBERG-ROOTS.md) and [FAMILY-LIFT](HEISENBERG-FAMILY-LIFT.md).
The pattern-selection strategy retains their Pilatte/Walsh attribution;
the polynomial comparison framework remains MRTTZ,
[arXiv:2007.15644v3, Definition 4.9 and Appendix C](https://arxiv.org/html/2007.15644v3).
These are contributor dependencies, not independently re-proved source
theorems. No novelty claim is made.

**Follow-up:** [DOMAIN-SELECTION](HEISENBERG-DOMAIN-SELECTION.md) now
tests the actual extraction intervals. It gives conditional gated error
bounds, a fixed-geometry obstruction to prescribed-anchor retention,
and a free-anchor cell count. Joint incidence remains an additional input.

Evidence is written contributor mathematics awaiting lab assessment,
including explicit abstract polynomial controls. It is not an experiment,
compiled formal proof or independent validation. None of the controls is
claimed to be a correlated Liouville-source graph.

## Inputs: a fine outgoing star and coarse complete pairs

Use a finite normalized 1-separated set A, N=|A|, centers c_x=d x,
d=P ell, M prime labels in [P,2P], P>=2, and fixed Heisenberg polynomial
maps g_x. Write R(C,e)(r,s;x,y) for exactly

```text
|r c_x-s c_y|<=CPd,
D_s g_x=E D_r g_y gamma,                    gamma in Lambda,
||log E||_(ell,[c_x/s,c_x/s+ell))<=e.                     (1)
```

Define T_rho(p,q;x,y) by the SHARP geometry |p x-q y|<=P/10 and the
analytic comparison in (1) with error at most rho. This is the full
sharp-comparability relation, not a restriction to a supplied graph.
All identities hold at every real argument, and log-C2 uses derivatives
through order two with the indicated physical norm scale.

Let S be a complete R(C,e_c) cluster, C>=1, of size n>4C+2, containing
(x,t). In addition, every (u,r) in S has an OUTGOING designated comparison
R(C,s)(t,r;x,u), with 0<=s,rho<=e_c. This fine star need not assert the
same bound in the reverse direction. Supply, for each (u,r), an actual
T_rho transport (u,v,p,q) under the SAME p,q. Let y be the image of x.

Use the usual coarse REPLICATION constants

```text
b_c=20C^2 e_c,             f_c=3b_c+12b_c^2,
D=6C,                     a_c=k(D)f_c,
b_2=8D^2 a_c,             nu_c=2b_2+4b_2^2,
k(D)=1+D+D^2/2.                                         (2)
```

Require ell>=12P^2 and b_c,b_2<=1/16. These coarse smallness conditions
are retained; the new statement does not eliminate them. Define

```text
A_s=5s,                    B_rho=8C^2 rho,
F_C(s,rho)=A_s+2B_rho+4B_rho^2+8A_s B_rho
         =5s+16C^2rho+256C^4rho^2+320C^2s rho.            (3)
```

Since A_s,B_rho<=b_c, we have F_C(s,rho)<=f_c<1/4.

## Sharp two-path calculation with mixed errors

Consider two parallelograms as in REPLICATION(7), with distinct outer
prime labels p_1,p_2. Their two transport comparisons have SHARP geometry
and error rho; their source-pair comparison has geometry C and error s.
Denote the corresponding left factors e_i,e'_i,f_i. For
U=D_s' g_y,V=D_r' g_(y'), the ordered identity is

```text
D_(p_i)U=[(D_(s')e_i)^(-1)(D_(q_i)f_i)(D_(r')e'_i)]
          D_(p_i)V
          [(D_(r')alpha'_i)(D_(q_i)beta_i)(D_(s')alpha_i)^(-1)]. (4)
```

Here r',s' are the source-pair labels; the symbol s in (3) is an error
budget. Right factors stay integral in the displayed order. On the target
interval I=[c_y/s',c_y/s'+ell), pull (4) back by p_i. The three normalized
starting offsets and scale ratios, in their respective old intervals, are

| Factor | Absolute starting offset | Scale ratio | Safe log-C2 bound |
| --- | --- | --- | --- |
| e_i(s'z/p_i)^(-1) | <=1/10 | <=2 | 5rho |
| f_i(q_i z/p_i) | <=1/10 | <=2 | 5s |
| e'_i(r'z/p_i) | <=C+1/5 | <=2 | 8C^2rho |

The first two offsets use the original sharp transport. For the third,
the numerator identity from REPLICATION is

```text
r'q_i c_y-s'p_i c_(x'_i)
 =r'(q_i c_y-p_i c_(x_i))
   +p_i(r' c_(x_i)-s' c_(x'_i)).                         (5)
```

Dividing by s'p_i q_i ell gives C+1/5. The last factor's argument lies
in [-C-1/5,C+11/5], at distance at most C+6/5 from its old unit interval.
Quadratic Taylor extension bounds its value by
(C^2/2+11C/5+73/25)rho, first scaled derivative by (2C+22/5)rho,
and second by 4rho. Each is <=8C^2rho for C>=1. The other two factors
have distance at most 11/10, and their first/second derivative costs
are <=21/5 and4, so5 is safe.

Bound the two transport factors by B_rho and the middle factor by A_s.
The step-two BCH bound is their sum plus four times the sum of pairwise
products, giving exactly (3). The common interval contains three multiples
of p_1p_2, so ROOTS retains either pulled-back error literally and yields
the target relation R(6C,F_C(s,rho)). Positional geometry is in fact
at most (2C+2/5)Pd, by the two sharp transports and source bound C.
The coarser label6C is kept for compatibility with REPLICATION.

The fine bound (3) is independent of e_c. That observation concerns the
star calculation, not the coarse completeness and root-existence tests.

## Fine failures, selection and the target root

Let Q be any outer graph whose edges satisfy T_rho. For fixed t, define
N_f(e;t), e=(x,y,p,q), to count triples (u,v,r) with

```text
T_rho(p,q;u,v),       R(C,s)(t,r;x,u),
NOT R(6C,F_C(s,rho))(t,r;y,v).                           (6)
```

Internal transports and comparisons use the FULL indicated relations
on A and the prime labels; they are not required to belong to Q.
Then

```text
sum_(e in Q) N_f(e;t) <=(6C+1)NM^2.                     (7)
```

For a fixed failed target tuple (y,v,r), two different possible outer
primes p would give (4) and contradict its failure. At most one p is
therefore possible. One witness already implies
|t y-r v|<=(2C+2/5)P<=3CP, giving at most6C+1 positions v for fixed
y,r. After choosing q, sharp transport geometry permits at most one
source x and at most one u. Count N choices of y, M each of r,q, and
at most6C+1 choices of v to prove (7). This is a counting contradiction;
it does not assert that every individual edge has two outer witnesses.

Let N_2,c be the original coarse count REPLICATION(12), with input
(C,e_c) and failed target relation R(6C,f_c), retaining full comparability.
Assume for the specific transported family

```text
N_f(e;t)<=n/100,        N_2,c(x,p,q;t)<=n^2/100.          (8)
```

Then there is a target family S' containing (y,t), with actual preimages
in S and the same p,q transports, such that

```text
|S'|>=19n/20,
S' is complete R(12C,nu_c),
R(6C,F_C(s,rho))(t,r;y,v) for EVERY (v,r) in S'.          (9)
```

To prove this, form the usual coarse adjacency on all n transported
triples: both target orientations must satisfy R(6C,a_c), with loops
included. Every missing ordered adjacency injects into N_2,c. Because
F_C<=f_c, any fine outgoing star relation gives both coarse orientations
by reversal. Hence at most n/100 neighbors of the designated image
are missing, using N_f, without an additional coarse N_1 assumption.

The vertices with at least3n/4 coarse neighbors exclude fewer than n/25
members, and include the designated image. Two such vertices have at
least n/2 common neighbors among the ORIGINAL transported triples.
Since n/2>2C+1, two of those neighbors have distinct labels. The usual
two-path closure proves complete R(12C,nu_c) on this high-degree set.
Now discard the at most n/100 members failing the direct fine star.
At least19n/20 remain. The designated image is not discarded because
its self-comparison is the identity. Removing those members does not
undo the already established coarse comparisons; the common neighbors
need not lie in the final S'. This proves (9).

The coarse aggregate N_2 bound remains 1053C^5NM^3. Thus at thresholds
eta M/100 and (eta M)^2/100, the outer-edge failure proportion in a
graph of density delta is at most

```text
[100(6C+1)/eta+105300C^5/eta^2]/(delta M).                (10)
```

This does not count missing transports or provide a fine source star
for a family that lacks one.

If additionally ell>=48P^2 and k(12C)nu_c<=1/16, choose the canonical
parent J'=[t c_y,t c_y+Pd). The coarse family supplies the other links
needed by FAMILY-LIFT. Use (9)'s fine designated relations as the FIRST
anchor comparisons. Their pullbacks to J'/(tr) start exactly at c_y/r
and have scale ratio P^2/(tr)<=1. The resulting root beta, exact at (y,t),
therefore has member errors at most F_C(s,rho) on J'/r, retained literally.
This is a root for this particular family; coherence with different
families still needs its own hypotheses.

## Control: a transport floor even with many exact source members

Choose distinct primes p,q in [P,2P], and n>=8 other prime labels in a
set calR, including t. Let X>=8P^2, and put

```text
u_r=tX/r,      v_r=(p/q)u_r                 (r in calR).
```

All2n positions are distinct and 1-separated. Within either family,
the separation is at least X/(8P). A cross-collision would require
qs=pr for r,s in calR, impossible since p,q are excluded; the smallest
nonzero cross difference is at least X/(8P^2). Both clusters have exact
root-coordinate geometry: r u_r=tX and r v_r=ptX/q. Every transport
p u_r=q v_r is geometrically exact.

Set all source polynomial maps to the identity, set g_(v_t)=(0,0,rho),
and set g_(v_r)=(0,0,-rho) for r!=t, with 0<rho<1/4. These are constant
central maps. The source has complete pair and star error ZERO. Every
forward and reverse transport has error at most rho. Nevertheless each
target designated comparison to a nonanchor has unavoidable error at
least2rho: at an integer argument, its residual belongs to the coset
(0,0,2rho)Gamma. Any nonzero integral horizontal coordinate has log norm
at least one; otherwise the central coordinate differs from2rho by an
integer, whose minimum absolute value is2rho.

The same lower bound holds for a root exact at (v_t,t). Evaluate a member
comparison at a point tn in J'/r, with rtn in J'. Exactness makes the
root term equal to g_(v_t) times an integral group value there. Thus its
left residual is again in (0,0,2rho)Gamma. The usual long-parent condition
ensures such a multiple of tr exists in J'.

With C=1 and a sufficiently small positive coarse e_c>=rho, this example
meets the coarse smallness tests. Its standard coarse pattern counts
vanish: every allowed geometry has a constant comparison of norm<=2rho,
whereas f_c>=60rho. Keeping the designated image and any other image
still cannot retain the zero source-star budget, or even a bound rho.
This refutes that proposed unchanged-star conclusion, not (3)--(9),
which correctly pay a transport term. It does not have to meet the new
fine failure bound for a falsely smaller target tolerance.

## Control: quadratic transport cost from the anchor displacement

The C^2rho dependence is not solely an artifact of the upper bound.
Here is a TWO-MEMBER local control, not a full large-family replication
counterexample. Choose integer P with four distinct primes p,q,t,r in
[P,2P], integer C>=1, integer H>=48, and

```text
ell=qrH,    d=Pell,    X integer >=4(C+1)P^2,
x=X,       a=(tX-CP)/r,       y=pX/q,       b=pa/q.
```

These four normalized positions are 1-separated: their coefficients of
X are distinct prime-product ratios with common denominator qr, and
their offset differences have numerators at most2CP^2. The chosen X
dominates those offsets. Source geometry has
t c_x-r c_a=CPd; both transports are exact geometrically.

Take g_x=g_a=g_y=1, and define the central quadratic target map

```text
g_b(w)=(0,0,-(rho/2)((w/p-c_a/q)/ell)^2).                (11)
```

The anchor transport is exact. The other supplied left transport error
is (0,0,(rho/2)((z-c_a/q)/ell)^2), with log-C2 norm exactly rho on
[c_a/q,c_a/q+ell). Source star error is zero. At the integer target
left endpoint z_0=c_y/r=pPHX, the required target-star residual is

```text
(rho/2)[CP^2/(qr)]^2,
rho C^2/32 <= residual <= rho C^2/2.                     (12)
```

For rho C^2<=1/4 this lies below1/2. No integral right factor can lower
the log norm there below rho C^2/32, by the same central-coset argument.
Taking C large and rho small with rho C^2<=1/4 rules out a universal
geometry-independent O(rho) bound for this local input class. The source
star is exact and geometry of the transports is exact; the growth comes
from evaluating the quadratic transport error away from its old anchor.
No coarse pattern-density assumptions or Liouville correlations are
asserted for this two-member control.

## What this does and does not repair

Fine outgoing stars need not be replaced by the coarse complete-pair
error nu_c after selection. The sharper formula (3) has leading source
term5s rather than a C^2s term, and (7) improves its failure count.
But rho and the geometry-dependent transport cost remain, and the
coarse pair conditions needed for completion and root existence remain.
The controls explain why simply declaring the star budget unchanged,
or dropping its displacement-dependent term, would be false.

There is also a covering gap. COVERING's greedy cluster K supplies
complete coarse comparisons and cardinality domination. It does not
automatically supply a fine designated-star comparison from an arbitrary
occurrence to EVERY member of K. Replacing the original source by K in
(9) needs this extra input. Terminal first-anchor retention alone does
not establish it. Thus this lemma does not repair the stopped coupled
tolerance/depth prescription or supply a new tower.

The next bounded investigation should target the actual missing interface:
can a cover/selection preserve enough members with controlled designated-
anchor displacement and fine comparisons, without a refinement-dependent
loss that recreates the seed-depth contradiction? State the retention and
domain requirements before attempting closure. The quadratic control
means that any claimed geometry-independent error must supply genuinely
additional input, such as control on the enlarged comparison domain;
it cannot follow from the present anchored intervals alone. Test one such
precise interface or preserve its obstruction before another iteration.
A concrete first test is to retain EXTRACTION's actual interval metadata
and count transports whose required arguments stay in its supplied
[z-h,z+2h] domain. That fixed padding is not an arbitrary Ch domain;
discarding transports outside it requires a quantitative incidence bound.
Even success there would leave the source-star multiplier and coarse
pair budgets to be checked against the stopped seed-depth prescription.

No full nilsequence/U3 cancellation, quantitative RMS, twisted moment M
or Chowla is established. Liouville applications retain GRH and the prior
quadratic-claim dependencies. Abstract controls do not refute the actual
correlated-source graph, and original correlations are not transferred
to enlarged parent intervals by this argument.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
mixed-error interface and controls; `/root/derivative_audit` derived and
checked the sharp domain budgets and fine failure count;
`/root/derivative_check` checked selection and the central controls.
These are preparation contributors, not independent lab reviewers.
Earlier notes retain transitive attribution. Requested lab assessment:
(3)--(12), the distinction between direct star retention and complete-pair
closure, and the scoped controls. No canonical lab state, admission or
scientific approval is changed.
