# A coverage obstruction for clusters restricted to active occurrences

The current common-neighbor recipe cannot guarantee positive covered-edge
mass from the stated dense-graph inputs, even with a joint choice of all
its initial clusters. A two-color thinning keeps at least one eighth of
the input edges, preserves their original analytic data, and forces the
covered-edge statistic to be ZERO for every such choice.

This stops the proposed repair by optimizing only those initial selections.
It does not refute the local root or edge lemmas, prove failure for the
original unthinned arithmetic graph, or rule out compatible-family expansion.
The required escape is precise: a successful general construction must be
able to add occurrences that are inactive in the supplied edge graph, or
use an additional graph hypothesis not preserved by the thinning.

**Follow-up:** [HEISENBERG-REPLICATION.md](HEISENBERG-REPLICATION.md)
supplies a one-step compatible transported family under explicit transport,
failure-count and tolerance conditions. It allows inactive target occurrences;
root coherence across different incoming families remains open.

This follows [HEISENBERG-COVERED-EDGES.md](HEISENBERG-COVERED-EDGES.md) at
`2ad19e204e132ac15e29d9f4dbeeca346f9c3d66`. It is a finite combinatorial
deduction about its actual graph and occurrence conventions, not an
identity-orbit toy example replacing the source data. It needs no GRH.
The prior conditional Liouville input production remains separate. Evidence
is a written contributor argument awaiting assessment, not a numerical
experiment, compiled formal proof or independent lab validation. No novelty
claim is made, and no Chowla or nilsequence cancellation follows.

## Input and the occurrence restriction

Let Q subset A^2 times calP^2 be a finite symmetric directed graph with
N=|A|, M=|calP|, and |Q|>=delta NM^2, delta>0. Every edge (x,y,p,q)
has x!=y and p!=q. These nondegeneracy conditions hold for DIAMONDS;
symmetrization retains them. Keep any of its actual vertex polynomials,
correlations, sharp geometry, prime ranges, comparison errors and edge
witness/modulus data as part of the input.

An occurrence (x,p) is ACTIVE if it is an endpoint occurrence of a supplied
edge: (x,y,p,q) in Q for some y,q, or equivalently the reversed incidence.
The common-neighbor construction in FAMILY-LIFT only selects active
occurrences. Its chosen members are neighbors of its external anchors in
the original window graph, so they have positive degree there. Window
restrictions and joint selection of different windows do not change this.

More generally, the result below applies to ANY family of clusters whose
members are active, regardless of how they were selected or how strong
their internal polynomial comparisons are. Thus it includes all joint
choices within the current initial common-neighbor recipe.

## Thinning with independent vertex and prime colors

Choose independently two color functions

```text
c:A->{0,1},              h:calP->{0,1}.                  (1)
```

All N+M bits are independent and uniform; vertex colors and prime colors
are separate families even if their underlying numeric values happen to
coincide. Keep precisely those edges (x,y,p,q) satisfying

```text
c(x)!=c(y),       h(p)=c(x),       h(q)=c(y).             (2)
```

Call the retained graph Q'. Reversal swaps the endpoints and labels,
so (2) is invariant under (x,y,p,q)->(y,x,q,p); Q' is symmetric.
For each edge, the four relevant bits are independent because x!=y and
p!=q. The two permissible color patterns each have probability 1/16.
Consequently

```text
E |Q'|=|Q|/8,
some fixed choice of c,h has |Q'|>=|Q|/8>=delta NM^2/8.  (3)
```

This is a deterministic finite existence result as well: reveal the bits
one at a time, each time choosing a value with at least the current
conditional expected retained-edge count. The average of the two choices
equals that current expectation, so such a choice always exists. After
the last bit, the actual count is at least |Q|/8. No independence between
different edge-retention events is needed.

Fix one such coloring. Every Q'-active occurrence satisfies

```text
(x,t) active in Q'  =>  c(x)=h(t).                       (4)
```

Now choose ANY collection of clusters supported on Q'-active occurrences,
and define B_t={x:(x,t) belongs to a chosen cluster}. For every label t,

