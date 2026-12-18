# Almost-sure bulk trajectories for the coupled frame lattice

The bulk equilibrium construction in [BULK-GIBBS-LIMIT.md](BULK-GIBBS-LIMIT.md)
also supplies the hypotheses needed for a classical existence argument for
infinite Hamiltonian trajectories. This addresses the actual mixed quartic
interaction, with all fields moving. No pair-potential replacement is used.

This is an author-checked application of established mathematics, submitted
for lab assessment. It is not an independently reviewed or formally compiled
proof, a novelty claim, or a transfer from a recent AI result.

## Claim and its boundary

Keep exactly the Hamiltonian, positive-mass/coercivity assumptions and fixed
temperature T>0 of the [README](README.md). Let nu be any periodic bulk Gibbs
limit constructed in the preceding note. Write

    Q_n=(psi_n,r_n,E_n) in R^7,   P_n=(p_n,pi_n,Pi_n) in R^7.

For nu-almost every initial configuration, the infinite Hamilton equations

    dQ_n/dt=P_n,   dP_n/dt=F_n(Q)

have a global solution. It is unique among solutions satisfying, for every
finite tau,

    sup_(|t|<=tau) sup_n |Q_n(t)|/(1+|n|) < infinity.          (1)

The existence construction also yields a finite initial-state-dependent C
such that

    |Q_n(t)-Q_n(0)| <= C(1+t^2) sqrt(log(2+|n|))              (2)

for all n and t. Euclidean norms are used; equivalent finite-dimensional
norms change only constants. The uniqueness assertion is restricted to (1),
not to every conceivable solution with unrestricted growth at infinity.

This statement concerns trajectories from almost every equilibrium initial
point. This note does not establish a measurable, measure-preserving bulk
flow or its Koopman generator, convergence of periodic dynamics, a bulk
retarded-response formula, a pure ordered phase, a real pole or linewidth.
Those conclusions are not inferred from trajectory existence alone.
The subsequent [stationary-flow construction](STATIONARY-BULK-FLOW.md)
pays measurability, invariance and finite-probe scalar generator domains
with an additional path-law argument; it retains the response/phase limits.

## Classical input and applicability

