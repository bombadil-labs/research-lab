# Selecting a common Heisenberg root without a fiber-size loss

Two coprime anchors select one root, rather than pigeonholing over its
p^5 possible values. A finite family with comparisons to both anchors
then retains ALL its members and the first anchor's error exactly. A
second lemma constructs the required comparisons from two external common
neighbors. Both statements require explicitly aligned physical domains.

**Follow-up:** [HEISENBERG-EDGE-LIFT.md](HEISENBERG-EDGE-LIFT.md) preserves
cross-cluster edges from supplied compatible member-pair witnesses, with
explicit domain and fixed-tolerance costs. Selecting enough such witnesses
remains unresolved.

This continues [HEISENBERG-ROOTS.md](HEISENBERG-ROOTS.md), pinned at
`3b4685680fc5765a04bf1817e1bbeebf5e29267a`. It is local written contributor
work awaiting assessment, not independent lab validation or formal proof.
The algebra is unconditional under its inputs; a Liouville application
would inherit the earlier GRH and contributor-claim dependencies. No graph
tower, nilsequence/U3 cancellation, quantitative RMS, M or Chowla follows.

The polynomial comparison framework and nonabelian Bezout background are
MRTTZ [arXiv:2007.15644v3, Definition 4.9 and Appendix C](https://arxiv.org/html/2007.15644v3).
The common-neighbor strategy is already used in
[QUADRATIC-INITIAL-CLUSTERS.md](QUADRATIC-INITIAL-CLUSTERS.md), with its
Pilatte/Walsh attribution. We check the noncommutative algebra and domains
here; the scalar lifting formulas are not imported. No novelty is claimed.

## Conventions and a bijection between fibers

Use calP, Lambda, H_s, K_s and D_s from HEISENBERG-ROOTS. All equalities
of polynomial maps below hold for every real argument. Orbit equalities
mean equality of right-action cosets g Lambda, conventionally left cosets.
For an interval J and positive a, J/a={x/a:x in J}.
Write ||log e||_(H,I) for max_(0<=j<=2) sup_I H^j |(log e)^(j)|_infinity.

For a point x in calP/Lambda let F_p(x)={b:D_p b=x}. For coprime positive
integers p,q, the map

```text
D_q: F_p(x) -> F_p(D_q x)                                (1)
```

is a bijection. It maps into the stated fiber because dilations commute.
If two roots have the same image, their representative quotient lies in
both K_p and K_q, hence in Lambda by HEISENBERG-ROOTS. Thus (1) is
injective. Both fibers have exactly p^5 elements, so it is surjective.
No normality, additive kernel or group law on a fiber is used.

## Two-anchor family lift

Let J be a half-open real interval of length L. A finite family consists
of occurrences (g_i,r_i), with g_i in calP and prime labels r_i in [P,2P],
P>=2. Repeated labels are allowed. Fix occurrences (g_a,p),(g_b,q) with
p!=q. Suppose 0<rho<=1/16, and supply

```text
D_q g_a = e_ab D_p g_b gamma_ab,
D_r g_a = e_ai D_p g_i gamma_ai,
D_r g_b = e_bi D_q g_i gamma_bi,       r=r_i,             (2)
```

where all gamma factors are in Lambda. The log-C2 norms of e_ab,e_ai,e_bi
are at most rho on J/(pq), J/(pr), J/(qr), at scales L/(pq), L/(pr),
L/(qr), respectively. Supply these comparisons for EVERY member, including
repeated-label occurrences. Identity self-comparisons may be used. Assume

```text
L/r >= 3pq for every member i.                           (3)
```

There is a selected root beta Lambda such that D_p beta Lambda=g_a Lambda
and, for every i, some eta_i in Lambda satisfies

```text
D_r beta(x)=e_ai(x/p) g_i(x) eta_i(x).                    (4)
```

Its left log-C2 budget on J/r, at scale L/r, is at most rho. More strongly,
the actual first-anchor error in (2) is retained, so any sharper individual
budget survives. There is no loss of members and no factor p^5 in a count.

To select beta, set E(t)=e_ab(t/p). The point E g_b Lambda belongs to
F_p(D_q g_a Lambda), by the first line of (2). Apply (1) to obtain the
unique root satisfying both

```text
D_p beta=g_a h_p,       D_q beta=E g_b h_q,
h_p,h_q in Lambda.                                       (5)
```

Uniqueness here refers to these prescribed anchor cosets, including the
chosen e_ab. We do not assert uniqueness among all approximate solutions.

For a member i put U=D_r beta,V=g_i. Using (2) and (5) gives

```text
D_p U = e_ai D_p V (gamma_ai D_r h_p),
D_q U = [e_ab(r t/p)e_bi(t)] D_q V (gamma_bi D_r h_q).    (6)
```

Integer dilation preserves Lambda, so the right factors are integral.
Pull (6) back to the SAME interval J/r. Its two left errors become

```text
e_ai(x/p),          e_ab(r x/(pq)) e_bi(x/q).              (7)
```

Each individual log factor in (7) has scaled C2 norm at most rho:
the argument and derivative-scale transformations match its input domain
exactly. Step-two BCH and the bound
||[A,B]||_C2<=8||A||_C2||B||_C2 give the product budget
2rho+4rho^2<1/4. The first error is also at most 1/4. By (3), J/r
contains three multiples of pq. HEISENBERG-ROOTS applies to (6) and gives
(4), retaining the first error literally. This proof is simultaneous for
all members, not a sequence of branch choices.

## Two external common neighbors supply a complete family

This avoids requiring triangles in the original graph. Let (g_i,r_i),
i in T, have prime labels in [P,2P], and two external anchors (v,p),(w,q)
have distinct prime labels in that range. Suppose, for every i,

```text
D_p g_i = a_i D_(r_i) v alpha_i,
D_q g_i = b_i D_(r_i) w beta_i,        alpha_i,beta_i in Lambda. (8)
```

The errors a_i,b_i have log-C2 norm at most rho_0<=1/64 on J/(p r_i),
J/(q r_i), with scales equal to the corresponding interval lengths.
Assume

```text
L/(r_i r_j)>=3pq for all i,j in T.                       (9)
```

Then EVERY ordered pair has a comparison

```text
D_(r_j)g_i = c_ij D_(r_i)g_j gamma_ij,   gamma_ij in Lambda,
c_ij(x)=a_i(r_j x/p) a_j(r_i x/p)^(-1),
||log c_ij||_(L/(r_i r_j),J/(r_i r_j)) <= sigma,
sigma=2rho_0+4rho_0^2 <= 1/16.                           (10)
```

Indeed set U=D_(r_j)g_i,V=D_(r_i)g_j. Eliminating the shared polynomial
D_(r_i r_j)v from the p-comparisons in (8) gives

```text
D_p U = A_p D_p V B_p,
A_p(t)=a_i(r_j t)a_j(r_i t)^(-1),
B_p(t)=alpha_j(r_i t)^(-1)alpha_i(r_j t) in Lambda.       (11)
```

The analogous q-relation uses b_i,b_j and beta_i,beta_j. On the physical
interval J/(r_i r_j), both pulled-back left factors have C2 budget sigma,
by exactly matching domains and BCH. Condition (9) permits the two-prime
lemma, which keeps A_p(x/p) unchanged and proves (10). No anchor v-w edge
or common auxiliary-prime witness intersection is needed.

If T contains at least two distinct labels, choose those as the internal
anchors in (2), using (10). Provided (3) also holds for those anchors,
the family lift retains all of T with budget sigma. One convenient joint
sufficient condition for (3) and (9) is

```text
L>=48P^4.                                               (12)
```

This follows from r_i r_j p q<=16P^4 and r_i p q<=8P^3,
with P>=2. Two external neighbors therefore suffice; a graph being
triangle-free is not an obstruction to this mechanism.

## A control: one anchor alone does not select a branch

Fix coprime primes p,q. Let x=Lambda and take all p^5 roots beta_h in
F_p(x). Set g_h Lambda=D_q beta_h Lambda. These are distinct by (1),
yet every g_h satisfies D_p g_h Lambda=D_q x. Thus one anchor with
label p has exact zero-error comparisons to all p^5 members of label q.
Any chosen p-root matches only ONE of those members exactly. Equal
multiplicity copies give the same 1/p^5 retained fraction.

This refutes a uniform zero-error root selection from a lone star with
repeated labels. It is an abstract polynomial-orbit control, not a
counterexample to the separated DIAMONDS graph or to a distinct-label
two-neighbor construction. The extra comparisons in (2) or (8) remove
precisely this freedom. A lone repeated label also cannot give uniqueness.

## Producing many families from the current graph

[HEISENBERG-DIAMONDS.md](HEISENBERG-DIAMONDS.md) supplies fixed orbit
representatives, many labelled edges, errors <=9rho on edge intervals
[w_i/r_j,w_i/r_j+ell), and integral right factors (indeed in H_(Q_e)).
The following window construction supplies the common domains. Discarding
the stronger H_(Q_e) membership is legitimate here, but no conclusion about
preserving those moduli through a tower is made.

Normalize A={w/d}, a finite 1-separated set, and write N=|A|. Let calP
be the M primes in [P,2P]. Suppose the supplied directed edge set Q has
at least delta N M^2 elements, 0<delta<=1, each satisfying

```text
|p x-q y|<=P/10,
D_q g_x=E D_p g_y Gamma,   Gamma in Lambda,
||log E||_(ell,[dx/q,dx/q+ell))<=9rho,   ell=d/P.         (13)
```

The DIAMONDS geometry is stronger than (13). Assume

```text
rho<=1/768,       ell>=48P^2,       M>=10000 delta^(-4).   (14)
```

Then there are at least 3delta N/20 pairwise disjoint occurrence clusters,
each of size at least delta^4 M/5000, with at most one occurrence of each
prime label. Each cluster admits a common root by (4), with left log-C2
budget at most

```text
sigma=24rho+576rho^2<=1/16.                              (15)
```

Disjointness is in A times calP, not necessarily in base vertices. There
are at least 3delta^5 M/200000 candidate lifting primes, each occurring
in clusters at at least 3delta^5 N/200000 distinct base vertices. This is
a supply of possible labels; no globally preferred label is selected.

Here are the domain and count details. For real z put

```text
V_z={(x,p): |p x-z|<=P/4},    Q_z=Q cap (V_z times V_z),
J_z=[dz,dz+Pd).                                          (16)
```

There is at most one occurrence of each prime label in V_z by separation,
so |V_z|<=M. Each occurrence belongs to windows of measure P/2, while an
edge of (13) belongs to windows of measure at least 2P/5. Consequently

```text
integral |V_z| dz=(P/2)NM,
integral |Q_z| dz >= (2/5)delta PNM^2.                    (17)
```

Let epsilon=delta^2/25 and B={z:|Q_z|>=epsilon M^2}. Outside B,
|Q_z|<=sqrt(epsilon) M |V_z|, since |Q_z|<=|V_z|^2. Its integral is
at most delta PNM^2/10. Since |Q_z|<=M^2, measure(B)>=3delta PN/10.
A maximal P-separated set Z in B has |Z|>=3delta N/20; its occurrence
windows are pairwise disjoint.

Fix z in Z and forget edge orientations, joining distinct occurrences
if either directed edge is present. If S is the degree sum, then
S>=|Q_z|-|V_z|>=epsilon M^2/2>=2|V_z|. The assumptions (14) imply
epsilon M>=4. Counting ordered pairs of neighbors and using Cauchy gives

```text
sum_v deg(v)(deg(v)-1) >= S^2/(2|V_z|)
                         >=epsilon^2 M^3/8.             (18)
```

There are at most M^2 ordered distinct vertex pairs. Hence two external
anchors in V_z have a common neighborhood T_z of size at least
epsilon^2 M/8=delta^4 M/5000. By (14) this is at least two. Every label
in the window is distinct, so both the external and internal anchor pairs
have coprime labels. No edge between external anchors is required.

It remains to justify the new edge domains before applying (8). For an
edge ((x,p),(y,q)) in the window and t in J_z/(pq), the normalized argument
on its original interval in (13) is

```text
(t-dx/q)/ell = P(pqt/d-px)/(pq) in [-1/4,5/4].           (19)
```

The new interval scale relative to ell is P^2/(pq)<=1. Every coordinate
of log E has degree at most two. Taylor expansion from the nearest old
endpoint bounds its value by (1+1/4+1/32)9rho, its first normalized
derivative by (1+1/4)9rho, and its second by 9rho. Endpoints follow by
continuity for a half-open interval. Thus the new log-C2 norm is at most
(41/32)9rho<12rho. Reversal uses E^(-1) on the left and Gamma^(-1)
on the right; log E^(-1)=-log E. It introduces no conjugation or extra
loss, and (19) still uses the original source occurrence in the window.

All ordered edges on V_z therefore have the common-parent domains in
(8) with rho_0=12rho<=1/64. Since |J_z|=Pd=P^2 ell>=48P^4, condition
(12) holds. Apply (10) to T_z, then (4) with any two of its occurrences
as internal anchors. This proves the cluster conclusion and (15) without
discarding a member after choosing T_z.

Finally the number of selected occurrences is at least
3delta^5 NM/100000. A prime occurs in at most N clusters, at distinct
base vertices, because the occurrence clusters are disjoint. With
t=3delta^5 N/200000, primes occurring fewer than t times contribute
at most Mt occurrences. The remaining primes number at least
3delta^5 M/200000. This proves the candidate-label assertion.

For DIAMONDS take delta=alpha_0^2/40. A sufficiently small FIXED rho in
(14) is allowed by extraction, with corresponding fixed density costs.
The recorded ell>=const D^(.71), P<=D^(.1), and M tending to infinity
eventually meet (14). There is no tolerance shrinking with scale here.

## Next bounded task and remaining scope

This supplies many initial clusters and their local roots, not a graph
on those roots with most original edges retained. Next determine the
exceptional-edge/replication estimate needed to select a common lifting
prime and retain cross-cluster comparisons, with explicit source and target
intervals, factor order, error growth and counts. Compare the precise
obligations in QUADRATIC-EDGE-LIFT and QUADRATIC-REGION-LIFT; do not assume
their commuting phase subtraction survives in this coset space. Stop at
one checked cross-cluster lemma or obstruction before iteration.
No correlation on an enlarged parent interval is asserted for beta; the
original g_i remain the correlated objects.

Falsifiers include failure of fiber injectivity, the factor order in
(6)/(11), common-domain bounds, or a family satisfying (2)--(3) without
(4). Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` prepared the
family and common-neighbor deductions; `/root/derivative_audit` and
`/root/derivative_check` contributed algebra and input-boundary checks.
These are preparation contributors, not independent lab reviewers.
Earlier notes retain transitive attribution. Requested lab assessment:
check (1)--(19), all coset and factor orders, window domains and counts,
and initial clusters versus retention between clusters. No canonical lab
state changes.
