# An explicit finite-order lower bound from a Gaussian mixture

Use a=(c-1)/12, the odd-Laguerre space H_K, and the strictly feasible
certificate optimum D_K(c) defined in [PROOF.md](PROOF.md). Write z_+=max(z,0).
For every a>=2 and integer K>=2, the following written argument gives

    D_K(c) >= a + L_K(a),                           (F1)

    L_K(a) = [sqrt(4π(a-2))-sqrt(2K-2)-sqrt(2K-1)]_+²/(4π).

In particular, if K/a→κ>=0 along a sequence a→∞, then

    liminf D_K(c)/c
       >= {1+[1-sqrt(2κ/π)]_+²}/12.                (F2)

This is a necessary bound, not a sharp tradeoff or an existence theorem for
certificates attaining it. It uses the actual Cardy weight, represented below
as a positive mixture of squared norms of six-dimensional shifted Gaussians.
It does not substitute the different growing-dimensional gamma weight.
The derivation is author-checked only and submitted for independent review.

## 1. The exact positive Gaussian mixture

Let

    F(u,t)=I_0(4πsqrt(ut)),   u,t>=0,
    dμ_a(t)=exp(-2πt)V_a(t)dt.

The second difference has the exact integral representation

    V_a(t)=∫_0^1∫_0^1 ∂_u²F(a-r-s,t)dr ds.         (F3)

This follows twice from the fundamental theorem of calculus; all parameters
a-r-s are nonnegative. The I_0 series differentiated twice gives

    G_u(t):=exp(-2πt)∂_u²F(u,t)
      =exp(-2πt) Σ_{j>=0}(4π²)^(j+2)u^j t^(j+2)/[j!(j+2)!].

For u>=0 every term is nonnegative. Direct integration gives, for z>=0,

    ∫_0^∞ exp(-zt)G_u(t)dt
       =(4π²)²/(2π+z)³ * exp(4π²u/(2π+z)).        (F4)

In particular ∫G_u=2π exp(2πu). Divide (F4) by this mass to obtain

    (1+z/(2π))^(-3) exp[-zu/(1+z/(2π))].           (F5)

Let Z have six independent standard real Gaussian coordinates, let e_1
be the first coordinate vector, and define

    T_u=|Z+sqrt(4πu)e_1|²/(4π).

Completing the square in the Gaussian integral shows that E exp(-zT_u)
equals (F5). Uniqueness of the Laplace transform of finite positive measures
therefore identifies G_u(t)dt with 2π exp(2πu) times the law of T_u.
This includes u=0 by the same series and transform.

Thus, for every integrable function h,

    ∫ h(t)dμ_a(t)
      =2π∫_0^1∫_0^1 exp(2πu) E[h(T_u)]dr ds,
           u=a-r-s.                                (F6)

All polynomial moments exist. The measure has positive density for t>0.
For example, its total mass from (F6) is
exp(2πa)(1-exp(-2π))²/(2π), agreeing with the original Bessel transform.
Equation (F6) is an identity of measures, not a large-a approximation.

## 2. A Gaussian polynomial multiplication bound

If f(Z) is a real polynomial of total degree at most D, then

    ||Z_1 f||_2 <= [sqrt(D)+sqrt(D+1)] ||f||_2,      (F7)

where the norms use the standard Gaussian law. To check the normalization,
define orthonormal Hermite polynomials h_j by

    exp(tx-t²/2)=Σ_{j>=0} h_j(x)t^j/sqrt(j!).

Gaussian integration of two generating functions gives E[h_i(Z_1)h_j(Z_1)]
=1 if i=j and zero otherwise. Differentiating the generating function gives

    x h_j(x)=sqrt(j+1)h_{j+1}(x)+sqrt(j)h_{j-1}(x),

with the second term absent when j=0. Expand
f=Σ_{j=0}^D h_j(Z_1)f_j(Z_2,...,Z_6). Orthogonality shows that the lowering
part has norm at most sqrt(D)||f||_2 and the raising part has norm at most
sqrt(D+1)||f||_2. Their sum satisfies (F7) by the triangle inequality.

For any ρ>=0, the reverse triangle inequality consequently gives

    E[(Z_1+ρ)²f²]
      >= [ρ-sqrt(D)-sqrt(D+1)]_+² E[f²].            (F8)

Let q be a nonzero real polynomial of degree at most K-1 and take
f(Z)=q(T_u). Its total degree is at most D=2K-2. Since
4πT_u>=|Z_1+sqrt(4πu)|², (F8) implies

    E[T_u q(T_u)²]
      >= [sqrt(4πu)-sqrt(2K-2)-sqrt(2K-1)]_+²
                        /(4π) * E[q(T_u)²].        (F9)