[Lanford, Lebowitz and Lieb, *Time Evolution of Infinite Anharmonic Systems*,
J. Stat. Phys. 16 (1977), 453-461](https://doi.org/10.1007/BF01152283)
([primary full text](https://cmsr.rutgers.edu/images/people/lebowitz_joel/publications-archived/lanford_lieb_125.pdf)),
Theorem 3, provides almost-sure global trajectories with a logarithmic
spatial displacement bound for a Gibbs state of a smooth finite-range
Hamiltonian, provided every fixed-exterior finite subsystem has a complete
flow and a finite Gibbs integral. The authors explicitly allow vector
coordinates on page 454. This theorem does not require their stronger
self-energy-dominates-interaction assumptions A3-A4.

Here is the hypothesis check for our model.

1. **Local smooth force.** Each energy term is a polynomial of total degree
   at most four in the seven position coordinates. The completed star
   W_n=(eta/2)|E_n Dpsi_n-(g/eta)r_n|^2 has radius one. A force can depend on
   sites at distance two because a differentiated star also contains its
   opposite neighbor. Taking force radius two covers every term.

2. **Complete fixed-exterior finite dynamics.** For a finite set A, retain
   every edge and whole completed star whose support meets A, and freeze
   exterior coordinates. With delta^2=Delta^2-g^2/eta>0, the local Hamiltonian
   satisfies the preceding note's bound

       H_A >= sum_(n in A) [|P_n|^2/2 + m^2 psi_n^2/2
                 +delta^2 |r_n|^2/2 +(lambda/4)||E_n||^4]
                 -2lambda v^4 |A|.                          (3)

   Every sublevel in the finitely many interior variables is compact.
   Smooth finite-dimensional Hamiltonian evolution conserves H_A, so it
   cannot escape in finite time. This holds for each fixed finite exterior
   boundary vector, not only for a typical or small boundary.

3. **Finite conditional integral and actual Gibbs state.** Bound (3) makes
   the conditional partition function finite and positive for every such
   boundary and every T>0. The DLR identity for nu was proved in the bulk
   note; it is not asserted for a periodically repeated finite sample.
   The independent momenta under nu are centered Gaussians of variance T.
   Finite-region flows preserve the conditional Gibbs law by energy
   conservation and Liouville's theorem, and hence preserve nu by DLR.

Theorem 3 therefore applies to this mixed, many-site interaction. In
particular its use here requires neither quartic confinement in every
position direction nor reduction to an even polynomial pair potential.
Finite-dimensional vector norms only change the Gaussian maximum estimate
underlying (2).

## The growth condition is paid by the existing moments

The preceding note proves sup_n E_nu |Q_n|^4 < infinity. For any a>0,

    sum_n nu{|Q_n| > a(1+|n|)}
       <= a^(-4) sup_n E_nu |Q_n|^4 sum_n (1+|n|)^(-4)
       < infinity                                           (4)

because the lattice dimension is two. Borel-Cantelli implies that only
finitely many sites violate this linear bound. Each of those finitely many
coordinates is finite. Thus sup_n |Q_n(0)|/(1+|n|)<infinity almost surely.
Combining this fact with (2) proves (1) for the constructed solution.
No independence of position variables is used in (4).

## Uniqueness for the actual polynomial force

The polynomial degree and finite support give, for a parameter-dependent
constant C_0,

    sum_j ||partial F_n/partial Q_j||
      <= C_0 [1+max_(|j-n|<=2)|Q_j|^2].                      (5)

The constant term is retained: quadratic energy terms have constant Hessian.
This bound includes onsite anisotropy, all gradient terms and the mixed
star; it is not a bound only for the uncoupled frame potential.

Consider two solutions with the same initial positions and momenta, each
satisfying (1) on [-tau,tau]. Their position segments at each time also
satisfy a common bound K_tau(1+|n|). Apply the mean-value theorem to their
force difference and integrate the acceleration twice. For

    d_j(t)=max_(|n|<=2j)|Q_n(t)-Q'_n(t)|,   j>=1,

equation (5) gives, for t>=0,

    d_j(t) <= A_tau(j+2)^2 integral_0^t (t-s)d_(j+1)(s) ds.

Also d_j(t)<=B_tau(j+1). Iterating the integral r times yields

    d_j(t) <= B_tau(j+r+1) A_tau^r
              [(j+r+1)!/(j+1)!]^2 t^(2r)/(2r)! .             (6)

For fixed j, the right side tends to zero if A_tau t^2<4: the factorial
ratio is 4^(-r) times a factor growing only polynomially in r. Thus both
solutions agree on a common positive time interval. Restarting with equal
positions and momenta covers [0,tau]; time reversal covers [-tau,0].
Their momenta agree because they are derivatives of the equal positions.
This verifies uniqueness without dropping the constant term in (5).

## Consequence, next obligation and attribution

The static bulk state is now accompanied by an almost-sure, globally defined
trajectory, unique in the stated growth class. A remaining construction
obligation is to turn this into a measurable stationary bulk flow and to
justify the domains and limit passages needed for response. The central
near-real-frequency and ordered-phase questions remain open.

The existence mechanism is due to Lanford, Lebowitz and Lieb; their
uniqueness framework also motivates the explicit estimate (6). Brooklyn
Rose Ludlow supplied the research agenda and historical source reports.
The preceding bulk note and README retain the original model provenance
and all earlier derivation contributors. In source session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, /root prepared and checked this
application and the local-force/growth verification. Earlier helper reviews
do not cover this extension. No independent preparation review was obtained.

Requested lab check: the fixed-exterior Hamiltonian and its coercivity,
the vector/many-site applicability of Theorem 3, the fourth-moment growth
argument, and the factorial uniqueness estimate, with the stated scope.
