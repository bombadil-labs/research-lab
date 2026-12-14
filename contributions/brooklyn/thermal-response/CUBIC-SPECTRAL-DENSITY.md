# A positive local cubic spectral density at fixed output momentum

The [four-wave coefficient](FOUR-WAVE-RESONANCE.md) has nonzero spectral
weight in the thermodynamic **harmonic reference** at a fixed nonzero output
momentum. Here we construct the actual corrected-force kernel and prove a
positive finite local density at the lower frequency. Its harmonic resolvent
norm diverges at that frequency. No full nonlinear thermal linewidth, selected
Gibbs phase or kinetic limit follows from this statement.

This is an author-checked written derivation. Additional mathematical review
is requested; the preparation reviews of earlier notes do not cover this one.

## 1. Actual kernel, not an assumed scattering multiplier

Use exactly the baseline and source parameters in the [README](README.md).
Choose `p=2pi/M` strictly inside both `(0,1/4)` and the small-momentum radius
in [TWO-MODE-GAP](TWO-MODE-GAP.md). Take tori of side L divisible by M,
`N=L^2`, and fix `x=(p,0)`, `y=(0,p)`, `q=-y`, `w=omega_-(q)`.
The external momentum stays fixed as L grows.

Write the Hamiltonian generator `L=L0+L1+L2`, where Lj comes from its
homogeneous Taylor Hamiltonian of degree j+2 at `E=I`. For lower coordinate
Q_q the corrected cubic force is

    G3_q=N3_q-(L0 L1+L1 L0)Y2_q,
    (L0^2+w^2)Y2_q=N2_q.                                  (1)

The mixed bilinear inverse previously proved fixes Y2 uniquely in its stated
space. Define W_q(k1,k2) as the coefficient of the all-lower monomial with
two positive-frequency inputs at k1,k2 and a conjugated input at
`k3=k1+k2-q`, combining BOTH positive-input orderings. Exclude the Fourier
convolution factor `1/N` from W. The explicit finite-matrix recipe below
constructs this coefficient directly from (1). In particular,

    W_q(x,-x)=Gamma(p)>0.                                  (2)

The inverses and simple lower polarization in that recipe are analytic
near this quartet, so W is smooth and nonzero in a neighborhood. Its value
is the corrected cubic coefficient, not merely a bare quartic vertex.

## 2. Harmonic Gaussian measure and the permutation factor

Under the Gaussian H2 Gibbs law at T>0, with lower normal momentum P_k, put

    z_k=(Q_k+iP_k/omega_k)/2,     omega_k=omega_-(k).

Then `Q_k=z_k+conj(z_-k)`, and `z_k(t)=exp(-iomega_k t)z_k`. The covariance is

    E[z_k conj(z_l)]=c_k delta_kl,   c_k=T/(2omega_k^2),
    E[z_k z_l]=0.                                           (3)

This follows from coordinate covariance T/omega_k^2, momentum covariance T,
and zero coordinate-momentum covariance. The z_k are independent proper
complex Gaussian variables, including k and -k. The reality constraint on
Q and P does not impose `z_-k=conj(z_k)`.

Choose disjoint neighborhoods U1,U2,U3 of x,-x,y. On k1 in U1, k2 in U2,
k3 in U3, the product `z_k1 z_k2 conj(z_k3)` has no internal Wick contraction.
It belongs to third Gaussian chaos. Elsewhere Wick subtraction separates
the linear contractions; other normal-mode/sign sectors are orthogonal.

Choose a smooth cutoff `0<=chi<=1`, compactly supported in the allowed
(k1,k2) neighborhood with k3 in U3, equal to one near (x,-x). The selected
finite-volume component of the actual third-chaos force is

    F_q,L=(1/N) sum_(k1 in U1,k2 in U2)
                chi W_q z_k1 z_k2 conj(z_k3).               (4)

Disjoint patches force every nonzero Wick pairing in its Hermitian covariance
to match all three indices. Thus, for `nu=omega1+omega2-omega3`,

    E[F_q,L(t)conj(F_q,L(0))]=integral exp(-i nu t) dmu_L(nu),
    mu_L=(1/N^2) sum chi^2 |W_q|^2 c1 c2 c3 delta_nu.        (5)

There is no extra factorial: the two positive-input orderings were already
combined into W. An ordered symmetric kernel h would instead have W=2h and
weight 4|h|^2 here. Multiplication by smooth chi is a contraction in the
orthogonal coefficient sector, not an orthogonal projector itself. Formula
(5) is consequently dominated by the full third-chaos spectral measure;
other sectors cannot cancel it. Every finite-L measure remains atomic.

## 3. Fixed-output thermodynamic limit

Along L divisible by M, (5) is a Riemann sum for the pushforward by nu of

    chi^2 |W_q|^2 T^3/(8omega1^2 omega2^2 omega3^2)
                       dk1 dk2/(2pi)^4.                   (6)

This convergence holds against continuous frequency test functions. It is
a limit of covariance spectral measures, not convergence of a normalized
single Fourier variable as a global spatial L2 random variable.

Let `v=d/dp omega_-(p,0)>0`. At the base quartet, with q fixed,

    grad_k1 nu=v(ex-ey),  grad_k2 nu=-v(ex+ey),
    |grad_(k1,k2) nu|=2v>0.                                (7)

Shrink the support of chi so this gradient stays nonzero. Coarea gives the
smooth finite density of the local limit measure:

    rho_q,T(s)=(1/(2pi)^4) integral_(nu=s)
       chi^2 |W_q|^2 T^3 /
       [8omega1^2 omega2^2 omega3^2 |grad nu|] dH^3.        (8)

