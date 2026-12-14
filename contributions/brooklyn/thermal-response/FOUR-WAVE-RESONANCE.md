# A nonzero resonant cubic force at arbitrarily small momentum

The [quadratic-current gap](TWO-MODE-GAP.md) does not extend to every higher
order. For the same exact baseline and source parameter point, two counter-
propagating lower-branch waves along one lattice axis couple resonantly to
two along the other axis. The full order-three forcing coefficient, including
the mediated quadratic interaction, is nonzero. This rules out eliminating
all cubic forcing by the analogous bounded harmonic inverse. It does not
establish a thermal linewidth, a scattering rate or failure of propagation.

## A specified family, not just a band intersection

Use the Hamiltonian and Fourier symbols in the [README](README.md), expanded
at `psi=r=0,E=I`. On a square torus choose an allowed `0<p<=1/4`, for example
`p=2pi/L` with integer `L>=26`. Put

    x=(p,0), y=(0,p), s=sin p, ell=4sin^2(p/2),
    alpha=(5+s^2-sqrt((s^2-1)^2+8))/2,
    omega=sqrt(ell+alpha), b=1/(4-alpha),
    a=(1+b^2 s^2)^(-1/2), K=14+2ell.                      (1)

All four momenta `x,-x,y,-y` have the same lower-branch frequency omega.
Their normalized coordinate eigenvectors in the scalar/vector sector are

    u(k)=(a, i b a s(k)),      s(k)=(sin k1,sin k2).        (2)

We use **site plane-wave amplitudes** in this note: at first order in a small
amplitude parameter epsilon, the real scalar/vector field is

    X1(n,t)=A u(x)e^(i x.n-i omega t)
           +C u(-x)e^(-i x.n-i omega t)
           +B u(y)e^(i y.n-i omega t) + complex conjugates. (3)

The order-one frame is zero. In particular the positive-frequency amplitude
at -y is initially absent. On all terms of (3), including conjugates,
`r1=b Dpsi1`. We compute the coefficient of `A C conjugate(B)` in the
positive-frequency lower mode at -y. It has exactly the required momentum
`x+(-x)-y=-y` and frequency `omega+omega-omega=omega`.

Expand fields as `epsilon X1+epsilon^2 X2+epsilon^3 X3+...`, without factorials.
This is finite-order differentiation of a finite-dimensional smooth ODE at
fixed times, not a convergence claim on times growing as epsilon tends to zero.

## The complete intermediate force for this monomial

With `F=E-I`, `d=Dpsi`, the mixed cubic Hamiltonian is

    H3,mixed=sum_n[d dot Fd-r dot Fd].

The frame equation therefore has order-two source
`-(1-b) d1 d1^T`, a symmetric matrix. The antisymmetric mass-two frame is
absent for these inputs. Symmetric off-diagonal frames have squared mass14,
and diagonal frames squared mass16. Since

    omega^2<=1+(5/3)p^2<=53/48,       (2omega)^2<14,

none of the order-two frame forcing frequencies 0 or ±2omega is resonant.
We may select the bounded particular frame response; adding free order-two
frame motion does not change the resonant coefficient computed below.

There are three partitions of the desired input monomial into a frame-source
pair and one remaining wave. In the two cross-axis partitions the frame is
static. Writing `h=(1-b)a^2 s^2/K`, their coefficients are

| Pair | Frame momentum | F12=F21 coefficient | Remaining wave |
| --- | --- | --- | --- |
| A conjugate(B) | x-y | -h A conjugate(B) | C at -x |
| C conjugate(B) | -x-y | +h C conjugate(B) | A at x |
| A C | 0 | F11 only, frequency 2omega | conjugate(B) at -y |

The opposite signs in the first two rows come from the opposite x-gradients.
The diagonal frame in the last row cannot act on the y-directed remaining
gradient or vector polarization, so contributes zero to the output mode.

These are all contributions at this order for this monomial. Scalar/vector
quadratic forcing vanishes on the first-order input because F1=0. Pure-frame
cubic potential terms give quadratic forces in F1 and also vanish. The bare
quartic mixed Hamiltonian `|F Dpsi|^2/2` would require two first-order frames
to contribute a cubic scalar force. Thus it contributes zero here. The
calculation retains the mediated H3 interaction rather than treating a bare
quartic vertex as the whole effective coefficient.

## Projection, coefficient and secular term

For a symmetric intermediate frame the scalar and vector quadratic forces are

    Npsi,k=i s(k)^T[(2-b)F Dpsi1]_k,
    Nr,k=[F Dpsi1]_k.                                    (4)

Project onto the lower mode at -y with
`u(-y)^*=(a,+i b a s e_y^T)`. In the first row of the table the projection
of the remaining -x wave gives `-2(1-b)a^2 s^2 F12 C`; the second gives
`+2(1-b)a^2 s^2 F12 A`. Both signs therefore produce the same positive
contribution. The projected third-order oscillator has the resonant term

    (d_t^2+omega^2) q3,-y
      = Gamma A C conjugate(B) e^(-i omega t) + other terms,
    Gamma=4a^4(1-b)^2 s^4/(14+2ell) > 0.                  (5)

