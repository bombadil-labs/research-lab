# Remove the small horizontal residual before the common drift

The large approximate-drift remainder in
[VALUE-TRANSPORT](HEISENBERG-VALUE-TRANSPORT.md), pinned at
`069b90b79165628946d813a92a7fe92913e5bcdf`, can be avoided by changing
the order of gauges. First remove only the small residual delta_x,
using its own centered gauge. This leaves exact common drift V/x
with a controlled full error norm, and preserves the actual right factors.
It does not cancel the remaining lattice transport.

Below, a supplied real horizontal split on a minimum-degree graph gives
the required paired approximation on ONE graph ball. Both coordinates
use the same paths and the same restriction. This closes the paired
real-part estimate under the displayed inputs, not construction of the
supplied split from an actual Liouville correlation.

This is written contributor mathematics, not an experiment, compiled
formal proof, independent lab assessment or novelty claim. The positional
expansion input and Pilatte/Walsh provenance are those of
[REAL-PART](QUADRATIC-REAL-PART.md) and the real scalar section of
[GLOBAL-PHASE](QUADRATIC-GLOBAL-PHASE.md). Their conditional analytic
inputs are retained, not independently re-proved here.

## One ball for both real coordinates

Let A be nonempty, 1-separated in[Y/10,10Y], with N=|A|<=11Y.
All vector absolute values below mean the infinity norm.
Use all M primes in[P,2P], P>=1000. Supply a simple undirected graph
of minimum degree at least dM^2>=1, with 0<d<=1. Each traversal has
unique labels p!=q, reversed by interchange, and satisfies

```text
|px-qy|<=P/10,       |q U_x-p U_y|_infinity<=rho/ell,
0<rho,              ell>0.                              (1)
```

Each undirected edge must witness at least one direction of the original
Heisenberg relations. Supply actual real horizontal slopes v_x=R_x+U_x
with qR_x-pR_y equal to the actual integral right-factor slope.
R_x may be rational with a common denominator, but the following argument
does not create or enlarge that denominator. Original left errors have
anchored log-C2 norm at most rho on their supplied one-sided intervals.
Physical centers are c_x=P ell x.

Use the following notation and finite hypotheses:

```text
L=ceil(log(11Y)/log 3)+1,    eta=d/3,    W_occ=402000L,
2^L<=Y/2,                  Y>=200P^3,
P>=(log(200Y))^C,
E W_occ^2 P^(2-c)/M^2<=eta/2,
Y>4400 E W_occ^2/eta.                                    (2)
```

Here E,c,C are constants for the wider-support multiset positional
estimate REAL-PART(7)--(9): for n occurrences in[Y/200,200Y] with
unit-interval occupancy at most W_occ, the count at tolerance epsilon P
is at most E W_occ^2[nP^(2-c)+epsilon n^2M^2/Y], for
200/Y<=epsilon<=1. Its recorded RH-based sufficient range is included
in (2); it is an input, not a consequence of graph density.

Fix x_0 in A. The ball-growth argument of REAL-PART selects B=B_j,
j<=L, with |B_j|<=3|B_(j-1)|. Write n=|B|. It retains at least
eta nM^2 oriented undirected edges and at least (eta/2)nM^2
original directed records. Choose paths from x_0 of length at most L,
with products Rprod_x of p labels and Sprod_x of q labels. The geometric
path bounds in that note give, with r_x=Sprod_x/Rprod_x,

```text
all subpath ratios and reciprocals in[1/200,200],
|r_x-x_0/x|<=200L/Y,
|U_x-r_x U_0|_infinity<=200L rho/(P ell).                 (3)
```

The last line sums the real errors in (1), each multiplied by a suffix
ratio at most 200. It holds for the vector on the SAME paths. The
occurrences z_x=Y r_x have support[Y/200,200Y] and occupancy at most
W_occ, by the separation argument in REAL-PART.

Choose a coordinate i with |U_0^(i)|=|U_0|_infinity. On each internal
edge, (1) and (3) imply

