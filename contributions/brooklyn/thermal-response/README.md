# Thermal scalar response of the interacting frame lattice

External contribution preparation; unassessed by the lab. This is a written
model-specific argument using established Gibbs, Gaussian and spectral methods,
not a simulation, compiled formal proof, novelty claim or recent AI theorem transfer.

Brooklyn's source–kinetic research asks whether independently calibrated
information and propagation tensors can be physically forced to agree. Its
candidate03 already has a prepared classical symmetry argument. Thermal response
is a separate problem: a protected shape does not create a regular propagating pole.

For the actual baseline on finite periodic square lattices, we prove
volume-independent bounds on static scalar susceptibility and retarded response
at fixed complex frequency in the upper half-plane. The latter differs from the
exact uniform-mode oscillator by `O(|k|^2)`. This pays a finite-resolution response
estimate, **not** a real pole, selected bulk phase, propagation tensor or its
equality with the independent information tensor.

[BULK-GIBBS-LIMIT.md](BULK-GIBBS-LIMIT.md) constructs translation-invariant
infinite-volume Gibbs states as periodic subsequential limits and carries
the static scalar bounds to a bounded spatial spectral density. This
author-checked extension does not select a pure phase.
[BULK-TRAJECTORIES.md](BULK-TRAJECTORIES.md) then applies the classical
Lanford-Lebowitz-Lieb existence theorem and verifies uniqueness in a
linear spatial growth class, for almost every bulk equilibrium initial
point. [STATIONARY-BULK-FLOW.md](STATIONARY-BULK-FLOW.md) constructs a
measurable invariant bulk flow and proves the scalar generator-domain and
force identities for finitely supported probes.
[BULK-SPECTRAL-RESPONSE.md](BULK-SPECTRAL-RESPONSE.md) constructs scalar
spatial/temporal spectral measures and bulk response densities at almost
every momentum, carrying the bound to the stationary bulk state. The
near-real-frequency and selected-phase problems remain open.

## Model and theorem

Set lattice spacing and Boltzmann's constant to one. On
`Lambda=(Z/LZ)^2`, `L>=3`, `N=L^2`, use periodic boundary conditions for every
field. The real coordinates at each site are `psi_n`, `r_n in R^2`, and
`E_n in Mat(2,R)`, with canonical momenta `p_n,pi_n,Pi_n`. Matrix norms are
Frobenius norms. With `c_1,c_2` the columns of E, define

    (D_i psi)_n=(psi_(n+e_i)-psi_(n-e_i))/2,
    G_c[f]=(c/2) sum_(n,i)|f_(n+e_i)-f_n|^2,
    V(E)=lambda sum_(j=1,2)(|c_j|^2-v^2)^2
         +mu(c_1 dot c_2)^2+kappa sum_(j=1,2)E_(1j)^2 E_(2j)^2.

The source Hamiltonian is

    H=sum_n[p_n^2/2+m^2 psi_n^2/2+|pi_n|^2/2+Delta^2|r_n|^2/2
            +|Pi_n|^2/2+V(E_n)]
      +G_(c0^2)[psi]+G_(cr^2)[r]+G_(kappaE)[E]
      +sum_n[eta|E_n Dpsi_n|^2/2-g r_n dot E_n Dpsi_n].          (1)

Assume `m,Delta,v,lambda,mu,kappa,eta>0`, `g` real,
`c0^2,cr^2,kappaE>=0`, and `eta>g^2/Delta^2`. At fixed `T>0`, angle brackets
denote the **full** canonical Gibbs law proportional to `exp(-H/T)` on all
coordinates and momenta. No independent or frozen-frame law is substituted.

For an allowed torus wavevector k put

    e_k(n)=exp(i k dot n)/sqrt(N),  q_k=e_k*psi,  p_k=e_k*p,
    ell(k)=4 sum_i sin^2(k_i/2),   s(k)=(sin(k_1),sin(k_2)),
    S(k)=<|q_k|^2>,   M=N^-1 sum_n<E_n^T E_n>,
    d(k)=c0^2 ell(k)+eta s(k)^T M s(k),
    C_T=v^2+sqrt(v^4+2T/lambda),
    dbar(k)=c0^2 ell(k)+(eta C_T/2)|s(k)|^2.

