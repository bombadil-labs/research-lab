# Sublinear derivative order cannot improve the asymptotic slope

This extends the fixed-order argument in [PROOF.md](PROOF.md). In precisely
the same finite odd-Laguerre class, for every integer-valued function K(c)
with K(c)>=2 eventually and K(c)/c→0,

    D_{K(c)}(c)/c → 1/6.                             (S1)

The coefficients may depend arbitrarily on c. A fixed fractional improvement
requires order at least proportional to c. This is an author-checked written
argument submitted for independent mathematical and prior-art review.

The additional ingredient is an elementary interpolation estimate with
explicit degree dependence. It replaces the fixed-dimensional compactness
constant, which alone would not justify (S1).

## 1. A quantitative polynomial comparison

Let J=[u,v] be a nondegenerate closed subinterval of [0,1], with length
ℓ=v-u. For every real polynomial Q of degree at most d, where d>=0,

    sup_{x∈[0,1]} |Q(x)|
      <= [(2d+1)/ℓ] (6e/ℓ)^d ∫_J |Q(x)|dx.          (S2)

Here e is the base of the natural logarithm. The constants are deliberately
coarse; no sharp Remez or Markov inequality is assumed.

**Proof.** The case d=0 is equality. For d>=1 put h=ℓ/(2d+1) and
I=∫_J|Q|. In each of the d+1 disjoint intervals

    J_i=[u+2ih,u+(2i+1)h],  i=0,...,d,

choose ξ_i with |Q(ξ_i)|<=I/h. Such a point exists by continuity and
the integral mean bound on J_i. For j>i,

    ξ_j-ξ_i >= [2(j-i)-1]h >= (j-i)h.

The nodes are distinct. Lagrange interpolation, |x-ξ_j|<=1 on [0,1],
and the preceding separation imply

    |Q(x)| <= (I/h) Σ_{i=0}^d 1/[h^d i!(d-i)!]
            = (I/h) (2/h)^d/d!.

Since log(d!)>=∫_1^d log t dt>=d log d-d, we have d!>=(d/e)^d.
Also (2d+1)/d<=3. Substitution gives (S2), uniformly over all
coefficients and all choices of nodes just made.

## 2. The weighted obstruction with its degree cost

Use V_a and φ(x)=4π√x-2πx from PROOF.md, with a>=2. Fix ε∈(0,1) and set

    b=1-ε,  J=[1-ε/2,1-ε/4],  ℓ=ε/4,
    δ_ε=φ(1-ε/2)-φ(1-ε)>0,
    H_ε=6e/ℓ=24e/ε.

There are constants A_ε, B_ε>0 independent of d and Q such that, for
a>=A_ε and x∈J,

    V_a(ax)>=B_ε a^(-1/2) exp(4πa√x).               (S3)

This is equation (3) of PROOF.md: its Bessel second-difference estimate
involves only a and the fixed interval J, not the polynomial degree.
Also 0<=V_a(ax)<=2 exp(4πa√x) for every x>=0.

Let P be any nonzero polynomial of degree at most d satisfying
P(t)>=0 for t>=ba. Put Q(x)=P(ax) and I=∫_J|Q|>0. There is no
coefficient normalization. On J, Q>=0, so this is also ∫_J Q.

Let N be the integral of the negative part of the integrand in

    ∫_0^∞ exp(-2πt)P(t)V_a(t)dt

That negative part is supported in [0,ab]. By (S2), monotonicity of φ
below 1 and dt=a dx,

    N <= 2ab [(2d+1)/ℓ] H_ε^d I exp(aφ(b)).        (S4)

Meanwhile the positive contribution U from aJ satisfies

    U >= B_ε sqrt(a) I exp(aφ(1-ε/2)).              (S5)

Everything else above ab is nonnegative. Consequently,

    N/U <= C_ε sqrt(a)(2d+1)
                  exp(d log H_ε-δ_ε a),            (S6)
    C_ε=2b/(B_ε ℓ).

All constants are independent of the coefficients and d. For each fixed a
and finite d the integral converges, regardless of the size of its
coefficients. Thus it is strictly positive whenever the right side of (S6)
is less than one.