Here q is the projection of the site Fourier coefficient, consistent with
(3). In the README's unitary Fourier coordinates the cubic coefficient is
`Gamma/N`, because each quadratic convolution contributes `N^(-1/2)`.
These conventions describe the same physical field.

One particular resonant solution is

    q3,-y = i Gamma A C conjugate(B) t e^(-i omega t)/(2omega).

This secular term in the perturbation coefficient demonstrates mode exchange;
it is not a prediction of indefinite growth of the exact nonlinear solution.
It is distinct from a frequency shift proportional to the target's own
positive-frequency amplitude, which was zero in (3).

As p tends to zero, `b->1/3`, `a->1`, and

    Gamma=(8/63)p^4+O(p^6).                               (6)

Thus the coupling is present at arbitrarily small nonzero allowed momenta
along increasing tori, but vanishes at zero consistently with the exact
uniform oscillator. Taking L large also places the four external modes
inside the small-momentum range of the preceding quadratic-gap theorem.

## Compatibility with the quadratic correction

For this paragraph also take p within the preceding quadratic-gap radius;
there are arbitrarily large finite tori with such nonzero allowed momenta.
Write the Hamiltonian generator as `L=L0+L1+L2`, where L1 comes from H3
and raises polynomial degree by one, while L2 comes from H4 and raises it
by two. For the selected harmonic coordinate q let N2,N3 be its original
quadratic and cubic forcing. If the preceding bounded inverse defines Y2 by
`(L0^2+omega^2)Y2=N2`, the corrected observable `q-Y2` has homogeneous
cubic forcing

    N3-(L0 L1+L1 L0)Y2.                                  (7)

This is a coordinate correction, not automatically a canonical transform.
On (3), Y2 has no order-two contribution since every term contains a frame
variable. Its order-three value uses the bounded particular F2 and X1.
For the two static cross-axis frames this is a bounded harmonic expression
at frequency omega, annihilated by `d_t^2+omega^2`. The third partition and
free-frame terms are bounded as well and cannot cancel a resonant secular
term. Therefore the nonzero coefficient (5) survives the quadratic correction.

Equivalently, the resonant cubic monomial is in the kernel of the harmonic
operator `L0^2+omega^2`, while its effective forcing coefficient is nonzero.
There is no solution removing that component inside the finite-dimensional
harmonic cubic polynomial space. The quadratic gap was a valid input, but
an all-orders nonresonance strategy fails on this explicit channel.

## The channel persists on a bulk resonance surface

For continuous Bloch momenta put `k4=k1+k2-k3` and define

    E(k1,k2,k3)=omega_-(k1)+omega_-(k2)-omega_-(k3)-omega_-(k4).

At `(k1,k2,k3)=(x,-x,y)`, `E=0` and
`grad_k3 E=-2 grad omega_-(y) != 0`: the nonzero component has numerator
`2sin p+2alpha_-'(sin^2 p)sin p cos p>0` and denominator `2omega`.
The implicit function theorem gives a local five-dimensional resonance
surface in the six independent momentum coordinates.

The mediated coefficient is continuous near this point. The lower mode is
simple with analytic polarization, and all frame-exchange denominators
remain nonzero there. Even the inactive antisymmetric frame has static
denominators at least2, and its zero-momentum sum denominator is
`2-4omega^2<=-2`. The other frame denominators were already bounded away
from zero. Since (5) is
nonzero, the full coefficient remains nonzero on a relative-open patch of
this surface. For compatibility with the previous correction choose p
strictly inside its radius and a sufficiently small neighborhood.

This is a continuous-momentum statement, not a count of exact resonances
on any fixed finite torus. No uniform patch size as p tends to zero,
thermal occupation or positive kinetic rate is inferred.

## What this changes and what it does not

A useful continuation must retain resonant mode exchange rather than try to
invert it away. Deriving controlled resonant dynamics, its state-dependent
effect on response, and a selected thermal phase are separate tasks. One
coherent finite-order channel does not prove irreversible thermal decay,
a positive kinetic rate, the absence of a quasiparticle pole or a linewidth.
The full-Gibbs upper-half-plane response theorem remains unchanged.

Brooklyn supplied the original agenda and model; historical source and
unknown original authors remain recorded in the [README](README.md#provenance-and-requested-review).
In session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed this
axis-exchange channel and prepared the note; `/root/derivative_audit` and
`/root/codec_design_review` checked the forces, projection, intermediate signs,
normalization and correction. This is same-session preparation QA, not
independent lab assessment, a formal build or a claimed new general theorem.

Please check the completeness of the three partitions, the nonzero projected
coefficient and the restricted obstruction after (7). No empirical output is
required to check this written result.

The subsequent [fixed-output calculation](CUBIC-SPECTRAL-DENSITY.md) uses
this coefficient in the harmonic Gaussian measure, with an explicit kernel
recipe and thermodynamic normalization. Its review status is stated separately.