```text
|U_0^(i)| |q z_x-p z_y| <= 810Y L rho/ell.                (4)
```

In fact 1+800L suffices in place of 810L. The case U_0=0 is immediate.
Otherwise use tolerance epsilon_0=810Y L rho/(|U_0|P ell).
If epsilon_0>=1 the following bound already holds; otherwise apply
the positional estimate at max(epsilon_0,200/Y). Absorption and n<=11Y
give epsilon>=eta/(22E W_occ^2), while the strict last condition of
(2) excludes the artificial floor. Consequently put

```text
B_0=22*810 E W_occ^2 Y L rho/(eta P ell),
epsilon_* =200 B_0 L/Y+200L rho/(P ell),
V=x_0 U_0.
Then |V|<=10Y B_0,       U_x=V/x+delta_x,
|delta_x|<=epsilon_*                 for every x in B.  (5)
```

The maximum coordinate bounds both coordinates at once. No independently
selected second ball or intersection of dense subsets is involved.
For fixed d and source constants, (5) is the claimed
|V|=O(rho Y^2(log Y)^3/(P ell)) and
epsilon_*=O(rho(log Y)^4/(P ell)).

For an absolute retained-mass bound, also assume the original-position
estimate of [LAYERS](QUADRATIC-LAYERS.md)(1), with constant E_pos, and
E_pos P^(2-c)/M^2<=eta/2. Counting the oriented edges inside B gives
n>=eta Y/(2E_pos). Thus at least eta^2 Y M^2/(4E_pos), and hence
eta^2 N M^2/(44E_pos), original records remain. These are explicit
one-time costs, not near-all-mass estimates or costs to repeat each level.

## A local gauge with a paid full norm

On the retained ball let epsilon=max|delta_x| and G=P ell epsilon.
Use exponential Heisenberg coordinates and take

```text
T_x(w)=exp(delta_x(w-c_x),0),
f_x=T_x^(-1)g_x,
E^1_e=(D_q T_x)^(-1) E_e D_p T_y.                        (6)
```

Then D_q f_x=E^1_e D_p f_y gamma_e with the SAME integral gamma_e.
The horizontal slope of f_x is exactly R_x+V/x; the horizontal slope
of E^1_e is exactly (q/x-p/y)V. No record is deleted by (6).

Define ||F||_2=max_(0<=j<=2) ell^j sup_I |F^(j)|_infinity
for Lie-algebra-valued polynomials on the original I=[u,u+ell], u=c_x/q.
Let A(w)=log T_x(qw), B(w)=log T_y(pw), X(w)=log E_e(w).
Because qw-c_x=q(w-u), ||A||_2<=2G. Sharp geometry gives
|pu-c_y|<=P ell/10, so ||B||_2<=2.1G<=3G.
These use only the original one-sided interval, including endpoints
by continuity, and do not estimate any coefficient at a distant origin.

Leibniz and the horizontal bracket give
||[F,H]||_2<=8||F||_2||H||_2. The exact step-two BCH identity is

```text
log E^1_e=-A+X+B+(-[A,X]-[A,B]+[X,B])/2.
```

Using both gauge bounds <=3G therefore proves the full bound

```text
||log E^1_e||_2 <= rho_1,
rho_1=rho+6G+24rho G+36G^2.                              (7)
```

With (5), G<=P ell epsilon_*=O(rho(log Y)^4), hence rho_1 is
polylogarithmic at fixed rho,d. This is an explicit local normalization
cost. It is not a fixed error budget or an application of the existing
constant-horizontal tower: the common drift still gives variable
horizontal errors. Any later scalar use must check its finite precision
inequality with the actual resulting budget.

Right integral constants may now reduce the new horizontal vertex
constants into[0,1)^2, transforming gamma as in VALUE-TRANSPORT(3)
and leaving E^1 unchanged. Its exact-common-drift formula then applies
without the large generic approximate-drift remainder. The remaining
lattice and geometric terms are computed from THESE new representatives
and actual right factors, not copied unchanged from the old ones.

