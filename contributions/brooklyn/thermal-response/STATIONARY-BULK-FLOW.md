# Stationary bulk flow and scalar generator domains

This continues the actual coupled frame-lattice model in [README](README.md),
using the Gibbs measures from [BULK-GIBBS-LIMIT.md](BULK-GIBBS-LIMIT.md) and
the growth-class uniqueness proved in [BULK-TRAJECTORIES.md](BULK-TRAJECTORIES.md).
It supplies the measurability and stationarity that trajectory existence
alone did not establish. All fields evolve under the original Hamiltonian.

This is an author-checked written argument using classical compactness,
measurable inversion and unitary-group theory. It is not independently
reviewed, formally compiled, a novelty claim or a recent AI theorem transfer.

## Statement

Keep the original parameter assumptions and fixed T>0. Let nu be any of
the periodic bulk Gibbs limits already constructed, on
Omega=(R^7 x R^7)^(Z^2), with coordinates (Q_n,P_n).

There is a Borel set D in Omega with nu(D)=1 and a jointly Borel flow
Phi: R x D -> D such that

    Phi_0 x=x,   Phi_(s+t) x=Phi_s(Phi_t x),
    (Phi_t)_*nu=nu.                                         (1)

Every orbit solves the infinite Hamilton equations and has at most linear
spatial position growth on each bounded time interval. These are the unique
orbits in that growth class. The operators

    U_t h=h composed with Phi_t

form a strongly continuous unitary group on complex L^2(nu). Write
U_t=exp(-it A), with A self-adjoint, and L=-i A for its skew-adjoint generator.

For any finitely supported complex lattice function f, set

    q_f=sum_n f_n psi_n,   p_f=sum_n f_n p_n,
    F_f=sum_n f_n F_n^psi.

Then q_f is in Dom(A^2), p_f is in Dom(A), and

    L q_f=p_f,   L p_f=F_f,
    ||A q_f||_2^2=T sum_n |f_n|^2,
    ||A^2 q_f||_2^2=T Gamma_f,                              (2)

where

    Gamma_f=m^2 sum_n |f_n|^2
       +c0^2 sum_(n,i)|f_(n+e_i)-f_n|^2
       +eta E_nu sum_n |E_n (D f)_n|^2.                      (3)

Every sum in (3) is finite. The frame moment bound gives

    Gamma_f <= m^2 ||f||_2^2
       +c0^2 sum_(n,i)|f_(n+e_i)-f_n|^2
       +(eta C_T/2) sum_n |(D f)_n|^2.                       (4)

These are bulk statements for finitely supported probes. They do not yet
define a fixed-momentum spectral fiber or justify a real-frequency limit.
The subsequent [bulk spectral-response note](BULK-SPECTRAL-RESPONSE.md)
constructs a.e. scalar momentum fibers and their upper-half-plane response;
it preserves the real-frequency and individual-momentum limitations.
No ordered or pure phase, Gibbs-state uniqueness, pole, linewidth, kinetic
limit or equality of information and propagation tensors follows here.

## 1. Fixed-exterior flows preserve the same bulk Gibbs measure

Let A_N be an increasing sequence of finite boxes exhausting Z^2. Evolve
all positions and momenta in A_N with the local Hamiltonian containing
every interaction whose support meets A_N; freeze the exterior coordinates
and momenta. Denote this map on Omega by Phi_t^N.

Whole completed stars are nonnegative. The coercivity estimate in the
preceding notes makes every such finite flow complete for every exterior
boundary vector. The force is smooth and depends on finitely many exterior
positions, so finite-time solutions depend continuously on the initial
interior variables and that boundary vector. In particular Phi_t^N is Borel.

The conditional Gibbs density in A_N is invariant by finite-dimensional
Liouville's theorem and energy conservation. Exterior variables are fixed.
The DLR property therefore gives (Phi_t^N)_*nu=nu for every N and t.
This uses an already constructed infinite-volume Gibbs measure throughout;
it does not mistake a periodic extension for a DLR measure.

