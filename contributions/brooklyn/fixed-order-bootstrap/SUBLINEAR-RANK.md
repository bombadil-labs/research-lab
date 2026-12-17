# Sublinear positive rank cannot move the limiting dual threshold

December 17, 2026 UTC. Written derivation by /root for Brooklyn in external
session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a. Author checked;
submitted for independent mathematical assessment. No priority claim,
formal build, numerical experiment or independent review is asserted.

The next question after [DUAL-BOUND.md](DUAL-BOUND.md) was whether a
growing number of effective dual directions can improve the proportional-order
limit. This note rules out every **sublinear positive rank**, including ranks
that tend to infinity. It does not address positive rank proportional to a,
or solve the original odd-Laguerre optimization problem.

## Statement for the actual Bessel measure

Keep the actual measure dmu_a(t)=exp(-2*pi*t)V_a(t)dt and its K-point
Gauss nodes 0<x_(1,K)<...<x_(K,K). Let a tend to infinity, K/a tend to
kappa in (0,infinity), and let integers r=r(a) satisfy 1<=r<=K and r=o(a).
Then

    x_(r,K)(a)/a -> A(kappa).                         (R1)

Here A is the elliptic endpoint in ELLIPTIC-ORDER-BOUND.md. Its previously
proved lower bound for x_(1,K), and the quantile localization estimates in
QUADRATURE-ENDPOINT.md, are premises of the extension. We do not substitute
a classical Laguerre Jacobi matrix for this Bessel measure.

Let J_(a,K) be the actual truncated multiplication matrix. For any real
symmetric perturbation E=E(a,K,T), let E_+ be its spectral positive part.
If rank(E_+)=o(a) and

    J_(a,K)-T*I+E >= 0,

then

    limsup T/a <= A(kappa).                          (R2)

The perturbation can depend arbitrarily on a,K,T and have arbitrarily
large norm and negative rank. Thus adding a diverging but sublinear number
of positive matrix directions cannot improve this normalized dual threshold.
This is a statement about effective matrix rank, not the number of named
scalar constraints or multipliers.

## A multiplier estimate uniform in its growing degree

Fix a nondegenerate interval J=[u,v] in (0,infinity), of length L. For any
real polynomial l of degree at most d and I=integral_J |l(x)|^2 dx, put

    C_J=max(1,6*e*(1+v)/L),
    H_d=(4*d+1)*C_J^(2*d)/L.

For every x>=0,

    |l(x)|^2 <= I*H_d*(1+x)^(2*d).                  (R3)

If l is nonzero then I>0. For d=0 this is equality with H_0=1/L.
For d>=1 apply separated-node interpolation, as in SUBLINEAR-ORDER.md,
to Q=l^2 with degree bound D=2*d. Partition J into 2*D+1 equal pieces
of length h=L/(2*D+1), and select one point xi_i in each even-numbered
piece, i=0,...,D, where Q(xi_i)<=I/h. The points obey
|xi_i-xi_j|>=|i-j|*h. For x>=0, |x-xi_j|<=x+v. Lagrange interpolation
and D!>=(D/e)^D therefore give

    Q(x) <= (I/h)*(2*(x+v)/h)^D/D!
          <= I*(2*D+1)/L * [6*e*(x+v)/L]^D.

Since x+v<=(1+v)*(1+x), this proves (R3). Actual degree less than D
causes no problem. No bounds on the coefficients of l are imposed.
For d=o(a), log H_d=o(a), with constants depending only on the fixed J.

## The r-dimensional localization argument

Fix 0<gamma<kappa, eta in (0,1] with gamma+eta<kappa, and zeta in (0,1).
Use the same polynomial and fixed constants as QUADRATURE-ENDPOINT.md:

    q_a(x)=p_floor(a*gamma)(x)*(1-x/C)^floor(a*eta),
    A=A(gamma), b=A+zeta, F_A, gap>0,
    h_0=min(gap,1)/4,
    w_a(x)=a*exp(-2*pi*a*x)*V_a(a*x).

Its fixed interval J lies strictly below A. Uniformly there, its construction
gives |q_a|^2*w_a>=c*sqrt(a)*exp(a*(F_A-2*h_0)). This is the pointwise
estimate from (N5)-(N11), not an inference from an integrated lower bound.
The companion upper estimates are

    |q_a|^2*w_a <= C_1*a*exp(a*(F_A-gap+o(1))), b<=x<=C/2,
    |q_a|^2*w_a <= 2*a*exp(-a*(ell+3+x)),       x>=C/2,
    F_A > -ell-1.