## The actual central coefficients give a twisted scalar relation

Assume now that D is a supplied positive integer clearing the rational
slopes R_x. Apply VALUE-TRANSPORT's exact-common-drift gauge to f, using
the normalized representatives just specified. Write Z_e for the
exponential central coordinate of E^1_e and L_e,G_e for the lattice
and geometric terms computed there. The second transformed error has
constant horizontal part and central derivative Z'_e+L_e+G_e.

Normalize its vertex values at zero as in
[CENTRAL-ERROR-REDUCTION](HEISENBERG-CENTRAL-ERROR-REDUCTION.md).
Let phi_x be D times the resulting zero-constant matrix central coordinate.
That note's exact integral-polynomial calculation gives an ACTUAL
integer-valued quadratic N_e, with zero constant, such that

```text
D_q phi_x-D_p phi_y
 = N_e+D[Z_e(w)-Z_e(0)+(L_e+G_e)w].                     (8)
```

Indeed the new constant horizontal slopes are R_x; multiplying the
cross terms in CENTRAL-ERROR-REDUCTION(3) by D makes them integer-valued.
Subtracting the central error at zero leaves the displayed polynomial
because its derivative is Z'_e+L_e+G_e. No bound at zero is inferred.

Write phi_x=a_x^phi binom(w,2)+b_x^phi w,
z_x^phi=2b_x^phi-a_x^phi, and N_e=n_2 binom(w,2)+n_1w. At the original
anchor u, (8) becomes the exact pair

```text
A_err=q^2 a_x^phi-p^2 a_y^phi-n_2=D Z_e'',
q z_x^phi-p z_y^phi-(2n_1-n_2)+2u A_err-2D L_e
     =2D[Z'_e(u)+G_e].                                  (9)
```

Thus the top weighted error is <=D rho_1 and the second displayed
error, after multiplication by ell, is <=2D(rho_1+ell|G_e|).
The integer pair is the SAME pair from N_e; its parity is retained.
The large remaining connection 2D L_e has been kept explicitly rather
than included in that small-error budget. This is a twisted scalar
relation, not the ordinary R_1 predicate of the existing scalar tower.
In particular there is no right to absorb D L_e w into an integral
polynomial, discard parity, or select unrelated scalar lifting primes.

## Restoration and the remaining central problem

If a full tower for f is later constructed with product Q of lifting
primes and errors E^1_e(w/Q), set beta_x=D_(1/Q)T_x beta_x^f.
Its root identity is D_Q beta_x=g_x h_x and its comparisons contain
the original E_e(w/Q) literally: the two outer T factors cancel in
(6). If f was subsequently replaced by f lambda_x for integral
constants, use beta_x=D_(1/Q)T_x beta_x^f lambda_x^(-1); the resulting
right corrections/factors remain integral by conjugation. Restoration
has no new deletion or analytic estimate. It presupposes that tower.

The next task is a compatible lifting law for (8)--(9), retaining the
actual V-dependent connection. Neither these identities nor (5)--(7)
force the real cycle compatibility in VALUE-TRANSPORT(8). The unknown central solution,
any further norms, prime compatibility and the whole-tower mass budget
remain obligations. The supplied exact real split and minimum-degree
graph are additional input hypotheses; this note does not turn the
unpublished horizontal rationalization/descent audit into a theorem.
No general Heisenberg tower, actual Liouville extraction, nilsequence/U3
bound, RMS, full twisted M or Chowla proof is established.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root/derivative_audit`
proposed removing the small residual first; `/root/derivative_check`
checked its full BCH norm and exact restoration; `/root/derivative_audit`
also derived (8)--(9) from the actual central coefficients; `/root` derived the
joint vector-ball version; `/root/binary_transfer_audit` checked its
finite hypotheses, constants and retained mass. These are preparation
contributors, not independent lab reviewers. Transitive attribution is
preserved in the linked notes. Requested assessment: (1)--(9), the
one-time graph restriction and the remaining supplied-input boundary.
