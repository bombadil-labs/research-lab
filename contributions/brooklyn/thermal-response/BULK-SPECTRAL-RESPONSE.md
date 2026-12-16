# Bulk scalar spectral measures and retarded response

The [stationary bulk flow](STATIONARY-BULK-FLOW.md) makes time correlations
well defined for finite probes in the actual coupled frame lattice. This
note constructs their joint spatial/temporal spectral measure, disintegrates
it over momentum, and proves the earlier response bound in this bulk state.
No infinite plane-wave sum is treated as an L^2 observable.

This is an author-checked application of classical spectral and measure
theory, submitted for lab assessment. It is not independently reviewed,
formally compiled, a novelty claim or a recent AI theorem transfer.

## Statement and conventions

Keep the original Hamiltonian, parameter assumptions and fixed T>0 from
[README](README.md). Let nu be any periodic bulk Gibbs limit already
constructed, with its stationary flow Phi_t. Use the inner product
<h,g>=E_nu[conj(h)g] and the Koopman convention U_t=exp(-it A).
Write dk=d^2k/(2*pi)^2 on the Brillouin torus and set

    a=m^2,  M=E_nu(E_0^T E_0),
    ell(k)=4 sum_i sin^2(k_i/2),  s(k)=(sin(k_1),sin(k_2)),
    d(k)=c0^2 ell(k)+eta s(k)^T M s(k),
    dbar(k)=c0^2 ell(k)+(eta C_T/2)|s(k)|^2.

The existing square symmetry and moment bounds give 0<=d<=dbar.
There is a measurable family of finite positive measures rho_k on R,
defined up to Haar-null changes in k, such that on a common full-measure
set of momenta

    rho_k is even in frequency,
    integral d rho_k=S_nu(k),
    integral omega^2 d rho_k=T,
    integral omega^4 d rho_k=T[a+d(k)].                       (1)

S_nu is the previously constructed static spatial density. For every
finitely supported complex f, put q_f=sum_n f_n psi_n and
fhat(k)=sum_n f_n exp(-ik dot n). The temporal spectral measure of q_f is

    rho_f(B)=integral |fhat(k)|^2 rho_k(B) dk.                (2)

For t>=0 and Im z>0 define, at those momenta,

    r_k(t)=T^(-1) integral omega sin(omega t) d rho_k,
    R_k(z)=integral_0^infinity exp(izt) r_k(t) dt
          =T^(-1) integral omega^2/(omega^2-z^2) d rho_k.     (3)

These are the spatial densities of the finite-probe retarded response,
as specified below. With b(z)=dist(z^2,[0,infinity))>0,

    |R_k(z)-1/(a-z^2)|
      <= dbar(k) max(1,|z|^2/b(z))/|a-z^2|^2.               (4)

The same full-measure set works for every Im z>0. Since dbar(k)=O(|k|^2),
(4) gives an essential small-momentum limit at fixed complex frequency,
locally uniform for z in compact subsets of the upper half-plane.
It does not assign an intrinsic value to an individual exceptional momentum,
including k=0, or prove a pole or a real-frequency limit.

## 1. Commuting spatial and temporal symmetries

Let tau_n shift a configuration by (tau_n Q)_j=Q_(j+n), and define
V_n h=h composed with tau_n. The bulk measure is translation invariant,
so V_n is unitary. A translated trajectory solves the same equations and
retains linear spatial growth on bounded time intervals. Growth-class
uniqueness therefore gives tau_n Phi_t=Phi_t tau_n on the common domain
of all such solutions used in STATIONARY-BULK-FLOW. Thus V_n commutes
with U_t, and (n,t)->V_n U_t is a strongly continuous unitary representation
of the locally compact abelian group Z^2 x R.

The joint spectral theorem supplies a projection-valued measure P(dk,domega)
with the convention

    V_n U_t=integral exp(-ik dot n-it omega) P(dk,domega).

For q_0=psi_0 define the finite positive scalar measure

    mu(B)=<q_0,P(B)q_0>.

Since V_n q_0=psi_n, the spectral measure for q_f is |fhat(k)|^2 mu.
The marginal of mu on the spatial torus is S_nu(k) dk by the preceding
static construction and uniqueness of the spatial covariance measure.

Disintegrate mu over this marginal, obtaining probability kernels kappa_k.
Set rho_k=S_nu(k) kappa_k. This proves (2). The lower static bound is
strictly positive almost everywhere, so marginal-null and Haar-null sets
coincide. The construction concerns scalar spectral measures associated
with psi_0; it does not assert that a plane wave itself belongs to L^2(nu).

## 2. Moment identities hold fiberwise, not only after spatial averaging

The preceding generator-domain theorem proves q_f in Dom(A^2) and

    ||A q_f||_2^2=T ||f||_ell2^2,
    ||A^2 q_f||_2^2=T Gamma_f,
    Gamma_f=integral |fhat(k)|^2 [a+d(k)] dk.                 (5)

The last equality uses translation invariance of M and Parseval for the
nearest-neighbor and centered gradients in the actual scalar Hessian.
For j=2,4 define the spatial measures

    mu_j(B)=integral_(B x R) omega^j d mu.

They are finite because q_0 is in Dom(A^2). Spectral calculus and (5) give
equality of their integrals against every |fhat|^2 with, respectively,
T dk and T[a+d(k)]dk. Squared trigonometric polynomials determine a finite
measure: uniformly approximate the square root of a nonnegative continuous
function by trigonometric polynomials. Hence

    mu_2=T dk,   mu_4=T[a+d(k)]dk.

