# The elliptic endpoint is attained in the quadrature relaxation

Use a=(c-1)/12, dμ_a(t)=exp(-2πt)V_a(t)dt, and the smallest K-point
Gauss node x_{1,K}(a) from FINITE-ORDER-BOUND.md. Let A(κ) be the elliptic
function defined in ELLIPTIC-ORDER-BOUND.md. This written argument proves,
for K>=2 and every sequence a→∞ with K/a→κ∈[0,∞),

    x_{1,K}(a)/a → A(κ).                            (N1)

The previous note proves the lower limit. Here we construct polynomials
giving the matching upper Rayleigh bound for the actual Bessel measure.
The result is author-checked and submitted for independent review.

This also determines the asymptotic optimum when the odd-Laguerre
restriction is removed. It does not show that the original derivative
certificates attain this endpoint. That restriction is the remaining gap
between this relaxation and the bootstrap optimization problem.

## 1. Quantile polynomials approximate the comparison potential

Fix γ>0. Take the positive comparison density ρ of mass γ on S=[A,B]
constructed in ELLIPTIC-ORDER-BOUND.md, with A=A(γ)>0. Write

    dν(s)=ρ(s)ds/γ=f(s)ds,
    U(x)=∫_A^B log|x-s|ρ(s)ds,
    H(x)=Q(x)-2U(x),   Q(x)=2πx-4πsqrt(x).

Here ν is a probability measure with bounded density, and the preceding
note proves H=ℓ on S and H>=ℓ on [0,∞). U is continuous on the real line.

For an integer n>=1 partition S into consecutive intervals I_j of ν-mass
1/n, and choose z_j to be the midpoint in probability of I_j. The density
is positive inside S, so the quantiles exist uniquely. Define

    p_n(x)=∏_{j=1}^n(x-z_j).

We need an upper estimate even near these zeros, where two-sided uniform
logarithmic approximation is impossible. Put

    L_δ(x,s)=log(max(|x-s|,δ)),   δ>0.

As a function of s, L_δ is Lipschitz with constant 1/δ. Therefore

    |n^(-1)Σ_j L_δ(x,z_j)-∫L_δ(x,s)dν(s)|
        <= (B-A)/(nδ).                             (N2)

Indeed each interval contributes at most its length divided by nδ, and
their lengths sum to B-A. Also, uniformly for real x,

    0<=∫[L_δ(x,s)-log|x-s|]dν(s)
        <=2||f||_∞ δ.                              (N3)

To check (N3), integrate log(δ/|x-s|) over |x-s|<δ and bound the density.
Consequently, with δ=n^(-1/2),

    n^(-1)log|p_n(x)| <= U(x)/γ+O(n^(-1/2)).       (N4)

At a zero the left side is -∞, so the estimate remains valid. The error
constant in (N4) is uniform for all real x. On any fixed compact interval
J disjoint from S, log|x-s| itself is uniformly Lipschitz in s. Repeating
(N2) without truncation gives the two-sided estimate

    n^(-1)log|p_n(x)| = U(x)/γ+O_J(1/n), x∈J.     (N5)

If n=floor(aγ), equations (N4)-(N5) imply, respectively,

    a^(-1)log|p_n(x)| <= U(x)+o(1)
        uniformly on each fixed compact real interval,
    a^(-1)log|p_n(x)| = U(x)+O_J(1/a), x∈J.       (N6)

Boundedness of U on each such compact set controls the floor error.

## 2. A small degree reserve selects the left endpoint

Suppose κ>0 and fix 0<γ<κ. Choose 0<η<=1 with γ+η<κ.
Set n=floor(aγ), m=floor(aη). We will use

    q_a(x)=p_n(x)(1-x/C)^m,                        (N7)

where C is a fixed large constant. Its degree n+m is at most K-1 for all
sufficiently large a, by the strict reserve γ+η<κ.

Choose C>4(B+1), large enough that, for all x>=C/2,

    Q(x)-2γ log(x+B)-2log(1+x) >= ℓ+3+x.          (N8)

Such C exists: after subtracting x, the left side tends to +∞ linearly
with leading coefficient 2π-1. This condition controls the unbounded tail
directly; no compact approximation is extrapolated to infinity.

For 0<=x<C, define

    Φ(x)=-H(x)+2η log(1-x/C),
    F_A=Φ(A)=-ℓ+2η log(1-A/C)>-ℓ-1.              (N9)

The last inequality follows from A/C<1/4 and η<=1.
Fix ε∈(0,1) and set b=A+ε<C/2. On [b,C/2], H>=ℓ and the logarithm
decreases strictly, so

    Φ(x)<=F_A-d,
    d=2η log[(1-A/C)/(1-b/C)]>0.                  (N10)

After scaling t=ax the actual density is
w_a(x)=a exp(-2πax)V_a(ax). PROOF.md establishes

    w_a(x)<=2a exp(-aQ(x)), x>=0,
    w_a(x)>=c_J sqrt(a) exp(-aQ(x)), x∈J,         (N11)