Here `*` is conjugate transpose. We prove

    0<=d(k)<=dbar(k),
    T/[m^2+dbar(k)]<=S(k)<=T/[m^2+c0^2 ell(k)].                  (2)

The retarded scalar response to a force coupled linearly to psi is

    R_k(t)=1_(t>=0)<conj(p_k(0)) q_k(t)>/T,
    R_k(z)=integral_0^infinity exp(i z t)R_k(t)dt,  Im z>0.      (3)

This is the Fourier diagonal of the real response matrix, extended linearly to
complex sine/cosine coordinates. Let `b(z)=dist(z^2,[0,infinity))>0`. Then

    |R_k(z)-1/(m^2-z^2)|
      <=dbar(k) max(1,|z|^2/b(z))/|m^2-z^2|^2.                 (4)

On the principal Brillouin square, `ell(k),|s(k)|^2<=|k|^2`. These constants are
independent of L, so (2) and (4) apply along any sequence of allowed momenta
tending to zero on growing tori, without first assuming a bulk Gibbs limit.

At the source point `m^2=c0^2=eta=v=1`, `Delta^2=4`, `g=cr^2=kappaE=1`,
`lambda=2,mu=3,kappa=1`, the coefficient is
`dbar(k)<=[1+(1+sqrt(1+T))/2]|k|^2`.

## 1. Gibbs integrability and conditional scalar covariance

For `a=EDpsi`, complete the mixed term:

    Delta^2|r|^2/2-g r dot a+eta|a|^2/2
      =eta|a-(g/eta)r|^2/2+(Delta^2-g^2/eta)|r|^2/2.

Also `(|c|^2-v^2)^2>=|c|^4/2-v^4`. These inequalities bound H below by positive
quadratic scalar/vector/momentum terms and positive quartic frame terms, up to
a finite constant. The finite Gibbs integral and all polynomial moments exist;
compact energy sublevels give complete smooth Hamiltonian flow preserving Gibbs measure.

Let `A_lat` be the nonnegative nearest-neighbor Laplacian and
`B=(Delta^2 I+cr^2 A_lat) tensor I_2`. Conditional on E, integrating the Gaussian
vector r gives scalar precision

    A_E=m^2 I+c0^2 A_lat+D*E^T[eta I-g^2B^-1]ED.                (5)

Thus the scalar conditional covariance is `T A_E^-1`, and

    m^2 I+c0^2 A_lat<=A_E<=m^2 I+c0^2 A_lat+eta D*E^T ED.       (6)

E need not commute with B. The actual frame marginal includes
`det(A_E)^(-1/2)`; it is not its bare onsite/gradient Gibbs law.

For positive Hermitian A and unit e, `(e*Ae)(e*A^-1e)>=1`. Pointwise application
followed by Jensen and (6) gives

    S(k)/T = <e_k*A_E^-1e_k>
           >= 1/<e_k*A_Ee_k> >= 1/[m^2+d(k)].                  (7)

Order-reversing inversion in (6) gives the upper bound in (2). Equation (7) is
an inequality, not an interchange of averaging and inversion.

## 2. A frame-moment bound for the full coupled measure

Set `X=sum_n||E_n||^2` and write

    sum_n V(E_n)=U(E)-2lambda v^2X+2lambda N v^4,
    U(E)>=(lambda/2)sum_n||E_n||^4,

where U is homogeneous quartic. Integration by parts in all 4N frame coordinates gives

    4NT=<4U-4lambda v^2X+2G_(kappaE)[E]
           +eta||EDpsi||^2-g r^T EDpsi>.                       (8)

Coercivity justifies boundary decay; frame momenta contribute zero to coordinate
scaling. The mixed term is not pointwise nonnegative. Conditional on E and psi,
however, `<r|E,psi>=g B^-1EDpsi`, so its conditional expectation is

    (EDpsi)^T[eta I-g^2B^-1](EDpsi)>=0.                         (9)