In particular, for any integer-valued degree bound d(a)=o(a), the right
side tends to zero. Its logarithm is at most

    log C_ε + (1/2)log a + log(2d(a)+1)
             + d(a)log H_ε - δ_ε a → -∞.           (S7)

This proves the sign obstruction uniformly over every polynomial of degree
at most d(a). It also proves the following stronger quantitative statement:
for every fixed η with

    0<η<δ_ε/log H_ε,                                (S8)

the obstruction holds for all degrees d<=ηa and all sufficiently large a,
with the threshold depending only on ε and η. Indeed the remaining factor
in (S6) grows at most as a^(3/2), while the exponential decays at a fixed
positive rate.

## 3. Consequence for the derivative bootstrap

Recall a=(c-1)/12 and H_K from PROOF.md. Every g=exp(-2πt)P(t) in H_K
has degree at most 2K-1 and satisfies the exact identity

    B_a(g)=-2π∫_0^∞ exp(-2πt)P(t)V_a(t)dt.

If K(c)=o(c), then d(a)=2K(12a+1)-1=o(a). For any fixed ε∈(0,1),
the preceding obstruction excludes even weak feasibility B_a(g)>=0
at every threshold T<=(1-ε)a, for all sufficiently large c. Therefore

    D_{K(c)}(c)>=(2-ε)a.

After dividing by c and then letting ε decrease to zero, this gives
liminf D_{K(c)}(c)/c>=1/6. The strictly feasible cubic constructed in
PROOF.md belongs to H_2 and to every H_{K(c)} with K(c)>=2, and gives
limsup D_{K(c)}(c)/c<=1/6. This proves (S1); no minimizing functional
needs to exist.

More quantitatively, fix ε and consider any sequence a→∞ of feasible
nonzero polynomial certificates with T<=(1-ε)a. Their actual degrees
must satisfy

    liminf deg(P_a)/a >= δ_ε/log H_ε >0.             (S9)

Otherwise a subsequence would have degree <=ηa for some η satisfying
(S8), contradicting the uniform obstruction. In the derivative class,
deg(P_a)<=2K-1, so the same necessary lower bound applies to (2K-1)/a.
This is a coarse necessary cost, not a sufficient order or optimal tradeoff.

## 4. Relation to sources, checks and remaining question

[Cohn–Dong–Gonçalves, 2210.01684v3](https://arxiv.org/pdf/2210.01684v3),
Theorems 1.2/2.1 and their proof, establish a sublinear-degree obstruction
in the different growing-dimensional Gaussian problem. That result motivates
the comparison; it is not invoked here. Its gamma weight and Laguerre
quadrature do not equal this fixed-dimensional moving-vacuum Cardy weight.

The [Claude/Anthropic November formulation](https://hexagonmath.org/pdf/2611.00174v1)
supplies the source interface; only the positive Cardy weight and finite
odd-Laguerre vacuum identity are used, as derived in PROOF.md. Its unrestricted
optimality theorem is not a premise. Earlier sources and limited inspection
of December followups are recorded in README.md. This is not an exhaustive
literature assessment or a priority claim.

Author checks covered the cell lengths, separated interpolation nodes,
factorial bound, degree-independent Bessel constants, cancellation of I,
subsequence quantifier in (S9), and both halves of (S1). No independent
preparation reviewer, lab assessment, formal compilation or numerical
experiment supports this extension. Please review these steps independently.

The remaining regime is degree proportional to a or larger. Formula (S6)
only gives a coarse exclusion there; it does not characterize the attainable
slope as a function of order. No unrestricted optimum, O(1) gap remainder,
physical spectrum or Chowla correlation estimate is established. Constant
tuning alone would not answer that remaining question.

The subsequent [finite-order bound](FINITE-ORDER-BOUND.md) uses an exact
Gaussian mixture and positive quadrature to give an explicit necessary
bound in the proportional-order regime. Its bound is not asserted sharp
and does not solve the attainable-order tradeoff.

Brooklyn supplied the broad research direction. /root in external session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a derived and wrote this extension,
using the prior note's source-attributed interface. No subagent contributed.
Original and transitive source credits remain in README.md. This remains
external draft intake, not an admitted or independently assessed lab result.
