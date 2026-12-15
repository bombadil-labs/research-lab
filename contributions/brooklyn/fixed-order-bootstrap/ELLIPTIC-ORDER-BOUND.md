# An elliptic lower bound at proportional derivative order

Use a=(c-1)/12 and the certificate optimum D_K(c) from PROOF.md. For every
sequence a→∞ with K>=2 and K/a→κ∈[0,∞), this written argument establishes

    liminf D_K(c)/c >= [1+A(κ)]/12.                 (E1)

Here A(0)=1. For κ>0, define the complete elliptic integrals in the
parameter convention (m is the square of the usual modulus):

    Kcal(m)=∫_0^(π/2) (1-m sin²θ)^(-1/2)dθ,
    Ecal(m)=∫_0^(π/2) (1-m sin²θ)^(1/2)dθ.

There is a unique m∈(0,1) satisfying

    κ=(2Kcal(m)/π)[(2-m)Kcal(m)-2Ecal(m)],
    A(κ)=4(1-m)Kcal(m)²/π².                        (E2)

A is continuous and strictly decreasing from 1 to 0, and A(κ)>0 for every
finite κ. At small κ, A(κ)=1-2sqrt(κ/π)+O(κ).

This is an author-checked necessary bound, submitted for independent review.
It is not asserted to be the attainable certificate optimum. We prove a
lower bound on the actual smallest quadrature node directly, without
assuming that weak zero convergence excludes outliers or importing a
whole-line strong-asymptotic theorem into this half-line problem.

## 1. The endpoint parameters

Let Q(x)=2πx-4πsqrt(x) on [0,∞). Fix a comparison mass γ>0. Write
A=A(γ), B=4Kcal(m)²/π², so A=(1-m)B. Substitution of
x=B(1-m sin²θ) verifies

    ∫_A^B Q'(s)/sqrt((B-s)(s-A)) ds = 0,
    ∫_A^B s Q'(s)/sqrt((B-s)(s-A)) ds = 2πγ.        (E3)

Indeed the corresponding integrals of 1, 1/sqrt(s), sqrt(s), and s
against ds/sqrt((B-s)(s-A)) are respectively

    π,  2Kcal/sqrt(B),  2sqrt(B)Ecal,  π(A+B)/2.

For completeness, put F(m)=(2-m)Kcal(m)-2Ecal(m). Differentiating the
elliptic integrals gives

    Kcal'=[Ecal/(1-m)-Kcal]/(2m)>0,
    Ecal'=(Ecal-Kcal)/(2m),   F'=m Kcal'>0.

Thus γ=2Kcal F/π increases strictly from 0 to ∞. Also

    dA/dm=(4/π²)Kcal(Ecal-Kcal)/m<0.

