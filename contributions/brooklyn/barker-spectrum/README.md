# No zero-damping atom in the four-site Barker response

Written contributor deduction, December 10, 2026; import proposal awaiting
lab assessment. This is a continuation of Brooklyn's source–kinetic research,
not a claim about Chowla or about a generic physical system.

For the precise finite model in the preserved Round 8 source, the resonant
operator C_omega has trivial kernel. Consequently the actual observable's
damping measure has no atom at zero and its limiting slow-time envelope tends
to zero. This settles the zero-atom question left open in that manuscript.
It does **not** determine whether the observable's support approaches zero,
give a decay rate, or establish a resonance at fixed positive flip strength.

The [exact resonant projection](RESONANT-PROJECTION.md) specifies the next
moment calculation: seven frequency-group angles retain all degenerate-mode
relative phases. The [frame marginal](FRAME-MARGINAL.md) eliminates the 4,096
frame configurations from the resonant operator using nine explicit rate
terms. [Hermite approximation bounds](HERMITE-BOUNDS.md) give analytic tail
and moment-error estimates, including a 29-coefficient resonant space through
degree three whose coefficients reduce to four-dimensional Gaussian integrals.
The [validated calculation](certified/RESULTS.md) now encloses the mean and
full second spectral moment at beta=1, J=5, kappa=7/10. It proves an upper
bound of 5.5484% for the observable's mass below half its mean damping.
It does not establish positive mass there; m3 remains uncomputed.

The [complete cubic Dirichlet calculation](certified/CUBIC-DIRICHLET.md)
now excludes the direct overlap witness throughout that 29-dimensional space:
`A-(alpha/2)e0 e0*` is positive definite. All 435 independent entries reuse
existing certified rate moments; interval LDL and a separate rational interval
checker verify the result. A subsequent fixed-form check of the same matrix
also proves `A-(alpha/2)I` positive definite: every nonzero vector in this
cubic space has Rayleigh quotient above alpha/2. These finite exclusions
leave the original slow-mass question open.

## Source and scope

The original is *Round 8 — Resonant response and the final mechanism synthesis*,
dated October 8, 2026, file
`35_R8_RESONANT_RESPONSE_AND_FINAL_MECHANISM_SYNTHESIS.md`.
The original file's SHA-256 is
`187bf08f7c020218af219f2006a8042cd8c58ef4c8c6c6fcba725ed2988c2482`.
[The source excerpt](sources/R8-excerpt.md) preserves the model, observable,
Dirichlet form and the explicitly unresolved zero-atom question. The
[manifest](SOURCE_MANIFEST.json) records the exact extracted line ranges and
digests. The original source's broader conclusions are not adopted wholesale.

We use its finite four-site model with beta>0, finite ferromagnetic J>0 and
kappa_B>0; the kernel argument also works for any finite J for which the
specified frame measure and irreducible reversible frame generator are used.
The source fixes the positive quadratic Hamiltonian, positive Barker rates,
compensated frame dynamics and allowed uncompensated local flips. The proof
below uses those definitions, not a numerical approximation of the spectrum.

The source's weak-flip response theorem is a separate adopted result when
interpreting the final envelope as a physical response. We have not compiled
its proof, independently audited all of Round 8, or qualified a physical device.

## The actual operator

Order the sites as (0,0),(1,0),(0,1),(1,1), and let
Q=(psi,s) in R^4 x R^8 and P=(p,rho) in the same space. The Gibbs law is

    mu = mu_Potts x N(0,beta^-1 B^-1)_Q x N(0,beta^-1 I)_P,
    B = [[I+L+D^T D, -D^T],[-D,4I]].                 (1)

Here L is the pinned Dirichlet Laplacian: diagonal four and minus one on
interior nearest-neighbor edges. D has rows (site,coordinate) and acts by
the central difference (psi_(n+e)-psi_(n-e))/2 with zero exterior values.
All frame configurations have strictly positive probability for finite J.

The harmonic generator is

    A h = P dot grad_Q h - BQ dot grad_P h.

The independent compensated frame generator Q_Potts is finite, irreducible
and reversible. Thus L0=A+Q_Potts has purely imaginary eigenspace at
i omega, omega=sqrt(3), consisting of frame-independent functions satisfying
Ah=i omega h. Denote this closed eigenspace by H_omega and its orthogonal
projection by E_omega. This follows by decomposing the frame generator into
its real nonpositive eigenvalues: only its constant eigenvector has real
part zero, since A is skew-adjoint for the harmonic Gibbs measure.

The local involution T_n reverses O_n, s_n and rho_n and leaves psi,p
unchanged. Its Barker rate b_n is strictly positive everywhere and at most
kappa_B. The reversible bounded jump operator K satisfies

    -<h,Kh> = (1/2) sum_n integral b_n |h(T_n z)-h(z)|^2 dmu,
    K=K*<=0,       ||K||<=8 kappa_B.                 (2)

On H_omega put C_omega=-E_omega K E_omega. It is bounded positive and
self-adjoint. The normalized source observable f belongs to H_omega, and
nu_f(S)=<f,1_S(C_omega)f> is its unit-mass spectral measure.

## Theorem and proof

**Theorem.** For the model (1)-(2), ker C_omega={0} at omega=sqrt(3).

Let h belong to this kernel. Since E_omega h=h, positivity and (2) imply
that every local flip leaves h invariant almost everywhere. In particular,
Kh=0. Since h is frame-independent, this is invariance under the linear map
R_n that changes the sign of the two s_n coordinates and two rho_n
coordinates. The strictly positive Gaussian density and finite frame weights
make these almost-everywhere identities Lebesgue almost-everywhere identities
in the continuous coordinates.

