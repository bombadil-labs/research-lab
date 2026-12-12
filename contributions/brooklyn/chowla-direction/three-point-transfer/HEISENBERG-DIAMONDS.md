# A graph layer from two Heisenberg extraction stages

Two extraction stages with globally fixed representatives supply many
comparisons of the SAME orbit pair, on the SAME interval, for distinct
auxiliary primes. The ordered diamond identities below allow the
consolidation lemma of [HEISENBERG-CRT.md](HEISENBERG-CRT.md), at
`88ab09bcb9f23c856d040cb7723fe930ab74bdf9`, to apply to a dense family of
edges. This closes its bounded graph-compatibility question for one layer.

The combinatorics and algebra are unconditional under the stated inputs.
Producing those inputs from Liouville correlations inherits GRH and validity
of the earlier quadratic chain. This is contributor written work awaiting
assessment, not independent lab validation or a formal proof. It does not
establish a growing-depth tower, full nilsequence cancellation, local U3
decay, quantitative RMS, full twisted moment M or Chowla.

The construction specializes the existing two-stage method of MRTTZ,
[arXiv:2007.15644v3, Proposition 3.6 and its nilsequence counterpart 4.15](https://arxiv.org/html/2007.15644v3#S4.SS3).
It uses a common original interval and auxiliary prime to connect two
successive paths. We supply explicit short-scale domains, constants and
witness counts. This is not the earlier scalar root-lifting construction,
and no novelty claim is made.

**Follow-up:** [HEISENBERG-PATH-BUDGET.md](HEISENBERG-PATH-BUDGET.md) now
audits growing paths. It gives polynomial left-error growth, but stops the
direct extension of the published cycle certificate at the recorded bins.
It does not show that actual common-prime intersections are empty.

## Inputs and statement

Use the Heisenberg model and H_d=Poly((1/d)Z -> Gamma) from HEISENBERG-CRT.
Let D be a positive integer, Y=X/D>=max(4,2P), and S be D-separated in
[X,2X], with N=|S|<=2Y. Let

```text
P,R>=3,   D/(2P)<=h<=D/P,    d=h/R,    ell=d/P>=3,
0<theta_1,theta_2<=1/50,    0<rho<=1/100.
```

The first and second prime windows are [P,(1+theta_1)P) and
[R,(1+theta_2)R). Let M_1,M_2 count ALL primes in [P,2P], [R,2R].
Assume M_2>=1. All selected primes are odd. The two windows need not
be disjoint.

Supply an h-separated middle family T with representatives v_z, and a
d-separated final family U with representatives u_w. These polynomial
maps are fixed ONCE per vertex, before any paths or edges are chosen.
Assume |U|>=kappa Y, with fixed kappa>0. Supply two incidence sets:

```text
(c,z,p): 0<=c/p-z<theta_1 h,
  g_c(pt)=a_(c,z,p)(t) v_z(t) alpha_(c,z,p)(t), alpha in H_1;

(z,w,r): 0<=z/r-w<theta_2 d,
  v_z(rt)=b_(z,w,r)(t) u_w(t) beta_(z,w,r)(t), beta in H_r. (1)
```

These are identities for every real t. For a Lie-valued log map L,
its scaled C2 norm at scale s on I means
max_(0<=j<=2) sup_I s^j |L^(j)|_infinity. First left factors have log
norm at most rho at scale h on [z-h,z+2h]; second left factors have
log norm at most rho at scale d on [w-d,w+2d].

Each middle vertex has at least b_1 M_1 incoming first incidences, and
each final vertex has at least b_2 M_2 incoming second incidences, for
fixed b_1,b_2>0. Assignments (c,p)->z and (z,r)->w are single-valued.
Separation and (1) also make (z,p)->c and (w,r)->z single-valued:
their possible input starts occupy an interval shorter than D or h.
Set alpha_0=min(1,kappa b_1 b_2), and assume M_1>=4/alpha_0.

There are at least (alpha_0^2/8)Y M_1^2 directed edges
e=(w_1,w_2,p_1,p_2), with distinct vertices and distinct first primes,
each with at least (alpha_0^2/40)M_2 distinct auxiliary primes calR_e,
such that, for every real t,

```text
|p_1 w_1-p_2 w_2|<Pd/20,
u_(w_1)(p_2 t)=E_e(t) u_(w_2)(p_1 t) Gamma_e(t),
Gamma_e in H_(Q_e),       Q_e=product_(r in calR_e) r.     (2)
```

On I_e=[w_1/p_2,w_1/p_2+ell),

```text
||log E_e||_(C2_ell,I_e)<=8rho+96rho^2<=9rho.              (3)
```

The interval and orbit pair are independent of the witness prime r.
Each u_w and its correlation on its supplied base interval are unchanged.

## Counting repeated diamonds

A two-hop path (c,z,w,p,r) satisfies both incidences in (1). There are
A>=kappa b_1 b_2 Y M_1 M_2>=alpha_0 Y M_1 M_2 paths, uniquely determined
by (c,p,r). Bucket them by (c,r) in at most N M_2<=2Y M_2 buckets.
Each bucket has distinct p labels. Cauchy--Schwarz gives at least
A^2/(N M_2)-A ordered nonidentical path pairs. Since
A/(N M_2)>=alpha_0 M_1/2>=2, this count is at least

```text
(alpha_0^2/4)Y M_1^2 M_2.                                 (4)
```

Such a pair is a diamond with the same c,r and distinct p_1,p_2.
For each path, the two nonnegative alignment errors give

```text
0<=c/r-pw<=p(theta_1 h/r+theta_2 d)<=beta P d,
beta=(1+theta_1)(theta_1+theta_2)<=0.0408<1/20.             (5)
```

Subtracting errors gives (2)'s geometry without doubling beta. Every
reached final vertex satisfies

```text
w>=[Y/((1+theta_1)(1+theta_2))-theta_1-theta_2]d>=Yd/2,
w<=2X/(PR)<=4Yd.                                          (6)
```

For the lower bound use c>=X, h<=D/P and
w=c/(pr)-(c/p-z)/r-(z/r-w). For the upper bound use h>=D/(2P).
All final vertices are reached because their degrees are positive.
Their d-separation gives |U|<=4Y+1<=5Y. If w_1=w_2 and p_1!=p_2,
(5) would force w_1<=beta Pd, contradicting (6) and Y>=2P.

For fixed (w_1,p_1,p_2), the possible w_2 occupy an interval of length
2beta Pd/p_2<d. There is at most one, and hence at most 5Y M_1^2
candidate directed edges. For fixed e and r there is at most one diamond:
reconstruct z_1 from (w_1,r), then c from (z_1,p_1), after which the
remaining incidences are determined. Thus each edge has at most M_2
diamonds, with distinct auxiliary primes.

Discard edges with fewer than (alpha_0^2/40)M_2 witnesses. Their diamond
count is at most (alpha_0^2/8)Y M_1^2 M_2. By (4), at least that many
diamonds remain, on at least (alpha_0^2/8)Y M_1^2 edges. This proves the
counts. Relative to |U|M_1^2, edge density is at least alpha_0^2/40.

## Ordered transport and a common interval

For one diamond abbreviate the factors by a_i,b_i,alpha_i,beta_i, and set
A_i(s)=a_i(rs)b_i(s), B_i(s)=beta_i(s)alpha_i(rs). Then B_i is in H_r,
and (1) gives g_c(p_i r s)=A_i(s)u_(w_i)(s)B_i(s). Evaluate the two
paths at s=p_2 t and s=p_1 t, so their left sides agree. Cancellation
in the correct order gives

```text
u_(w_1)(p_2 t)=E_(e,r)(t)u_(w_2)(p_1 t)Gamma_(e,r)(t),
E_(e,r)=A_1(p_2 t)^(-1) A_2(p_1 t),
Gamma_(e,r)=B_2(p_1 t) B_1(p_2 t)^(-1) in H_r.             (7)
```

Indeed B_i(p_j t) is in H_(p_j r), hence in H_r. This only needs p_j
to be an integer, even if p_j=r. No orbit is conjugated.

For t in I_e from (3), geometry gives p_2 t in
[w_1,w_1+(1+theta_1)d), and p_1 t in
[w_2-beta d,w_2+(beta+1+theta_1)d). Both lie in
[w_i-d/10,w_i+6d/5]. Multiplying by r and using
0<=z_i-rw_i<theta_2 r d places the arguments of a_i inside
[z_i-h/5,z_i+5h/4]. Thus all four factors are controlled on the SAME
I_e for every r, inside their supplied enlarged domains.

At scale ell, each of the four log factors in E_(e,r) has C2 norm at
most 2rho: the largest rescaling ratio is (r/R)(p_j/P), whose square
is less than two. Differentiating the central bracket x_1 y_2-y_1 x_2
twice gives ||[L_1,L_2]||_C2<=8||L_1||_C2||L_2||_C2. The step-two BCH
formula for four factors has four linear terms and six half brackets, so

```text
||log E_(e,r)||_C2<=8rho+96rho^2<=9rho<1/4.                (8)
```

All u_w were chosen globally. For a fixed edge, (7) consequently supplies
the SAME pair and interval for every r in calR_e. Since ell>=3, I_e
contains three integers. The small-factor consolidation in HEISENBERG-CRT
therefore makes the E_(e,r) one polynomial E_e and the Gamma_(e,r) one
polynomial Gamma_e. Intersect their H_r memberships to obtain H_(Q_e).
This proves (2)--(3) without additional witness loss or any orbit changes.

## Producing these inputs at the short scales

Start from the fixed-strength separated Liouville correlations of
HEISENBERG-EXTRACTION. Perform its first extraction and the separated-family
selection of HEISENBERG-CRT, keeping the incidence record and an actual
representative v_z at each selected middle vertex. This gives fixed positive
density and degree b_1M_1. Gluing the first stage is unnecessary: its
H_1 integral factors already suffice for (1).

The original middle length is h_0=D/P. Set h=floor(h_0). Eventually
h>=h_0/2. Trimming [z,z+h_0) to [z,z+h) loses at most one summand, so
its correlation is at least eta h/16 after weakening the fixed threshold
from eta h_0/8. The old domain contains [z-h,z+2h], and rescaling from
h_0 to h improves derivative bounds. Replace the first alignment width
theta by theta_1=2theta<=1/50; (1) then remains valid.

The selected middle starts lie in one fixed-factor dyadic band. Flooring
its lower endpoint and discarding at most two boundary starts makes the
origin an integer as required by extraction, without losing fixed positive
density. Apply extraction a SECOND time to these fixed v_z, with fixed
weakened correlation/density thresholds and the same prescribed rho. Then
perform the separated-family selection and CRT gluing at the final vertices.
This produces globally fixed u_w, beta in H_r, and fixed b_2,kappa>0.
Assignments remain deterministic. Discarding final vertices does not alter
the degree of a retained vertex or any first-stage representative.

The second prime scale satisfies h^(a_2)<=R<=h^(1/10), with a_2>0 fixed.
The scale regime log D/log log X->infinity, log D/log X->0 survives both
stages by HEISENBERG-EXCEPTIONS. Since P<=D^(1/10) and h>=D/(2P),

```text
ell=h/(RP)>=h^(9/10)/P>=2^(-9/10)D^(71/100) -> infinity.   (9)
```

Also Y/P->infinity and both full prime counts tend to infinity. All finite
thresholds are eventually satisfied. Fixed losses depend on F and the
original fixed correlation/density thresholds, not on X,D. The algebraic
graph conclusion does not use GRH, which is needed upstream to produce
these two families via the conditional exception-removal argument.

## Next budget to audit

One dense graph layer now has an edge-dependent set of many auxiliary
primes. Those sets are NOT automatically common across a long path or cycle.
The next bounded investigation is the cost of transporting and intersecting
them at path lengths of order log Y/log M_1, as required by the source's
structural stage at our short scales. Quantify smooth-error growth and the
number of surviving common primes. Fixed per-edge density can be insufficient
over a growing number of edges; it is not a bound on their intersection.
If the source's bounded-length argument does not extend, record its failed
budget and compare it with a compatible lifting alternative before attempting
global structure. Stop at that budget audit or a checked transport lemma.

A failure of uniqueness, the common interval, factor order or consolidation
would invalidate this graph layer. Evidence is a written source-relative
deduction. Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` prepared the statement
and scale handoff; `/root/derivative_audit` checked ordered transport and
smooth domains; `/root/derivative_check` checked counts and multiplicities.
These are preparation contributors, not independent lab reviewers. Earlier
notes retain transitive attribution. Requested lab check: (1)--(9), length
trimming, and the one-layer versus growing-length distinction. No canonical
lab state is changed.