Consequently `<U><=NT+lambda v^2<X>`. Jensen over the Gibbs law and a uniformly
chosen site, with `x=<X>/N`, gives

    (lambda/2)x^2<=T+lambda v^2x,  hence x<=C_T.                 (10)

This controls the actual coupled measure, including the determinant. Square
geometry and the physical right/spatial D4 action give `M=(x/2)I`: a symmetric
two-by-two matrix invariant under a quarter-turn is scalar. Therefore
`M<=(C_T/2)I`, proving (2). Without square symmetry the same moment argument
gives `M<=C_T I`, with the corresponding larger constant.

## 3. Exact force sum rule

On complex `L^2(Gibbs)`, with inner product `<u,v>=<conj(u)v>`, let
`L_H f={f,H}`. Completeness and Gibbs invariance give a strongly continuous
unitary Koopman group, with self-adjoint generator `A=i L_H`. The polynomials
`q_k,L_H q_k,L_H^2 q_k` are square integrable. The flow integral identity and
strong continuity therefore put q_k in the domain of `A^2`; the derivatives
are not being used merely formally.

For the positive spectral measure rho_k of q_k under A,

    integral d rho_k=S(k),     integral u^2 d rho_k(u)=T.       (11)

The second identity uses `L_H q_k=p_k` and Gaussian canonical momenta. Time
reversal is a complex-linear unitary operation fixing q_k and sending A to -A,
so rho_k is even, without requiring spatial inversion.

Scalar-coordinate Gibbs integration by parts gives

    ||L_H^2 q_k||^2=T<e_k*(Hessian_psi H)e_k>=T[m^2+d(k)],
    <q_k,L_H^2 q_k>=-T.

The mixed r–psi term is linear in psi and has no scalar Hessian. With `a=m^2`,
`D_k=T-aS(k)>=0` and `V_k=||(L_H^2+a)q_k||^2`, it follows that

    aD_k+V_k=T d(k),
    integral (u^2-a)^2 d rho_k(u)=V_k<=T dbar(k).               (12)

Thus, for every h>0,

    rho_k({|u^2-a|>=h})<=T dbar(k)/h^2.                        (13)

This is concentration of an observable's spectral measure, not the existence
of an atom near m. The response-weighted measure `d nu_k=u^2 d rho_k/T` has
total mass one by (11).

## 4. Retarded-response bound

A real infinitesimal force impulse shifts scalar momenta. Differentiating their
shifted Gaussian density gives (3), fixing sign and normalization.
Cauchy–Schwarz bounds the kernel by `sqrt(S(k)/T)<=1/m`, so its transform
converges absolutely for `Im z>0`. Since `exp(tL_H)=exp(-itA)` and rho_k is even,

    R_k(t)=1_(t>=0) T^-1 integral u sin(ut)d rho_k(u),
    R_k(z)=T^-1 integral u^2/(u^2-z^2)d rho_k(u).               (14)

The oscillator control returns `1/(m^2-z^2)`. For `Delta_z=a-z^2`, algebra gives

    R_k(z)-1/Delta_z
      =[-aD_k+z^2 integral (u^2-a)^2/(u^2-z^2)d rho_k(u)]
        /[T Delta_z^2].                                      (15)

Because `|u^2-z^2|>=b(z)`, the numerator is bounded by

    aD_k+(|z|^2/b(z))V_k<=T d(k)max(1,|z|^2/b(z)),

which proves (4). At k=0, every scalar difference annihilates the normalized
constant mode Q, so `H=(P^2+m^2Q^2)/2+H_perp` canonically. Thus
`R_0(z)=1/(m^2-z^2)` exactly and its inverse has derivative `-2m` at z=m,
without freezing the frame or taking T to zero.

## Remaining obligations and failures of extension

- The estimates are volume-uniform at fixed `Im z>0`, and locally uniform on
  compact subsets of that half-plane. At `z=m+i epsilon`, the displayed
  absolute error bound grows as `O(dbar(k)/epsilon^3)` as epsilon decreases.
  It does not resolve a putative frequency shift of order `|k|^2`.
- Static `S/T` is not automatically the zero-frequency retarded limit: a
  zero-frequency invariant component of rho_k contributes to S but is removed
  by the factor u^2 in (14).
