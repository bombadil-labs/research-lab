# Barker local integral certification: one-dimensional route

December 10, 2026. Contributor preparation by `/root/derivative_audit` in
session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. These analytic error
budgets were derived before the implementation. The subsequent validated
evaluations are recorded separately in [RESULTS.md](RESULTS.md); their
error bounds do not rely on convergence of quadrature orders.

The definitions are those in [HERMITE-BOUNDS.md](../HERMITE-BOUNDS.md),
[FRAME-MARGINAL.md](../FRAME-MARGINAL.md), and the
[R8 source excerpt](../sources/R8-excerpt.md). At beta=1,J=5,kappa=.7 all
logistic shifts are a=5d. The packaged implementation uses pinned
python-flint/Arb ball arithmetic. Floating diagnostics are not used to
certify the error budgets or the reported enclosures.

## 1. Common integral and explicit Gaussian bounds

After the already proved conditioning, each needed integral is a finite
linear combination of E[P(Z) f(t)], where Z is standard Gaussian in R^4,
t=Z^T C Z, C is symmetric and ||C||<=1/6. P is a known real or complex
polynomial. This includes coefficients, m3 for a fixed polynomial, and
the local derivative energies: their scalar f is r, r^2, rr' or (r')^2.
The actual complex coefficient and conditional covariance errors must
be enclosed, not replaced by floating transforms.

Let m=deg P and choose an explicit coefficient bound

    |P(z)| <= C_P(1+||z||)^m.

For real b with |b|<3 put v_b=(1-|b|/3)^(-1) and

    M_P(b)=v_b^2 C_P sum_(j=0)^m binom(m,j) v_b^(j/2) E chi_4^j.

Then E[|P(Z)| exp(-b t)]<=M_P(b). This follows from the exact Gaussian
tilt with covariance (I+2bC)^(-1), determinant normalizer at most v_b^2,
and covariance at most v_b I. Here
E chi_4^j=2^(j/2) Gamma(2+j/2). M_P can be replaced by a sharper exact
polynomial-moment majorant when available. It is monotone in |b|.

The implementation uses the sharper diagonal formula for an even monomial
P(zeta)=product_i zeta_i^alpha_i, with each alpha_i nonnegative and even:

    M_alpha(b)=product_i (alpha_i-1)!!
                 * (1-|b|/3)^(-2-|alpha|/2),

where (-1)!!=1. The tilted covariance is diagonal; each variance is at most
v_b and the determinant normalizer is at most v_b^2. Multiplying the four
nonnegative even Gaussian moments proves this bound directly. It applies
to either sign of C and to all monomials used by both packaged engines.

For a direct four-dimensional box fallback, the complement of [-R,R]^4
is contained in {||Z||>R}. In the preceding bound replace E chi^j by its
tail beyond R/sqrt(v_b). For even j=2k the exact tail is

    E[chi_4^(2k) 1_(chi_4>u)]
       =2^k (k+1)! exp(-u^2/2) sum_(l=0)^(k+1) (u^2/2)^l/l!.

