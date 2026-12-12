# Hermite approximation bounds for Barker moments

Written contributor deduction, December 10, 2026; awaiting lab assessment.
This note gives analytic bounds for approximating the actual cyclic moments
m2 and m3, including Gaussian truncation tails and coefficient errors. It
identifies a 29-dimensional complex resonant space through degree three.
No continuous quadrature, numerical moment enclosure, low-damping spectral
mass certificate or measured runtime improvement is claimed.

The original model and observable are in the October 8 manuscript
`35_R8_RESONANT_RESPONSE_AND_FINAL_MECHANISM_SYNTHESIS.md`, SHA-256
`187bf08f7c020218af219f2006a8042cd8c58ef4c8c6c6fcba725ed2988c2482`.
The [preserved source excerpt](sources/R8-excerpt.md) and
[source manifest](SOURCE_MANIFEST.json) identify the original K, f and
Gaussian Gibbs law (R8 lines 169-187 and 207-230). The exact normal modes
and seven-torus projection are in [RESONANT-PROJECTION.md](RESONANT-PROJECTION.md);
the exact finite frame weights and continuous compression are in
[FRAME-MARGINAL.md](FRAME-MARGINAL.md). These contributor reductions are
used explicitly; the frame enumeration and separate zero-atom proof are
not repeated here.

## 1. Exact reduced input

Write kappa=kappa_B, omega=sqrt(3), x=exp(-beta J), and pi_d=P_d(x)/Z(x) for the exact frame weights, -4<=d<=4. They satisfy `pi_(-d)=x^d pi_d`. Define

    r_x(t)=kappa sum_d pi_d/[1+x^(-d) exp(t)],
    t_n=2 beta s_n dot Dpsi_n,
    ell_n=Delta_n f=-sqrt(2 beta) v_(s,n) dot (rho_n+i omega s_n).

The exact continuous compression from [FRAME-MARGINAL.md](FRAME-MARGINAL.md) is

    Kbar u=sum_n r_x(t_n)[u(R_n y)-u(y)],
    h=Kbar f=sum_n r_x(t_n) ell_n,
    g=E_omega h=-Cf.

Kbar is self-adjoint nonpositive with `||Kbar||<=K0=8 kappa`. The target moments are

    m2=||g||2^2,
    m3=-<g,Kbar g>.

The normalization has ||f||=1. No selected-mode bath or finite action cutoff has replaced the original continuous measure.

## 2. Whiten the original Gaussian; isolate four local position variables

Put

    xi=sqrt(beta) B^(1/2) Q,   eta=sqrt(beta) P.

Then xi,eta are independent standard real Gaussians of dimension 12 each. Let P_n be the 12-by-12 orthogonal coordinate projector retaining the two s coordinates at site n and setting every other coordinate to zero, and set

    w_n=P_n v,
    z_n=omega B^(-1/2)w_n,
    a_n=||w_n||^2=1/12,
    b_n=||z_n||^2<=a_n.

The last inequality uses B>=3I and omega^2=3. The flip increment is

    ell_n=-sqrt(2)[w_n dot eta+i z_n dot xi],
    Lambda_n:=||gradient ell_n||^2=2(a_n+b_n),
    sum_n Lambda_n<=4/3.                            (1)

The dimensionless local vector

    U_n=(sqrt(beta)s_n, sqrt(beta)Dpsi_n) in R^4
        =M_n xi

is Gaussian with positive covariance Sigma_n=M_n M_n^T. Its four defining linear functionals are linearly independent, so Sigma_n is nonsingular. With `J4=[[0,I2],[I2,0]]`,

    t_n=U_n^T J4 U_n=xi^T C_n xi,
    C_n=M_n^T J4 M_n.

Equivalently `C_n=B^(-1/2) A_n B^(-1/2)`, where A_n has the local cross block D_n between the two s coordinates and the scalar coordinates. D_n has two singular values 1/2. Therefore

    rank C_n<=4,
    ||C_n||op<=1/6,
    Tr C_n^2<=1/9.                                  (2)

