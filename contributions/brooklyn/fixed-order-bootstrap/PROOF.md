# Fixed-order modular-bootstrap certificates have asymptotic slope 1/6

Author-checked written argument; submitted for mathematical review.

For real a>=2 and t>=0 define

    V_a(t)=I_0(4π√(at))-2I_0(4π√((a-1)t))+I_0(4π√((a-2)t)),

where I_0 is the modified Bessel function. Write
L_j(z)=Σ_{k=0}^j binomial(j,k)(-z)^k/k! for the ordinary Laguerre polynomial.
All polynomials and functionals are real. Constants below may depend on d
and ε, never on the polynomial coefficients.

## Proposition 1: the weighted sign obstruction

Fix an integer d>=0 and ε in(0,1). There is A(d,ε) such that, for every real a>=A and every nonzero real polynomial P of degree at most d satisfying

    P(t)>=0 for t>=(1-ε)a,

one has

    ∫_0^∞ exp(-2πt) P(t) V_a(t)dt > 0.                 (1)

Crucially, the coefficients may depend arbitrarily on a; there is no uniform coefficient-size hypothesis. No Fourier eigenfunction condition is needed for this proposition. The integral converges because exponential decay in t dominates exp(O(√t)) times any polynomial at fixed a.

### 1. Positive weight and a uniform upper bound

For a>=2 the power series of I_0 gives

    V_a(t)=Σ_{k>=2}(4π²t)^k/(k!)²
                  [a^k-2(a-1)^k+(a-2)^k] >=0, t>=0.

Convexity of u^k on u>=0 proves each bracket is nonnegative. Also, from I_0(z)<=exp(z) for z>=0 (its angular integral),

    0<=V_a(ax)<=2exp(4πa√x), x>=0.                   (2)

The factor2 bounds the two positive terms; dropping the negative middle term is legitimate for this upper bound.

### 2. A uniform lower bound away from x=0

