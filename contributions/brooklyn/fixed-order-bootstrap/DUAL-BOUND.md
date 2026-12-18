# A finite dual improvement and its asymptotic ceiling

December 17, 2026 UTC. Written derivation by Codex for Brooklyn, session
01a21a8d-14b0-72a2-be27-b5ea53bd5d7a. Author checked and submitted for
mathematical review; not independently reviewed, formally compiled or
numerically evaluated.

This extends the actual-measure bounds and endpoint construction in this
contribution. A top-coefficient dual gives a strictly positive finite gap
above the smallest Gauss node. However, we prove that every fixed-index
node has the same scaled limit, and that any scalar multiplier of this
one constraint is bounded by the second node. Thus this entire dual family
cannot improve the proportional-order limiting slope.

The methods are classical sum-of-squares, polynomial localization and
matrix variational arguments. No novelty priority is claimed, and no new
strongly polynomial LP result is invoked.

## Objects and bound

Use the actual positive measure dmu=exp(-beta*t)V_a(t)dt, beta=2*pi, a>=2,
defined in [PROOF.md](PROOF.md). Fix K>=2, n=K-1, d=2K-1, and write
chi=d^2/(2*beta). Let p_j be its orthonormal polynomials with positive
leading coefficients kappa_j. The K by K truncated Jacobi matrix J has
diagonal b_0,...,b_n and positive off-diagonal alpha_j between j-1 and j.
Its eigenvalues are 0<x_1<...<x_K. Let u be a unit x_1 eigenvector.
Irreducible tridiagonality implies u_n!=0: otherwise the last row and then
successive rows would force every component to vanish.

Put e=e_n, f=e_(n-1), S_n=sum_(j=0)^(n-1)b_j, S=S_n+b_n, and define

    H(T)=(chi-T-2*S_n) e e^T + alpha_n (e f^T+f e^T),
    Delta=2*S-x_1-chi,
    h=Delta*u_n^2,
    g=x_2-x_1,
    M=(|chi-x_1-2*S_n|+sqrt((chi-x_1-2*S_n)^2+4*alpha_n^2))/2,
    epsilon=min(1/2, g/(2*M+4*M^2/h)),
    delta=epsilon*h/4.

All these data refer to the actual Bessel measure, not its asymptotic
potential. The expression for M is exactly the operator norm of H(x_1),
from its nonzero two by two block. Below we prove h>0, hence delta>0.

Every nonzero polynomial P in the span of
L_1(2*beta*t), L_3(2*beta*t),...,L_d(2*beta*t), nonnegative for
t>=x_1+delta, has integral P dmu>0. The vacuum identity in PROOF.md therefore gives

    D_K(12*a+1) >= a+x_1+delta.

This excludes weak as well as strict feasibility at the displayed threshold.
Infimum conventions justify >=, with no attainment assumption.

## Positivity of the scalar input