Disintegration and uniqueness of Radon-Nikodym densities prove all three
moment identities in (1) on one full-measure set. This is stronger than
one integrated moment estimate and requires no pointwise Fourier series.

For evenness, let J be momentum reversal acting on observables by composition.
It is complex-linear and unitary, fixes q_0 and commutes with V_n. Reversing
a Hamiltonian trajectory and its momenta retains the growth class; uniqueness
gives J U_t J=U_(-t). The joint scalar measure is therefore invariant under
(k,omega)->(k,-omega), without changing k. Uniqueness of disintegration
gives even rho_k almost everywhere. A countable determining family of
frequency sets makes this a single exceptional set, not one set per test.

## 3. From a finite physical impulse to the bulk response density

First take real finitely supported f and perturb only the scalar momenta
at time zero by p_n->p_n+epsilon f_n. The full Gibbs state has independent
centered Gaussian momenta. The shifted law is absolutely continuous with
respect to nu with density

    exp(epsilon p_f/T-epsilon^2 ||f||_ell2^2/(2T)).

Thus the flow is defined almost surely also under the shifted law. The
density is differentiable at zero in L^2(nu); q_f composed with Phi_t is
in L^2 by invariance. Differentiating its expectation therefore gives

    r_f(t)=1_(t>=0) <p_f,U_t q_f>/T.                        (6)

This verifies response to an actual finite momentum impulse. Cross-probes
and their complex sesquilinear extension define the corresponding formula
for complex f; no physical complex force is required.

Since p_f=-i A q_f, spectral calculus, (2) and evenness give

    r_f(t)=integral |fhat(k)|^2 r_k(t) dk.

By (1) and Cauchy-Schwarz,

    |r_k(t)| <= T^(-1) integral |omega| d rho_k
               <= sqrt(S_nu(k)/T) <= 1/m.                 (7)

Consequently the Laplace-Fourier transforms converge absolutely for Im z>0.
The bounds also justify exchanging spatial, frequency and time integrals.
In particular, integrating exp(izt) omega sin(omega t) gives
omega^2/(omega^2-z^2), proving (3), and

    R_f(z)=integral |fhat(k)|^2 R_k(z) dk.

R_k is holomorphic on the upper half-plane for each good k. This is a
response multiplier defined through all finite probes, with an almost-
everywhere momentum interpretation. It is not an assertion of convergence
of finite-torus trajectories or their individual momentum observables.

## 4. The response estimate in the constructed bulk state

Set, on the common full-measure set,

    Delta_k=T-a S_nu(k),
    W_k=integral (omega^2-a)^2 d rho_k.

The static upper bound gives Delta_k>=0. From (1),

    a Delta_k+W_k=T d(k),   W_k>=0.                         (8)

The weighted measure omega^2 d rho_k/T has total mass one. As in the
finite-volume algebra, with Delta_z=a-z^2,

    R_k(z)-1/Delta_z
      =[-a Delta_k + z^2 integral (omega^2-a)^2
                          /(omega^2-z^2) d rho_k]
          /[T Delta_z^2].                                  (9)

Since |omega^2-z^2|>=b(z), (8) bounds the absolute numerator by
T d(k) max(1,|z|^2/b(z)), proving (4). Every integral is finite by (1).
These arguments use properties of a fixed rho_k, so no uncountable union
of z-dependent exceptional sets is taken.

The same moments also give S_nu(k)>=T/[a+d(k)] by Cauchy-Schwarz and
rho_k{|omega^2-a|>=h}<=T dbar(k)/h^2 for h>0. Spectral concentration
does not imply an atom: continuous temporal measures are not excluded.

## Remaining obstruction and attribution

The bulk spatial/temporal spectral construction and response representation
are now supplied. The original near-real-frequency problem remains open.
At z=m+i epsilon, (4) deteriorates as O(|k|^2/epsilon^3); it does not
resolve an O(|k|^2) frequency shift or a linewidth. No selected ordered
phase, pure-state claim, periodic dynamic-limit theorem, kinetic limit,
propagating pole or information/propagation tensor equality is established.
Static S_nu/T need not equal the zero-frequency retarded limit when rho_k
has an invariant component at frequency zero. The separate harmonic cubic
density calculation does not determine this nonlinear Gibbs spectral measure.

An assigned value at the single momentum k=0 is not a bulk observable here.
The finite-volume uniform oscillator remains exact in its own setting;
the present statement is the essential small-k limit at Im z>0. Additional
regularity would be needed to turn these a.e. fibers into canonical values
at every prescribed momentum.

Classical inputs are the joint spectral theorem and finite-measure
disintegration. See Karl-Hermann Neeb's 2010 notes,
[Theorem6.3.4](https://www.math.fau.de/wp-content/uploads/2024/01/rep.pdf#page=168),
and Michikazu Hirata's 2023 [Disintegration Theorem entry](https://isa-afp.org/entries/Disintegration.html)
for precise general statements. The latter's formalization is a reference
for the classical input, not a formal verification of this contribution.
The relevant statements were inspected; their entire dependency proofs
were not audited. No recent-release or novelty claim is made.

Brooklyn Rose Ludlow supplied the agenda and historical model reports.
README and the preceding notes retain the original/transitive contributors,
including the adopted finite-volume Gaussian/frame bounds and response
algebra. In source session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a,
/root prepared and checked this bulk spectral extension. Earlier helper
reviews do not cover it. No independent preparation review, formal build,
numerical experiment or physical qualification was obtained.

Requested lab check: translation/time-reversal equivariance, the joint
spectral and disintegration step, fiberwise moment passage, finite-impulse
differentiation, transform interchanges and the common-null-set scope.
