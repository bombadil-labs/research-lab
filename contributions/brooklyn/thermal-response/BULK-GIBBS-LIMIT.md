# Bulk equilibrium states and static scalar bounds

This note supplies an infinite-volume equilibrium construction for the actual
coupled frame lattice in the [README](README.md), under exactly its parameter
assumptions. Every sequence of periodic square volumes tending to infinity
has a subsequence converging locally to a translation-invariant Gibbs state.
Every such limit retains the scalar static covariance bounds below.

This is an author-checked application of classical tightness, Gibbs-kernel
continuity and Fourier methods. It is not an independently reviewed or
formally compiled proof, a new general existence theorem, or an application
of a recent AI theorem. It constructs possibly mixed equilibrium states;
it does not select an ordered phase or construct infinite-volume dynamics.

## Statement and conventions

Use Hamiltonian (1), all fields, parameters and the centered difference D
from the README. In particular m, Delta, lambda and eta are positive and
eta > g^2/Delta^2. Fix T>0 and put

    delta^2 = Delta^2 - g^2/eta > 0,
    C_T = v^2 + sqrt(v^4 + 2T/lambda),
    F_T = 2T/lambda + 2v^2 C_T.

Let nu_L be the full canonical Gibbs measure on the L-by-L torus, including
momenta. Periodically extend a sampled configuration to Z^2, obtaining a
probability measure on Omega=(R^14)^(Z^2): seven coordinates and seven
momenta per site. Use its countable product topology and Borel sigma field.

For any L_j tending to infinity, some subsequence of these extended measures
converges weakly to a probability measure nu. Every such limit is a Gibbs
measure for the original finite-range interaction in the Dobrushin-Lanford-
Ruelle (DLR) sense: conditional on the exterior of any finite set, the
interior has the finite-volume Gibbs density with that exterior fixed.
The limit is translation invariant and retains the physical square-group
symmetries of the periodic measures. At each site,

    E_nu psi_n^2 <= T/m^2,
    E_nu |r_n|^2 <= 2T/delta^2,
    E_nu ||E_n||^2 <= C_T,
    E_nu ||E_n||^4 <= F_T.                              (1)

Momenta are independent centered Gaussian variables of variance T and
independent of all coordinates, as in finite volume. The scalar mean is zero.

Write dk for normalized Haar measure d^2k/(2*pi)^2 on [-pi,pi]^2 and set

    ell(k)=4 sum_i sin^2(k_i/2),
    s(k)=(sin(k_1),sin(k_2)),
    lower(k)=T/[m^2+c0^2 ell(k)+(eta C_T/2)|s(k)|^2],
    upper(k)=T/[m^2+c0^2 ell(k)].

The scalar covariance has an absolutely continuous spatial spectral measure:
there is a measurable density S_nu with

    lower(k) <= S_nu(k) <= upper(k)  for Haar-almost every k.   (2)

For every finitely supported complex f on Z^2,

    E_nu |sum_n f_n psi_n|^2
      = integral |fhat(k)|^2 S_nu(k) dk,
    fhat(k)=sum_n f_n exp(-i k dot n).                         (3)

Consequently E_nu[psi_0 psi_n] tends to zero as |n| tends to infinity.
This is scalar two-point clustering without a rate, not clustering of all
observables or an assertion about frame order. The essential limit of S_nu
at k=0 is T/m^2; indeed (2) gives S_nu(k)=T/m^2+O(|k|^2) almost everywhere
near zero. A density's assigned value at the single point k=0 is immaterial.

## 1. Uniform moments for the unbounded fields

The finite-volume frame virial argument in README section 2 already gives
E||E_n||^2 <= C_T. Its stronger intermediate estimate is

    E U <= NT + lambda v^2 E X,
    U >= (lambda/2) sum_n ||E_n||^4,
    X=sum_n ||E_n||^2,   N=L^2.

Translation invariance therefore gives E||E_n||^4 <= F_T, uniformly in L.
These are expectations under the full coupled Gibbs measure, including
the scalar determinant in the frame marginal.