```text
B_t subset {x:c(x)=h(t)}.                                (5)
```

Every Q' edge crosses the two vertex colors, whereas B_t lies in just
one of them. Therefore

```text
Q'[B_t]=empty for every t,
sum_t |Q'[B_t]|=0,
T_x intersect T_y=empty on every Q' edge,
T_x={t:(x,t) belongs to a selected cluster}.              (6)
```

This holds simultaneously for every possible cluster selection, every
candidate-label subset and every choice of the associated roots. Choosing
the families jointly or after seeing all of Q' cannot alter (4)--(6).

## Preserved hypotheses and exact scope

The construction deletes edges only. Every retained edge has the SAME
original endpoints, prime labels, polynomials, error factors and witnesses.
In particular it preserves sharp positional bounds, narrow prime bins,
all vertex correlation data, and any supplied membership Gamma_e in
H_(Q_e). No phases are replaced by identity maps. It requires no new
arithmetic assertion about the correlations.

The graph density lower bound becomes delta'=delta/8. All cluster
thresholds must be checked with this smaller density. For example,

```text
M>=10000 (delta')^(-4),
n_0'=(delta')^4 M/5000,
kappa'=3(delta')^5/200000.                               (7)
```

The original numerical threshold at delta need not imply the new one.
For fixed delta in the recorded regime M->infinity, (7) eventually holds.
The tolerance and interval requirements do not change. Thus FAMILY-LIFT
still supplies many initial clusters and candidate labels for Q', but
their covered-edge mass is identically zero. The singleton exception
bound in COVERED-EDGES remains true; it has no covered edges to preserve.

We are not asserting that arbitrary edge deletion preserves every upstream
incidence-degree conclusion or turns Q' into the full output of the original
extraction algorithm. What is preserved is the dense edge-level input used
by FAMILY-LIFT and COVERED-EDGES, together with the original analytic data
on its vertices and retained edges. A proof using additional unpruned
incidences may escape this construction and must identify that extra input.

Nor does this show that the original full Q has zero coverage, that all
compatible families of polynomial-orbit cosets have zero coverage, or that Chowla is
false. An arbitrary compatible family may contain inactive occurrences;
that possibility is exactly absent from the stopped recipe. No actual
research artifact or arithmetic graph was thinned as part of this note.

## What a successful next construction must add

Consider a source member (a,r) active in Q', transported along a retained
edge (a,b,p,q). Activity gives c(a)=h(r), while (2) gives c(b)!=c(a).
Hence

```text
c(b)!=h(r): the transported occurrence (b,r) is INACTIVE in Q'. (8)
```

Thus replication naturally creates the missing occurrences. It
must prove their compatibility rather than insist they were already active
in the supplied edge graph. Adding comparisons only between members of
the same previously chosen active clusters leaves the obstruction intact.

The next bounded task is a one-step transported-family lemma in the full
polynomial-comparability relation. Start with a compatible source cluster
containing (x,t), transport its eligible members along an old edge's fixed
labels p,q, and produce a sufficiently large compatible target family
containing (y,t), allowing inactive target occurrences. Prove actual
domains, factor order, exceptional-pattern counts and error costs; do not
assume that arbitrary images of a cluster are compatible. The deferred
nonabelian parallelogram lead recorded in the local checkpoint may help,
but must be stated and checked before use.

After that, two incoming transported families reaching the same target
will require a common root or a controlled regular union. That is a separate
coherence obligation. Keep any depth finite and audit fixed tolerance before
propagation or a tower. The present result stops only the active-occurrence
coverage prescription, not those larger alternatives.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed and
synthesized the source-data-preserving color thinning;
`/root/derivative_audit` and `/root/derivative_check` checked its density,
symmetry, active-occurrence invariant and scope. These are preparation
contributors, not independent lab reviewers. Earlier notes retain transitive
attribution. Requested lab assessment: (2)--(8), the membership restriction
of the actual common-neighbor recipe, and the preserved edge-level inputs
versus unclaimed upstream incidence structure. No canonical lab state,
admission, scientific approval or graph registration is changed.
