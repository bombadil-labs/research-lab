# Near-all anchor coverage with one root candidate per component

A lifting prime can be selected so that almost all graph edges, fine-cell
pairs, occurrences and vertices survive in components with one full root
candidate determined by a chosen anchor and spanning tree. This is a
statement about forced candidates:
they still must satisfy the remaining constraints. We do not prove that
they do, or that compatible roots retain the same mass.

The new point is to choose a short witness at EVERY vertex before choosing
the lifting prime. This controls components created by the prime-label
cut; one witness per original component would not do so.

This continues [COMMON-FIXED-POINT](HEISENBERG-COMMON-FIXED-POINT.md), at
`152e3ccf66de4ee5728a9f31654f304cad9c13b9`, using the actual affine root
maps in [CYCLE-COVERAGE](HEISENBERG-CYCLE-COVERAGE.md) and the label cuts
and fine-cell bijections in [FLEXIBLE-ROOTS](HEISENBERG-FLEXIBLE-ROOTS.md).
The distinct-label argument is the same finite path mechanism used in
COMMON-FIXED-POINT and the earlier scalar notes. This is written contributor
mathematics awaiting assessment, not an experiment, formal build,
independent validation or novelty claim. Original/transitive attribution
in those notes remains.

**Alternative follow-up:** [HORIZONTAL-LIFT](HEISENBERG-HORIZONTAL-LIFT.md)
uses the existing scalar lifting chain jointly on the two horizontal
coordinates. Under its expansion and finite-budget hypotheses, it solves
both horizontal systems at its own selected prime on fixed positive Q
mass. It does not automatically use the prime or graph chosen here;
central feasibility and full candidate agreement remain open.

## Inputs and conclusion

Supply a symmetric loopless sharp Q graph on N vertices with M>1 available
prime labels, at most one target for each(source,p,q), and p!=q. Its actual
outgoing degree is at least mu M^2 at every vertex, 0<mu<=1. Used Q labels
lie in[P,mP), P>=2, m<=1.01. All comparisons, representatives and their
right factors are fixed. Let calT be any set of K available ODD candidate
primes in[P,2P], with K>=1. Define

```text
k=ceil(log N/log M)+1,
M>=max(8k,2k^2)/mu,             beta=12k.                 (1)
```

Also supply occurrence-disjoint fine-complete cells B_j as in FLEXIBLE,
with at most one occurrence of each label in a cell and distinct base
vertices within it. Assume n_j=|B_j|>=eta M and M>=3/eta. Their labels are
among the M available primes. Write E for the number of undirected labelled
Q edges, F for the number of tagged unordered distinct cell pairs, and
S=sum_j n_j for occurrence mass. Assume F,S>0; absent categories can instead
be omitted from the argument. No replacement of the supplied maps is made.

There is t in calT and a restriction, described below, such that, with
losses measured against these ORIGINAL totals,

```text
(E-E_ret)/E + (F-F_ret)/F + (S-S_ret)/S
  + (N-N_ret)/N <= (5+6beta)/K.                          (2)
```

Every retained component has one root candidate determined by fixed anchor
and tree choices, and at most one feasible assignment. Its
actual Q outgoing degree remains at least mu M^2-2M>=mu M^2/2. Each retained
cell has at least n_j-1>=eta M-1 members, at least two, and all the original
comparisons among those members. Individual fractions are bounded by (2)'s
right side. The conclusion is useful when K is large compared to k.

The same averaging proof allows fixed nonnegative Q-edge, cell-pair and
occurrence weights, with positive totals, in place of E,F,S. Vertex count
can likewise be replaced by fixed vertex weight. Degree and cell-size
assertions remain unweighted. All weights and witnesses must be fixed
BEFORE t is selected. For symmetric directed edge counts or ordered pair
counts, both numerator and denominator double, so the loss fractions agree.

## A short unbalanced witness at every vertex

Fix x. Construct length-k walks from x using 2k distinct labels. At step i,
at most4iM choices use a previous prime. By (1), at least mu M^2/2 choices
remain at every step. If all such walks ending at the same vertex had the
same gain, unique factorization of their disjoint numerator/denominator
prime sets would give at most(k!)^2 walks per endpoint. The deterministic
labelled transitions make each ordered pair of sequences determine at most
one walk. But

```text
(mu M^2/2)^k/(k!)^2 >= (mu M^2/(2k^2))^k
                         >= M^k > N.                    (3)
```

Thus two walks reach one endpoint with different gains. Follow the first
and reverse the second to obtain a closed walk W_x based at x, of length
L_x<=2k, with products A_x=product q, B_x=product p satisfying A_x!=B_x.
Fix one such W_x for EVERY x now, independently of t.

Call a candidate prime bad for x if it occurs as a label of W_x or divides
(A_x-B_x)(A_x+B_x). Both factors are nonzero, since A_x,B_x are positive
and distinct. Products of distinct prime divisors at least P give

```text
#bad candidates for x
 <=2L_x + [log|A_x-B_x|+log(A_x+B_x)]/log P
 <=2L_x +2L_x log(mP)/log P +log2/log P
 <=12k=beta.                                            (4)
```