Let mu_N be the law, starting with x distributed as nu, of the full path
t -> Phi_t^N x in the Polish space

    X=product_(n in Z^2) C(R,R^14),

with uniform convergence on compact time intervals at each fixed site.
Every time marginal of mu_N is nu, and mu_N is invariant under time shifts.

## 2. Tightness of the path laws needs only the moments already proved

The preceding bulk note gives uniform fourth moments for Q_n; P_n has
the same centered Gaussian law at every time under mu_N. The local force
has polynomial degree at most three and radius two. Thus

    |F_n(Q)|^(4/3) <= C[1+sum_(|j-n|<=2)|Q_j|^4].            (5)

The constant depends on the fixed parameters, not the site or box. For
each finite tau, stationarity and (5) give uniform expectation bounds for

    |Q_n(0)|^4 + integral_(-tau)^tau |dQ_n/dt|^4 dt,
    |P_n(0)|^(4/3)
              + integral_(-tau)^tau |dP_n/dt|^(4/3) dt.      (6)

For frozen sites the derivatives are zero, so these bounds remain valid.
Hölder's inequality bounds Q increments by a random constant times
|t-s|^(3/4), and P increments by a random constant times |t-s|^(1/4).
Markov's inequality and Arzela-Ascoli give tightness for each site on each
compact interval. A countable compact-product and diagonal argument gives
tightness on X. Prokhorov yields a subsequential weak limit mu.

In particular no unproved sixth position moment or L^2 bound on every
force component was used to obtain path tightness.

## 3. The limit solves the equations and has the uniqueness growth bound

For a fixed site n, once n is interior to A_N its path satisfies

    Q_n(t)=Q_n(0)+integral_0^t P_n(s) ds,
    P_n(t)=P_n(0)+integral_0^t F_n(Q(s)) ds.                  (7)

The residuals in (7) are continuous functions on X at fixed t: the force
is continuous and uses only finitely many sites. The zero-residual sets
are closed. Weak convergence puts mu on these sets for every site and
rational t, hence for all t by continuity. Its paths are classical
solutions. Evaluation at any time is continuous, so every time marginal
of mu is nu. Continuous time shifts also preserve mu.

For each fixed tau, integration of dQ/dt and Hölder give

    E_mu_N sup_(|t|<=tau)|Q_n(t)|^4 <= C_tau                 (8)

uniformly in n and N: bound the supremum by a constant times |Q_n(0)|^4
plus (2tau)^3 integral_(-tau)^tau |P_n(t)|^4 dt. The same estimate holds
under mu by lower semicontinuity. Since sum_n(1+|n|)^(-4)<infinity in two
dimensions, Markov and Borel-Cantelli imply

    sup_(|t|<=tau,n) |Q_n(t)|/(1+|n|)<infinity               (9)

mu-almost surely. Intersect over positive integer tau. The uniqueness
argument in BULK-TRAJECTORIES now applies to mu's paths. This is a bound
on the whole time interval, not merely on each fixed-time marginal.

## 4. A common Borel domain makes an actual flow

Let G be the set of all paths in X satisfying (7) and (9). It is Borel:
the equations are countable closed conditions at rational times, and
for each integer tau the growth condition is a countable union over an
integer bound followed by countable intersections over sites and rational
times. We just proved mu(G)=1.

Initial evaluation e_0:G->Omega is injective by growth-class uniqueness.
The Lusin-Souslin theorem gives a Borel image D=e_0(G) and a Borel inverse
J:D->G. Since (e_0)_*mu=nu, this D has full nu measure. Define

    Phi_t(x)=J(x)(t).

Evaluation is jointly continuous on R x X, so Phi is jointly Borel.
Time shifts preserve G. A shifted path has the same growth condition on
each bounded time interval, and uniqueness implies

    J(Phi_t x)(s)=J(x)(s+t).