Let G be the group of all 16 independent local signs. Write R for its
12-by-12 action on Q, with the same action on P. Distributionally,

    A h = i omega h,       h(RQ,RP)=h(Q,P).

Conjugation by each such linear transformation therefore gives

    A_R h = i omega h,
    A_R = P dot grad_Q - (RBR Q) dot grad_P.          (3)

There is an important measure issue here: R need not preserve the original
Gibbs measure, and its pullback is not being treated as a unitary or bounded
operator on the original global L2 space. Instead h is locally L2 for
Lebesgue measure, because the positive smooth Gibbs density is bounded below
on compact sets. The harmonic eigen-equation holds in distributions, and
linear changes of variables preserve that local distributional equation.
Consequently the finite average in (3) is valid without a global pullback
operator-domain assumption.

Averaging the matrices cancels every scalar–vector cross term:

    Bbar = (1/16) sum_(R in G) RBR
         = diag(I+L+D^T D,4I),
    Abar h = i omega h.                              (4)

Direct exact calculation gives D^T D=I/2. The four Walsh vectors diagonalize
L with eigenvalues 2,4,4,6. Hence Bbar has eigenvalues

    7/2, 11/2, 11/2, 15/2, 4 (multiplicity eight).   (5)

An orthogonal change of coordinates puts Abar into twelve independent
oscillators. On positive-action boxes, their action-angle coordinates give

    Abar = sum_(j=1..12) Omega_j partial_(theta_j),

where the four distinct frequencies are sqrt(14)/2, sqrt(22)/2,
sqrt(30)/2 and 2. The repeated frequencies retain all their separate
angles; no independence or projection that discards relative angles is used.

For completeness, this Fourier step is local in the actions. On every
compact box bounded away from zero action, the coordinate transformation
has smooth nonsingular volume density, and h is L2 over the product of that
box with the angle torus. Taking angular Fourier coefficients in the weak
equation (4) shows, as a distribution in the actions, that

    (sum_j n_j Omega_j - sqrt(3)) h_n = 0,
    n in Z^12.                                      (6)

None of these scalar factors is zero. Indeed a zero would imply, after
combining equal-frequency charges and multiplying by two,

    a sqrt(14)+b sqrt(22)+c sqrt(30)+4d=2 sqrt(3),
    a,b,c,d in Z.                                   (7)

In the multiquadratic field Q(sqrt(2),sqrt(3),sqrt(5),sqrt(7),sqrt(11)),
the automorphism reversing sqrt(7) alone forces a=0. Reversing sqrt(11)
alone forces b=0, and reversing sqrt(5) alone forces c=0. These sign changes
exist because the five distinct primes have independent square classes.
The remaining 4d=2 sqrt(3) is impossible for an integer d. This is an exact
algebraic argument, not a finite search for short frequency relations.

Every angular Fourier coefficient in (6) is therefore zero. Fourier
completeness implies h=0 on each such action box. A countable exhaustion
covers all positive actions; the zero-action coordinate sets have Lebesgue
measure zero. Thus h=0 in the original Gibbs Hilbert space. QED.

## Consequence for the actual observable

The spectral theorem now gives

    nu_f({0}) = ||1_(ker C_omega) f||^2 = 0,
    lim_(t->infinity) integral exp(-lambda t) nu_f(dlambda) = 0.  (8)

The second conclusion uses dominated convergence for the probability
measure nu_f. More generally e^(-t C_omega) tends strongly to zero on
H_omega. This is strong convergence for each vector, not operator-norm
decay. It is compatible with the source's separate assertion that zero
belongs to the essential spectrum.

Equation (8) takes the long-time limit of the already-defined limiting
slow-time envelope. It does not exchange that limit with epsilon->0 in the
original physical dynamics. There is no estimate here for a fixed epsilon,
no rate for (8), and no proof that inf supp(nu_f)=0. An injective positive
operator can have arbitrarily small spectrum; an observable can still have
its spectral support separated from zero. Those distinctions remain intact.

## Exact finite checks and next target

Run `python verify.py`. The checker uses rational arithmetic to verify D^T D,
the pinned L eigenvectors, the source's stated lowest-mode eigenpair Bv=3v, and the
entire 16-element matrix average (4). It includes a boundary-diagonal
negative control. These checks corroborate the finite algebra, not the
distributional/Fourier proof or the full original model's response theorem.
The [saved receipt](verification-output.json) records the passing execution.

The next meaningful target remains observable mass below a specified
positive threshold, initially alpha/2 with alpha=<f,C_omega f> certified
in the actual model. Cyclic polynomial witnesses require actual projected
moments, and a noncyclic compression's eigenvalues are not spectral atoms.
The cubic direct-overlap family is now excluded by the linked Dirichlet
calculation. Repeating its optimization cannot advance that witness; a next
approach needs a different justified test or space. The new kernel result
does not make higher moments free.

## Attribution and assessment boundary

Brooklyn supplied the historical research agenda and the original source
archive. The preserved October manuscript supplies the model and prior
results; its excerpt is not relabeled as newly authored or independently
validated by this contribution. Its file header does not identify individual
sentence authors, and this packet makes no further authorship inference.

In preparation session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, root
proposed and wrote the parity-averaged kernel proof; derivative_audit checked
the local distributional and action-angle argument; continuation checked the
exact harmonic algebra and recovered the original target; codec_design_review
prepared the rational matrix checker. Their checks are contributor-side
preparation, not independent lab review. No priority claim is made for the
general tools of Dirichlet forms, parity averaging or Fourier analysis.