The deliberately loose last bound follows from P>=2, m<=1.01 and k>=1.
It uses a bounded LABEL product, not a bound on orbit or right-factor
coefficients. If t is good for x, W_x survives deletion of all t-labelled
Q edges and has multiplier v_x=A_x/B_x modulo t^2, with
v_x!=1,-1 modulo t. Therefore W_x lies inside x's surviving component,
even if the original component has fragmented.

## One such cycle determines a unique full root candidate

Actual root maps on Omega=Lambda/H_t have the form L_gamma D_v, with gamma
in Lambda and v a unit modulo t^2. Their compositions have this form too,
by the normalization identity in CYCLE-COVERAGE. For v!=1,-1 modulo t,

```text
L_gamma D_v has exactly ONE fixed point in Omega.        (5)
```

To check (5), use COMMON-FIXED-POINT's equations on the single condition
h H_t=gamma D_v h H_t: take p=1,q=v in those algebraic formulas. This is
a permutation calculation, not an invented Q self-loop. In order, 1-v
determines the two horizontal coordinates B,E uniquely modulo t. Their
canonical integer lifts determine the carry term. Then 1-v^2, a unit
modulo t^2, determines R uniquely; finally 1-v determines G uniquely
modulo t. Existence and uniqueness hold for this ONE map regardless of
the integral coefficients of gamma. No t^5 fiber search is needed.

In each retained component choose one good x and a spanning tree of the
full pair-constraint graph, with fixed tie-breaking rules. Solve the fixed
point of W_x at x, then propagate that root along the tree. Its maps are
bijections, so this gives one candidate at every
vertex. Any assignment satisfying all component constraints must equal
this candidate: it must satisfy W_x and then the tree edges. Conversely,
the candidate is a valid assignment if and only if it satisfies every
remaining edge. Existence for W_x alone does not imply this last check.

## Weighted selection and component retention

For each t, first delete Q edges with p=t or q=t, and delete cell occurrences
labelled t, together with the pairs involving them. Keep all base vertices
for the moment. Let L_Q(t),L_F(t),L_S(t) be the corresponding edge, pair
and occurrence losses. Each object is charged by at most two, two and one
candidate primes respectively. Let Bad(t) be the set of x for which (4)
declares t bad, and let d_Q(x),d_F(x),d_S(x) count original incident
undirected Q edges, tagged unordered pairs and occurrences. Define

```text
C(t)=L_Q(t)/E+L_F(t)/F+L_S(t)/S+|Bad(t)|/N
     +sum_(x in Bad(t))[d_Q(x)/E+d_F(x)/F+d_S(x)/S].      (6)
```

The original degrees sum to2E,2F,S. Since each vertex is bad for at most
beta candidates, averaging (6) gives

```text
average_(t in calT) C(t) <=(2+2+1+beta+2beta+2beta+beta)/K
                         =(5+6beta)/K.                  (7)
```

Choose t with C(t) no greater than this average. Form the FULL remaining
pair-constraint graph, with a separate edge for each surviving Q constraint
and each tagged fine cell pair. Discard only its components that contain
no good vertex. Every vertex of a discarded component is in Bad(t); their
Q-edge, pair and occurrence losses are paid by the last sum of (6), and
their vertex loss by |Bad(t)|/N. Adding the initial label losses proves (2).
Overcounting objects incident to two bad vertices is harmless.

No remaining Q edge joins different components. Whole-component deletion
therefore causes no further degree loss at retained vertices; the initial
t-label cut loses at most2M outgoing edges at any vertex. This proves the
degree assertion. Each cell, after losing its possible t-occurrence, has
at least two members, and its complete pair graph puts all of them in one
component. Consequently the component deletion keeps or removes that
entire restricted cell. Surviving cells incur no additional fragmentation.

Every retained component contains a good vertex and hence the surviving
witness needed for (5). This proves anchor coverage without making a
compatibility claim about any non-tree constraint. For K comparable to M
and the recorded fixed-density scales, k=O(log N/log M) and k/K tends to
zero. The near-all limit concerns CANDIDATE coverage only.

## Remaining task and scope

The unresolved step is AGREEMENT: prove that the uniquely forced candidate
satisfies useful mass of the other actual Q/cell constraints, or control
the loss needed to make it do so. Different good vertices may force
incompatible candidates in the same component. The weight bound (2)
does not charge those potential failures and must not be quoted as a
near-all compatible-root theorem.

The complete extraction buckets remain available for an exact cancellation
or weighted agreement argument. Balanced-only full-rank coverage remains
stopped at fixed density. The raw commutator sufficient bound still has
its primitive-dilation cost; a unique pivot does not pay it. Actual
right-factor data are needed to perform the candidate checks, and no
Liouville graph coefficient table or such execution is supplied here.
The central carry term and all prior depth/intersection stops remain.

No full nilsequence/U3 cancellation, quantitative RMS, full twisted M or
Chowla is established. Producing Liouville inputs retains GRH and the
earlier contributor quadratic claims. The finite argument above needs
only its explicit graph and fiber hypotheses. No enlarged-interval
correlations are inferred.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root/derivative_check`
derived the full-root pivot and the all-vertex weighted selection;
`/root` added the simultaneous occurrence/vertex accounting and synthesized
the claim; `/root/derivative_audit` checked the algebra and selection scope.
They are preparation contributors, not independent lab reviewers.
Requested assessment: (1)--(7), especially selection before t, post-cut
components, and candidate coverage versus actual constraint satisfaction.
No canonical lab state changes.
