# Extracting relations between the original Heisenberg orbits

A fixed-strength separated family of Liouville correlations in the standard
three-dimensional Heisenberg model yields a fixed-density prime-labelled
graph of exact orbit relations. The original orbits and correlations are
retained. Each relation has a left smooth factor and a right integral factor;
the smooth factor can be made small at any FIXED prescribed tolerance by a
finite refinement. This does not yet supply a nonabelian lifting theorem.

**Follow-up:** [HEISENBERG-CRT.md](HEISENBERG-CRT.md) supplies explicit
one-step gluing and common-pair consolidation, with density and correlation
costs. Compatibility across families and iteration remain separate gaps.

This is a conditional written contributor deduction awaiting lab assessment.
It assumes GRH and the earlier quadratic lifting/structure chain through
[HEISENBERG-EXCEPTIONS.md](HEISENBERG-EXCEPTIONS.md), pinned at
`1238bf294c17b0c902ea5badfa0a6e813c1a952d`. That dependency has not been
independently proved here. Full nilsequence cancellation, local U3 decay,
quantitative RMS, the full twisted moment M and Chowla remain unresolved.

The existing local relation and large-sieve inputs are MRTTZ,
[arXiv:2007.15644v3, Definition 4.9 and Propositions 4.10--4.12](https://arxiv.org/html/2007.15644v3).
We use their finite coarse cover after the two exceptional alternatives have
been excluded. Its relation holds for all real arguments with a smooth left
factor and an integral right factor. The new work below checks the short-scale
exception losses, finite refinement, and graph count on our parameters.
The elementary prime selection is already proved in
[QUADRATIC-EXTRACTION.md](QUADRATIC-EXTRACTION.md), at
`9d4aea1bff87e6b42845a2f788e127ea244db6e7`; its Elliott bound applies to
arbitrary bounded sequences, not only quadratic phases. No novelty claim.

## Statement and quantifiers

Use

```text
(x,y,z)*(x',y',z')=(x+x',y+y',z+z'+x y'),
Gamma=Z^3,  G_0=G_1=G,  G_2=center,  G_3={1}.
```

Polynomial maps for this filtration have coordinate degrees at most (1,1,2).
Fix a Lipschitz function F on G/Gamma with |F|<=1, and fixed
0<eta,nu,rho<=1. Let positive integers X,D tend to infinity with

```text
log D/log log X -> infinity,       log D/log X -> 0.
```

Put Y=X/D. Supply D-separated real centers S in [X,2X], N=|S|>=nu Y,
and polynomial maps g_c:R->G satisfying

```text
|sum_(c<=n<c+D) lambda(n) conjugate(F(g_c(n)Gamma))|>=eta D. (1)
```

All sums are over integers. Set theta=eta/100 and
a=(1/10)exp(-128/eta^2). For sufficiently large scales there is a selected
P with D^a<=P<=D^(1/10). Put h=D/P and let M count ALL primes in [P,2P].
There is a finite K=K(F,eta,rho), independent of X,D,P and all orbit
coefficients, such that the ORIGINAL vertices and orbits carry at least

```text
sigma N M^2 directed edges,   sigma=nu theta^3/(8192K)>0.    (2)
```

An edge is a distinct-vertex, distinct-prime quadruple (c,d,p,q), with
p,q in the narrower selected window [P,(1+theta)P). It has a deterministically
assigned real grid point z and polynomial maps epsilon,gamma such that

```text
0<=c/p-z<theta h,       0<=d/q-z<theta h,
|q c-p d|<=PD/10,
g_c(p t)=epsilon(t) g_d(q t) gamma(t)    for EVERY real t,
gamma(n) in Gamma for EVERY integer n.                     (3)
```

In Lie coordinates log(x,y,z)=(x,y,z-xy/2), with the maximum coordinate
norm, the left factor satisfies

```text
max_(0<=j<=2) sup_(z-h<=t<=z+2h)
    h^j |(d/dt)^j log epsilon(t)| <= rho.                   (4)
```

Thus the derivatives are controlled on an actual real neighborhood, including
both scaled original intervals. With x=c/D, y=d/D, r=q, s=p, the geometry is
|r x-s y|<=P/10 and the relation compares g_c(s t) to g_d(r t).
No correlation for an altered orbit, or for an enlarged physical interval,
is asserted. All constants and rho are fixed BEFORE the scales grow. In
particular (2) makes no assertion uniform as rho tends to zero with X.

## Prime selection and alignment retain actual correlations

Apply the restricted Elliott estimate in QUADRATIC-EXTRACTION to
b_c(n)=lambda(n) conjugate(F(g_c(n)Gamma)) on [c,c+D). This is 1-bounded.
For p<=D^(1/10), its normalized discrepancy Delta_(c,p) obeys
sum_p |Delta_(c,p)|^2/p<=4. Thus primes with |Delta_(c,p)|>eta/2 have
reciprocal mass at most 16/eta^2, for each c. Since lambda(pn)=lambda(p)lambda(n)
and |lambda(p)|=1, every remaining pair has

```text
|sum_(c/p<=n<(c+D)/p)
    lambda(n) conjugate(F(g_c(pn)Gamma))|>=eta D/(2p).       (5)
```

The harmonic-mass and short-window argument of that note selects P and at
least theta NM/16 such pairs in [P,(1+theta)P). It uses the FULL dyadic
prime count M for normalization; it does not require P=D^(1/10).

Assign each good (c,p) to
z=theta h floor(c/(p theta h)), J_z=[z,z+h). Replacing the interval in (5)
by J_z changes at most 3theta h+2 terms. For h>=100/eta, (5) and
theta=eta/100 therefore give

```text
|sum_(n in J_z) lambda(n) conjugate(F(g_c(pn)Gamma))|>=eta h/8. (6)
```

The rescaled map remains the original map composed with t->pt.
There are at most 4Y/theta occupied grid points for large scales.

## Excluding bad grids before making a cover

Choose once and for all the finite catalogs, bounds and correlation
thresholds in the cited large-sieve consequence for fixed F and eta/8.
This choice precedes X,D,P and any greedy selection. On intervals where
its two exceptional alternatives are absent, a greedy construction yields
at most K0 actual maps u_k(t)=g_c(pt) among those in (6), with every other
u_i assigned to a representative and a decomposition

```text
u_i(t)=epsilon_i(t) u_k(t) gamma_i(t),
gamma_i in Poly(Z -> Gamma),   sup_(t in J_z)|log epsilon_i(t)|<=B0. (7)
```

K0 and B0 are fixed. To be explicit about this use of greedy selection:
fix a uniform relation bound allowed by the source, add a map only if it
has no relation with that bound to any previously selected map, and stop
before exceeding its fixed packing bound. Inverting an oriented relation
only inverts its smooth and lattice factors, so orientation causes no loss.
Representatives satisfy (6). The source's finite catalog is not regenerated
with growing complexity as the greedy procedure proceeds.

We now justify excluding the exceptional grids at our scales. Write
V=X/P. Eventually every occupied z is in [V/2,2V]. Color the integer
grid index modulo L=ceil(1/theta); each color has h-separated starts.
Divide each color into [V/2,V) and [V,2V], assigning the common boundary
only once. HEISENBERG-EXCEPTIONS applies to each of these finitely many
families, with length h, and removes o(V/h)=o(Y) intervals in total.
Outside them its exceptional correlations are o(h), below the fixed
large-sieve thresholds. This proves the availability of (7) there.

For each fixed z,p, possible c lie in [pz,pz+p theta h), an interval of
length at most (1+theta)theta D<D. D-separation allows at most one c.
Hence each removed grid loses at most M good pairs. The total loss is
o(YM)=o(NM), so at least

```text
theta NM/32 good pairs remain.                              (8)
```

This use is uniform over the selected P: every sequence D^a<=P<=D^.1
satisfies log h/log log V->infinity and log h/log V->0. A failure of the
asserted uniform small-o would select a sequence contradicting the prior
maximal estimate, which is itself uniform over separated interval families.
Only fixed catalogs and finitely many colors are involved.

## Refinement respects the order of group multiplication

First, two assignments to the same coarse representative give exactly

```text
u_i=(epsilon_i epsilon_j^(-1)) u_j (gamma_j^(-1) gamma_i).   (9)
```

There is no interchange of factors. Products and inverses of these filtered
polynomial maps remain polynomial; the right factor takes integer arguments
into Gamma because Gamma is a group. No bound on its coefficients is needed.
The left factor is bounded on J_z by a constant depending only on B0, but
this COARSE statement alone does not give (4).

Here is a finite refinement giving exactly the stated fixed tolerance.
Use v=(t-z)/h and U_i(v)=log epsilon_i(z+hv). Its horizontal coordinates
are affine and its central coordinate quadratic. Let |U|_* denote the
maximum of its seven real coefficients. Interpolation at v=0,1/2,1 and
(7) imply |U_i|_*<=B for a fixed B>=1 depending only on B0. Endpoint
values follow by continuity even though J_z was half-open.

Partition this coefficient box into cells of side

```text
delta=rho/[7(1+2B)].
```

Choose an actual map in each occupied cell of each coarse class and make
all assignments single-valued. There are at most
K0(2+2B/delta)^7 cells; take K to be an integer upper bound. If i,j are
in the same cell, Delta=U_i-U_j has coefficient norm at most delta.
The step-two BCH formula in these coordinates gives

```text
log(epsilon_i epsilon_j^(-1))
   =Delta - (1/2)[Delta,U_j].                               (10)
```

The bracket has only central coordinate
Delta_x (U_j)_y-Delta_y (U_j)_x. Each coefficient has magnitude at most
4B delta, so the coefficient norm in (10) is at most (1+2B)delta.
For a quadratic with coefficient norm C on -1<=v<=2, its value and
first two v-derivatives have magnitudes at most 7C, 5C and 2C,
respectively. The chain rule now proves (4) for the factor in (9).

The mesh is applied to the bounded LEFT factors, not the potentially
unbounded orbits or right factors. Consequently there is no hidden
conjugation by u_j and no loss depending on its coefficients. This is a
fixed-tolerance refinement of a coarse cover, not a uniform sharp lifting
or tower theorem. The number of classes can grow as rho shrinks.

## Edge count and preservation of original data

Label every retained pair by its unique (z,coarse class,coefficient cell).
There are at most 4KY/theta labels. Cauchy--Schwarz and (8) give at least

```text
(theta NM/32)^2/(4KY/theta)
  =theta^3 N^2 M^2/(4096KY)
  >=2sigma NM^2                                             (11)
```

ordered pairs sharing a label. Each yields (9)--(10). Since both c/p and
d/q belong to the same grid cell,
|qc-pd|<(1+theta)^2 theta PD<=PD/10. Each quadruple has just one label,
so there is no witness multiplicity to divide out.

At most NM pairs are identical. For M>=1/sigma, deleting them leaves
(2). If p=q, geometry forces |c-d|<=D/10, hence c=d. If c=d and p!=q,
it would force X<=PD/10, impossible for large scales since Y/P->infinity.
Thus all remaining quadruples have distinct vertices and prime labels.
Both orientations are counted as directed edges with the indicated labels.

The vertices still use g_c and the input correlations (1); no new orbit
has replaced them. Integer D makes the elementary discrepancy proof exact
even for real c. One may floor a real D and halve the fixed eta and nu
when necessary, losing at most one summand per original interval.

## Next obligation and limits

The next bounded investigation is an explicit Heisenberg lifting interface:
given relations (3)--(4), determine which integral subgroup and ordered
factorization allow prime roots or CRT gluing, preserving original orbit
values on integer arguments. Audit the one-step smoothness/density cost
before attempting iteration. MRTTZ Proposition 4.14 is a source candidate;
its qualitative bounded-complexity statement must not be assumed to pay
the number of growing layers at these scales. The finite refinement above
does not provide that missing quantitative control.

Stop that investigation at a checked one-step implication or a concrete
obstruction. Do not port the commuting binomial-coefficient lattice proof
to these coordinates. This model also does not cover all two-step products
or nilmanifolds appearing in the inverse theorem. Even its eventual local
cancellation would leave the broader nilsequence family, quantitative RMS
and full M obligations visible.

A failure of the finite-cover uniformity, exceptional-pair loss, ordered
identity or count would invalidate the extraction. Evidence here is a
written argument, not a numerical experiment, Lean build or independent
lab assessment. Brooklyn supplied the research direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` prepared the argument;
`/root/derivative_audit` checked the local relation and refinement, and
`/root/derivative_check` checked the grid loss and graph count. They are
preparation contributors, not independent lab reviewers. Earlier notes
retain transitive attribution. Requested lab check: the finite catalogs,
(7)--(11), and the distinction between this extraction and lifting.
No canonical lab state is changed.