Let J be any fixed compact interval in(0,∞). The standard fixed-order modified Bessel asymptotic, [DLMF10.40.1](https://dlmf.nist.gov/10.40.E1), gives, uniformly for x in J and j=0,1,2,

    I_0(4π√((a-j)ax))
      = exp(4πa√x)/(sqrt(8π²a√x))
          [exp(-2πj√x)+O_J(1/a)].

Indeed, 4π√((a-j)ax)=4πa√x-2πj√x+O_J(1/a); all arguments grow proportionally to a. Therefore

    V_a(ax)=exp(4πa√x)/(sqrt(8π²a√x))
               [(1-exp(-2π√x))²+O_J(1/a)].

The bracket's leading term has a strictly positive minimum on J. There are C_J>0 and A_J such that

    V_a(ax)>=C_J a^(-1/2) exp(4πa√x)                 (3)

for all x in J and a>=A_J. This explicitly controls the cancellation in the second difference; positivity of a single Bessel term would not suffice.

### 3. Coefficient normalization cannot suppress a whole interval

Write P(ax)=Σ_{j=0}^d b_j x^j and divide by max_j|b_j|>0. Positive rescaling preserves every sign and (1), so assume max_j|b_j|=1 and denote the rescaled polynomial Q(x). On[0,1], |Q(x)|<=d+1.

For a fixed nondegenerate compact interval J, there exists m(d,J)>0 such that every such coefficient-normalized Q obeys

    ∫_J |Q(x)| dx >= m(d,J).                         (4)

Proof: the coefficient unit sphere in R^(d+1) is compact, and the integral is continuous there. If its minimum were zero, a nonzero polynomial would vanish everywhere on J, impossible. This argument is uniform over all a-dependent coefficients, including exponentially small coefficients and repeated roots.

### 4. Exponential separation wins over all bounded-degree choices

Set b=1-ε and J=[1-ε/2,1-ε/4]. All of J lies in(b,1), so Q>=0 there. Define

    φ(x)=4π√x-2πx.

It is strictly increasing on[0,1]. Thus

    δ := φ(1-ε/2)-φ(b)>0.

The only negative contribution to the integral can be from t in[0,ab]. By(2), normalization, and dt=a dx, its absolute value is at most

    2a(d+1)b exp(aφ(b)).                             (5)

On aJ, equations(3),(4) and Q>=0 give a positive contribution at least

    C_J m(d,J) sqrt(a) exp(aφ(1-ε/2)).                (6)

Everything else with t>=ab is nonnegative. The ratio of(5) to(6) is bounded by a constant depending only on d,ε times sqrt(a)exp(-δa), which tends to zero. Hence(6) exceeds(5) for all sufficiently large a. This proves(1).

## The finite-order interface, with its identity proved

Put a=(c-1)/12, with c the central charge in each chirality. For K>=1 let

    H_K = { exp(-2πt)P(t) : P ∈ span(L_1(4πt),L_3(4πt),...,L_(2K-1)(4πt)) }.

These are the derivative functionals in the
[source convention, §2.2](https://hexagonmath.org/pdf/2611.00174v1).
Define B_a(g)=g(-a)-2g(-a+1)+g(-a+2). A nonzero g in H_K is feasible
at T if g(t)>=0 for every t>=T and B_a(g)>0. Weak feasibility uses >=0
instead. Let D_K(c) be the infimum of a+T over feasible pairs, with
infimum of the empty set equal to +∞. This is a certificate optimum,
not the actual gap of an individual conformal field theory.

For all g in H_K and a>=2,

    B_a(g)=-2π ∫_0^∞ g(t)V_a(t)dt.                   (7)

We prove the identity directly. The I_0 power series gives

    ∫_0^∞ exp(-βt)I_0(2√(γt))dt = β^(-1)exp(γ/β), β>0, γ>=0.

Multiply the Laguerre generating function

    Σ_{j>=0}z^j L_j(u)=(1-z)^(-1)exp(-uz/(1-z))

by exp(-2πt), set u=4πt, and integrate against I_0(4π√(αt)). For complex
z in a small disk about0, the result is

    exp(2πα(1-z)/(1+z))/[2π(1+z)]
      = exp(2πα)/(2π) Σ_{j>=0}(-z)^j L_j(-4πα).

A common exp(-b t+O(√t)) majorant on a smaller disk, b>0, justifies
integration and coefficient extraction. Thus, for α>=0,

    ∫_0^∞ exp(-2πt)L_j(4πt)I_0(4π√(αt))dt
       = (-1)^j exp(2πα)L_j(-4πα)/(2π).

For odd j this equals -g_j(-α)/(2π). Take α=a,a-1,a-2 and the second
difference, then use linearity. This proves(7), including its sign.

## Corollary 2: every fixed order K>=2 has slope 1/6

For every fixed K>=2,

    lim_{c→∞} D_K(c)/c = 1/6.                        (8)

**Lower bound.** The polynomial degree in H_K is at most2K-1.
Proposition1 and(7) rule out even weak feasibility at T<=(1-ε)a,
uniformly over coefficients, for all sufficiently large a. Hence
D_K(c)>=(2-ε)a. Divide by c, use a/c→1/12, and let ε decrease to0.
This also covers an infimum not attained by a functional.

**Matching cubic.** Set r=exp(-2π) and

    u_j(a)=L_j(-4πa)-2r L_j(-4πa+4π)+r² L_j(-4πa+8π).

Direct polynomial expansion gives

    u_1(a)=(1-r)²(1+4πa)+8πr(1-r)>0,
    u_3(a)=(1-r)²(4πa)³/6+O(a²).

Choose κ(a)=u_3(a)/u_1(a)+1 and

    P_a(t)=-L_3(4πt)+κ(a)L_1(4πt),
    g_a(t)=exp(-2πt)P_a(t).

Then g_a is in H_2 and hence H_K, and

    B_a(g_a)=exp(2πa)[-u_3+κu_1]=exp(2πa)u_1>0.

Since κ(a)=(4πa)²/6+O(a), coefficient by coefficient

    a^(-3)P_a(ax) → (4π)³(x³-x)/6.                  (9)

The limiting roots -1,0,1 are distinct. Take small disjoint intervals
around them. The limiting polynomial has opposite signs at each pair
of endpoints, and coefficient convergence preserves those signs for
large a. Each rescaled cubic has one real root in each interval and
can have no additional roots. Its leading coefficient is positive.
Let R_a be the largest root of P_a in the original t variable.
Then R_a/a→1, with P_a>=0 on
[R_a,∞). Thus(g_a,R_a) is strictly feasible and
D_K(c)<=a+R_a=(2+o(1))a, proving the upper bound in(8).

At K=1 the only eventually nonnegative orientation is a positive
multiple of(4πt-1)exp(-2πt), with negative vacuum value because u_1>0.
Its feasible set is empty for a>=2, so K=1 is properly excluded.

## Scope and validation

In this note, order K is fixed before c→∞. Coefficients may vary arbitrarily with c;
no expansion of an optimizing polynomial is assumed. Integrated mass
handles weak vacuum equality and multiple roots. No estimate uniform
in K is supplied: m(d,J) can deteriorate with degree. We prove neither
the growing-order optimum nor an O(1) remainder for D_K(c). The separate
[sublinear extension](SUBLINEAR-ORDER.md) replaces compactness with an explicit
degree bound and covers K(c)=o(c). No CFT
saturating the bound is constructed; spin, integral degeneracies,
charged-hole physics and Chowla correlations are separate questions.

Inputs are the classical I_0 asymptotic, positive power series,
polynomial norm compactness and the displayed generating functions.
No numerical optimization or extrapolation supports the quantifiers.
Root checked the cancellation, normalization, signs, vacuum identity,
cubic orientation and limit order. This is author checking only.
Please independently assess these steps and the prior art in
[README.md](README.md).