The level nu=w intersects an interior region where chi=1 and W is nonzero.
The regular three-dimensional surface has a patch of positive measure, so

    rho_q,T(w)>0,      rho_q,T(s)=T^3 rho_q,1(s).            (9)

Smooth compact support handles the boundary of this local calculation.
No existence or regularity of a GLOBAL full-force density is asserted.
The earlier free-output five-dimensional resonance surface alone would not
have established (7)-(9).

## 4. A harmonic resolvent obstruction

In the localized translation fiber, A0 acts on coefficient functions by
multiplication by nu. Its force vector f has the spectral measure (8), hence

    ||(A0-(w+i epsilon))^-1 f||^2
       =integral rho_q,T(s)/[(s-w)^2+epsilon^2] ds,
    lim_(epsilon down0) epsilon ||(A0-(w+i epsilon))^-1 f||^2
       =pi rho_q,T(w)>0.                                  (10)

There is no L2 solution to `(A0^2-w^2)u=f` in this fiber: its required norm
integral contains a nonintegrable `(s-w)^(-2)` singularity. A full harmonic
realization containing this commuting coefficient sector inherits the
obstruction. The contraction chi suffices to detect it.

Take the thermodynamic limit before epsilon tends to zero, at fixed
nonzero p. No uniform p-to-zero density bound or nonlinear long-time
approximation has been proved. In particular T^3 here is a harmonic
force-covariance factor, not an established thermal damping law.

## Appendix: a 48-dimensional construction of W

This supplies a reproducible coefficient definition for (1). Fourier
amplitudes below omit convolution normalization; insert 1/N in (4).
Vectorize F in order `(F11,F12,F21,F22)` and write

    A_E(r)=ell(r)I4+[[16,0,0,0],[0,8,6,0],[0,6,8,0],[0,0,0,16]],
    B(k)=ell(k)I3+[[1+|sin k|^2,i sin(k)^T],[-i sin(k),4I2]],
    K_E(r)=[[0,I4],[-A_E(r),0]], K_X(k)=[[0,I3],[-B(k),0]],
    M_q(r)=K_E(r) tensor I6+I8 tensor K_X(q-r).            (11)

Use phase vectors `e=(vec F,vec Pi)` and `X=(psi,r,p,pi)`.
The row n_q(r) is defined on the 48 products e tensor X by the lower-mode
projection of

    ( i sin(q)^T[(F+F^T)i sin(k)psi-F^T r],
      F i sin(k)psi ),      k=q-r.                        (12)

There are no momentum terms in (12). With row-coefficient convention set

    y_q(r)=n_q(r)[M_q(r)^2+w^2 I48]^-1.                   (13)

The preceding two-mode theorem guarantees this inverse. Matrix transpose,
not conjugate transpose, converts (13) into a column-coefficient solve.

For the three signed inputs put
`kappa=(k1,k2,-k3)`, `lambda=(omega1,omega2,-omega3)` and `nu=sum lambda`.
Let u_j be the normalized lower coordinate polarization at kappa_j,
`X_j=(u_j,-i lambda_j u_j)`, `d_j=i sin(kappa_j)(u_j)_psi`, and let r_j
be its two vector coordinate entries. For each unordered pair {i,j}, with
remaining index l, form

    r=kappa_i+kappa_j,
    Q_ij=vec(r_i d_j^T+r_j d_i^T-d_i d_j^T-d_j d_i^T),
    V_ij,l=(0_4,Q_ij) tensor X_l.

The required combined coefficient is exactly

    W_q(k1,k2)=sum_{{i,j},l} [i nu y_q(r)-y_q(r)M_q(r)] V_ij,l. (14)

Indeed L1 replaces a frame momentum by its quadratic scalar/vector source.
Every other L1 contribution to Y2 has two frame factors and vanishes in the
all-lower sector. N3 also has two frame factors there. L0 differentiating
the resulting triple gives -i nu; differentiating Y2 first multiplies its
coefficient row by M. Applying the minus sign in (1) yields (14). All three
pair partitions appear exactly once, including both positive input orders.

A separate check uses a bounded particular frame. If its pair frequency is
lambda_i+lambda_j, solve
`f=[A_E(r)-(lambda_i+lambda_j)^2 I]^-1 Q_ij` and put
`Vpart=(f,-i(lambda_i+lambda_j)f) tensor X_l`. Then the corresponding term
of (14) equals

    n_q(r)Vpart-(w^2-nu^2)y_q(r)Vpart.                    (15)

The second term matters off resonance; using only the bare mediated force
would not define the observable in (1). On resonance (15) recovers the
previous complete coefficient Gamma.

## Validation, provenance and limits

Root derived and checked the argument and matrix recipe. A small floating-
point diagnostic evaluated (14) and (15) at three axis quartets
`p=0.003,0.007,0.01`, checking Gamma and exchange symmetry, and at one
off-resonance quartet checking the correction. These checks passed; they
are not a proof of the continuum density or a certified numerical bound.
The written Gaussian/coarea argument supplies that claim.

The model and historical sources retain the attribution in the
[README](README.md#provenance-and-requested-review). This extension was
prepared by `/root` in session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`;
earlier contributors' work is used through the explicitly linked prior
proofs. No separate reviewer, formal build or independent lab assessment
is claimed for this extension. Please check (13)-(15), the Gaussian and
permutation normalization, and the fixed-output limit before adopting it.
