# One-step replication into a compatible target family

A compatible source family can be transported to a compatible target
family that includes its designated image and retains at least half its
members, under the explicit transport and failure-count hypotheses below.
Target occurrences need not be active in the supplied graph. With a
stronger fixed tolerance, the target family also admits a common root
exact at its designated occurrence. Roots obtained from DIFFERENT incoming
families are not yet reconciled.

**Follow-up:** [HEISENBERG-MERGE.md](HEISENBERG-MERGE.md) gives exact
merging with a second shared occurrence and a bounded branch list under
additional size and geometry hypotheses. Enough eligible transport edges
and global iteration remain unresolved.

This addresses the escape required by
[HEISENBERG-COVERAGE-OBSTRUCTION.md](HEISENBERG-COVERAGE-OBSTRUCTION.md),
at `630f2009ef2f905d695ef170ba7230aa626e3d32`. It does not revive an
active-only coverage guarantee. It uses the standard Heisenberg model and
common-grid rigidity of [HEISENBERG-ROOTS.md](HEISENBERG-ROOTS.md).

The scalar pattern-count and selection mechanisms are Pilatte,
[arXiv:2604.26564v1, Lemmas 6.3, 8.3 and 8.4](https://arxiv.org/html/2604.26564v1#S8.SS2),
with Walsh attribution there, as organized in QUADRATIC-PATTERNS and
QUADRATIC-REPLICATION. Polynomial comparisons follow MRTTZ,
[arXiv:2007.15644v3, Definition 4.9 and Appendix C](https://arxiv.org/html/2007.15644v3).
Here we supply the ordered noncommutative calculations, physical intervals
and tolerance costs. No scalar subtraction formula is imported.

This is a written contributor deduction awaiting lab assessment, not
independent validation, a numerical experiment or a compiled formal proof.
No novelty claim is made. The local finite argument needs no GRH; supplying
its Liouville inputs inherits the earlier GRH and quadratic-claim dependencies.
No global root coherence, near-all retention, tower, full nilsequence/U3,
quantitative RMS, full moment M or Chowla follows.

## Relation, parameters and statement

Let A be finite and 1-separated, N=|A|, with physical starts c_x=d x,
d=P ell, P>=2. Let calP be M primes in [P,2P], and assign one fixed
Heisenberg polynomial map g_x to each x. Lambda is the integral polynomial
subgroup. All polynomial identities hold at every real argument.

For C>=1 and epsilon>=0, write R(C,epsilon)(r,s;x,y) when

```text
|r c_x-s c_y|<=C P d,
D_s g_x=E D_r g_y gamma,                 gamma in Lambda,
||log E||_(ell,[c_x/s,c_x/s+ell))<=epsilon.               (1)
```

The norm is max_(0<=j<=2) sup ell^j |(log E)^(j)|_infinity. Geometry and
analytic error are separate parameters. A complete (C,epsilon)-cluster
is a finite set of occurrences (x,r) satisfying (1) for EVERY ordered pair,
including equal-label pairs. Its per-label multiplicity is at most 2C+1:
comparison to a fixed member confines the other positions to length 2C
in the normalized 1-separated set A.

Define

```text
k(D)=1+D+D^2/2,
B=20C^2 epsilon,              f=3B+12B^2,
D=6C,                        a=k(D)f,
B_2=8D^2 a,                  nu=2B_2+4B_2^2.             (2)
```

Assume ell>=12P^2 and B,B_2<=1/16. Let S be a complete (C,epsilon)-cluster
of size n>4C+2 containing (x,t). Fix p,q in calP. Supply, for every
(u,r) in S, a target v in A with

```text
|p u-q v|<=P/10,          R(C,epsilon)(p,q;u,v).          (3)
```

Let y be the image of x. For the failure counts defined below, assume

```text
N_1((x,y,p,q);t)<=n/100,
N_2(x,p,q;t)<=n^2/100.                                   (4)
```

Then there is a complete (12C,nu)-cluster S' of transported occurrences
(v,r), containing (y,t), with |S'|>=n/2. Every retained member has its
actual source preimage in S under the SAME labels p,q. Neither (u,r)
nor (v,r) is required to be active in the supplied edge graph.

Conditions (3)--(4) are hypotheses for this particular source family.
The aggregate counts below make (4) quantitatively useful, but do not
silently supply missing transports in (3).

## Reversal and two-path closure

Reversal sends R(C,epsilon)(r,s;x,y) to
R(C,k(C)epsilon)(s,r;y,x). Indeed the reverse left factor is E^(-1),
its logarithm is -log E, and the two interval starts differ by at most
C ell. Taylor expansion of degree-two logarithmic coordinates gives
the factor k(C); derivative costs are smaller. No orbit is conjugated.

For a two-path calculation, suppose for j=1,2, with q_1!=q_2,

```text
D_(q_j)g_x=a_j D_r g_(y_j) alpha_j,
D_s g_(y_j)=b_j D_(q_j)g_z beta_j,                       (5)
```

represent two R(D,a) relations. For U=D_s g_x,V=D_r g_z, their exact
composition is

```text
D_(q_j)U=(D_s a_j)(D_r b_j) D_(q_j)V
                         [(D_r beta_j)(D_s alpha_j)].    (6)
```

On the common physical interval I=[c_x/s,c_x/s+ell), the pulled factors
are a_j(su/q_j), b_j(ru/q_j). The first has normalized old argument in
[0,2] and scale ratio <=2, giving log-C2 norm <=4a. The second has starting
offset at most D old interval lengths and scale ratio <=2, so its old
normalized argument lies in [-D,D+2]. Taylor expansion bounds its value,
scaled first derivative and scaled second derivative by at most 6D^2 a.
Use the common bound B_2=8D^2 a for both factors.

Step-two BCH gives a product norm at most 2B_2+4B_2^2, using
||[L_1,L_2]||_C2<=8||L_1||_C2||L_2||_C2. If B_2<=1/16 this is below
1/4. The interval I contains three multiples of q_1 q_2 because
ell>=12P^2. ROOTS applies to (6) and yields a target R(2D,nu) relation.
Its positional bound is the sum of the two input positional bounds.
Only the intermediate labels q_1,q_2 need to be distinct.

## Parallelogram closure at the actual anchor

Suppose p_1!=p_2 and, for i=1,2, there are three R(C,epsilon) relations

```text
D_(q_i)g_(x_i)  = e_i  D_(p_i)g_y    alpha_i,
D_(q_i)g_(x_i') = e_i' D_(p_i)g_(y') alpha_i',
D_s g_(x_i)    = f_i  D_r g_(x_i')  beta_i.              (7)
```

For U=D_s g_y,V=D_r g_(y'), cancellation in order gives

```text
D_(p_i)U = [(D_s e_i)^(-1)(D_(q_i) f_i)(D_r e_i')]
           D_(p_i)V [(D_r alpha_i')(D_(q_i) beta_i)(D_s alpha_i)^(-1)]. (8)
```

Use I=[c_y/s,c_y/s+ell). After pulling (8) back by p_i, each input
factor has scale ratio <=2. The starting displacements in its original
normalized coordinate are at most C,C,4C, respectively. For the third,
the numerator identity

```text
r q_i c_y-s p_i c_(x_i')
 = r(q_i c_y-p_i c_(x_i))
   +p_i(r c_(x_i)-s c_(x_i'))                            (9)
```

and division by s p_i q_i give the bound 4C ell. The other two offsets
follow directly from |p_i c_(x_i)-q_i c_y|<=C P d.
Every normalized argument lies in [-4C,4C+2], at distance <=5C from
the old interval. Taylor expansion, with scale ratios <=2, bounds each
log-C2 norm by B=20C^2 epsilon.

The three-factor product in (8) therefore has norm <=f=3B+12B^2.
At B<=1/16, f<=15/64<1/4. ROOTS with the distinct p_i on I produces
the same bound f for U versus V. Positional geometry satisfies

```text
q_i(r c_y-s c_(y'))
 =p_i(r c_(x_i)-s c_(x_i'))
  -r(p_i c_(x_i)-q_i c_y)
  +s(p_i c_(x_i')-q_i c_(y')),
|r c_y-s c_(y')|<=6C P d.                               (10)
```

This proves R(6C,f)(r,s;y,y'). All right factors in (6),(8) are integral;
nonnormality causes no factor-order change or additive subtraction rule.

## Failure counts and their actual quantitative meaning

Let Q be any set of outer edges (x,y,p,q) satisfying R(C,epsilon).
For fixed t in calP, define N_1(e;t) to count triples (x',y',s) with

```text
R(C,epsilon)(p,q;x',y'),     R(C,epsilon)(t,s;x,x'),
NOT R(6C,f)(t,s;y,y').                                   (11)
```

Define N_2(x,p,q;t) to count tuples (x_1,x_2,y_1,y_2,s_1,s_2) with

```text
R(C,epsilon)(p,q;x_1,y_1), R(C,epsilon)(p,q;x_2,y_2),
R(C,epsilon)(t,s_1;x,x_1), R(C,epsilon)(s_1,s_2;x_1,x_2),
NOT R(6C,f)(s_1,s_2;y_1,y_2).                            (12)
```

All quantified vertices are in A and labels in calP. Internal relations
are tested in the FULL polynomial-comparability relation, not restricted
to edges of Q. In particular, inactive occurrences are allowed.

The closure (7)--(10) gives

```text
sum_(e in Q) N_1(e;t) <=117 C^3 N M^2,
sum_((x,y,p,q) in Q) N_2(x,p,q;t) <=1053 C^5 N M^3.      (13)
```

For the first count, fix (y,y',s). At most one prime p can occur among
failed witnesses: two different p values would give (7) and contradict
the failed target. One witness's geometry already gives
|t y-s y'|<=6CP. Hence fixed (y,s) allow at most 12C+1 values of y'.
With the unique possible p and one of M values of q, geometry allows at
most 2C+1 values each of x,x'. Multiplication gives
(12C+1)(2C+1)^2 NM^2<=117C^3 NM^2. For the second, fix s_1 and use
this first count on the internal failed pattern, then allow at most
2C+1 choices of the incoming x and 2C+1 choices of the outer y. Summing
over M values of s_1 gives the second bound. The outer y multiplicity
is retained even though N_2 does not list it as an argument.

If |Q|>=delta NM^2 and prospective source subsets have n>=eta M, the
fraction of outer edges failing either FIXED sufficient threshold
N_1<=eta M/100, N_2<=eta^2 M^2/100 is at most

```text
[11700 C^3/eta +105300 C^5/eta^2]/(delta M).              (14)
```

This holds for each fixed t. If both outer orientations are demanded,
take their union and at most double the bound. Equation (14) concerns
pattern failures only; it does not count missing transports or guarantee
that a specified family has eta M transportable members.

## Selecting the transported family

Sharp geometry in (3) gives a unique target for each source, and a unique
source for each target. Thus the transported triples (u,v,r) form a set V
of size n, with the same per-label bound 2C+1 as S. Declare two triples
adjacent when BOTH target orientations satisfy R(D,a), D=6C,a=k(D)f.
Include loops once. Reversal shows that if either orientation satisfies
R(D,f), both satisfy R(D,a). A missing adjacency therefore fails the
R(D,f) relation in both orientations.

Every ordered missing pair injects into (12), since its source members
belong to the complete source cluster and both transports are supplied.
Every missing neighbor of the designated triple (x,y,t) injects into
(11). By (4), there are at most n^2/100 ordered missing pairs and at
most n/100 missing neighbors of the designated triple.

Retain vertices with at least 3n/4 neighbors. The designated triple has
at least 99n/100 and is retained. Fewer than n/25 vertices are excluded,
because each excluded vertex has more than n/4 missing neighbors. In
particular at least n/2 remain. Any two retained vertices share at least
n/2 neighbors in V. Since n/2>2C+1, two of those common neighbors have
distinct labels. Both directed R(D,a) paths are available, so (5)--(6)
prove R(2D,nu) between every ordered pair of retained targets. This proves
the statement, including repeated labels, designated-image inclusion and
the actual source preimages. Target occurrences can be inactive in Q.

## Source domains and a common root for one target family

The initial FAMILY clusters have comparisons with norm sigma on
J/(rs), at scale L/(rs), where L=Pd and their root coordinates lie within
L/4 of the start of J. Converting to (1)'s interval
[c_u/s,c_u/s+ell) gives normalized old arguments in [-1/4,17/4] and
scale ratio rs/P^2<=4. Taylor extension costs at most 17, so the safe
bound epsilon=20sigma gives a complete R(1,epsilon) source cluster.
Do not equate epsilon with sigma without this domain cost. Subsets retain
the relation. Whether enough members transport along a chosen edge is
still a separate condition.

For the target S', put C_out=12C and choose J'=[t c_y,t c_y+Pd).
Completeness and the designated occurrence imply
|r c_v-t c_y|<=C_out P d for every (v,r) in S'. For each ordered pair,
moving (1)'s comparison to J'/(rs) changes its starting normalized argument
by at most C_out and has scale ratio P^2/(rs)<=1. Thus its common-parent
log-C2 norm is at most

```text
omega=k(C_out)nu <=432 C^2 nu.                           (15)
```

If omega<=1/16 and ell>=48P^2, the two-anchor FAMILY lemma applies on
J', since |J'|=P^2 ell>=48P^4. There are at least two labels because
|S'|>=n/2>2C+1. It supplies one root exact at (y,t) with comparisons to
all of S'. This is a root for this particular transported family, not a
claim that different families reaching y choose the same root.

One conservative simultaneous sufficient choice, for fixed C, is

```text
epsilon<=10^(-10) C^(-8),          ell>=48P^2.            (16)
```

Indeed f<=61C^2 epsilon and k(6C)<=25C^2, so
B_2<=439200C^6 epsilon<=4.392*10^(-5) C^(-2).
Then nu<8.8*10^(-5) C^(-2) and omega<0.039<1/16; both earlier
smallness tests hold. Such a tolerance is FIXED before the scale limit.
For initial C=1, sigma=24rho+576rho^2 and rho<=10^(-13) are sufficient
for epsilon=20sigma in (16). This entails new fixed extraction density
and threshold costs; coarser already-produced data are not retroactively
improved. The constants are sufficient certificates, not optimality claims.

## Remaining coherence and depth obligations

This gives a one-step target family and, with (15), its own root. It does
not select one root at every vertex that works for ALL incoming families.
Nor do (13)--(14) alone supply enough transported members for every source
family. The next bounded task is a compatible merge/regular-union interface:
determine when two target families sharing the designated occurrence admit
one root retaining both, and quantify the extra overlap or exception input
needed when they share only one label. Preserve the actual domains, family
membership and tolerances; sharing a vertex is not by itself two-prime
compatibility. Covering/regularity can be considered only after that local
interface is checked.

The one-step geometry grows to 12C and the displayed small-error bound
has size O(C^6 epsilon). Repeating these upper-bound certificates k times
can produce exp(O(k^2)) growth while C grows geometrically. Any prescribed
finite depth can be paid by a sufficiently small fixed initial tolerance,
but the displayed estimates do not certify unbounded depth from one fixed
tolerance. This is a limitation of these bounds, not a lower bound on actual
errors or a no-go theorem for other arguments. Retain original versus
reversed-edge orientation provenance if rebuilding initial clusters.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
replication statement and domain/root handoffs; `/root/derivative_audit`
checked ordered closure and smallness; `/root/derivative_check` checked
failure counts, selection, transported domains and scope. These are
preparation contributors, not independent lab reviewers. Earlier notes
retain transitive attribution. Requested lab assessment: (1)--(16), the
inactive-target interpretation and one-family versus common-root distinction.
No canonical lab state, admission or scientific approval is changed.
