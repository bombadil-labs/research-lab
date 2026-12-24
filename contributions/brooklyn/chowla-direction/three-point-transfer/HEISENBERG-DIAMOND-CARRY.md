# A two-path diamond can require a large horizontal constant

The twisted scalar relation in
[DRIFT-NORMALIZATION](HEISENBERG-DRIFT-NORMALIZATION.md), pinned at
`ed0d76a4bf22e97776fba2a1904f235a9a6ec53c`, retains a real connection
depending on the actual integral right factor. The following explicit
diamond shows why corrected central budgets alone cannot give a
two-path closure theorem with a uniformly bounded horizontal error.
All four input errors have horizontal norm at most one and zero
corrected central error. Every sufficiently precise output needs a
horizontal constant of magnitude at least one of the prime labels.

An output with a larger constant DOES exist. This is a limitation of
bounded-output closure from these enlarged inputs, not failure of every
connection-aware closure, a dense-graph obstruction or a Chowla result.
The existing small-error theorem in
[HEISENBERG-REPLICATION](HEISENBERG-REPLICATION.md)(5)--(6) has a
strict smallness hypothesis that this example does not satisfy.
The ordinary untwisted scalar hypotheses are not being asserted either.

**Follow-up:** [MIXED-CLOSURE](HEISENBERG-MIXED-CLOSURE.md) supplies one
positive two-path closure with separately retained fine original horizontal
errors and larger corrected-central budgets. Its strict horizontal smallness
excludes this control; it does not establish repeated closure or a tower.

This is an exact written contributor control, not an executed experiment,
compiled formal proof, independent lab assessment or novelty claim.
The ordered two-path diagram is the one used in that Heisenberg note
and [QUADRATIC-REPLICATION](QUADRATIC-REPLICATION.md), with their
Pilatte/Walsh and MRTTZ provenance retained.

## Four actual maps with exact positional geometry