- No selected pure bulk Gibbs phase, real nonzero-momentum pole, damping rate,
  twice-differentiable dispersion or interchange of limits is proved.
  Spectral concentration can coexist with a continuous distribution.
- The unselected periodic state can have `<E>=0`, hence a zero mean calibrated
  internal-force map. The scalar probe here is not the source's independent
  internal-vector information experiment.
- Scalar Dirichlet boundaries break the constant-mode split. Frame-only
  selectors preserve the split and Gaussian conditioning, but add a scaling
  derivative to (8), so they do not inherit this C_T without another bound.
- This is baseline (1), not every symmetry-preserving deformation. Adding
  positive `epsilon sum_n psi_n^4` preserves the point group and the zero-state
  Hessian but destroys Gaussian conditioning and the exact uniform oscillator.

The next decisive obligation is control of the actual nonzero-momentum force
spectral measure or resolvent near the oscillator frequency in a common selected
state. Any pole and curvature claim must pay the boundary, long-time and
thermodynamic limits. Repeating the prepared Hessian, zero-mode split or a
different stochastic model would not supply that control.

## Provenance and requested review

The baseline comes from Brooklyn's collaborative *grand physics experiment*,
R3 below, dated October7,2026, sections4.2–4.6, equation4.4. R4 sections2.2–2.5
identify the thermal qualification; R8 sections8.3 and10 retain it. We set the
source's lattice spacing to one explicitly. Historical reports remain in the
contributor's local archive and are not redistributed here; original individual
or agent author identities are not independently established. The model and
present proof above can be checked without that archive. Source fidelity and
the present deduction remain separate assessment questions.

| Historical source | SHA256 of inspected file |
| --- | --- |
| R3: `35_R3_RETURN_CYCLES_AND_FINITE_SOURCE_TESTS.md` | `da70d41439cf38506fed1bffc91ee675227ef5c92db5910616613bca5b12d2d8` |
| R4: `35_R4_PHASE_SELECTION_AND_READOUT_CLOSURE.md` | `50c903589a580e5cb661b6ecd706b9f2b1a4a06e4aeed8adabb259da7ceaffa9` |
| R8: `35_R8_RESONANT_RESPONSE_AND_FINAL_MECHANISM_SYNTHESIS.md` | `187bf08f7c020218af219f2006a8042cd8c58ef4c8c6c6fcba725ed2988c2482` |

These are classical methods: see [Koopman (1931)](https://doi.org/10.1073/pnas.17.5.315)
for the Hilbert-space formulation and [Kubo (1957)](https://doi.org/10.1143/JPSJ.12.570)
for response/correlation relations. The model-specific bounds and conventions
are derived here; those references do not establish the missing propagation theorem.

Brooklyn supplied the agenda and reports. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the zero-mode and
response-moment route and prepared this note; `/root/derivative_audit` recovered
the source and derived the conditioning and uniform frame bound;
`/root/codec_design_review` checked the spectral-response argument. These are
same-session preparation contributors, not independent lab reviewers.

Please check the full-measure virial, Schur inequalities, spectral domains,
sum rule (12) and real-frequency limitation of (4). The requested assessment
is this finite-volume theorem and its uniform constants, not the broader
physical interpretation. No code or empirical outputs are needed for the claim.

The follow-up [quadratic-current gap](TWO-MODE-GAP.md) establishes a uniform
two-mode harmonic exclusion near the lower scalar frequency at the source
parameter point, including small nonzero momenta. Its bounded quadratic
inverse is a separate perturbative ingredient; it does not upgrade (4) to
a full thermal propagation or no-damping theorem.

The subsequent [four-wave calculation](FOUR-WAVE-RESONANCE.md) finds a
nonzero resonant cubic force at arbitrarily small momentum, including the
mediated quadratic interaction. This blocks an all-orders nonresonance
strategy. It identifies coherent mode exchange, not a thermal damping rate.

The [fixed-output spectral calculation](CUBIC-SPECTRAL-DENSITY.md) constructs
the corrected cubic kernel and a positive local harmonic spectral density
in the thermodynamic limit. This author-checked extension requests further
mathematical review and does not assert a nonlinear thermal linewidth.
