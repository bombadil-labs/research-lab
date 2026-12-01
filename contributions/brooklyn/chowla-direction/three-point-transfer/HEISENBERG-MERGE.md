# Merging transported families and bounding incompatible root branches

Two families exact at the same designated occurrence have the SAME root
coset if they share one additional occurrence with a different prime label,
under the common-domain and smallness conditions below. Merging preserves
every member's left error literally. Without that overlap, different roots
can persist. Bounded geometry and sufficiently large families nevertheless
bound the number of root branches independently of the prime scale.

**Follow-up:** [HEISENBERG-INCIDENCE.md](HEISENBERG-INCIDENCE.md) supplies
positive eligible-edge mass and a one-step fixed-root lift under explicit
thresholds. Its density loss is not a growing-height iteration theorem.

This continues [HEISENBERG-REPLICATION.md](HEISENBERG-REPLICATION.md), at
`4c899f78fd48bfb15102592e1f57b29afb5a477d`. It is a written contributor
deduction awaiting lab assessment, not independent validation or a formal
proof. The polynomial conventions come from MRTTZ,
[arXiv:2007.15644v3, Definition 4.9 and Appendix C](https://arxiv.org/html/2007.15644v3).
The precise finite rigidity input is the contributor
[HEISENBERG-ROOTS.md](HEISENBERG-ROOTS.md), at
`3b4685680fc5765a04bf1817e1bbeebf5e29267a`; the family construction is
[HEISENBERG-FAMILY-LIFT.md](HEISENBERG-FAMILY-LIFT.md).
No novelty claim is made. These local implications need no GRH under their
stated inputs. Producing the Liouville inputs retains the earlier GRH and
quadratic-claim dependencies. No Chowla conclusion follows.

## Exact common anchor and a second shared occurrence

Use the Heisenberg polynomial group, integral subgroup Lambda and dilation
D_s from ROOTS. All polynomial identities hold at every real argument;
g Lambda is a right-action coset, not an element of a quotient group.
Let J be a half-open interval of length L, and let labels be primes in
calP subset [P,2P], P>=2. Write ||log e||_(H,I) for the scaled C2 norm
max_(0<=j<=2) sup_I H^j |(log e)^(j)|_infinity.

Families S_i consist of actual occurrences (v,r), with globally fixed maps
g_v. They share (y,t), and each has a supplied root beta_i satisfying

```text
D_t beta_i = g_y h_i,                         h_i in Lambda,
D_r beta_i = e_(i,v,r) g_v eta_(i,v,r),        eta_(i,v,r) in Lambda,
||log e_(i,v,r)||_(L/r,J/r) <= omega_i.                    (1)
```

The designated comparison is exact. Suppose S_1 and S_2 additionally share
the SAME occurrence (a,r), r!=t. Sharing a label at different positions
does not supply this hypothesis. Assume

```text
L >= 3tr,
omega_1+omega_2+4omega_1 omega_2 <= 1/4.                  (2)
```

Then beta_1 Lambda=beta_2 Lambda. Indeed, abbreviating the errors and
right factors for the shared occurrence by e_i,eta_i, the ordered identities
are

```text
D_t beta_1 = D_t beta_2 (h_2^(-1)h_1),
D_r beta_1 = (e_1 e_2^(-1)) D_r beta_2 (eta_2^(-1)eta_1). (3)
```

Pull both comparisons to the physical interval J. The first error is the
identity. The second is e_1(z/r)e_2(z/r)^(-1); its scaled C2 norm at scale
L is at most the expression in (2), by step-two BCH and the bound
||[A,B]||_C2<=8||A||_C2||B||_C2. Since t and r are coprime and J contains
three multiples of tr, ROOTS retains the zero first error exactly. Thus

```text
beta_1 = beta_2 lambda,                         lambda in Lambda. (4)
```

Choose beta_1 for both families. For a member of S_2, its right factor
changes from eta_(2,v,s) to eta_(2,v,s) D_s lambda. Its left factor is
UNCHANGED. No conjugation of the left error, fiber-size loss or chain-length
error cost occurs. The intervals J/s also stay unchanged.

Uniform omega_i<=1/16 suffices in (2), since 2omega+4omega^2<=9/64<1/4.
The replication certificate gives omega_i<0.039 on precisely the same
J=[t c_y,t c_y+Pd) for every incoming family at (y,t). Its L=Pd=P^2 ell
and ell>=48P^2 imply L>=48P^4>=3tr. Thus this merge uses the already
stated tolerances, provided the additional shared occurrence exists.

In particular, any two roots satisfying (1) for a SINGLE family containing
a second label are equal as cosets under these hypotheses. This strengthens
the prescribed-anchor uniqueness in FAMILY on these explicitly common,
long domains. It does not assert uniqueness without (2).

## Simultaneous unions and their pair comparisons

For simultaneous unions and the branch counts below, assume uniformly
L>=3t max(calP); the simpler L>=12P^2 suffices. This pays (2) for EVERY
possible shared label, not just one earlier pair of families.
Make a finite overlap graph whose vertices are families satisfying (1)
with the same (y,t), J and omega<=1/16. Join two families when they share
an occurrence with label different from t. Every connected component has
one root coset by (3)--(4). Choosing any one representative preserves all
member errors in its union, with no dependence on the number of families
or the overlap-path length. Disconnected components MAY have the same root;
merge those too if their cosets agree. No assertion equates disconnectedness
with incompatibility.

For a common representative beta, let
D_r beta=e_a g_a eta_a and D_s beta=e_b g_b eta_b. Eliminating D_(rs) beta
gives the ordered cross-pair relation

```text
D_s g_a = [(D_s e_a)^(-1)(D_r e_b)] D_r g_b
          [(D_r eta_b)(D_s eta_a)^(-1)].                 (5)
```

On J/(rs), at scale L/(rs), its left log-C2 norm is at most
omega_a+omega_b+4omega_a omega_b. This is a single pairwise cost, independent
of union size. If every member satisfies |r c_v-t c_y|<=D Pd, the union's
pairwise geometric bound is 2D Pd. Equation (5) uses common-parent domains;
it does not silently identify those norms with the anchored relation R
from REPLICATION, or assert that its output meets a new replication budget.

## A scale-independent bound on surviving branches

Retain the uniform length and error assumptions of the preceding section.
Suppose now A is 1-separated in normalized coordinates, c_v=d v,
d=P ell, M=|calP|, and every member of every incoming family satisfies

```text
|r c_v-t c_y| <= D Pd,                       D>=1.        (6)
```

For a fixed label r, (6) confines v to an interval of length
2DP/r<=2D. There are at most B=2D+1 possible occurrences with that label.
Assume every family has at least n_min>B members. Partition the families
by equality of their root cosets, and let K be the number of nonempty
classes. Distinct classes have DISJOINT unions of non-t occurrences:
any shared one would force (4). Each class contains at least n_min-B
such occurrences. There are at most B(M-1) in the entire geometric universe.
The exact t-root fiber also has t^5 elements. Consequently

```text
K <= min(t^5, B(M-1)/(n_min-B)).                          (7)
```

If n_min>=eta M and M>=2B/eta, this simplifies to

```text
K <= 2B/eta.                                            (8)
```

This bound is independent of t and the scale for fixed D,eta. There is
no pigeonhole loss of t^5. Intersections of size greater than B automatically
contain a non-t occurrence and therefore merge. Conversely, the size of
each family alone does not force K=1. The bound counts DISTINCT occurrences,
not repeated presentations of a family or repeated copies of an occurrence.

For replicated families one can use D=12C and n_min equal to the minimum
retained size. REPLICATION alone asserts retained size >2C+1, which does
NOT imply n_min>24C+1 as required for this version of (7). A supplied
positive-density size n_min>=eta M and the explicit threshold in (8)
pay this extra condition. Using the sharper inherited t-label multiplicity
can improve the denominator, but is unnecessary for the stated bound.

## Control: the designated occurrence alone does not glue roots

Choose distinct primes t,r in [P,2P], take Y>=4P, and set
y=Y, a=tY/r, b=a+1. These three normalized positions are 1-separated:
|y-a|>=2 and |y-b|>=1. Assign

```text
beta_0(u)=1,             beta_1(u)=(u/t,0,0),
g_y=g_a=1,               g_b(u)=(ru/t,0,0),
S_0={(y,t),(a,r)},       S_1={(y,t),(b,r)}.               (9)
```

Both families are complete R(2,0), since their root-coordinate diameters
are respectively zero and rd<=2Pd, and all required comparison right
factors are integer-valued polynomial maps. For example D_t g_b(u)
=(ru,0,0) is integral. They have roots beta_0 and beta_1, respectively,
exact at (y,t); D_t beta_1(u)=(u,0,0) is integral. Their extra labels are
the SAME, but their extra occurrences differ. Their root cosets are
different because beta_1(1) is not integral.

Take their common J=[t c_y,t c_y+Pd) with L>=3tr. No root exact at (y,t)
can retain both families with member errors at most 1/4 on J/r: comparison
to beta_0 through (a,r) and to beta_1 through (b,r), each with one zero
error, would force both unequal cosets to equal that root by (3).
This is a zero-error local polynomial-family control. It is not asserted
to arise from the Liouville extraction or to disprove graph-wide selection.

Large families do not by themselves remove the issue. On a larger prime
set, partition the non-t labels into two disjoint nonempty sets. At
a_s=tY/s assign g_(a_s)=D_s beta_0 or D_s beta_1 according to the set,
and include (y,t) in each family. For distinct s,s',
|a_s-a_(s')|=tY|s-s'|/(ss')>=1 when Y>=4P. Every root coordinate is
t c_y, and each family has zero-error pair comparisons. They share only
(y,t), can each have a positive fraction of the labels, and still cannot
have a common root when L>=12P^2 and the same small-error conditions hold.

## What a bounded branch list would buy on eligible edges

There is a simple conditional selection consequence; it does not produce
eligible edges. Fix one prime t for all vertices of a graph. Suppose each
vertex has a nonempty list of at most K root branches from the preceding
construction. For a specified set Q_eligible of directed edges with DISTINCT
endpoints, supply at least one pair of endpoint branches satisfying the
actual [EDGE-LIFT](HEISENBERG-EDGE-LIFT.md) hypotheses, including a second
member-pair witness with label r!=t, its domains and tolerance. Define a
compatible branch pair by the resulting valid lifted edge relation.

Choose one branch uniformly and independently at each vertex. Every eligible
edge survives with probability at least 1/K^2. By linearity of expectation,
some joint choice retains at least

```text
|Q_eligible|/K^2                                        (10)
```

directed edges, counting the original labelled multiplicity. Correlations
between different edge events do not affect this calculation. The selected
root is fixed once per vertex. This is a one-step fixed-density conclusion
under eligibility, not near-all retention and not an unbounded tower.

## Remaining input and next bounded task

Local overlap now gives exact merging, and bounded geometry plus large
families gives a bounded list even when overlaps fail. This does NOT prove
that different incoming families at every vertex must use one root, nor
that enough of them can be transported. Root equality inside a union also
does not create original graph edges or restore coverage of the stopped
active-only recipe.

The next task is the actual eligible-edge incidence bound: from the supplied
DIAMONDS graph and chosen initial families, quantify how many members can
be transported along outer edges, build the families satisfying REPLICATION,
and count edges admitting a second member-pair witness between the resulting
branch lists. Keep missing transports separate from N_1,N_2 pattern failures.
Prove a positive-density bound with all selection losses, or give an
actual-input-preserving obstruction to that precise prescription. The
conditional random selection (10) is not a substitute for that bound.
Stop at that one-step incidence question before asserting iteration.

No full nilsequence/U3 cancellation, quantitative RMS, full twisted moment
M or Chowla is established. Error/depth obligations in REPLICATION remain.
Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` prepared this synthesis;
`/root/derivative_audit` contributed the ordered merge, union and branch-count
checks; `/root/derivative_check` contributed the controls and selection check.
These are preparation contributors, not independent lab reviewers. Earlier
notes retain transitive attribution. Requested lab assessment: (1)--(10),
especially exact root equality versus sufficient overlap/eligible-edge mass.
No canonical lab state, admission or scientific approval is changed.