The bound increases with u. Every u in (F6) is at least a-2, and its
mixing coefficient is positive. Integrating (F9) proves

    ∫ t q(t)² dμ_a(t) >= L_K(a) ∫ q(t)² dμ_a(t)    (F10)

for every such q. Arbitrary coefficients are allowed; no parameter-dependent
normalization or limiting exchange was used.

## 3. Positive quadrature turns this into a certificate bound

Let p_K be the degree-K monic orthogonal polynomial for μ_a. Its K zeros
0<x_1<...<x_K are simple. The standard positive Gauss quadrature rule is
exact through degree 2K-1:

    ∫ P(t)dμ_a(t)=Σ_{i=1}^K w_i P(x_i),  w_i>0.     (F11)

These facts apply because μ_a is positive on (0,∞) and has all moments;
see [DLMF §3.5(v)](https://dlmf.nist.gov/3.5#v).
For completeness, exactness follows by dividing P by p_K and integrating
the orthogonal part, then interpolating the remainder at the zeros. If
ell_i is the cardinal interpolation polynomial, the resulting weight is
∫ell_i=∫ell_i²>0: ell_i²-ell_i is divisible by p_K with quotient of degree
at most K-2. The usual sign-change argument for orthogonal polynomials
places all K simple zeros inside the positive support.

Applying (F11) to q² and tq² gives

    x_1 = min_{q≠0, deg q<=K-1}
                   [∫tq²dμ_a / ∫q²dμ_a].          (F12)

Indeed every quotient is a weighted average of the x_i; q=ell_1 attains
x_1. By (F10), x_1>=L_K(a).

Now a certificate in H_K has g(t)=exp(-2πt)P(t) with deg P<=2K-1.
Strict vacuum feasibility, using the exact identity from PROOF.md, requires

    B_a(g)=-2π∫P(t)dμ_a(t)>0.

If its positivity threshold T were <=x_1, every P(x_i) would be
nonnegative, contradicting (F11). Thus every strictly feasible threshold
satisfies T>x_1>=L_K(a). Taking the infimum of a+T gives (F1).

For weak feasibility the same argument excludes T<x_1. In that case,
an integral <=0 forces all P(x_i)=0, and each zero lies in the interior of
the nonnegative half-line, hence has even multiplicity. This would require
degree at least 2K. Equality T=x_1 is not excluded by this argument and is
not claimed to be excluded.

## 4. Proportional order and the remaining gap

Divide (F1) by c=12a+1 to obtain (F2). For a prescribed b∈(0,1), any
sequence of feasible certificates with T<=ba must in particular satisfy

    liminf K/a >= (π/2)(1-sqrt(b))².                (F13)

Otherwise take a subsequence with K/a converging to a smaller finite value;
(F1)'s threshold bound would give liminf T/a>b, a contradiction.
This is an explicit necessary order cost. When K=o(a), (F1) recovers the
lower half of the 1/6 limit, and the prior feasible cubic supplies the upper
half. For K proportional to a, (F2) is only a lower bound. It becomes the
baseline a/c→1/12 when κ>=π/2 and does not prove that baseline attainable.

The Gaussian norm relaxation allows many polynomials outside the radial
composition q(T_u), and quadrature ignores the odd-Laguerre restriction on
P. These are genuine potential losses. Sharpening the actual smallest-node
asymptotics and constructing admissible odd-Laguerre certificates are
separate obligations for an optimal order-versus-slope law.

The subsequent [elliptic lower bound](ELLIPTIC-ORDER-BOUND.md) proves an
asymptotic lower bound on the actual smallest node which remains positive
after scaling for every finite K/a limit. The
[quadrature endpoint note](QUADRATURE-ENDPOINT.md) then proves matching node
convergence and the exact relaxed polynomial threshold. The admissible
odd-Laguerre certificate construction remains unresolved.

## Sources, attribution and validation

The source interface and previous arguments are attributed in README.md.
Positive quadrature is classical. Cohn–Dong–Gonçalves' related
[growing-dimension result](https://arxiv.org/pdf/2210.01684v3) motivated
investigating its nodes; its specific gamma-weight bound is not used here.
The Gaussian mixture and the finite-order estimate above were derived here
by /root in external session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a,
following Brooklyn's broad research direction. No subagent contributed.
No priority or exhaustive literature claim is made.

Author checking covered the double-difference identity, Laplace constants,
six Gaussian coordinates, Hermite normalization and degree doubling,
positive-mixture inequality, quadrature degree, strict versus weak boundary,
and proportional-order limits. There is no independent preparation review,
formal compilation, numerical experiment or lab assessment. Please check
these identities and quantifiers independently. This is an external draft
contribution; no CFT spectrum, optimal unrestricted slope or Chowla result
is established.