Condition on the entire frame E. The joint (psi,r) law is centered Gaussian.
Complete the square, with a_n=E_n Dpsi_n:

    Delta^2 |r_n|^2/2 - g r_n dot a_n + eta |a_n|^2/2
      = delta^2 |r_n|^2/2 + (eta/2)|a_n-(g/eta)r_n|^2.

Together with the nonnegative gradient terms, this puts the joint precision
above diag(m^2 I,delta^2 I). Its covariance is therefore at most
T diag(m^(-2) I,delta^(-2) I). Each scalar coordinate has uniformly bounded
fourth moment: at most 3T^2/m^4 for psi and 3T^2/delta^4 for a component
of r. More generally the fourth moment of a real linear combination is
at most three times the square of the corresponding diagonal covariance
bound. Integrating over E preserves these bounds. Gaussian momentum
fourth moments are 3T^2.

Thus every site vector has a uniform second and fourth moment. This supplies
tightness and uniform integrability of every fixed quadratic local observable;
no infinite-volume Gaussian conditioning is assumed in this argument.

## 2. Product tightness and inherited properties

Enumerate the lattice sites. Given epsilon>0, choose a radius at the j-th
site so that the uniform second-moment bound gives probability at most
epsilon*2^(-j) of leaving its closed Euclidean ball. The product of these
balls is compact in the countable product topology, and a union bound
gives measure at least 1-epsilon for every extended nu_L. Prokhorov's
theorem on this Polish product space yields a weakly convergent subsequence.

Translations and physical square-group actions are continuous and preserve
each extended periodic measure, hence preserve its limit. Finite Gaussian
momentum marginals and independence pass through bounded cylinder tests.
Uniform fourth moments give convergence of local second moments; Fatou
gives the asserted fourth-moment upper bound. These facts prove (1), the
zero scalar mean, and the inherited frame second-moment symmetries.

In addition, for every s>2,

    sum_n (1+|n|)^(-s) |Y_n|^2 < infinity  almost surely,

where Y_n is the complete site vector. Its expectation is finite by the
uniform second-moment bound and summability of the weights. This weighted
growth property does not by itself establish a global Hamiltonian flow.

## 3. The local kernels are well defined and continuous

Use the square-completed representation above to define the interaction:
onsite kinetic, scalar-mass, delta-mass and V(E) terms; nonnegative
nearest-neighbor gradient terms; and nonnegative star terms

    W_n=(eta/2)|E_n Dpsi_n-(g/eta)r_n|^2.

Each W_n has support contained in {n,n+/-e_1,n+/-e_2}. This representation
is exactly the original Hamiltonian, not a replacement Gibbs law.

For a finite set A and an exterior configuration xi, let H_A contain the
onsite terms in A and every edge/star term whose indicated support meets A.
Terms depending only on the fixed exterior may be included; they cancel in
the normalized kernel. The potential estimate

    V(E) >= (lambda/4)||E||^4 - 2lambda v^4

follows by applying (u-v^2)^2 >= u^2/2-v^4 to the two column squared norms
and then using |c_1|^4+|c_2|^4 >= ||E||^4/2. The other quartic terms in V
are nonnegative. Hence, for every exterior xi,

    H_A >= sum_(n in A) [kinetic_n + m^2 psi_n^2/2
                         +delta^2 |r_n|^2/2+(lambda/4)||E_n||^4]
             -2lambda v^4 |A|.                              (4)

This gives an integrable upper bound on exp(-H_A/T), independent of xi.
The partition function is finite and strictly positive for every finite
exterior boundary vector. Its continuity follows by dominated convergence.
It has a positive minimum when that boundary vector ranges over a compact
set. The same domination proves that the normalized kernel gamma_A maps
bounded continuous local functions to bounded continuous local functions:
only finitely many exterior coordinates enter. The kernels are proper and
consistent by finite-dimensional integration of the same interaction.

Compact single-spin-space existence theorems cannot simply be quoted here:
our spins are unbounded. Equations (1), (4) supply the tightness and kernel
continuity needed for this particular interaction.

## 4. Passing the DLR identity through periodic volumes

The periodically extended nu_L is NOT itself an infinite-lattice DLR
measure: the full exterior reveals periodic copies of interior variables.
We instead use the finite-volume conditional identity only on fixed tests.

