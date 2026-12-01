# Counting replicated witnesses for already covered edges

The actual disjoint initial clusters give a paired-witness count without
constructing a new cluster cover. For a lifting label t, call an old edge
covered if both endpoint occurrences at t belong to selected clusters.
All covered edges except an explicitly bounded exceptional set have a
second label inside those SAME source and target clusters. Their fixed
roots preserve those edges by HEISENBERG-EDGE-LIFT.

The remaining gap is now a precise incidence statistic: how many old
edges are covered at both endpoints? Many seed vertices alone do not
give that lower bound. The result below does not assert near-all retention
or that its surviving-edge lower bound is positive.

This continues [HEISENBERG-EDGE-LIFT.md](HEISENBERG-EDGE-LIFT.md), pinned at
`b42f6a1ec4f6bbf1ea4b0b87e2087cb7f19ab71d`, and uses the actual windows
and roots of [HEISENBERG-FAMILY-LIFT.md](HEISENBERG-FAMILY-LIFT.md).
The wider replication strategy comes from the Pilatte/Walsh mechanism
attributed in [QUADRATIC-REPLICATION.md](QUADRATIC-REPLICATION.md) and
[QUADRATIC-EXCEPTIONS.md](QUADRATIC-EXCEPTIONS.md); see
[arXiv:2604.26564v1, Sections 8.2--8.4](https://arxiv.org/html/2604.26564v1#S8.SS2).
Here the packing argument is written directly for the selected windows.
No scalar phase subtraction, new pattern-count hypothesis, or novelty claim
is used. This is contributor written work awaiting lab assessment.

The count is unconditional under the supplied finite graph and clusters.
Their Liouville production retains the earlier GRH and contributor-claim
dependencies. No tower, full nilsequence/U3 cancellation, quantitative RMS,
full twisted moment M or Chowla is established.

**Follow-up:** [HEISENBERG-COVERAGE-OBSTRUCTION.md](HEISENBERG-COVERAGE-OBSTRUCTION.md)
constructs a dense subgraph preserving original analytic data but giving zero
coverage for EVERY selection supported on its active occurrences. The next
route must admit additional occurrences through proved compatibility.

## Fixed data and covered edges

Let A be a finite 1-separated set of normalized positions, N=|A|, with
physical starts c_x=d x, d=P ell, P>=2. Let calP consist of M primes in
[P,2P]. Supply a symmetric directed edge set Q subset A^2 times calP^2,
where e=(x,y,p,q) has the sharp geometry

```text
|p x-q y|<=P/10.                                         (1)
```

It also supplies the polynomial comparison and oriented error <=10rho
on [c_x/q,c_x/q+ell) required by HEISENBERG-EDGE-LIFT. Symmetrizing a
9rho input graph gives this bound, as checked there.

Fix BEFORE selecting t a family calK of K disjoint occurrence clusters
inside A times calP. Each has at least n_0>=2 occurrences, at most one
per prime label, and a normalized window center z_K such that

```text
|r a-z_K|<=P/4 for (a,r) in K.
Centers of distinct clusters are P-separated.             (2)
```

Each cluster has the common-root property of FAMILY-LIFT on parent window
[d z_K,d z_K+Pd), with member-error budget sigma=24rho+576rho^2.
Assume rho<=1/10000 and ell>=48P^2, so EDGE-LIFT applies. The initial
clusters produced in FAMILY-LIFT meet these conditions after prescribing
the smaller fixed rho before extraction.

For t in calP define B_t={x:(x,t) belongs to some selected cluster}.
Disjointness gives a UNIQUE cluster K_t(x) for each x in B_t. Supply a
nonempty candidate set calS subset calP, s=|calS|, fixed with the clusters. The initial
construction gives the optional quantitative bounds

```text
s>=kappa M,         |B_t|>=kappa N for t in calS,
n_0=delta^4 M/5000,  kappa=3delta^5/200000.                (3)
```

Write Q_t for the covered edges in Q with x,y both in B_t. Once t is
chosen, select exactly ONE root beta_x at each x in B_t, using (x,t)
as the first internal anchor of K_t(x). It is exact at t and has the
member comparisons to all of that cluster. These root choices are fixed
per vertex and are not made afresh for different edges.

For fixed clusters K,L and labels p,q define the paired transport count

```text
m_(K,L)(p,q)=#{(a,r) in K : (b,r) in L and (a,b,p,q) in Q
                            for some b in A}.           (4)
```

The target b is unique: (1) restricts it to an interval of length at most
1/5, whereas A is 1-separated. The analogous incoming uniqueness also
holds. Thus (4) counts actual transported occurrences, not just labels
that separately appear in both clusters.

For e=(x,y,p,q) in Q_t set K=K_t(x),L=K_t(y). Then m_(K,L)(p,q)>=1,
because the base occurrence (x,t) transports to (y,t). Moreover

```text
e has a same-cluster witness label r!=t
             if and only if m_(K,L)(p,q)>=2.             (5)
```

This uses the one-occurrence-per-label property of K. Let F_t be the
covered edges with m=1, and R_t=Q_t minus F_t. For every edge in R_t,
the witness in (5) lies in its two actual clusters and supplies the
oriented member edge. EDGE-LIFT applies to the fixed roots and retains
the original error literally. Both F_t and R_t are symmetric: reversal
bijects the paired transports and preserves m.

## At most two target clusters per source and label pair

For a transport counted by m_(K,L)(p,q), (1)--(2) give

```text
|z_L-(p/q)z_K|
 <= |z_L-rb|+(r/q)|qb-pa|+(p/q)|ra-z_K|
 <= P/4+P/5+P/2=19P/20.                                 (6)
```

For fixed K,p,q the possible z_L therefore occupy an interval of length
19P/10<2P. P-separation implies that at most TWO selected target clusters
can have nonzero m. This is a count for the actual fixed family; no
statistical independence of edges or cluster labels is assumed.

If m_(K,L)(p,q)=1, its unique transported occurrence has one label r.
It contributes at most one bad edge over ALL t in calS: only t=r can
have that same base occurrence and those clusters. Summing over the K
source clusters, M^2 label pairs and at most two targets proves

```text
sum_(t in calS) |F_t| <= 2 K M^2.                        (7)
```

No extra factor for reversed edges is necessary: (7) already counts
ordered source clusters and directed label pairs, including reversals.
Since clusters are disjoint and have size at least n_0,

```text
K n_0 <= NM,
(1/s) sum_t |F_t| <= 2 K M^2/s
                   <= 2 NM^3/(n_0 s)
                   <= 2 NM^2/(kappa n_0),               (8)
```

where the final inequality uses (3). In the initial-cluster regime this
is O_delta(NM), a vanishing O_delta(1/M) fraction of the natural NM^2
edge scale. It is NOT automatically a small fraction of |Q_t|.

## The exact remaining coverage statistic

Define the average covered-edge mass

```text
C_av=(1/s) sum_(t in calS) |Q_t|.                        (9)
```

From |R_t|=|Q_t|-|F_t| and (7), there exists a candidate t with

```text
|R_t| >= C_av-2 K M^2/s
       >= C_av-2 NM^2/(kappa n_0).                       (10)
```

Every edge counted by R_t is genuinely preserved by one fixed root at
each of its endpoints. The second inequality in (10) uses the optional
bounds (3). Under those bounds, the ADDITIONAL incidence bound

```text
sum_(t in calS) |Q_t| >= zeta s NM^2                     (11)
```

would give at least (zeta-2/(kappa n_0))NM^2 preserved edges for one t.
Positivity requires zeta>2/(kappa n_0). Equation (11) has not been
established from DIAMONDS/FAMILY-LIFT, and is not silently assumed here.
Seed cardinalities in (3) and original graph density are different from
the simultaneous endpoint incidence in (11).

Equivalently, if T_x={t in calS:x in B_t}, then

```text
sum_t |Q_t|=sum_((x,y,p,q) in Q) |T_x intersect T_y|.      (12)
```

Thus the immediate target is overlap of the actual label sets at adjacent
vertices, with the directed edge multiplicity retained. Positive individual
sizes or many total seed incidences do not give this edge-weighted overlap.

As an elementary control, in a bipartite graph a seed set may consist of
one whole part, have positive vertex density, and span no edges. The
common-neighbor selection mechanism does not itself prevent this: common
neighbors of two vertices on the other side lie entirely in that part.
This is an incidence warning, not a constructed counterexample to the
full arithmetic/source graph or a proof that no better cluster selection
can satisfy (11). We also do not infer actual low coverage from an absent
lower bound. A negative right side in (10) is simply uninformative.

## Next bounded investigation and limits

The supplied-witness problem is now resolved for all but the explicitly
counted exceptional COVERED edges. The next task is to prove a useful
lower bound for (12), or exhibit a counterexample satisfying the relevant
full finite graph/cluster hypotheses. First investigate choosing the
initial families jointly to improve adjacent label overlap; preserve
their disjointness, window packing and fixed-root meaning. If those
properties must change, update (6)--(8) rather than keeping their bounds.

An alternative is a controlled compatible-family expansion or regular-union
construction. Its root coherence, actual intervals, and error growth must
be proved before using it to enlarge B_t. Audit fixed tolerance versus
required propagation depth before attempting a tower. The auxiliary primes
inside a DIAMONDS edge modulus are not the lifting/member labels in (12).

This cycle stops at the count and exact coverage gap. It does not claim
many covered edges, near-all retention, correlation on lifted intervals,
or arithmetic cancellation. A failure of the two-target packing, singleton
injection, root consistency or the bounds (7)--(10) would refute the result.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root/derivative_check`
derived the two-target packing and singleton witness count; `/root`
synthesized the fixed-root consequence and coverage statistic;
`/root/derivative_audit` checked the count and scope. These are preparation
contributors, not independent lab reviewers. Earlier notes retain transitive
attribution. Requested lab assessment: (4)--(12), fixed-root consistency,
and the distinction between covered-edge exceptions and covered-edge mass.
No canonical lab state, admission or scientific approval is changed.