for every fixed compact J⊂(0,∞) and all sufficiently large a.
Combining (N6)-(N7), (N10) and the upper bound in (N11) gives

    ∫_b^(C/2) x|q_a(x)|²w_a(x)dx
        <=C_1 a exp(a[F_A-d+o(1)]).              (N12)

The error is uniform on this compact interval. In particular the floor in
m causes only O(1/a) error after dividing the logarithm by a, since
1-x/C lies between 1/2 and 1 there.

## 3. A fixed left interval supplies the denominator

Let h=min(d,1)/4. Continuity of Φ at A and A>0 allow a fixed nondegenerate
compact interval J⊂(0,A) on which

    Φ(x)>=F_A-h.

All roots z_j lie in [A,B], so (N5)-(N6) apply uniformly on J. The floor
in m again contributes O(1/a). The lower bound in (N11) therefore gives,
for all sufficiently large a,

    ∫_0^∞ |q_a(x)|²w_a(x)dx
        >=c_1 sqrt(a) exp(a[F_A-2h]).              (N13)

The fixed length of J is absorbed in c_1. This estimate uses a region
strictly below A, avoiding any need for a lower bound through the dense
zeros of p_n on S. The interval may depend on γ,η,ε, but not on a.

## 4. Tail control and the upper Rayleigh limit

For x>=C/2, all z_j belong to [A,B], hence

    |p_n(x)|<=(x+B)^n,
    |1-x/C|^m<=(1+x/C)^m.

Both upper-bound bases exceed 1. Using n<=aγ, m<=aη<=a, C>1,
(N8) and (N11) consequently gives

    |q_a(x)|²w_a(x)<=2a exp(-a[ℓ+3+x]), x>=C/2. (N14)

The integral of x times this expression is explicit and exponentially
smaller than (N13): F_A>-ℓ-1 and 2h<=1/2. On the bounded interval,
(N12)/(N13) tends to zero as well because 2h<=d/2. Thus

    ∫_b^∞ x|q_a(x)|²w_a(x)dx
        / ∫_0^∞ |q_a(x)|²w_a(x)dx → 0.           (N15)

The part below b contributes at most b to the full Rayleigh quotient.
Since q_a has degree at most K-1, the exact Rayleigh characterization gives

    limsup x_{1,K}(a)/a <= A(γ)+ε.

First send ε down to zero at fixed γ,η, and then γ up to κ. A is continuous,
so the upper bound tends to A(κ). Together with the lower bound of
ELLIPTIC-ORDER-BOUND.md, this proves (N1) for κ>0.

For κ=0, use the constant polynomial in the Rayleigh formula. The exact
Gaussian mixture in FINITE-ORDER-BOUND.md has component mean
E[T_u]=u+3/(2π), with u∈[a-2,a]. Hence

    x_{1,K}(a)/a <= (∫t dμ_a)/(a∫dμ_a)
                    <=1+3/(2πa).

The preceding lower bound tends to A(0)=1, proving (N1) also at κ=0.

## 5. What is sharp, and what is still missing

Remove the odd-Laguerre restriction and allow any real nonzero polynomial
P of degree at most 2K-1 with P>=0 on [T,∞) and ∫P dμ_a<0. Let
the infimum of such thresholds be R_K(a). Positive quadrature already
proves R_K(a)>=x_{1,K}(a). For the reverse inequality, let ell_1 be the
cardinal polynomial at the smallest Gauss node: ell_1(x_j)=1 for j=1
and zero otherwise. For every T>x_{1,K}(a), choose

    P_T(t)=(t-T)ell_1(t)².

Its degree is 2K-1, it is nonnegative for t>=T, and quadrature gives

    ∫P_T dμ_a = w_1[x_{1,K}(a)-T]<0.

Therefore R_K(a)=x_{1,K}(a), as an infimum, at every finite a>=2 and K>=2.
This relaxation has asymptotic gap ratio

    [a+R_K(a)]/(12a+1) → [1+A(κ)]/12.             (N16)

No assertion is made that P_T belongs to the odd-Laguerre span. Thus (N16)
does not turn the lower bound for the original D_K(c) into an equality.
The remaining question is whether an admissible construction can match this
relaxation or whether that subspace imposes a further obstruction.

## Sources, attribution and requested review

Quantile approximation and potential-theoretic polynomial localization are
classical techniques. For context, [Saff, arXiv:1010.3760v1, §6](https://arxiv.org/pdf/1010.3760v1)
describes weighted equilibrium measures and weighted polynomial peaking on
their support. This note proves its required discretization and localization
estimates directly, rather than invoking a general extreme-zero theorem.
The source formulation, elliptic measure and previous bound retain their
credits in README.md and ELLIPTIC-ORDER-BOUND.md. No priority or exhaustive
literature claim is made.

Brooklyn supplied the broad research direction; /root in external session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a derived and wrote this extension.
No subagent contributed. Author checking covered quantile errors near zeros,
floors and degree reserve, the lower interval, unbounded first-moment tail,
sequential limits, κ=0 and the relaxed certificate. No independent preparation
review, formal compilation, numerical experiment or lab assessment occurred.
Please independently check (N2)-(N6), (N12)-(N15), and the distinction between
the polynomial relaxation and the odd-Laguerre certificate space.