All constants and compact-uniform o(1) terms here are independent of the
multiplier l and its degree. Now take all polynomials l of degree at most
d=r(a)-1=o(a), and define I as above. For nonzero l the denominator obeys

    integral_0^infinity |q_a*l|^2*w_a
      >= c*I*sqrt(a)*exp(a*(F_A-2*h_0)).             (R4)

On [b,C/2], (R3) bounds |l|^2 by I*exp(o(a)), uniformly over all l.
The first-moment tail on this compact interval, divided by (R4), tends
to zero because gap-2*h_0>=gap/2>0.

For the unbounded tail, eventually d<=a/4, so
(1+x)^(2*d)<=exp(2*d*x)<=exp(a*x/2) for x>=0. Thus (R3) gives

    integral_(C/2)^infinity x*|q_a*l|^2*w_a
      <= 2*a*I*H_d*exp(-a*(ell+3))
                         * integral_(C/2)^infinity x*exp(-a*x/2)dx
      = 2*a*I*H_d*exp(-a*(ell+3+C/4))
                         * (C/a+4/a^2).           (R5)

This also tends to zero after division by (R4). Indeed log H_d=o(a),
2*h_0<=1/2 and F_A>-ell-1 leave a strictly positive exponential margin.
These bounds are uniform over the entire growing-dimensional multiplier
space, without fixed-dimensional compactness or uncontrolled polynomial tails.

The Rayleigh quotient below b contributes at most b. Since r=o(a), the
strict reserve gamma+eta<kappa ensures deg(q_a)+r-1<=K-1 eventually.
Multiplication by nonzero q_a is injective, so q_a*l forms an r-dimensional
trial subspace. Min-max for multiplication by x=t/a consequently gives

    limsup x_(r,K)(a)/a <= A(gamma)+zeta.

Take zeta down to zero, then gamma up to kappa, using continuity of A.
The lower bound x_(r,K)>=x_(1,K) and its known limit finish (R1).
The construction and its constants need not be uniform as zeta decreases:
each choice is fixed before a tends to infinity.

## Inertia ceiling and what it requires next

Write s=rank(E_+). If s<K, the span of the first s+1 eigenvectors of J
intersects ker(E_+) nontrivially. For a nonzero v in that intersection,

    v^T E v <= 0,
    v^T(J-T*I+E)v <= (x_(s+1,K)-T)*||v||^2.

Positive semidefiniteness forces T<=x_(s+1,K). If s=o(a) then s<K
eventually and s+1=o(a), so (R1) proves (R2). The case s=0 is included.

For a family with a uniform cap rank(E_+)<=s(a)=o(a), its supremum of
certifiable thresholds has the same upper limit. If that family contains
E=0 with no other failing certificate conditions, T=x_(1,K) is available,
and the normalized supremum converges to A(kappa).

In particular, achieving T/a>=A(kappa)+delta eventually for a fixed delta>0
requires liminf rank(E_+)/a>0: otherwise take a subsequence on which the
rank ratio tends to zero and contradict (R2). This supplies no explicit
positive rank fraction, and says nothing about sufficiency at linear rank.
Extra dual blocks and primal admissibility conditions must still be checked.

This closes sublinear-positive-rank dual perturbations as a route to a
better limiting slope. A next useful bootstrap step must address a
proportional-rank operator with controlled positivity, or construct an
original admissible family. It should not tune more sublinear rank choices.

## Provenance and review boundary

The interpolation and symmetric-matrix min-max methods are classical.
This note combines the contribution's already derived degree estimate with
its actual-measure localization. Earlier source attribution, including the
Claude/Anthropic formulation and the classical quadrature literature,
remains in README.md. No new recent-source theorem is required here.

Brooklyn supplied the research direction. /root in the session above derived
this extension; no subagent contributed. Author checks cover separated-node
constants, growing degree, cancellation of I, the exact tail integral,
degree reserve, successive limits, positive-part rank and supremum scope.
Independent assessment should check these points and the earlier actual-weight
premises. This is not a new CFT spectrum, an upper bound on the original
bootstrap optimum, a uniform node-spacing law, or a Chowla result.
