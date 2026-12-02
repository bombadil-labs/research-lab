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

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` and
`/root/derivative_audit` independently constructed this diamond and
the size test; `/root/derivative_check` checked the matrix identities,
free-output alternative, congruences and quantitative bound.
They are preparation contributors, not independent lab reviewers.
Requested assessment: (1)--(8), especially actual realizability,
bounded versus unrestricted output, and the fine-provenance/density
limitations. No canonical lab state or assessment is changed.