Fix A and a bounded continuous cylinder function F. Choose L so large that
the finite union of A, its interaction supports, and the support of F maps
injectively to the torus. Updating the coordinates of A in the finite torus
then has exactly the local kernel gamma_A as seen by F. Finite-dimensional
Gibbs conditioning gives

    nu_L(F)=nu_L(gamma_A F).                              (5)

Both F and gamma_A F are bounded continuous cylinder functions. Passing
to the chosen weak limit proves (5) for nu. Equality on these cylinder
tests determines probability measures on the countable product, so
nu gamma_A=nu on all Borel sets. Properness makes gamma_A a version of
the conditional interior law given the exterior. This proves the DLR claim
for every finite A without falsely imposing DLR on the periodic extensions.

## 5. Passing the static bounds without assuming a Fourier series converges

The finite-volume bounds from README (2), together with translation
invariance, give for every fixed finite-support f and sufficiently large L

    (1/N) sum_(k in torus dual) |fhat(k)|^2 lower(k)
      <= E_nu_L |sum_n f_n psi_n|^2
      <= (1/N) sum_(k in torus dual) |fhat(k)|^2 upper(k).       (6)

The middle term converges by the uniform fourth moments in section 1.
The outer terms are Riemann sums of continuous functions with denominators
bounded below by m^2>0. Thus (6) passes to the corresponding Haar integrals.

Stationarity and positivity give a finite spatial covariance measure sigma
by the classical Herglotz theorem on Z^2. The limiting inequalities say
that its integrals of |p|^2 lie between those for lower*dk and upper*dk,
for every trigonometric polynomial p. For any nonnegative continuous h,
uniformly approximate sqrt(h) by trigonometric polynomials and square.
The inequalities then hold for h. Consequently

    lower*dk <= sigma <= upper*dk

as measures. Radon-Nikodym gives (2)-(3), and the Riemann-Lebesgue lemma
gives decay of its Fourier coefficients. No absolute summability of the
real-space correlations was assumed or proved. The essential small-k
statement follows directly by squeezing (2), using ell(k),|s(k)|^2<=|k|^2.

## What this pays, and what remains open

An actual bulk equilibrium state and its bounded static scalar spectrum
now exist along periodic subsequences. This removes a static construction
obligation from the broader thermal-response investigation. Different
subsequences may give different measures, and the constructed state can
be a symmetry-preserving mixture. No extremality, uniqueness, ordered-frame
selection or nonzero calibrated mean frame has been established.

There is no claim here about infinite-volume Hamiltonian dynamics, a bulk
retarded response, a nonzero-momentum pole, damping, linewidth, kinetic
limits, or equality of the source's independent information and propagation
tensors. The harmonic cubic density in the companion note is still a
different calculation; this equilibrium construction does not turn it into
a nonlinear thermal spectral statement.

## Sources, attribution and requested check

The baseline and historical reports retain the provenance and hashes in
README's source table. The full-measure frame virial and conditional
covariance estimates are adopted from the preceding contribution at
6005fc410217e27accfa3b1e405e1438cfaba0cf. Brooklyn supplied the agenda and
reports. In source session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a,
/root/derivative_audit derived those finite-volume conditioning/frame bounds;
/root and /root/codec_design_review contributed the earlier response proof.
/root alone prepared and checked this bulk extension. Earlier helper checks
do not cover this extension; no independent preparation review was available.

For the established DLR framework and weak-limit argument, see
[Friedli-Velenik, chapter 6, section 6.4.3](https://www.unige.ch/~velenik/smbook/Infinite-Volume_Measures.pdf#page=21)
(2017), whose finite/compact-spin result is not directly imported for our
unbounded fields. The model-specific moment and domination arguments above
replace that compactness assumption. Prokhorov, Herglotz, Stone-Weierstrass
and Riemann-Lebesgue are classical inputs. No novelty or exhaustive
literature claim is made.

Please check the joint Gaussian precision bound, frame fourth moment,
boundary-star coercivity, the fixed-test periodic DLR passage, and uniform
integrability before passing (6). This is a written proof submission for
lab assessment, not an accepted lab result or an experimental report.
