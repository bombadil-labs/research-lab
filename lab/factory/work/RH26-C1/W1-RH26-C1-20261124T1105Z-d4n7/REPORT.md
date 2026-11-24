# RH26-C1 — Four operators, one scale dictionary

Task RH26-C1; question rh26-analytic-observers; W1, attempt W1-claim-RH26-C1-20261124T1105Z-d4n7. Frozen packet f6ccff5b2f2a2df78c4cb2013bf4dbdc85a162ca, portfolio 171a333a0c62e38063e47d9e3e367877dcf2deca §5 C1, accepted authorization rev 96. Scope: exact arithmetic functions and distributions, not a new prime bound. Falsifier: a sign, normalization or exact control mismatch; explanatory value only if the operations are distinguished rather than equated.

## 1. Arithmetic algebra (known identities, written derivation)

For b a positive integer let T_b f(n)=1_{b|n} f(n/b), Lf(n)=log(n)f(n), and let * be Dirichlet convolution. Write e=delta_1 and 1 for the constant arithmetic function. T_b is convolution by delta_b. Thus T_a T_b=T_ab (including the zero cases) and L T_b-T_b L=log(b) T_b, by log(n)=log(b)+log(n/b) on b|n. In each divisor summand log(n)=log(d)+log(n/d), giving L(f*g)=(Lf)*g+f*(Lg). This is a derivation of the convolution algebra, not a finite difference on the sequence index.

The sum of mu over divisors equals (1-1)^k for k distinct prime factors, with empty product 1. Hence mu*1=e. Also sum_{d|n} Lambda(d)=sum_{p^a||n} a log p=log n. Therefore mu*log=Lambda. Divisor integration I:f→1*f has inverse J:f→mu*f; J is not L (e.g. L(e)=0 but J(e)=mu). Both commute with T_b as convolution maps. L and I instead obey [L,I]f=log*f. This gives a simple separating example, not a theta-lift identification.

## 2. Observation as a retarded Green operator

Let X>0 and R_X f=sum_{n≥1}f(n)(X/n-1)_+. All sums are locally finite; at X=n the weight is zero. Reindex n=bm to obtain R_X T_b f=R_{X/b}f. Define t=log X and K(t)=(exp t-1)1_{t>0}. With distributional derivative ∂, K'=exp(t)1_{t>0}, K''=exp(t)1_{t>0}+delta_0. Thus A=∂²-∂ satisfies AK=delta_0. If m_f=sum_n f(n)delta_{log n}, then H_f(t)=R_exp(t) f=(K*m_f)(t) and AH_f=m_f on the entire real line. This convolution is well-defined locally by support in [0,infinity). At each atom the continuous H has a slope jump exactly f(n), including n=1 at t=0. H is uniquely selected by zero past support, since the homogeneous solutions of A are c0+c1 exp(t). Arbitrary initial values instead add those terms. A finite list of samples or only one-sided inequalities does not determine the atom measure.

For Re s>1, a single atom has transform ∫_n^∞ (X/n-1)X^{-s-1}dX=n^{-s}(1/(s-1)-1/s)=n^{-s}/[s(s-1)]. For general f the sum-transform exchange additionally needs absolute Dirichlet convergence; for Lambda this holds for Re s>1. Under log coordinates this is the Laplace multiplier of K. For Lambda the Dirichlet series is -zeta'/zeta in that half-plane.

## 3. Centering, boundary and cutoff

S1 v2 (22 Nov) p5 (I.2), p30 (II.1) and S2 v1 (21 Nov) p8 (2.1)-(2.3) directly inspected: both use the unnormalized ramp X/n-1 and G(X)=R_X Lambda-X log X+cX, c=1+gamma. S1 explicitly gives the above Mellin multiplier and centered transform
F(s)=-(zeta'/zeta)/(s(s-1))-1/(s-1)^2+c/(s-1).
S2 p8 separately uses G(X)/X as the normalized first Riesz mean, not the same observation. Its twisted nonprincipal centering is proportional to X and hence homogeneous for A. On t>0, A(te^t)=e^t and A(e^t)=0, so A G(e^t)=m_Lambda-e^t there. If the subtractions are analytically extended to t<0, this distribution identity holds on R. If instead the centered function on t≥0 is extended by zero, then g=H_Lambda+1_{t≥0}e^t(c-t). For a smooth q, A(1_{t≥0}q)=1_{t≥0}Aq+q(0)delta'_0+(q'(0)-q(0))delta_0. Therefore Ag=m_Lambda-1_{t≥0}e^t+c delta'_0-delta_0. Lambda(1)=0; for general f with nonzero f(1) the original atom at zero stays in m_f. The choice at the single boundary point does not change the distribution. These terms must not be lost by assuming all centered signals have zero past and no boundary jump.

For P_N truncation by zero extension on infinite sequences, [P_N,T_b]f(n)=1_{b|n}(1_{n≤N}-1_{n/b≤N})f(n/b). For n≤N it is zero, and for N<n≤bN the exterior contribution is -T_b P_N f(n); outside it vanishes. On the finite space itself P_N is identity and both restricted compositions agree. This is a boundary bookkeeping effect, not evidence of an intrinsic interior commutator.

## 4. Frozen checks

Previously executed standard-library checks.py at ec595a155ce0e3ddb9c2cc5f412ded0eec704b53, checks.json at 8c60d5aa0497e31d6ac19b2cb5408b2739f99e3b, accepted checkpoint rev126 at a502f38b1a9e6f64a007ba9407715a4a02a12ac3. Receipt records 1,264,674 exact assertions, zero failures: mu identity, log integral and Mobius-log each 10,000; commutator 240,000; shift composition 960,000; Leibniz 30,000; Riesz shift 240; analytic log-slope jumps 48; cutoff 4,386. Script uses formal log-prime monomials and rational fractions. Both sides of the Riesz test share the same summation routine, with distinct index arguments; this is not an independent implementation or source proof. The slope tests use exact one-sided formula, not numerical differencing. Centered boundary and Mellin formulas above are written derivations, not machine-checked distributions. No additional experimental scope.

## 5. Explanatory diagram and limits

Arithmetic functions --T_b--> arithmetic functions; R maps each to log-scale signal; lower horizontal map is translation h(t)→h(t-log b). The square commutes exactly. Separately, R maps a log-scale atom measure to a continuous signal; A takes the signal back to the atoms, with retarded boundary conditions. The arithmetic inverse J of I=1* acts on sequences, whereas A acts on distributions. L is log-weight multiplication on sequences, which corresponds to minus differentiation of the Dirichlet series in an absolute convergence region. These are different operations on different spaces, despite the tempting common words evolve/derive/integrate.

Actual source role: S1 II.1 uses a centered Mellin transform and a one-sided window criterion; S2 §2 uses positive weighted combinations of twisted means. Our dictionary explains the particular smoothing operator and its normalization, not why the source bound holds or why sparse one-sided windows force zero-freeness. The latter needs the actual analytic argument; preserve C2 and C3. Prior art: ordinary Dirichlet convolution, Mellin transforms, causal Green functions and Riesz means (S1 II.1 explicitly already has the multiplier); no mathematical novelty claimed. Value is a compact reader's translation with explicit loss of information at sampling/inequality and boundary controls. No Lean compilation, new proof, automorphic equivalence, or generalization to Wet Math asserted.

Verdict: finite controls pass, exact identities proved within stated scope, explanatory dictionary only; stop C1 at frozen bound, request independent exact-commit review. Preserve distinct C2/C3.