Use matrix coordinates with law
(a,b,c)(a',b',c')=(a+a',b+b',c+c'+ab'). Let R,S,t,r be four
distinct odd primes in[P,2P], P>=2. Take Y>=200P^3 and X=Y/P.
Set

```text
nu=R(1/t-1/r),
x=S X,        z=R X,        y_q=R S X/q   (q=t,r),
g_x(w)=(nu w/S,0,Rw/(St)),
g_z(w)=(nu w/R,0,0),
g_(y_q)(w)=(q nu w/(RS),0,qw/(St)).                      (1)
```

These four positions are distinct and lie in[Y/2,4Y]. Their pairwise
distances are at least X/4, hence they are 1-separated. In particular
the position assumptions in the wider-support framework cause no issue.
For each q=t,r,

```text
R x=q y_q,                 q y_q=S z.                    (2)
```

All four maps have horizontal slope V/a at position a, with shared
V=(nu X,0); their rational horizontal parts can be taken to be zero.
Use any comparison length H and physical centers c_a=P H a. All
source and target interval anchors on each leg agree by (2).

The first legs are literal identities, with identity errors and right
factors:

```text
D_q g_x=D_R g_(y_q)                    (q=t,r).           (3)
```

The second legs have the actual integral right factors shown:

```text
D_S g_(y_t)=D_t g_z (0,0,w),
D_S g_(y_r)=(0,-1,0) D_r g_z (0,1,w).                   (4)
```

For the second identity, multiplication gives central coordinate
w+r nu w/R=rw/t. Thus the four input errors are identity except
the constant (0,-1,0). Their log-C2 norms are respectively zero or
one on EVERY interval and scale. Their exponential central coordinates
are zero. No independent abstract edge labels have been assigned.

The exact geometry also makes the geometric correction G_e in
VALUE-TRANSPORT vanish. After its common-drift gauge, the entire central
derivative of each error is its displayed connection L_e. Hence the
corrected central top/derivative residuals are zero on every input leg.
Equivalently, DRIFT-NORMALIZATION(8)--(9) holds with denominator D=1
and zero corrected residuals for these actual factors.

## The two path connections and a free output

The target maps are

```text
U=D_Sg_x=(nu w,0,Rw/t),       W=D_Rg_z=(nu w,0,0).
```

Composing the ordered factors in (3)--(4) gives

```text
D_t U=D_t W (0,0,Rw),
D_r U=(0,-1,0) D_r W (0,1,Rw).                          (5)
```

Their right horizontal second constants are zero and one. The target
connection associated to a right horizontal constant (A,m) is
L(m)=nu m, since
-(S/x+R/z)[(A,m),V]/2=nu m. The child connections are tL(0)=0
and rL(1)=r nu. Thus the target scalar difference Rw/t has zero
corrected child residuals: at t its integer slope is R, and at r
its integer slope is R because rR/t=R+r nu.

For an output with constant horizontal error and zero central error,
its right second horizontal constant m must make R/t-nu m an integer.
Conversely this condition supplies such an output below. Since R is coprime to tr,
this condition is equivalent to

```text
m=0 (mod r),              m=1 (mod t).                  (6)
```

CRT supplies such m. Set n=R/t-nu m in Z. Then exactly

```text
U=(0,-m,0) W (0,m,nw).                                  (7)
```

So arbitrary existence is not obstructed. But every m in (6) is a
nonzero multiple of r, and consequently |m|>=r. Allowing the two paths
to choose a new output connection does not remove this size cost.

## The lower bound survives small nonzero derivative budgets

Fix 1<=B<r and H>Btr. There is NO relation U=E W gamma with
gamma an integral Heisenberg polynomial and ||log E||_(H,I)<=B
on any interval I of length H. In fact only horizontal values and
first derivatives, and central first/second derivatives, need that bound;
no central value or estimate at a distant origin is used.

To prove this, write the general right factor as

```text
gamma=(A+bw,m+ew,F+nw+N binom(w,2)),
A,b,m,e,F,n,N in Z.
```

Horizontal projection makes the slopes of E equal to -b,-e.
Since B/H<1, both integers vanish. Direct multiplication then gives

```text
horizontal(log E)=(-A,-m),
central(log E)=(R/t-nu m-n)w-N binom(w,2)+Am/2-F.         (8)
```

Its second derivative is -N. As H^2>B, the bound forces N=0.
The remaining central slope belongs to (1/(tr))Z. Because
B/H<1/(tr), it must also vanish. Now (6) applies and forces
|m|>=r>B, contradicting the horizontal value bound.

The input comparison length can be chosen arbitrarily large, so this
is not a short-interval counterexample. Increasing precision alone
does not make the necessary horizontal constant smaller. For example,
any proposed output budget B independent of P, or B=P^o(1), eventually
has B<r; H can satisfy both this argument and the scalar numerical
precision inequalities. Such a closure cannot follow from the enlarged
twisted-input conditions alone. This does not assert a failure of the
ordinary scalar predicate, whose inputs are different.

## What this test leaves open

The example is a four-vertex local diagram, not a configuration with
fixed positive prime-labelled edge density. It also uses only constant
input errors, so it does not contradict the supplied dense-configuration
constant-error tower. A larger-budget output such as (7) is valid.

It is not established that this diagram arises from the particular
shared residual gauge of a fine extraction graph. Its two path
horizontal errors differ by the integer vector (0,1). Shared endpoint
gauges preserve that relative difference. Sufficiently small original
path errors could exclude it, whereas the enlarged relation forgets
that information. Thus fine comparison provenance or a genuine
density-sensitive restriction remains a possible additional input.

The next approach must either exploit that additional input or carry
the unbounded horizontal constants without assuming a bounded-output
closure. A finite alphabet, arbitrary output twist, or a smaller
corrected central residual does not by itself pay the cost in (6).
No general variable-error tower, nilsequence/U3 bound, quantitative
RMS, full twisted M or Chowla proof follows.

## Exact-input consistency of the actual dense horizontal construction

The arbitrary rational/real split in (1) is not the split produced by the
dense horizontal construction when all horizontal derivative errors vanish.
Here is a conditional written consistency check of that ACTUAL algorithm,
using the earlier contributor claims as dependencies, not re-proving them.
It gives no stability estimate for nonzero derivative errors.

Supply the input and full finite hypotheses of
[HORIZONTAL-LIFT](HEISENBERG-HORIZONTAL-LIFT.md), with initial comparison
precision h_0>1, initial density sigma, and zero horizontal derivative
errors on every original edge. Horizontal constant errors may be nonzero.
Write the original real slopes as (alpha_(0,x),zeta_(0,x)). Thus their
edge differences equal the actual integral right slopes exactly.
Use the two-coordinate product extension there to run ONE whole
[QUADRATIC-TOWER](QUADRATIC-TOWER.md), including its LAYERS(2),
LIFT-OR-RESTRICT(9), and TOWER(1)--(2) hypotheses. Set

```text
mu=.99 sigma^2/(176 E_pos),  Lprod=product_j t_j,
h_T=Lprod h_0,              H=h_T/10,
eta=mu/32,                 d=mu/512.
```

Here E_pos is the positional expansion constant. The top graph has
density at least mu. Apply the finite scalar rationalization in
[QUADRATIC-DERIVATIVE](QUADRATIC-DERIVATIVE.md)(4)--(7) first to alpha_T,
then to zeta_T on the first retained original directed graph. These are
linear coordinates themselves, not the quadratic coordinate 2b-a; there
is no parity reconstruction or extra factor two. Its proof uses only
the scalar edge tolerance, support, separation and positional geometry.
For both applications it suffices to assume, for an integer k>=1,

```text
Q=(2P)^(2k),                 B_1=2k(2P)^(2k-1),
M>=4/eta,                   k<=eta M/32,
(eta M^2/16)^k > (k!)^2 11Y,
2 log Q/log P <= eta M/16,
H > 2(1+4P B_1)Q^2,         Q<=Y^10.                    (9)
```

The smaller second-stage density eta makes these sufficient for the
first stage also, since every domain has size at most 11Y. These are
top-precision conditions, not conditions imposed directly at h_0.

**Exactness through the selected tower.** At one selected lift t_j,
t_j alpha_(j,x)=alpha_(j-1,x)+n_x for actual integers n_x.
The sharp scalar edge relation gives a real residual epsilon_j of size
at most 1/h_j. If the preceding edge was exact, t_j epsilon_j is an
integer. Its magnitude is at most 1/h_(j-1)<1, so it is zero.
Induction gives exact edge relations at every recorded level and after
every restriction, for both coordinates. This holds for the selected
root branches; it does not replace them by more favorable roots.

**Exactness of the constructed split.** Every path error in DERIVATIVE's
collision proof now vanishes. Any of its eligible nontrivial closed
walks gives (S-R)alpha_(T,x) in Z, with 0<|S-R|<=Q. Its nearest-integer
construction therefore returns the exact rational torus value, with
real residual beta_x=0. The same construction for zeta gives gamma_x=0
on its further restriction. Even a different approximation satisfying
the published certificate must agree: distinct rational torus values
of denominator at most Q are at least 1/Q^2 apart, while B_1/H<1/Q^2.
The residual bound is also less than 1/2, so the real residual is zero.

**Common denominator and retained mass.** The first rationalization
retains original directed density at least mu/32; the second at least
mu/1024=d/2. The final undirected graph has minimum degree dM^2. Both
constant reduced denominators r_1,r_2<=Q and unit-label conditions hold
on this same final graph; the second restriction preserves the first.
Assume the GRH congruence expansion input in
[QUADRATIC-GLOBAL-PHASE](QUADRATIC-GLOBAL-PHASE.md), in its full prime
range for moduli at most Y^10, with constants E_cong,c_cong and

```text
E_cong P^(2-c_cong)/M^2 <= d/2,
E_pos  P^(2-c_pos) /M^2 <= d/2.                         (10)
```

Its degree-one count on the final graph gives, for i=1,2,
phi(r_i)<=22 E_cong/d and r_i<=2(22 E_cong/d)^2. Consequently

```text
D=lcm(r_1,r_2) <= 4(22 E_cong/d)^4.
```

This is fixed at fixed initial density and expansion constants. Counting
both traversals of the final undirected graph with positional expansion
gives N_f>=dY/(2 E_pos). Let N_0 be the original number of vertices.
At least one original direction per edge remains,
so its original records number at least

```text
(d/2) N_f M^2 >= d^2 Y M^2/(4 E_pos)
               >= d^2 N_0 M^2/(44 E_pos).               (11)
```

There is no intersection of independently selected coordinate sets here.
These are sequential restrictions of one graph, with fixed positive mass.

**Actual descent.** Real representatives satisfy
Lprod alpha_(T,x)=alpha_(0,x)+n_x, and likewise for zeta. Multiplying
the top rational part by Lprod and subtracting these actual integers
does not enlarge D. The descended residual is
U_x=Lprod(beta_x,gamma_x)=0, and the descended rational part equals
the FULL original real slope vector. Its edge differences therefore
equal the actual original integral right slopes, not merely congruences.
No coprimality between Lprod and D is needed for this descent.

In DRIFT-NORMALIZATION's prescribed subsequent construction,
V=x_0 U_(x_0)=0 and delta_x=0, so its residual and common-drift gauges
are identities. Thus (1)'s arbitrary zero-rational-part split is not
the output of this dense exact-input route. This does not dispose of
the local control, supply a full central lift, or extend to positive
horizontal derivative errors. The next unresolved interface is whether
actual nonzero-error provenance supplies useful control of the central
connection after this selected split; small corrected central errors
alone are still insufficient by (6)--(8).

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` and
`/root/derivative_audit` independently constructed this diamond and
the size test; `/root/derivative_check` checked the matrix identities,
free-output alternative, congruences and quantitative bound.
They are preparation contributors, not independent lab reviewers.
The same three preparation contributors derived and checked the exact-input
consistency argument (9)--(11), including actual branch selection, sequential
retention, denominator bounds and descent. This remains written mathematics,
not an experiment, compiled formal proof or independent lab assessment.
Requested assessment: (1)--(8), especially actual realizability,
bounded versus unrestricted output, and the fine-provenance/density
limitations; also the conditional exact-input consistency check (9)--(11).
No canonical lab state or assessment is changed.