This proves invariance of D and the group law for all real s,t on one
common domain. It avoids an uncountable intersection of unrelated
fixed-time full-measure sets. Also J_*nu=mu, since e_0 is injective on G;
the time marginals of mu now prove the measure invariance in (1).

Invariance makes U_t unitary. For bounded continuous cylinder h, path
continuity and dominated convergence imply ||U_t h-h||_2 ->0 as t->0.
These functions are dense in L^2(nu); unitarity extends continuity to
every h in L^2. Stone's theorem supplies A with the stated sign convention.

## 5. Scalar-force integrability and generator domains

The generic cubic-force estimate (5) supplies only L^(4/3). It is not
enough to put scalar momentum in the generator domain. The coupled
Gibbs law supplies a stronger identity specifically for scalar forces.

Let S contain the finite support of f. Condition on all variables except
the scalar positions (psi_n)_(n in S). DLR followed by finite-dimensional
conditioning gives a Gaussian with potential

    (1/2) psi_S^T K_S psi_S + b_S^T psi_S + constant,
    K_S >= m^2 I.

K_S and b_S are finite functions of the conditioned variables. The
scalar-force vector in S is -K_S psi_S-b_S. Its conditional mean is zero
and its conditional covariance is T K_S, independently of b_S. Hence

    E_nu |F_f|^2 = T E_nu [f^* K_S f]=T Gamma_f.             (10)

Extend f by zero outside S when calculating the quadratic form. The
scalar mass, nearest-neighbor gradients and eta|EDpsi|^2/2 give exactly
(3). The term -g r dot EDpsi is linear in psi and has zero scalar Hessian.
The square-symmetric bulk state has E_nu(E_n^T E_n)<= (C_T/2)I, proving
(4). Thus F_f is in L^2 without assuming sixth moments of all coordinates.

Also q_f is in L^2 by the static covariance bound, and p_f is in L^2 by
the independent Gaussian momenta. Equation (7), finite support and measure
invariance give the following identities as Bochner integrals in L^2:

    U_t q_f-q_f=integral_0^t U_s p_f ds,
    U_t p_f-p_f=integral_0^t U_s F_f ds.

Strong continuity makes their difference quotients converge in L^2.
Consequently Lq_f=p_f and Lp_f=F_f, with the asserted generator domains.
Gaussian momentum covariance and (10) give (2). No generator-core theorem
for all cylinder functions or all force components has been asserted.

## Remaining question and attribution

This completes the stationary bulk-flow and finite-probe scalar-domain
construction. It creates a legitimate setting for bulk time correlations.
The subsequent [bulk spectral-response note](BULK-SPECTRAL-RESPONSE.md)
constructs the spatial spectral disintegration, moment identities and
response representation. A plane wave is still not a finitely supported
L^2(nu) observable, and the fibers have an a.e. momentum interpretation.
The near-real-frequency and selected-phase problems remain open.

Classical inputs are Prokhorov, Arzela-Ascoli, Lusin-Souslin and Stone.
For the measurable-image/inverse step see Anush Tserunyan's
[Introduction to Descriptive Set Theory, Theorem14.3 and Corollary14.4](https://www.math.mcgill.ca/atserunyan/Teaching_notes/dst_lectures.pdf#page=53).
This is a reference for a standard theorem, not a new research release.
The preceding trajectory note credits Lanford, Lebowitz and Lieb's
existence and uniqueness framework; here the invariant path-law limit is
constructed explicitly. No independent novelty survey is claimed.

Brooklyn Rose Ludlow supplied the agenda and historical model reports.
README and the two preceding notes retain the original/transitive model
and finite-volume derivation contributors. In source session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, /root prepared and checked this
extension. Earlier helper reviews do not cover it, and no independent
preparation review, formal build or numerical experiment was obtained.

Requested lab check: conditional finite-flow invariance, path tightness
using only fourth moments, the full-interval growth estimate, the common
Borel flow domain, and the conditional scalar-force/domain identities.
