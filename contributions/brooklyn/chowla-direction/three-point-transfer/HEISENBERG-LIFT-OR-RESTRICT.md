# A density alternative and the failed coupled-tolerance prescription

The finite-region lift gives a conditional density alternative: lift a
region with nearly the original edge density, or restrict to its complement
and increase density. Keeping the ACTUAL graph density in the boundary
estimate improves the sufficient depth requirement. Even with that
improvement, the recorded extraction, seed and backward-tolerance
certificates cannot be chosen self-consistently. This stops that particular
prescription before iteration, not the underlying research direction.

**Follow-up:** [HEISENBERG-ANCHORED-REPLICATION.md](HEISENBERG-ANCHORED-REPLICATION.md)
gives a mixed-error one-step statement retaining fine outgoing stars,
alongside exact controls showing unavoidable transport and displacement
costs. It does not remove the coarse covering/root requirements or repair
the stopped coupled prescription.

This continues [HEISENBERG-REGION-LIFT.md](HEISENBERG-REGION-LIFT.md), at
`d71914adaf2bcd2099aeaa4d09dbf204ac0fc42c`. The density-partition mechanism
is Cedric Pilatte,
[arXiv:2604.26564v1, Lemma 3.2 and Appendix A.2, Lemma A.3](https://arxiv.org/html/2604.26564v1),
as organized in [QUADRATIC-LIFT-OR-RESTRICT.md](QUADRATIC-LIFT-OR-RESTRICT.md).
The application below uses the actual Heisenberg region, extraction and
family claims as dependencies; it is not an application of those scalar
lemmas with unchanged constants. No novelty claim is made.

Evidence is a written contributor deduction awaiting lab assessment, not
independent validation, a numerical experiment or a compiled formal proof.
The finite graph implications are unconditional under their inputs.
Producing the Liouville input retains GRH and the earlier contributor
quadratic-claim dependencies.

## Density split with the boundary weighted by actual density

Assume REGION-LIFT's hypotheses at a fixed integer L>=1. Retain its
original SYMMETRIC sharp graph Q, selected symmetric R subset Q, and
absolute loss bound |Q minus R|<=Delta. Write

```text
N=|A|,       d=|Q|/(NM^2),       0<delta<=d<=1,
a=sigma/2,                      0<a<=1/2.                (1)
```

Here sigma is the supplied seed fraction; its regularity budget preserves
at least aN seeds. Sharp target uniqueness gives d<=1. Choose a radius
cut S=V_j, j<L, from REGION-LIFT, and put T=A minus S. The chosen roots
preserve all F_S=|R[S]| internal retained edges, with their original
directed errors. Also |S|>=aN and the directed R boundary is <=|R|/L.

Partition Q into edges internal to S, internal to T, and crossing the
cut. Missing internal-S edges and crossing edges outside R are DISJOINT
subsets of Q minus R. Thus

```text
F_S+|Q[T]| >= |Q|-|R|/L-Delta
           >= (d-r)NM^2,
r=d/L+Delta/(NM^2).                                     (2)
```

The last line uses |R|<=|Q|=dNM^2. Replacing d/L by 1/L would be valid
but unnecessarily weaker. No factor of two or second Delta is needed:
both orientations were already counted as directed labeled edges.

Fix 0<theta<1 and suppose

```text
1/L+Delta/(dNM^2) <= theta a/2.                          (3)
```

Then at least one of the following holds:

- The lift of S has at least (1-theta)d|S|M^2 preserved sharp edges,
  with |S|>=aN and all their original errors unchanged.
- The nonempty proper subset T has |T|<=(1-a)N and

```text
|Q[T]|/(|T|M^2) > d+theta d |S|/(2|T|)
                >=d+theta d a/[2(1-a)].                 (4)
```

Indeed, if the first branch fails, substitute
F_S<(1-theta)d|S|M^2 into (2). Condition (3) gives
rN<=theta d aN/2<=theta d |S|/2, yielding (4). It also forces T to
be nonempty; if S=A, the lift branch necessarily holds. Restriction
keeps the original polynomial maps, sharp geometry and actual errors.
It does not manufacture an edge or spend another reversal budget.

This alternative is relative to the actual input density d. It improves
on the earlier blind delta^36 lift floor when its hypotheses are supplied,
but does not establish that repeated inputs satisfy those hypotheses.

## Explicit sufficient exception budgets

Use REGION-LIFT's active levels k=0,...,L, terminal level *, common active
eta, terminal eta_*=tau eta/2, and cover inputs D_k=4C_k. Suppose at least
kappa M candidate primes are supplied. Write H_(b,k)=H_b(C_k,eta_k),
where eta_k=eta on active levels and eta_* at the terminal. The explicit
H_b is defined in COVERING. LIFT-EXCEPTIONS(14) bounds the actual budgets by

```text
Delta/(NM^2)<=16(L+1)tau/kappa+Xi/M,
Xi=(8/kappa) sum_(k=0,...,L,*) H_(4,k)
   +2 sum_(k=0)^L [11700D_k^3/(tau eta)
                    +105300D_k^5/(tau eta)^2]
   +(8/kappa) sum_(k=0)^L tau H_(1,k).                   (5)
```

One sufficient prescription for (3) is

```text
L>=4/(theta a),
0<tau<=min(1,kappa theta delta a/[128(L+1)]),
M>=8Xi/(theta delta a).                                 (6)
```

Indeed (5) then gives Delta/(NM^2)<=theta delta a/4<=theta d a/4,
and 1/L<=theta a/4. Additionally require all REGION-LIFT input
conditions, including its backward tolerance, physical length and
terminal size condition. The sufficient seed-survival threshold is

```text
M>=8 sum_(k=0,...,L,*) H_(4,k)/(kappa sigma).             (7)
```

After choosing tau, one can fix eta<=alpha(tau/2)^L, compute Xi and the
H terms, and check (6)--(7) against the ACTUAL prime count M in [P,2P].
This is not permission to vary M independently of P. The constants in
the displayed budgets are explicit. At fixed compatible inputs they
are finite; compatibility of those inputs is the next issue.

## A direct input route and its recorded density certificate

For this audit, the direct
[HEISENBERG-EXTRACTION.md](HEISENBERG-EXTRACTION.md) graph already supplies
the data needed by [HEISENBERG-FAMILY-LIFT.md](HEISENBERG-FAMILY-LIFT.md).
The stronger auxiliary-modulus conclusion of DIAMONDS is not needed by
REGION-LIFT. This is a simpler proposed composition of existing claims,
not a claim that the prior two-stage work was historically direct.

In EXTRACTION, write eta_corr and nu for the fixed correlation and vertex
density inputs, and theta_ext=eta_corr/100. For the bounded left-factor
coefficient box, fix its coarse K_0>=1 and B>=1 independently of the fine
tolerance rho. Choose the explicit integer cover bound

```text
A_mesh=14B(1+2B),
K(rho)=ceil[K_0(2+A_mesh/rho)^7],
delta_cert(rho)=nu theta_ext^3/[8192K(rho)].              (8)
```

This is a particular CONSERVATIVE LOWER certificate for the extracted
graph density. The inequality K(rho)>=rho^(-7), since A_mesh>=42,
implies the numerical bound

```text
0<delta_cert(rho)<=rho^7.                               (9)
```

Equation (9) upper-bounds the chosen lower certificate, NOT the actual
graph density. Actual occupied cells, density and seed counts can be
much better. The construction promises at least delta_cert NM^2 edges;
it does not assert their density is at most rho^7.

Here is the domain handoff, to avoid using an unsupported density formula.
Set normalized x=c/D and physical d_region=D, ell=D/P=h, with the prime
labels relabeled as in EXTRACTION. Its anchored comparison interval
[c/p,c/p+h) lies in the supplied [z-h,z+2h] because
0<=c/p-z<theta_ext h. The reverse anchor lies there too. All ordered
edges are supplied by the same-cell construction, so the graph is
symmetric and BOTH oriented error norms are <=rho with no extra reversal
cost. The full dyadic prime count M is the same in both notes.
Since P<=D^(1/10), the required ell>=48P^2 holds at sufficiently large
scales. This last observation does not change any tolerance dependence.

Apply FAMILY-LIFT with rho_F=rho/9 and density input delta_cert. Its
common-parent family error sigma_F=24rho_F+576rho_F^2 converts to the
complete-cluster relation with error epsilon_seed=20sigma_F. Hence

```text
epsilon_seed=(160/3)rho+(1280/9)rho^2<=55rho  (rho<=1/100),
alpha=delta_cert^4/5000,
kappa=sigma=3delta_cert^5/200000,
a=sigma/2=3delta_cert^5/400000.                          (10)
```

The FAMILY thresholds, including M>=10000delta_cert^(-4), must also hold.
At each FIXED rho>0 these remain fixed thresholds. The conversion by20
is REPLICATION's actual domain cost; omitting it would mismatch the seeds.

## The coupled prescription has no solution

Take C_0=1 in REGION-LIFT. For each proposed integer L>=1, its displayed
sufficient tolerance is

```text
epsilon_0 <= E(L)
  =10^(-40)(5*10^12)^(-L)48^(-5L^2-13L)
  <=48^(-5L^2).                                        (11)
```

Consider the following specific prescription: choose any positive
epsilon_0<=E(L), extract at rho=epsilon_0/100, use (8) as the density
floor, and use exactly the seed floor (10) in (6). Both graph and seed
errors then fit epsilon_0; all constants refer to this SAME rho. The
depth requirement nevertheless forces

```text
L>=4/(theta a)
 =1600000/(3theta) delta_cert^(-5)
 >delta_cert^(-5)
 >=rho^(-35)
 >=48^(175L^2)>L.                                      (12)
```

This is impossible for every integer L>=1. Increasing M, P or the
physical interval length cannot fix (12), which already contradicts
the chosen fixed constants before their scale thresholds are considered.
Using an even smaller input tolerance only worsens these certificates.
Even the improved density-weighted boundary d/L leaves this contradiction;
it is not caused by the avoidable use of 1/L in the boundary count.

No extraction theorem uniform in rho tending to zero with the ambient
scale was used: for each candidate fixed L, rho is fixed FIRST. We tested
whether these fixed choices can meet the sufficient conditions together.
There are none for this prescription. Therefore do not present this
particular combination of recorded lower bounds and backward tolerance
as a scale-compatible lift-or-restrict iteration.

This is distinct from the earlier failure of blind delta^36 iteration:
here the density alternative is available conditionally, but the proposed
input-refinement/depth budget fails before starting that alternative.

## What survives and the next useful investigation

The finite-region theorem and conditional alternative (3)--(4) remain
valid under their supplied inputs. Equation (12) does not rule out better
actual graph density, larger seed sets, a sharper tolerance schedule,
another extraction, or a different boundary/selection mechanism. It is
not a lower bound on actual errors, an upper bound on actual density,
or a no-go theorem for Heisenberg lifting or Chowla.

The immediate priority is to remove the refinement/seed-depth dependency,
not increase the prime-count budget or iterate the same constants again.
Even replacing (11) by a schedule rho<=L^(-b) would leave (12)'s first
part forcing L>rho^(-35)>=L^(35b). For b>=1/35 that prescription still
cannot close. A qualitatively slower tolerance loss is not sufficient
without checking its actual exponent against the seed cost.
The next bounded test should inspect whether actual two-anchor replication
can retain a sharp designated-anchor error while allowing coarse errors
for non-anchor pairs. The existing terminal first-anchor retention is
only a ROOT OUTPUT fact for families already meeting the complete-cluster
smallness hypotheses. It does not by itself keep propagated cluster
errors small or remove (11).

Specify the proposed anchored-family inputs, common physical intervals,
exact transported members and ordered identities before claiming such a
repair. Test a SINGLE propagation step first, with geometry and error
budgets separate, and check whether it can feed covering/regularity.
A counterexample for abstract supplied polynomials would only refute the
proposed local lemma, not the actual correlated-source graph. If no useful
implication survives, preserve that obstruction and choose another input
mechanism; do not restart a stopped certificate under a new label.

No growing tower, full nilsequence/U3 cancellation, quantitative RMS,
full twisted moment M or Chowla is established. Original correlations
remain on their original intervals, and the arithmetic input retains its
GRH and earlier quadratic-claim dependencies.

## Attribution and requested check

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
density alternative and coupled-certificate audit;
`/root/derivative_audit` checked extraction domains, density certificates
and the contradiction; `/root/derivative_check` checked density-weighted
partitioning, exception budgets, seed constants and scope. All are
preparation contributors, not independent lab reviewers. Earlier notes
retain transitive attribution.

Requested lab assessment: (2)--(12), especially charging Delta once,
using d/L, the direct extraction-to-family handoff, and the distinction
between a conservative density certificate and actual density. No
canonical lab state, admission or scientific approval is changed.
