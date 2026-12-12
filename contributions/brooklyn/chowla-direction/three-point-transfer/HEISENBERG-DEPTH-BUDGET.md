# Exact-error symmetry and the depth paid by the current density bound

The positive-density lift can be made symmetric while retaining BOTH
original directed errors literally. Thus its small fixed tolerance need
not grow on reapplication. The remaining numerical obstruction is density:
blindly iterating the proved lower bound certifies only O(log log M)
steps, where M is the number of prime labels. At the recorded bins this
does not reach even the polynomial-in-Y precision benchmark used in the
earlier quadratic route, much less its prescribed tall tower.

This continues [HEISENBERG-INCIDENCE.md](HEISENBERG-INCIDENCE.md), at
`6b83961ec664973f2623494339ae9cdb466d739f`. It strengthens that note's
directed conclusion, then audits its precise certificate. Failure of a
lower-bound prescription is NOT an upper bound on actual retained density
or attainable height. No general impossibility claim is made.

**Follow-up:** [HEISENBERG-COVERING.md](HEISENBERG-COVERING.md) supplies
the fixed-parameter cover and regular-union interface, including roots
coherent with constructed cover clusters outside an explicit O(N) set.
Its combination with transport exceptions and growing depth remains open.

The comparison strategy is Pilatte,
[arXiv:2604.26564v1, Lemmas A.3--A.4](https://arxiv.org/html/2604.26564v1#A1.SS2),
which uses almost lossless lifts together with suitable restrictions.
The local quadratic adaptation and its explicit height are in
[QUADRATIC-TOWER.md](QUADRATIC-TOWER.md) and
[QUADRATIC-COMPOSITION.md](QUADRATIC-COMPOSITION.md). These are comparison
targets, not an established necessary height for every Heisenberg argument.
The noncommutative inputs here remain the contributor INCIDENCE, EDGE-LIFT,
ROOTS and MERGE claims; this note does not independently re-prove them.
It is written contributor work awaiting lab assessment, with no novelty,
independent validation, numerical experiment or compiled formal proof claimed.

## Reverse the same witness, retaining the original reverse error

Use the data and notation of INCIDENCE. Its symmetric input Q' supplies
both e=(x,y,p,q) and e^op=(y,x,q,p), each with its OWN old error of norm
at most 10rho. A certified forward pair of root classes has an actual
member transport (a,r)->(b,r), r!=t, source cluster at x and replicated
target family at y. The same input Q' supplies the reverse witness edge.

For the reverse lift use I_rev=[t c_y/p,t c_y/p+t ell). The member
factors are now b_0(pz/r) and a_0(qz/r)^(-1), with normalized old-domain
ranges [0,4] and [-1/5,21/5], and scale ratios at most four. They have
norms at most 16omega and 17omega, just as before. The middle factor is
the supplied ORIGINAL reverse witness error F_rev(z/r), whose original
domain is [c_b/p,c_b/p+ell). Because the replicated target satisfies
|t c_y-r c_b|<=12Pd, its normalized argument range lies in [-12,14],
with scale ratio at most two. Taylor extension gives

```text
value: 1+13+13^2/2 = 98.5,
first scaled derivative: 2(1+13) = 28,
second scaled derivative: 4.
Hence ||log F_rev(z/r)||_(t ell,I_rev) <=100epsilon.      (1)
```

Here epsilon=20sigma and omega=75000000epsilon from INCIDENCE, so
100epsilon<=20omega. All three factors are therefore bounded by 20omega.
The ordered reverse auxiliary product has the same bound

```text
60omega+4800omega^2 <=0.004527<1/4.                      (2)
```

The exact t-comparison uses the ORIGINAL reverse base error, of norm
<=10rho. Also |I_rev|=t ell>=3tr. Applying ROOTS through the ordered
EDGE-LIFT identity preserves that original reverse error literally.
No extrapolated inverse error replaces the supplied reverse one.
Changing representatives within the selected root classes still affects
only integral right factors, as in INCIDENCE.

After the joint branch choice, adjoin the reverses of all retained certified
edges. The same fixed roots work. Density cannot decrease, and the output
is now symmetric with the original 10rho bound in both directions.
Duplicate reverses are counted only once. This strengthens the INCIDENCE
conclusion without changing its density floor or prime-count thresholds.

## A reapplicable finite-step statement

Use d_j for a CONSERVATIVE density floor at level j; it is not assumed
equal to the graph's actual density. To avoid confusing the input delta/2
used internally by INCIDENCE with iteration indices, define constants

```text
a=1/80000,                  b=3/6400000,
e=b^2 a/16,
c=b e^2/80000 = 3^5/(2^84 5^37).                        (3)
```

Then its parameters at density d are alpha=a d^4, kappa=b d^5,
eta=e d^15, and its guaranteed output density relative to the output
vertex set is at least c d^36. Define

```text
d_0 in (0,1],               d_(j+1)=c d_j^36.            (4)
```

At each level construct fresh initial clusters from the current symmetric
graph, rather than transporting the preceding level's clusters indefinitely.
The initial smallness assumption rho<=10^(-15) stays unchanged, because
both directed errors are preserved by (1)--(2). The length condition only
gets easier: ell_(j+1)=t_(j+1) ell_j, t_(j+1) in [P,2P]. Normalized
positions remain 1-separated, the prime set is unchanged, and all retained
right factors remain in Lambda. There is no repeated reversal penalty.

Whenever the numerical prime threshold of INCIDENCE holds at every d_j
for 0<=j<k, these arguments give k successive symmetric lifts on nested
nonempty vertex domains, with graph density at least d_j at level j.
Each exact root equation is an equality of right-action cosets;
integer dilations preserve Lambda, so their composition remains exact.
There is no assertion of Liouville correlation on the enlarged intervals.

Fresh reconstruction here avoids accumulated member-error bounds from
propagating one cluster for many steps. This does not invalidate the
exp(O(k^2)) certificate in REPLICATION for that different prescription.

Core restrictions also have a cost. Sharp outgoing uniqueness gives at
most NM^2 edges on N vertices. The core in one step has size at least
d_j N_j/2, and the lifted vertex set has size at least d_(j+1) times
that core size. Thus the elementary guaranteed cardinality is only

```text
N_(j+1) >= (d_j d_(j+1)/2) N_j.                         (5)
```

This is a lower certificate, not a statement that these losses occur.
Neither (4) nor (5) supplies a fixed retained density or vertex fraction
through arbitrarily many steps.

## The exact prime budget and its iterated height

For 0<d<=1, the third term of INCIDENCE's maximum prime threshold
dominates its first two. Indeed they are 160000d^(-4) and
(100/e)d^(-15), whereas the third is

```text
Psi(d)=187200/(b e) d^(-21)+1684800/(b e^2) d^(-36).      (6)
```

Its positive coefficients, with b,e<1, dominate both smaller powers.
Multiplying by the output floor from (4) simplifies the threshold exactly:

```text
Psi(d) * (c d^36) = (1053+117 e d^15)/50.               (7)
```

Consequently the numerical hypotheses for the j-th lift are equivalent to
M d_j >=(1053+117eta_(j-1))/50, apart from the unchanged length and
tolerance assumptions. Here eta_(j-1)=e d_(j-1)^15 and j starts at one.
Since Psi increases as d decreases, the LAST input threshold is the
largest. For k>=1, all its displayed prime thresholds therefore hold
exactly when M>=Psi(d_(k-1)). This concerns the sufficient numerical
conditions, not necessity for any lift.

Let beta=log(1/c)>0, A_0=log(1/d_0)+beta/35. Solving the recursion gives

```text
log(1/d_j)=36^j A_0-beta/35.                            (8)
```

Set C_-=1053/50 and C_+=(1053+117e)/50. A sufficient condition for k
steps, and a condition whose violation rules out this certificate, are
respectively

```text
36^k A_0 <= log M+beta/35-log C_+,                      (9a)
36^k A_0 <= log M+beta/35-log C_-.                      (9b)
```

For fixed initial d_0, the largest certified k is therefore
log_36(log M)+O_(d_0)(1), when M tends to infinity. At finite M these
inequalities may certify no positive number of steps; floors and the
first-step condition must be retained. The formula is not an upper bound
on actual density, or on height obtained by measuring larger densities
or proving a stronger retention theorem. It stops ONLY blind iteration
of the displayed guaranteed floors.

## Comparison at the recorded bins

The explicit earlier quadratic target is T=floor((log Y)^10), with
Y comparable to X/D. The recorded scale assumptions are

```text
log X=R^(A_exp)+O(R), A_exp>=1000 fixed,
R^0.995-O(1)<=log D<=2R,
D^a0<=P<=D^(1/10), a0>0 fixed,
log ell_0=O(log D).                                    (10)
```

The two-stage Heisenberg input also has log ell_0=O(log D); passing to
normalized final positions changes Y only by fixed factors in that setup.
In particular log Y is asymptotic to R^(A_exp). Since M<=2P, the
guaranteed-height prescription has k=O(log R), whereas T has order
R^(10 A_exp). No full-prime asymptotic is needed for this upper comparison.

Even the weaker benchmark ell_k>=Y^B for fixed B>0 is beyond that
prescription at these bins. Every lift multiplies ell by at most 2P, so

```text
log ell_k <= log ell_0+k log(2P)=O(R log R)=o(log Y).     (11)
```

Thus certified heights only give ell_k=Y^(o(1)). Reaching the benchmark
would require at least (B log Y-log ell_0)/log(2P) steps, which is
Omega(R^(A_exp-1)) here. This comparison is to the precision-based
quadratic strategy; it does not establish that every Heisenberg proof
needs that precision. The more general condition log P=o(log Y) alone
would NOT justify (11); the stronger recorded bins do.

## Next approach: improve retention before increasing height

The symmetry repair removes an artificial accumulated-error obstacle.
The remaining certificate has two large losses: keeping only outgoing
seed edges gives the factor kappa d/8, and branch selection gives eta^2/10000.
Removing branch ambiguity alone would still leave a power-loss density
recurrence. A route to a tall tower must address broader edge coverage
as well as compatible root choices.

The next bounded task is a Heisenberg covering/regular-union lemma at
fixed geometry, error and size parameters. Adapt the geometric overlap
argument in [QUADRATIC-COVERING.md](QUADRATIC-COVERING.md), but prove its
noncommutative bounded-chain closure and actual domain/error costs. Target
an O_(C,epsilon,eta)(N) exceptional-occurrence bound, with controlled
cover incidence, rather than merely a bounded root list at every vertex.
Then determine whether common roots on those unions preserve sufficiently
many edges for a finite-region construction. Constants must be checked
again if propagation depth or geometry grows; a fixed-parameter statement
does not supply that uniformity by itself.

Do not repeat the stopped active-only coverage recipe or the separate
growing-cycle witness certificate. This audit stops blind iteration of
the current density floor, while retaining the valid symmetric finite-step
construction. Full nilsequence/U3 cancellation, quantitative RMS, full
twisted M and Chowla remain unresolved. Liouville input production still
inherits GRH and earlier quadratic contributor-claim dependencies.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
reverse-witness and composition audit; `/root/derivative_audit` checked
reverse domains, exact prime thresholds and scale comparisons;
`/root/derivative_check` checked constants, recurrence and error preservation.
These are preparation contributors, not independent lab reviewers. Earlier
notes retain transitive attribution. Requested lab assessment: (1)--(11),
exact-error symmetry, and numerical certificate failure versus actual
impossibility. No canonical lab state or scientific approval is changed.