These are analytic bounds on the original matrix, not empirically fitted constants. All dependence on beta in the continuous normalized coordinates disappears; beta J remains in x.

## 3. Exact Hermite truncation and a first explicit error bound

Let P_(<=d) be orthogonal projection onto total Gaussian Hermite degree at most d in the full 24 standardized coordinates. The oscillator torus action is orthogonal on these coordinates and hence preserves total Gaussian chaos degree. Thus it commutes with P_(<=d). Define

    h_d=P_(<=d)h,   g_d=E_omega h_d=P_(<=d)g.

The Gaussian Hermite derivative identity gives, for h in Gaussian W^(1,2),

    ||h-P_(<=d)h||2^2 <= S/(d+1),
    S=E ||gradient h||^2.                            (3)

One can verify this directly by expanding in normalized multivariate Hermites: the gradient energy weights degree k by k, while the omitted degrees have k>=d+1. Projection contraction therefore gives

    ||g-g_d||2^2<=S/(d+1).                           (4)

Here h is in that Sobolev space: r is smooth with `0<=r<=kappa`, `|r'|<=kappa/4`, and its composition is multiplied only by linear and quadratic Gaussian polynomials. All derivative moments used below are finite.

For T_n denoting the Gaussian quantity

    T_n=E[|ell_n|^2 ||gradient t_n||^2],

Wick's identity yields

    T_n=8[(a_n+b_n)Tr C_n^2+2 z_n^T C_n^2 z_n]
       <=8[a_n/9+b_n/6],
    sum_n T_n<=20/27.                               (5)

