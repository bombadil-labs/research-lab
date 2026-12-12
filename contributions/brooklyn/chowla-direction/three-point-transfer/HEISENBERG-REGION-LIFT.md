# Exact-error Heisenberg roots on a finite reachable region

One fixed root at each vertex of a finite reachable region preserves every
internal retained edge, including its original left error. An explicit
finite parameter ladder puts all the necessary source and target families
inside the same terminal eligible class. A cut of the region also has a
controlled absolute boundary. Neither internal edge density nor growing
tower height follows from this statement alone.

**Follow-up:** [HEISENBERG-LIFT-OR-RESTRICT.md](HEISENBERG-LIFT-OR-RESTRICT.md)
proves a conditional density alternative with a sharper density-weighted
boundary budget, then shows that the recorded extraction/seed and backward-
tolerance certificates cannot close their coupled depth prescription.
That limitation concerns those sufficient certificates, not actual density.

This continues [HEISENBERG-LIFT-EXCEPTIONS.md](HEISENBERG-LIFT-EXCEPTIONS.md),
at `43710916fa79ccc90e797573859a513889f7e24f`, using the contributor
[COVERING](HEISENBERG-COVERING.md), [REPLICATION](HEISENBERG-REPLICATION.md)
and [EDGE-LIFT](HEISENBERG-EDGE-LIFT.md) claims. The finite-region strategy
is Cedric Pilatte,
[arXiv:2604.26564v1, Section 8.4, Claims 1--2 and the root construction](https://arxiv.org/html/2604.26564v1#S8.SS4),
as organized in [QUADRATIC-REGION-LIFT.md](QUADRATIC-REGION-LIFT.md).
The argument below supplies the noncommutative domain budgets and a
compatible finite tolerance schedule. These local dependencies are not
independently re-proved here. No novelty claim is made.

This is written contributor mathematics awaiting lab assessment, not
independent validation, a numerical experiment or a compiled formal proof.
It needs no GRH under the supplied finite inputs. Producing the Liouville
inputs still inherits GRH and the earlier contributor quadratic claims.

## Inputs and finite schedule

Use finite nonempty normalized 1-separated A, N=|A|, physical centers
c_x=d x, d=P ell, P>=2, M prime labels calP in [P,2P], and fixed Heisenberg
polynomial maps g_x. Lambda is the integral polynomial subgroup. The
relation R(C,epsilon) and log-C2 norm are exactly those of REPLICATION:

```text
|r c_x-s c_y|<=CPd,
D_s g_x=E D_r g_y gamma,                       gamma in Lambda,
||log E||_(ell,[c_x/s,c_x/s+ell))<=epsilon.                (1)
```

Completeness requires every ordered pair, including equal labels. Fix
a symmetric graph Q subset A^2 times calP^2 with |p x-q y|<=P/10.
For EACH oriented e=(x,y,p,q) in Q, supply an actual error E_e and
integral Gamma_e with

```text
D_q g_x=E_e D_p g_y Gamma_e,
||log E_e||_(ell,[c_x/q,c_x/q+ell))<=epsilon_0.            (2)
```

Original and reversed errors are supplied separately. The conclusion
will preserve each supplied E_e, not replace it by an inverse estimate.

Fix a nonempty candidate set calS subset calP, s=|calS|, and positive
alpha,sigma. For each t in calS supply a seed set B_t of size at least
sigma N. Every x in B_t must lie at occurrence (x,t) in a complete
(C_0,epsilon_0)-cluster of size at least alpha M, with C_0>=1. These
are actual families in A times calP, fixed before choosing t. The
FAMILY-LIFT construction can be used when its hypotheses hold, but
candidate and seed existence is explicit input here.

Fix an integer L>=0, 0<tau<=1, and 0<eta<=alpha(tau/2)^L. Put

```text
C_k=48^k C_0                              (0<=k<=L+1),
epsilon_(k+1)=5*10^12 C_k^10 epsilon_k     (0<=k<=L),
C_*=C_(L+1),     epsilon_*=epsilon_(L+1),
eta_*=tau eta/2.                                        (3)
```

A sufficient input tolerance and scale/size certificate is

```text
0<epsilon_0<=10^(-40)(5*10^12)^(-L)
                 C_0^(-10L-18)48^(-5L^2-13L),
ell>=48P^2,          eta_* M>=2(2C_*+1).                  (4)
```

To check (4), expand the recurrence:

```text
epsilon_k=epsilon_0(5*10^12)^k C_0^(10k)48^(5k(k-1)).
epsilon_k<=10^(-40)C_k^(-18)                 (0<=k<=L),
epsilon_*<=5*10^(-28)C_L^(-8)<=10^(-12)C_*^(-8).         (5)
```

The most restrictive active inequality is the one at k=L; inserting
C_L=48^L C_0 gives (4). The terminal inequality follows from
5*10^(-28)*48^8<10^(-12). Thus all active and terminal COVERING tests
and all active REPLICATION smallness tests hold. The tolerances and
geometries increase with k. For each active level let D_k=4C_k and
e_k=epsilon_(2,k), using COVERING's three-step closure recurrence at
(C_k,epsilon_k). Then e_k>=epsilon_k>=epsilon_0, so (2) supplies the
required R(D_k,e_k) comparisons for all oriented Q edges. The replica
error satisfies nu_k<=4.67140608*10^12 C_k^10 epsilon_k<=epsilon_(k+1).

Apply LIFT-EXCEPTIONS with regularity levels 0,...,L,* and active levels
0,...,L only. Use eta at every active level, eta_* at the terminal,
and fraction tau at every active level. Set

```text
T_(1,k)=tau eta M/100,
T_(2,k)=(tau eta M)^2/100.                               (6)
```

The terminal size condition implies all preceding size conditions:
tau eta M=2eta_*M>=8C_*+4>4D_k+2, and eta M exceeds the active
COVERING thresholds. No replication at the terminal level is required.

For the fixed covers, let W_k be their actual total incidence and I_k
their actual irregular-occurrence count, including k=* for regularity.
Define

```text
E_v=(1/s)(sum_(k=0)^L I_k+I_*),
E_t=(M^2/s)sum_(k=0)^L tau W_k,
E_p=2 sum_(k=0)^L [117D_k^3 NM^2/T_(1,k)
                   +1053D_k^5 NM^3/T_(2,k)],
Delta=8M^2 E_v+E_p+8E_t.                                (7)
```

Assume E_v<=sigma N/8 to keep at least half the seeds. Any desired
smallness of Delta is a separate condition, not automatic from (4).

## Region and conclusion

LIFT-EXCEPTIONS selects t in calS, a regular vertex set A_reg and
symmetric R subset Q with |Q minus R|<=Delta. Let A_0=B_t intersect
A_reg; then |A_0|>=sigma N/2. In the undirected adjacency graph of R
on A_reg, let V_j contain every vertex at distance at most j from A_0.
Isolated seeds are included; unreachable vertices are excluded.

There are fixed polynomial roots beta_x for every x in V_L with

```text
D_t beta_x=g_x h_x,                         h_x in Lambda,
D_q beta_x(z)=E_e(z/t)D_p beta_y(z)gamma'_e,  gamma'_e in Lambda,
  for EVERY e=(x,y,p,q) in R internal to V_L.             (8)
```

Set c'_x=t c_x, ell'=t ell, d'=t d. The normalized positions remain x.
The error E_e(z/t) has exactly the old anchored normalized log-C2 bound
on [c'_x/q,c'_x/q+ell'). Every sharper derivative, zero or asymmetric
budget supplied for E_e is retained. Sharp positional bounds also persist.
Both directions are covered with their own supplied errors. At most Delta
old Q edges internal to V_L are excluded from this preservation assertion.
This is an absolute count, not a relative internal-density guarantee.
No stronger H_Q membership or Liouville correlation on an enlarged interval
is asserted.

## Propagating eligibility and fixing the terminal roots

A vertex at distance k<=L has a complete (C_k,epsilon_k)-cluster through
(x,t), of size at least alpha M(tau/2)^k. At k=0 this is supplied by its
seed family. For a distance-k vertex x and an R edge to a distance-(k+1)
vertex y, the source family has size at least eta M. The active-k cover
provides K containing (x,t) with size AT LEAST that of this family.
This uses COVERING's cardinality domination, not containment of the
entire source family in K.

The cover K is complete R(4C_k,e_k). LIFT-EXCEPTIONS and (6) replicate
it along the edge to a family through (y,t) with size at least tau|K|/2
and relation R(48C_k,nu_k). By (3)--(5) this is a valid next-level
(C_(k+1),epsilon_(k+1))-cluster. Its members have actual source
preimages under the same p,q. All transport comparisons use Q and the
full original A; auxiliary members need not be in A_reg or V_L.
Induction proves the assertion.

Every such family is also terminal-eligible: C_k<=C_*, epsilon_k<=epsilon_*,
and its size is at least eta M>=eta_* M. For each x in V_L, let U_x be
the union of ALL terminal (C_*,epsilon_*)-clusters of size at least
eta_* M through (x,t). It is nonempty by propagation and regular by
the simultaneous selection. Choose its canonical parent

```text
J_x=[t c_x,t c_x+Pd),             W=Pd=P^2 ell.
```

COVERING gives one root beta_x exact at (x,t), with comparisons

```text
D_r beta_x=a_(x;u,r) g_u A_(x;u,r),       A_(x;u,r) in Lambda,
||log a_(x;u,r)||_(W/r,J_x/r)<=epsilon_*  for all (u,r) in U_x. (9)
```

These are the ORIGINAL terminal epsilon_* member bounds, rather than
the larger coarse complete-union budget used to establish existence.
Every member lies in some eligible BASE cluster through (x,t), so the
first-anchor comparison can be retained literally. The same observation
gives the sharper anchored geometry

```text
|r c_u-t c_x|<=C_* Pd                      for (u,r) in U_x. (10)
```

The complete union has diameter parameter 8C_*, but (10) uses the
individual base cluster containing both occurrences. Every eligible
cluster has at least two labels by (4). Fix one representative beta_x
once for each x, before checking incident edges. Changing its representative
within the root coset changes only integral right factors, not (9)'s errors.

## Actual witnesses and enlarged-domain edge preservation

Fix e=(x,y,p,q) in R internal to V_L. The propagated cluster at x can
be treated as an active-L cluster, by monotonicity and its size>=eta M.
Take a size-dominating active-L cover K through (x,t), and replicate it
along e. The resulting S' through (y,t) has relation R(C_*,nu_L) with
nu_L<=epsilon_* and size>=tau eta M/2=eta_* M. Also K itself is
terminal-eligible: its parameter is 4C_L<C_*, e_L<=nu_L<=epsilon_*,
and |K|>=eta M. Consequently K subset U_x and S' subset U_y.

Choose (b,r) in S' with r!=t, which exists by (4) and the terminal
per-label multiplicity bound 2C_*+1. Its actual preimage (a,r) lies
in K, with a supplied Q edge (a,b,p,q). Using the roots already fixed,
write

```text
D_r beta_x=a_0 g_a A,       D_r beta_y=b_0 g_b B,
D_q g_a=F D_p g_b C,                     A,B,C in Lambda. (11)
```

Here a_0,b_0 have bound epsilon_* on J_x/r,J_y/r at scale W/r, and
F is the chosen original witness error with bound epsilon_0<=epsilon_*
on [c_a/q,c_a/q+ell). The ordered pulled-back auxiliary error is

```text
a_0(qz/r) F(z/r) b_0(pz/r)^(-1),
I=[t c_x/q,t c_x/q+t ell),               H=t ell.         (12)
```

Its actual domain costs are as follows. Normalized arguments are measured
in each factor's old interval, and scale ratios refer to old norm scales.

| Factor | Normalized argument range | Scale ratio | Log-C2 bound on I |
| --- | --- | --- | --- |
| a_0(qz/r) | [0,4] | <=4 | 16epsilon_* |
| F(z/r) | [-C_*,C_*+2] | <=2 | 6C_*^2 epsilon_* |
| b_0(pz/r)^(-1) | [-1/5,21/5] | <=4 | 17epsilon_* |

The middle offset is (t c_x-r c_a)/(qr ell), at most C_* by (10),
since Pd=P^2 ell and qr>=P^2. The target member factor's starting
offset is t(p c_x-q c_y)/(qPd), at most 1/5 by the SHARP BASE edge.
The source member factor starts exactly at its old interval's left end.
The respective length ratios are qt/P^2,t/r,pt/P^2, giving the table.

For a degree-two logarithmic coordinate, extension to distance v from
the old interval costs at most 1+v+v^2/2 in value, 1+v in its normalized
first derivative, and one in its second. Include the new derivative
scale ratios above. For F, v<=C_*+1 gives a maximum <=6C_*^2;
the two other ranges give 16 and 17. Inversion only negates the logarithm.
Thus every factor is bounded by b=20C_*^2 epsilon_*. Step-two BCH gives

```text
||log(auxiliary error)||_(H,I)<=3b+12b^2,
b<=2*10^(-11)C_*^(-6),
3b+12b^2<=6*10^(-11)+4.8*10^(-21)<1/4.                  (13)
```

The old pulled error E_e(z/t) has its original norm<=epsilon_0<1/4
on I. The interval has length t ell>=3tr, because ell>=48P^2 and r<=2P,
and hence contains three distinct multiples of tr. The ordered identity
in EDGE-LIFT and the two coprime dilation labels t,r now give (8),
retaining E_e(z/t) literally. No commuting of group factors is used.

This proves (8) for every oriented internal edge with the SAME roots.
Alternatively, reverse this witness: (b,r) has anchored geometry (10)
at y, and Q supplies its original reverse witness error. The same table
and (13) apply on the reverse lifted interval, retaining the original
reverse base error. No extra factor, root choice or reverse error growth
is required. The terminal member bounds suffice; invoking a finer root
for each cover or replica is unnecessary for this edge argument.

## Boundary and fixed-depth costs

For L>=1, some j in {0,...,L-1} satisfies

```text
#{e in R: exactly one endpoint in V_j}<=|R|/L,
#{e in Q: exactly one endpoint in V_j}<=|R|/L+Delta.       (14)
```

Distances of adjacent vertices differ by at most one. Each directed
labeled R edge therefore crosses at most one of these cuts; unreachable
vertices cross none, and no edge connects a reachable vertex to an
unreachable one. Sum the crossing counts and average over j. Both
orientations are counted separately throughout, so there is no additional
factor of two. Add |Q minus R| to obtain the second inequality. Restrict
the fixed roots to V_j; all its internal R edges are preserved and it
still contains at least sigma N/2 vertices.

The conditions are compatible for FIXED L, supplied C_0,alpha,sigma and
input analytic/seed data. If s>=kappa M and |Q|>=delta NM^2, the exact
exception formula in LIFT-EXCEPTIONS gives

```text
Delta/(NM^2)<=16(L+1)tau/kappa+O_fixed(1/M).              (15)
```

The remainder is its explicit equation (14), with eta_k=eta, eta_*=tau eta/2
and active indices 0,...,L. First fix geometry and tolerance (4), then
obtain the supplied graph/candidate/seed data and their positive constants.
Choose tau small enough for the desired old-edge loss, choose
eta<=alpha(tau/2)^L, and finally increase M to pay the explicit exceptional
and size thresholds. This ordering does not require extraction density
to survive a later tightening of tolerance. It is still conditional on
the input construction supplying such data at those scales.

The boundary bound is absolute and gives no lower bound on the internal
edge count of V_j. Nonempty seeds can be isolated. The next bounded task
is the density alternative: combine preserved internal edges, (14),
and restrictions of Q to obtain a valid lift-or-restrict statement with
the exact seed, exception and depth costs. Only after that should a
scale-compatible iteration be attempted.

The sufficient input tolerance in (4) decreases as exp(-O(L^2)) for fixed
C_0. Shrinking eta also enlarges COVERING's H_K. Therefore the finite
construction cannot be read as uniform in growing depth or as preserving
an extraction density independent of L. These are certificate costs,
not lower bounds on actual errors or an impossibility theorem.
In particular, if a later density argument chooses L from the extracted
seed fraction or density, and those quantities depend on epsilon_0(L),
that parameter dependence must be resolved. The fixed-L ordering above
does not by itself solve such a coupled choice.

## Controls and attribution

Omitting terminal eligibility would leave the roots' member comparisons
unjustified. Replacing cover size domination by whole-family containment
would misstate COVERING. Using the initial narrow-window bound for F
would ignore C_* in (12). Requiring witnesses inside the reachable region
would add an unsupported assumption. Each of these controls is explicit
in the argument. A configuration meeting (1)--(7) but admitting no roots
with (8) would refute this written deduction.

This completes the finite-region edge handoff and absolute cut bound.
No long tower, full nilsequence/U3 cancellation, quantitative RMS, full
twisted moment M or Chowla is established. No correlation is assumed
on the larger parent intervals. The stopped active-only and blind-density
iteration prescriptions remain stopped in their stated scopes.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
finite ladder, terminal-root argument and domain handoff;
`/root/derivative_audit` checked the enlarged domains and exact-error
symmetry; `/root/derivative_check` checked propagation, tolerances and
boundary counts. They are preparation contributors, not independent
lab reviewers. Earlier notes retain transitive attribution. Requested lab
assessment: (3)--(8), terminal first-anchor retention, (10)--(14) and
fixed versus growing depth. No canonical lab state, admission or scientific
approval is changed.