The Bessel series writes V_a=t^2 W_a with W_a,W_a'>0 on (0,infinity).
Integrating the derivative of t*p_j^2*exp(-beta*t)*t^2*W_a gives

    beta*b_j=2*j+3+integral t*(W_a'/W_a)*p_j^2 dmu > 2*j+3.

Orthogonality gives integral t*p_j*p_j' dmu=j; both integration endpoints
vanish by the t^2 zero and exponential tail. Consequently
S>K*(K+2)/beta. Since x_1<=S/K,

    Delta >= (2-1/K)*S-chi > 5*(2K-1)/(2*beta)>0.

Thus h>0. No coefficient conditioning or compactness estimate is hidden
in this step. These are the earlier node-trace identities, included to make
the new bound's premise explicit.

## Half-line squares and the top constraint

The classical half-line polynomial theorem gives, for degree <=2K-1,

    P(t)=sum_l (t-T)q_l(t)^2 + sum_l r_l(t)^2,
    deg q_l,deg r_l <= n,

whenever P>=0 on [T,infinity). See Hank Yang, Theorem 4.14,
https://hankyang.seas.harvard.edu/Semidefinite/SOS.html . The sum formulation
avoids requiring a particular single-square factorization. Degree drops
are included. Write q_l=sum_j v_(l,j)p_j and r_l=sum_j w_(l,j)p_j.
Orthogonality and the multiplication matrix give

    integral P dmu=sum_l [v_l^T(J-T*I)v_l + ||w_l||^2].

For P=sum c_j t^j in the odd-Laguerre span, its two highest coefficients obey
c_(d-1)+chi*c_d=0. Indeed their ratio in L_d(2*beta*t) is -d^2/(2*beta),
and all the other permitted Laguerre polynomials have degree <=d-2.
The statement also holds when the leading coefficient vanishes.

The monic recurrence gives the next coefficient of p_n as -S_n*kappa_n,
and kappa_(n-1)/kappa_n=alpha_n. Expanding the two highest coefficients
of the squares and dividing their constraint by kappa_n^2 gives exactly

    sum_l [v_l^T H(T)v_l + (e^T w_l)^2]=0.

For example the q contribution is
2*alpha_n*v_n*v_(n-1)+(chi-T-2*S_n)*v_n^2; the r contribution is w_n^2.
These terms fix the sign of the multiplier and the threshold dependence.
Only this one necessary constraint is used; thus the argument even excludes
the larger polynomial class obeying only this highest-coefficient identity.

Subtract epsilon times the zero constraint from the integral:

    integral P dmu = sum_l [v_l^T (J-T*I-epsilon*H(T)) v_l
                            + w_l^T(I-epsilon*e*e^T)w_l].

## Quantitative positive definiteness

The last row of Ju=x_1u implies
alpha_n*u_(n-1)=(x_1-b_n)*u_n. Therefore

    u^T H(x_1)u=(chi+x_1-2*S)*u_n^2=-h.

In particular h<=M. For v=z*u+v_perp with v_perp orthogonal to u,
the spectral gap of J and the norm of H yield

    v^T(J-x_1*I-epsilon*H(x_1))v
      >= epsilon*h*z^2 - 2*epsilon*M*|z|*||v_perp||
                           +(g-epsilon*M)||v_perp||^2
      >= (epsilon*h/2)*z^2
                           +(g-epsilon*M-2*epsilon*M^2/h)||v_perp||^2
      >= (epsilon*h/2)*z^2+(g/2)||v_perp||^2.

The middle inequality is the elementary square/Young inequality. The last
uses the stated choice of epsilon. Also
epsilon*h<=g*h/(2*M+4*M^2/h)<=g/6, so the last line is at least
(epsilon*h/2)||v||^2.

Since H(x_1+delta)=H(x_1)-delta*e*e^T,

    J-(x_1+delta)*I-epsilon*H(x_1+delta)
      = J-x_1*I-epsilon*H(x_1)-delta*(I-epsilon*e*e^T)
      >= (epsilon*h/2-delta)*I = delta*I.

Furthermore I-epsilon*e*e^T >= I/2. Thus at T=x_1+delta,

    integral P dmu >= sum_l [delta*||v_l||^2+(1/2)||w_l||^2]>0

for every nonzero P. This proves the bound. The same exclusion covers all
smaller T because nonnegativity on a larger half-line is then automatic.

## Every fixed-index node approaches the same endpoint

For each fixed integer r>=1 and every sequence a tending to infinity with
K/a tending to kappa in (0,infinity), we claim

    x_(r,K)(a)/a -> A(kappa).                         (C1)

The index r is fixed before taking the limit; eventually K>=r. The previous
[QUADRATURE-ENDPOINT.md](QUADRATURE-ENDPOINT.md) proves this for r=1.
We extend its construction to an r-dimensional trial space.

Fix 0<gamma<kappa, eta in (0,1] with gamma+eta<kappa, and an endpoint
tolerance zeta in (0,1). Use exactly that note's quantile polynomial

    q_a(x)=p_floor(a*gamma)(x)*(1-x/C)^floor(a*eta),

and its constants A=A(gamma), b=A+zeta, C, F_A, d_gap>0, and
h_0=min(d_gap,1)/4. The fixed nondegenerate interval J is contained in
(0,A). All these choices are fixed before a grows. In the scaled variable
x=t/a let w_a(x)=a*exp(-2*pi*a*x)*V_a(a*x).

Its estimates (N5)-(N11), including their uniform lower estimate on J,
give for sufficiently large a

    |q_a(x)|^2*w_a(x) >= c*sqrt(a)*exp(a*(F_A-2*h_0)), x in J,
    |q_a(x)|^2*w_a(x) <= C_1*a*exp(a*(F_A-d_gap+o(1))),
                                                    b<=x<=C/2,
    |q_a(x)|^2*w_a(x) <= 2*a*exp(-a*(ell+3+x)),       x>=C/2.

The first line is a POINTWISE version of the bound used to obtain (N13):
all quantile roots lie above J, so the logarithmic approximation and the
Bessel lower bound are uniform there. It is not inferred just from a lower
bound on the integral.

Consider all q_a(x)*l(x) with deg(l)<=r-1. Normalize the coefficients of
nonzero l by max|l_j|=1. In this fixed finite-dimensional polynomial space,

    inf integral_J |l(x)|^2 dx = c_(J,r)>0.

Indeed the coefficient unit sphere is compact, the integral continuous,
and a polynomial vanishing on J is zero. Also
|l(x)|^2 <= r^2*(1+x^(2r-2)) for x>=0 (a harmless bound also for r=1).
Thus the denominator integral of |q_a*l|^2*w_a has the same uniform
exponential lower bound as above, with a different positive constant.
On [b,C/2] the multiplier is uniformly bounded. On the unbounded tail it
adds only a fixed polynomial factor of degree at most 2r-1 to the
first-moment integral. Integrating that polynomial against exp(-a*x)
preserves the strict exponential tail separation from the denominator.
As 2*h_0<=d_gap/2 and F_A>-ell-1, uniformly over nonzero l,

    integral_b^infinity x*|q_a*l|^2*w_a
      / integral_0^infinity |q_a*l|^2*w_a -> 0.

Below b the Rayleigh quotient contributes at most b. The strict degree
reserve makes deg(q_a)+r-1<=K-1 for large a. Multiplication by nonzero q_a
is injective on the r-dimensional multiplier space, so this gives an
r-dimensional trial subspace of the original degree<=K-1 polynomial space.
The finite-dimensional min-max principle for the compressed multiplication
operator now yields

    limsup x_(r,K)(a)/a <= A(gamma)+zeta.

First take zeta down to zero, then gamma up to kappa, using continuity of A.
Since x_(r,K)>=x_(1,K) and the latter already has limit A(kappa), (C1)
follows. In particular (x_2-x_1)/a -> 0. This does not assert a rate,
uniformity in growing r, or a local spacing law.

## No scalar tuning of this one constraint can change the slope

The preceding explicit choice already satisfies delta<=g/24. More strongly,
for ANY real multiplier epsilon, even depending arbitrarily on a,K,T,

    J-T*I-epsilon*H(T) >= 0  implies  T<=x_2.        (C2)

For epsilon!=0 the only nonzero block of -epsilon*H(T) has determinant
-epsilon^2*alpha_n^2<0, hence exactly one positive and one negative
eigenvalue. Its positive part E_+ has rank one. The two-dimensional span
of the first two eigenvectors of J intersects ker(E_+) in a nonzero
vector v. On that vector,

    v^T(-epsilon*H(T))v <= 0,
    v^T(J-T*I-epsilon*H(T))v <= (x_2-T)*||v||^2.

Positive semidefiniteness forces T<=x_2; positive definiteness forces
T<x_2. The case epsilon=0 directly requires T<=x_1. This argument does
not assume an eigenbasis shared by J and H, or a fixed sign of epsilon.

Define the threshold certifiable by this dual family as

    T_top(a,K)=sup{T>=0: some real epsilon satisfies
                   J-T*I-epsilon*H(T)>=0,
                   I-epsilon*e*e^T>=0}.

The square decomposition proves that each such T excludes a strictly
negative integral. This is a sufficient certificate family; no strong
duality or equivalence to all constraints is assumed. The explicit positive
gap above and (C2) give at every a>=2,K>=2

    x_1+delta <= T_top(a,K) <= x_2.

Consequently, when K/a -> kappa in (0,infinity),

    T_top(a,K)/a -> A(kappa),
    (a+T_top(a,K))/(12*a+1) -> [1+A(kappa)]/12.

The finite improvement is real but is negligible at this normalization,
even after arbitrary scalar optimization within the stated family.
This is NOT an upper bound on the original D_K, whose certificate space
satisfies all the odd-Laguerre constraints.

## Scope, provenance and requested review

The current result closes single-top-constraint multiplier tuning as a
route to a better proportional-order slope. A useful continuation must
use additional constraints in a way not covered by the rank-one positive
part argument, or construct original admissible odd-Laguerre polynomials.
Neither route is supplied here. No growing-r assertion, sharp rate,
physical CFT spectrum, full bootstrap optimum or Chowla result follows.

The subsequent [SUBLINEAR-RANK.md](SUBLINEAR-RANK.md) supplies a distinct
growing-index extension with explicit degree costs: r=o(a) still has the
same normalized endpoint, so every sublinear-positive-rank perturbation
has the same ceiling. It does not settle proportional positive rank or
the original admissible optimum.

The half-line SOS input is classical, with its degree bound cited above.
The Jacobi recurrence and zero relation are classical; see
[DLMF18.2(iv),(vi)](https://dlmf.nist.gov/18.2). The needed min-max estimate
is a finite-dimensional symmetric-matrix fact, applied to the displayed
trial subspace. Source credit for the actual bootstrap formulation and
comparison measure remains in README.md and ELLIPTIC-ORDER-BOUND.md.

Brooklyn supplied the research direction; /root in external preparation
session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a derived the node-trace
identity, explicit multiplier, fixed-index extension and inertia ceiling.
No subagent contributed. This is same-author written checking, not an
independent preparation review, formal build, numerical experiment or lab
assessment. Please check the highest-coefficient signs, uniformity over l,
unbounded polynomial tail, fixed-r quantifier, inertia argument and scope.