Using `||sum_(n=1)^4 u_n||^2<=4 sum_n||u_n||^2` and then the two-term square inequality gives

    S<=8 sum_n {Lambda_n E r(t_n)^2
                   +E[|ell_n|^2 r'(t_n)^2 ||gradient t_n||^2]}.
                                                               (6)

Equations (1), (5), r<=kappa and |r'|<=kappa/4 imply the completely explicit bound

    S<=(298/27) kappa^2.                            (7)

This is a global L2 error bound. By itself it does not establish an affordable degree for a requested moment tolerance or a practical low-degree spectral-mass certificate.

## 4. A sharper coefficient from the rare frame weights

Define the exact finite-frame probability

    c_x=pi_0+sum_(d<0) pi_d
       =[P_0(x)+sum_(d=1)^4 x^d P_d(x)]/Z(x).

The exact frame polynomials in [FRAME-MARGINAL.md](FRAME-MARGINAL.md) give `c_x=7x^4+O(x^6)` as x->0. No decimal evaluation is needed for the next bounds. Splitting the logistic mixture into positive d and nonpositive d, using `1/(1+u)<=1/u` on the positive part, gives

    r_x(t)<=kappa[c_x+(sum_(d<0)pi_d) exp(-t)]
           <=kappa c_x(1+exp(-t)).                  (8)

Also `|r_x'(t)|<=r_x(t)`, by differentiating each positive logistic summand. Hence both r^2 and (r')^2 are bounded by

    2 kappa^2 c_x^2 [1+exp(-2t)].                   (9)

Unlike a bound by a constant tiny rate, (8) retains the unbounded Gaussian argument and pays its exponential moment.

For a fixed site let

    Z_n^(2)=E exp(-2xi^T C_n xi)
            =det(I+4C_n)^(-1/2),
    V_n=(I+4C_n)^(-1).

By (2), I+4C_n>=I/3, rank C_n<=4, so `Z_n^(2)<=9` and `V_n<=3I`. The tilted xi law is exactly N(0,V_n); eta remains independent standard Gaussian. Therefore

    T_n^(2):=E_(xi~N(0,V_n),eta)[|ell_n|^2||gradient t_n||^2]
       =8[a_n Tr(C_n^2 V_n)
          +(z_n^T V_n z_n)Tr(C_n^2 V_n)
          +2z_n^T V_n C_n^2 V_n z_n]
       <=8[a_n/3+3b_n/2],
    sum_n T_n^(2)<=44/9.                            (10)

Combining (6), (9) and (10),

    S<=16 kappa^2 c_x^2 sum_n[
         Lambda_n(1+Z_n^(2))+T_n+Z_n^(2)T_n^(2)]
      <=(25088/27) kappa^2 c_x^2
      <1000 kappa^2 c_x^2.                          (11)

Thus a useful fully explicit choice in (3)–(4) is

    S_bound=kappa^2 min(298/27, (25088/27)c_x^2).     (12)

The second bound is O(kappa^2 exp(-8 beta J)) at large positive beta J. It pays the Gaussian tails analytically rather than pretending the Barker rate is uniformly small. It is still conservative; an affordable degree for the desired alpha/2 mass certificate has not been established.

## 5. A sharper computable S bound needs only four-dimensional integrals

Equation (6) is sharper than its uniform estimates. In the local variables U_n=(u,v), t=2u dot v, and

    ||gradient t||^2=4 U_n^T J4 Sigma_n J4 U_n,
    E_eta |ell_n|^2=2[a_n+omega^2(v_(s,n) dot u)^2].

Consequently the right side of (6) is exactly the explicit upper bound

    S_loc=8 sum_n Lambda_n E_(U_n) r_x(t)^2
      +64 sum_n E_(U_n)[
          (a_n+omega^2(v_(s,n) dot u)^2)
          r_x'(t)^2 U_n^T J4 Sigma_n J4 U_n].         (13)

All expectations in (13) are Gaussian integrals in dimension four. Symmetry can identify site contributions after the coordinate action is checked. A certified upper enclosure for (13) may replace S_bound. An observed convergence plateau in Gauss–Hermite orders is not such an enclosure.

## 6. Coefficient integrals are local; projection cost remains

Whiten U_n to four independent standard coordinates zeta_n. The position part of ell_n is linear in zeta_n, and its momentum part is a constant times one independent standard Gaussian momentum coordinate. Thus each h_n has the form

    A_n(zeta_n)+zeta_(momentum,n) B_n(zeta_n),

where A_n is linear times r_x and B_n is a constant times r_x. The exact total-degree truncation uses four-dimensional Hermite coefficients of A_n through degree d and of B_n through degree d-1. Across four sites this requires O(d^4) scalar coefficient integrals. Each is a four-dimensional Gaussian integral of a known polynomial times the nine-term logistic mixture.

This does **not** give an O(d^4) global algorithm. Expressing local Hermites in the normal-mode coordinates and projecting onto the seven-torus character can greatly expand the polynomial. There are up to `binom(24+d,d)` real monomials in total degree at most d before exploiting structure. Degenerate-mode relative phases must remain. Exact charge selection in complex normal coordinates is one valid projection method. Another is a finite tensor-product angular rule with at least 2d+3 equally spaced points in each of the seven angles: it is exact for the polynomial times the target character, since the Fourier degrees are bounded. That rule uses O(d^7) rotation nodes, and exact/certified algebraic evaluation is still required. It is not an exact quadrature rule for the original nonpolynomial h.

Gaussian polynomial inner products can then be computed by exact Wick contraction. For m2 one can use `<h_d,E_omega h_d>` to avoid explicitly multiplying two separate angular sums. For m3 a naive double projected representation can incur O(d^14) angular pairs before polynomial work. A tensor contraction improvement must state its actual representation and cost; no new Fourier/tensor asymptotic theorem is automatically an implementation advantage here.

### A posteriori local Sobolev bound

There is a stronger certificate after low-degree local coefficients have been enclosed. Write `h_n=r_x(t_n)ell_n`, let H_k denote the exact homogeneous Gaussian chaos projection of degree k, and put `S_n=E||gradient h_n||^2`. The derivative identity gives

    E||gradient(h_n-P_(<=d)h_n)||^2
       =S_n-sum_(k<=d) k||H_k h_n||^2.

Projecting the sum of the four residuals by E_omega and applying the four-term square inequality therefore yields

    ||g-g_d||^2
      <=4/(d+1) sum_n [S_n-sum_(k<=d) k||H_k h_n||^2].       (14)

Every h_n is odd under simultaneous negation of all Gaussian coordinates: t_n is quadratic and ell_n is linear. Hence only odd chaos degrees occur. The denominator in (14) can be replaced by the smallest odd integer strictly greater than d: d+2 for odd d and d+1 for even d. The same parity holds after resonant projection.

For a numerical certificate use a rigorous upper bound on S_n and rigorous lower bounds on the retained derivative energies. All terms refer to the exact local function and an orthonormal Hermite expansion. Their difference is nonnegative in exact arithmetic; inconsistent interval bounds must be repaired rather than silently clipped to manufacture a positive error. Subtracting only a certified subset of the orthogonal low-degree coefficients is also safe but weaker. Successive quadrature agreement does not certify S_n or the subtracted energy.

### The resonant space through degree three has 29 complex coefficients

The exact frequency multiplicities are `(1,1,2,2,1,1,4)`. In normalized complex normal coordinates with E|z_j|^2=1, label the unique sqrt(3) coordinate z0; the source f=i z0. Degree one in the target resonant character is one dimensional, spanned by f, and its coefficient in g is -alpha.

Rational independence of the seven distinct frequencies implies every resonant degree-three monomial is z0 times a charge-zero quadratic in one frequency group. In homogeneous complex Gaussian chaos, an orthonormal basis is:

    z0 (|z0|^2-2)/sqrt(2)                      for group 0,
    z0 [z_(g,j) conjugate(z_(g,k))-delta_(j,k)]
           for each g!=0 and 1<=j,k<=multiplicity(g).       (15)

For g!=0 the bracketed centered quadratic basis has Gram matrix `delta_(j,l)delta_(k,m)` by Wick's rule and is independent of z0. For group 0 the squared norm of `z0(|z0|^2-2)` is 2, explaining its normalization. Distinct group blocks are orthogonal. The dimension is

    sum_g multiplicity(g)^2=1+1+4+4+1+1+16=28.

Together with f this is a 29-dimensional complex space through degree three. The source's old action-weighted g1 is, up to the phase i, the first vector in (15); it represents only one of the 28 cubic directions. Any additional physical symmetry reduction must be proved separately.

The standard-library [cubic-basis checker](checks/check_cubic_basis.py)
enumerates every resonant cubic monomial and checks the charges, homogeneous
chaos degree and all 841 entries of the Gaussian Gram matrix. Its
[saved output](checks/cubic-basis-output.json) records 28 cubic directions
and 29 basis vectors through degree three, with the group-zero cubic's
unnormalized squared norm equal to two. The frequency-group independence
remains the written proof in RESONANT-PROJECTION.md. These finite checks
do not certify any coefficient integral or Barker moment.

For every basis vector psi in (15), self-adjointness of E_omega gives `<psi,g>=<psi,h>`. Thus the first projection can be computed from these 29 direct coefficient integrals without expanding a generic 24-dimensional polynomial or applying a seven-angle grid. Gaussian conditional expectation at each site reduces each coefficient integral to the same four-dimensional local logistic problem. A complete m2 degree-three lower bound is the sum of these squared coefficient magnitudes; (14), with certified local derivative energies, provides its missing tail bound. The associated finite polynomial's m3 still needs the separate Dirichlet integral and error accounting below.

## 7. Cyclic moment intervals and the energy norm

Because g_d is an orthogonal chaos truncation of g, the second moment has the stronger one-sided error

    m2=||g_d||^2+||g-g_d||^2,
    0<=m2-||g_d||^2<=S_bound/(d+1).                  (16)

This is better than a generic first-order perturbation bound for an arbitrary approximation.

Let `m3_d=-<g_d,Kbar g_d>` and

    delta_D=||(-Kbar)^(1/2)(g-g_d)||.

The energy-space triangle inequality gives

    |m3-m3_d|<=2 sqrt(m3_d) delta_D+delta_D^2,
    delta_D<=sqrt(K0) sqrt(S_bound/(d+1)).           (17)

A sharper energy-tail estimate would improve this, but must be proved; the L2 estimate alone only supplies the second inequality. Orthogonality of Gaussian degrees does not make the Kbar cross term vanish.

The polynomial energy can be evaluated without a 24-dimensional nonlinear integral:

    m3_d=(1/2)sum_n E_G[
        r_x(t_n)|g_d(R_n y)-g_d(y)|^2].              (18)

The squared increment is a known polynomial. Condition the full Gaussian on U_n. Its conditional polynomial expectation is computed exactly by Gaussian conditional means/covariances and Wick's rule. Equation (18) becomes a sum of four-dimensional Gaussian integrals of r_x times those known conditional polynomials. Individual flip pullbacks need not be bounded on the full Gibbs L2 space; this use is legitimate for finite polynomials with finite Gaussian moments and for the original bounded Dirichlet operator.

Coefficient-enclosure errors must be paid separately. If a computed resonant degree-d polynomial gtilde satisfies `||g_d-gtilde||<=epsilon_coef`, then the two errors are orthogonal in chaos degree:

    ||g-gtilde||^2<=S_bound/(d+1)+epsilon_coef^2.

For m2 a valid enclosure is

    max(0,||gtilde||-epsilon_coef)^2 <= m2
      <=(||gtilde||+epsilon_coef)^2+S_bound/(d+1).

For m3 use (17) with gtilde, its separately enclosed Dirichlet energy, and `delta_D<=sqrt(K0)*sqrt(S_bound/(d+1)+epsilon_coef^2)`. An uncertain Gram matrix or numerical coefficient cancellation cannot be hidden inside the truncation estimate.

## 8. Concrete certification path and remaining cost

Each required nonlinear integral now has a fixed four-dimensional Gaussian domain. One rigorous route is to whiten that local Gaussian, restrict to a radius/box R, use interval integration on the compact region, and add an analytic Gaussian-polynomial tail. For a known polynomial P of degree m, its coefficients give an explicit bound `|P(zeta)|<=C_P(1+||zeta||)^m`; r<=kappa and |r'|<=kappa/4 then reduce the exterior error to a computable chi_4 tail moment. Such moments are finite sums/incomplete-gamma expressions, or can be bounded by exponential tilting. The frame probabilities and square roots in the transforms also need exact or interval enclosures.

That is a genuine finite error budget, but no interval integrals have been performed here. High-degree Hermite growth, projection expansion, polynomial contraction and tail radius remain real computational costs. A bounded next task is to enclose the local covariance Sigma_n, c_x and the needed derivative energies rigorously, then determine the degree required for a declared m2/m3 tolerance. If that degree is unaffordable, improve S_loc or prove higher-order Sobolev/energy decay before running a large projection. No low-rate mass certificate follows from a small arbitrary compression or from quadrature convergence alone.

## Preparation and assessment boundary

Brooklyn Rose Ludlow supplied the research agenda and historical archive.
The preserved October manuscript supplies the model and observable; its
header does not identify individual sentence authors, and no additional
historical authorship is inferred.

In preparation session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a,
/root/continuation derived the Hermite/Sobolev bounds, Gaussian tilt
estimates, local-integral reductions, cubic resonant basis and moment
error formulas. /root supplied the exact frame marginal and continuous
compression, authored the finite cubic-basis checker, and checked the
joined bounds; /root/derivative_audit checked
the derivation and coordinate embedding. /root/codec_design_review prepared
this portable supplement and checked its finite-algebra constants and
scope. The exact projection's preparers remain attributed in its linked
note. These are author-side preparation checks, not independent lab review.

The lab is asked to assess the explicit constants (7),(11), the local and
retained-energy bounds (13)-(14), the basis (15), and the moment intervals
(16)-(18). Numerical coefficient and derivative-energy enclosures are
still required before using these formulas as a moment certificate. No
formal compilation, full upstream-proof audit or physical qualification
was performed. No novelty claim is made for Hermite expansions, Wick
identities, Gaussian conditioning or Sobolev tail estimates as general tools.