For odd powers use chi^j<=1+chi^(j+1), giving a finite exponential bound
without needing an uncertified incomplete-gamma implementation. The rare
frame inequality r(t)<=kappa c_x(1+exp(-t)) then pays a coefficient tail
using b=0,1 with prefactor kappa c_x, rather than kappa. For r^2 and
(r')^2 use 2kappa^2 c_x^2 and b=0,2. This is a tail certificate, not yet
a tractable four-dimensional cubature rule.

## 2. Exact one-dimensional Mellin–Fourier representation

Let L(u)=1/(1+exp u), j a positive integer and 0<c<1. Define

    Q_j(z)=prod_(l=1)^(j-1)(l-z)/(j-1)!,  Q_1=1,
    F_P(z)=E[P(Z)exp(-z t)].

Then the EXACT identity is

    E[P(Z)L(a+t)^j]
      =(1/2) integral_R exp(-(c+is)a) Q_j(c+is)
                    F_P(c+is)/sin(pi(c+is)) ds.             (A)

For L(a-t), replace C by -C in F_P. No small-t expansion is used.
Proof: the Fourier transform of exp(cu)L(u)^j is the Euler beta integral
Gamma(c+is)Gamma(j-c-is)/Gamma(j). Fourier inversion, gamma recurrence
and reflection give (A); the Gaussian majorant in section 1 justifies
interchanging integrals. Primary identities checked:
[DLMF 5.12.1](https://dlmf.nist.gov/5.12.E1),
[DLMF 5.5.1 and 5.5.3](https://dlmf.nist.gov/5.5).

F_P(z) is computable by finite Gaussian algebra:

    F_P(z)=det(I+2zC)^(-1/2) Wick_P((I+2zC)^(-1)).

Wick_P is the polynomial moment with that complex covariance, with zero
mean. The branch must be the analytic branch positive at real z=c.
One safe implementation isolates the four real eigenvalues lambda_i of C
and multiplies the principal square roots of 1+2z lambda_i individually;
their real parts are positive in the strip used below. Taking an
untracked principal square root of the determinant is not a substitute.
Alternatively use U covariance Sigma directly and isolate eigenvalues of
the matrix similar to Sigma J4, avoiding an uncertified whitening.

For negative shifts first use L(t-a)^j=(1-L(a-t))^j, a>=0. Expand the
finite binomial, paying its absolute coefficients and exact constant
Gaussian moment. This prevents gratuitously large exp(ca) factors.

## 3. Derivative energies also need only one-dimensional integrals

Put u=exp t and A_d=exp(5d). The functions r, r^2, rr', (r')^2 are
rational functions of u with poles only at -1/A_d, of order at most four.
Partial fractions therefore express them exactly as linear combinations
of L(t+5d)^j, 1<=j<=4 (and a constant if introduced by reflection).
They vanish at u=infinity before reflection, so no polynomial part is
needed. This includes the rr' cross term in the exact derivative energy.

For example, if A!=B,

    L_A L_B=(A L_A-B L_B)/(A-B),
    dL_A/dt=-L_A+L_A^2.

These identities and differentiation, or exact rational partial
fractions, generate the needed expressions. Adjacent shifts differ by5,
so after scaling A,B their ratios are separated from one. Nevertheless,
the actual sum of absolute partial-fraction coefficients MUST enter the
error budget, especially for energies of order alpha^2. Enclose it rather
than claiming numerical cancellation is free. This reduction itself has
no four-dimensional quadrature remaining. It does not remove polynomial
Wick/contraction costs or coefficient-conditioning issues.

## 4. Explicit tail and compact quadrature error for (A)

Use j<=4. For S>=1, |sin(pi(c+is))|>=sinh(pi|s|), so a safe bound for
the omitted |s|>S part of (A) is

    E_tail <= 3 exp(-ca) M_P(c)/(j-1)!
                     integral_S^infinity (s+j)^(j-1) exp(-pi s) ds.

The last integral is exactly

    exp(-pi S) sum_(l=0)^(j-1) binom(j-1,l)
                   (S+j)^(j-1-l) l!/pi^(l+1).            (B)

The constant3 bounds 2/(1-exp(-2pi)), including both tails and the
one-half prefactor. Thus S is selected by an actual scalar inequality,
not by stabilization of answers.

For the compact integral let delta=min(c,1-c), a_strip=delta/2. The
integrand f(s) in (A), including its factor1/2, is analytic in the
closed complex discs of radius a_strip around real s in [-S,S]. A safe
common modulus bound is

    M_f = exp(-(c-a_strip)a) M_P(c+a_strip)
          (S+j+2)^(j-1) / [2 (j-1)! sin(pi delta/2)].    (C)

Indeed Re(c+is) stays in [c-a_strip,c+a_strip] subset (0,1), so the
Gaussian integral remains absolutely dominated; the sine denominator
stays away from zero, and the other factors have the displayed bounds.
Cauchy's inequality gives |f^(2n)|<=(2n)! M_f/a_strip^(2n).

Use composite n-point Gauss–Legendre panels of widths at most h. The
positive Peano-kernel error bound, applied to the complex integrand,
gives

    E_GL <= 2S M_f (h/a_strip)^(2n)
                   /[(2n+1) binom(2n,n)^2].              (D)

This follows from the single-panel constant
h^(2n+1)(n!)^4/[(2n+1)((2n)!)^3] times sup|f^(2n)|.
See [DLMF 3.5(v)](https://dlmf.nist.gov/3.5#v) for the Gaussian quadrature
remainder framework. For h<=a_strip, the binomial factor gives geometric
decay in n; c=1/2 gives a_strip=1/4 and is a convenient robust baseline.
No dimension-four tensor grid is needed. Candidate S=20 or30 and moderate
n are useful implementation starting points, NOT certified choices until
the actual M_f, absolute partial-fraction mass and target error are inserted.

Node, weight and evaluation errors add separately to (B)+(D). Enclose
Legendre roots by rational polynomial root isolation/bisection, enclose
weights 2/[(1-x_i^2)P_n'(x_i)^2], and evaluate with interval arithmetic.
Positive weights and interval sums give a direct evaluation enclosure.
Rational endpoints can cover a requested panel length without gaps.

## 5. Particularly cheap coefficient control to compare first

For a>0, 0<=exp(-u)-L(u)<=exp(-2u) holds for every real u, not just u>0.
Pairing the exact frame probabilities pi_(-d)=exp(-5d)pi_d yields

    r0(t)=kappa[pi_0 L(t)+s_-(1+exp(-t))],
    s_-=sum_(d=1)^4 pi_d exp(-5d),
    0<=r0(t)-r(t)
       <=kappa c2 [exp(-2t)+exp(t)],
    c2=sum_(d=1)^4 pi_d exp(-10d).                     (E)

Therefore any coefficient integral has the certified replacement error

    |E[P(r0-r)]| <= kappa c2 [M_P(2)+M_P(-1)].         (F)

From the exact frame polynomials c2=15 exp(-40)+O(exp(-45)) at these
parameters viewed as x=exp(-5); equivalently c2=15x^8+O(x^9) as x->0.
This is a symbolic asymptotic, not a rounded certificate at x=exp(-5).
It can be enclosed with elementary scalar intervals. The r0 integrals
are exact Gaussian exponential moments plus ONLY the zero-shift logistic
integral, which can use (A). This may be substantially cheaper for the
29 first-projection coefficients. Both r and r0 obey the same detailed
balance relation, but no generator approximation is inferred from that.

Do NOT square (E) or multiply it by r0 without checking the new Gaussian
exponents: the generic ||C||<=1/6 bound pays |b|<3, not arbitrary b.
The energy route in sections 2–4 avoids this unpaid higher-tilt step.
A Mittag–Leffler/Taylor treatment of the zero channel is also possible,
but its high Gaussian moments grow factorially; no unproved convergent
global Taylor series or useful remainder bound is adopted here.

## 6. Error allocation and next implementation

For 29 orthonormal coefficients, an interval radius at most e/sqrt(29)
for each COMPLEX coefficient (Euclidean complex radius) implies total
coefficient L2 error at most e. Each coefficient sums four site terms,
so allocate those site and channel budgets before integration. A declared
e=1e-12 is a possible test target, not a certificate or assertion of the
necessary spectral tolerance. Comparing it with diagnostic alpha near
4e-9 suggests its scale, but a rigorous alpha enclosure is still needed.

For derivative energies or m3 first fix an absolute target, then charge
the total absolute partial-fraction coefficients, all Wick coefficient
intervals, (B), (D), and evaluation rounding. Use the public Hermite
posterior tail and energy-norm inequalities only after these enclosures.
An interval for r-squared integration alone is not the truncation tail.

The packaged implementation evaluates the actual nine-channel rate using
(A), with negative shifts reflected before summation. It uses c=1/2,
S=20, width1/4, and order24, charging (B)–(D), interval nodes/weights,
and evaluation rounding. It does not substitute the paired approximation
(E). The coefficient and derivative-energy results, their controls, and
the remaining spectral-moment obligations are stated in [RESULTS.md](RESULTS.md).