The logarithmic growth of Kcal at m=1 gives A→0, while A→1 at m=0.
Expansion of the defining integrands gives γ=πm²/16+O(m³) and
A=1-m/2+O(m²), yielding the stated small-γ expansion. These conventions
agree with [DLMF §19.4](https://dlmf.nist.gov/19.4) after setting m=k².

## 2. A positive comparison measure and its potential

Let S=[A,B], r(s)=sqrt((B-s)(s-A)), and let
R(z)=sqrt((z-A)(z-B)) be the branch asymptotic to z at infinity.
For z outside S define

    G(z)=R(z)/(2π) ∫_A^B Q'(s)/[(z-s)r(s)]ds.      (E4)

By (E3), its expansion at infinity is G(z)=γ/z+O(z^(-2)). The Cauchy
boundary formulas give G_+(x)+G_-(x)=Q'(x) on (A,B), and its jump defines
the density

    ρ(x)=r(x)/(2π²) ∫_A^B
                  [Q'(s)-Q'(x)]/[(s-x)r(s)]ds
        =r(x)/(πsqrt(x)) ∫_A^B
                  ds/[sqrt(s)(sqrt(s)+sqrt(x))r(s)].       (E5)

The divided difference is filled in continuously at s=x. The second
formula proves ρ>0 inside S. It is bounded and vanishes as a square root
at either endpoint, because A>0 and the remaining integral has a positive
smooth factor. Both G and the Cauchy transform of ρ are bounded at the
endpoints and have the same jump; their difference extends across S and
vanishes at infinity. Hence

    G(z)=∫_A^B ρ(s)/(z-s)ds,   ∫_A^B ρ(s)ds=γ.     (E6)

These statements can also be checked using
∫_A^B ds/[(z-s)r(s)]=π/R(z) in (E4); this identity fixes the branch sign.

Define the continuous logarithmic potential

    U(z)=∫_A^B log|z-s| ρ(s)ds,
    H(x)=Q(x)-2U(x),   x>=0.

The boundary sum above implies H'=0 on (A,B), so H equals a constant
ℓ on S. For real x outside S with x>0, (E4) and the arcsine identity give

    H'(x)=R(x)/π ∫_A^B
                  [Q'(x)-Q'(s)]/[(x-s)r(s)]ds.     (E7)

Q''(x)=πx^(-3/2)>0. Thus the integral in (E7) is positive. Since R(x)<0
for 0<x<A and R(x)>0 for x>B, H decreases toward S from the left and
increases to its right. By continuity at 0,

    H=ℓ on S,   H>ℓ on [0,∞) outside S.            (E8)

In particular, for every fixed ε∈(0,A), the minimum of H-ℓ on
[0,A-ε] is a positive number δ. These are the variational inequalities
needed below. No theorem identifying the extreme zeros has been assumed.

## 3. A polynomial bound proved by the maximum principle

Let q be any nonzero polynomial with deg q<aγ and put

    M=max_{x∈S} |q(x)| exp(-aQ(x)/2)>0.

The function log|q(z)|-aU(z) is subharmonic outside S. Its boundary values
are at most log M+aℓ/2 by (E8), and it tends to -∞ at infinity since
deg q<aγ. The maximum principle therefore gives, on all of C,

    |q(z)| <= M exp(a[U(z)+ℓ/2]).                  (E9)

On S this follows from the definition of M; continuity extends the exterior
bound to the endpoints. For real x>=0, squaring (E9) yields

    |q(x)|² exp(-aQ(x))
       <= M² exp(-a[H(x)-ℓ]).                     (E10)

This is a weighted Bernstein–Walsh argument, with its normalization and
strict degree condition explicit.

## 4. The actual Bessel weight: numerator and denominator

After t=ax, the actual measure has density

    w_a(x)=a exp(-2πax)V_a(ax),   x>=0.

The bounds already proved in PROOF.md give

    0<=w_a(x)<=2a exp(-aQ(x))  for all x>=0,
    w_a(x)>=c_γ sqrt(a) exp(-aQ(x))  for x∈S,      (E11)

for all sufficiently large a. The second bound uses only the fixed compact
interval S inside (0,∞); its constants are independent of q and its degree.
No Bessel asymptotic is used at the hard endpoint x=0 or at infinity.

By (E10)-(E11),

    ∫_0^(A-ε) |q(x)|² w_a(x)dx
       <= C_γ a M² exp(-aδ).                      (E12)

We also need a lower bound on the full norm uniform in q. Since ρ is
bounded and compactly supported, U is uniformly Hölder continuous with
exponent 1/2 near S:

    |U(z)-U(x)|<=C_γ |z-x|^(1/2),  x∈S.           (E13)

For example, split its logarithmic integral into |s-x|<=2d and its
complement, where d=|z-x|. The first integral is O(d(1+|log d|)); on
the complement the logarithmic difference is O(d/|s-x|), giving the
same bound after integration. This is O(sqrt(d)), uniformly in x and z
near S, including real z where the logarithmic singularity is integrable.

Choose x_0∈S attaining M and set h=a^(-2). Equations (E9), (E13) and
U(x_0)+ℓ/2=Q(x_0)/2 bound |q(z)| on |z-x_0|<=h by
C_γ M exp(aQ(x_0)/2). Cauchy's derivative estimate then bounds |q'|
on the disk of radius h/2 by C_γ a² M exp(aQ(x_0)/2). Consequently a
one-sided interval J_0⊂S next to x_0, of length c_γ a^(-2), satisfies

    |q(x)| >= (1/2) M exp(aQ(x_0)/2),   x∈J_0.

There is always such a direction inside S once a is large. Since Q has
bounded derivative on S, its exponential changes by at most a fixed factor
on J_0. The lower bound in (E11) now gives

    ∫_0^∞ |q(x)|² w_a(x)dx >= c_γ a^(-3/2) M².    (E14)

All constants in (E12)-(E14) are independent of q. Therefore the fraction
of its squared norm below A-ε is at most

    C_(γ,ε) a^(5/2) exp(-aδ) → 0.                 (E15)

This proves uniform exclusion of mass below the candidate endpoint for the
actual measure. Positivity and finiteness of all polynomial moments handle
the remaining unbounded part of the integral; no upper-tail approximation
is required for this lower bound.

## 5. From the norm bound to the smallest node and the certificate

Let x_{1,K}(a) denote the smallest K-point Gauss quadrature node for
exp(-2πt)V_a(t)dt in the original t variable. Its Rayleigh formula,
proved in FINITE-ORDER-BOUND.md, becomes after scaling

    x_{1,K}(a)/a = min_{q≠0, deg q<=K-1}
                    ∫x|q(x)|²w_a(x)dx / ∫|q(x)|²w_a(x)dx.

Suppose K/a→κ<∞ and choose any fixed γ>κ. For large a all polynomials
in this minimum have degree <aγ. Since x>=0, (E15) bounds their quotients
below by (A(γ)-ε)(1-o(1)), with the error uniform over q. Thus

    liminf x_{1,K}(a)/a >= A(γ).

Let γ decrease to κ, using the continuity of A, including A(0)=1.
Every strictly feasible certificate has T>x_{1,K}(a), so
D_K(c)>=a+x_{1,K}(a). Dividing by c=12a+1 proves (E1).

For each b∈(0,1), let κ_b be the unique value with A(κ_b)=b. Any sequence
of feasible certificates with T<=ba must have liminf K/a>=κ_b: otherwise
a bounded convergent subsequence of K/a would contradict the preceding
node bound. This remains a necessary order cost, not sufficient order.

## Scope, sources and requested review

This argument proves the lower limit. The subsequent
[quadrature endpoint note](QUADRATURE-ENDPOINT.md) supplies a matching upper
Rayleigh bound and proves x_{1,K}(a)/a→A(κ), with equality for the relaxed
polynomial threshold. Neither argument constructs odd-Laguerre certificates
attaining that bound. Equality in the original derivative class and the
unrestricted optimum remain separate questions. No CFT spectrum or Chowla
correlation estimate follows.

The endpoint normalization was compared with equation (4) in
[Deift et al., Uniform Asymptotics for Orthogonal Polynomials, ICM1998](https://ems.press/content/book-chapter-files/27262?nt=1).
Their displayed whole-line asymptotic theorem is not used. The classical
weighted Bernstein–Walsh method is also stated in the proof of Lemma 5.2 of
[Beckermann–Golub–Labahn, On the numerical condition of a generalized Hankel eigenvalue problem](https://pro.univ-lille.fr/fileadmin/user_upload/pages_pros/bernhard_beckermann/abs/pbgola.pdf),
citing Saff–Totik; (E9) is proved directly here. The Cauchy boundary formula,
maximum principle and Cauchy derivative estimate are standard complex
analysis. Original bootstrap and quadrature source credits remain in README.md.
No exhaustive literature or priority claim is made.

Brooklyn supplied the broad research direction. /root in external session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a derived this extension. No subagent
contributed. Author checking covered the branch/jump signs, density mass,
elliptic normalization, variational inequalities, strict degree margin,
uniform norm lower bound, actual weight bounds and limit order. No independent
preparation review, lab assessment, formal compilation or numerical experiment
was performed. Please independently check these steps, especially (E4)-(E8)
and the coefficient-uniform denominator estimate (E14).
