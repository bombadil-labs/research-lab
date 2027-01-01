# Certified fourth moments and a sharper omitted-energy bound

December 10, 2026. External contributor calculation for the same four-site R8
model, beta=1, J=5, kappa=7/10, normalized observable and exact seven-torus
projection as [RESULTS.md](RESULTS.md). Awaiting independent lab assessment.

The full local residual after Hermite degree three has, at each of the four
sites, fourth moment in

    [1.34893525177413362, 1.34893525177413414] x 10^-36.

The interval endpoints are rounded outward. The exact rational-endpoint
receipt is [barker-certified-l4-residual.json](barker-certified-l4-residual.json).
Writing e=g-g_3 and delta_D^2=-<e,Kbar e>, the new bound is

    delta_D^2 < 9.908 x 10^-26,
    delta_D^2 < 1.391428 alpha^3.

The two displayed upper bounds are established separately by interval arithmetic;
the rounded absolute ceiling need not itself be below the rounded relative one.
Compared with the earlier universal ceiling 8 kappa eta2, using the SAME certified
eta2 for ||e||_2^2, the new certified ceiling is more than eight million times
smaller. This compares upper bounds, not actual energies. It does not compute
m3, prove positive mass below alpha/2, or improve the published Cantelli bound.

## 1. Local residual and exact finite polynomial

Use the local Gaussian coordinates of
[barker-cubic-coefficients.md](barker-cubic-coefficients.md). They give

    h_n=r(t)(a Z_0+i b dot Z),
    t=sum_i tau_i Z_i^2,  Z_0 independent of Z~N(0,I4),
    a^2=1/6,
    r(t)=kappa sum_(d=-4..4) pi_d/(1+exp(5d+t)).

The exact frame probabilities are those of [FRAME-MARGINAL.md](../FRAME-MARGINAL.md).
The taus, ordered (A+,A-,B+,B-), equal
(nu +/- sqrt(nu^2+4nu))/4 for nu=86/1593 and2/43; all have modulus<1/6.
For each site, b=-sqrt(2) H^T ell using the exact conditional square root H
and ell=(sqrt(3)V_(site vector coordinates,0),0,0) from the cited coefficient
derivation. The implementation reconstructs all four sites separately.

Let M0=E r, Mi=E[r Z_i^2], Mij=E[r Z_i^2 Z_j^2]. With probabilists' Hermites,
the full degree<=3 projection of h_n is a Z_0 A(Z)+i B(Z), where

    A=M0+sum_i (Mi-M0)(Z_i^2-1)/2,
    B=sum_i b_i [Mi Z_i+(Mii-3Mi)(Z_i^3-3Z_i)/6
                   +sum_(j!=i)(Mij-Mi) Z_i(Z_j^2-1)/2].

These factorials are the Hermite squared norms. Put U=r-A, V=r(b dot Z)-B,
and R_n=(I-P_3)h_n. Integrating Z_0 exactly gives

    E|R_n|^4=E[3a^4 U^4+2a^2 U^2 V^2+V^4].                (1)

Expanding (1) needs only E[r^k Z^alpha], k<=4, |alpha|<=12. Coordinatewise odd
monomials vanish. For k=0 the moments are exact Gaussian integers; for k>0
the rate is the actual nine-channel expression, not a paired-rate approximation.
All A/B coefficients retain their existing certified interval uncertainty.

## 2. Partial fractions and the Mellin calculation

Write A_i=exp(5i). Near the pole w=1+A_i exp(t), decompose
r=kappa pi_i/w+R_i(w). The analytic Taylor coefficients are

    [w^n]R_i(w)=kappa sum_(j!=i) pi_j (-rho_ji)^n/(1-rho_ji)^(n+1),
    rho_ji=A_j/A_i.

The coefficient of w^-ell in r^k is exactly

    C_(i,ell)=sum_(m=ell..k) binom(k,m)(kappa pi_i)^m
                                  [w^(m-ell)]R_i(w)^(k-m).              (2)

Only Taylor degrees<=3 are needed. Subtracting all principal parts leaves a
polynomial in exp(t), which vanishes at infinity. This proves the identity.
The code also checks whole numerator-polynomial identities after clearing
denominators with exact rational control parameters, for each k=1,2,3,4.

Negative shifts are reflected using L(t-a)^j=(1-L(a-t))^j, where
L(x)=(1+exp x)^-1. The constant and every signed binomial term are retained.
For c=1/2 the Mellin formula, derived in
[barker-local-integral-certification.md](barker-local-integral-certification.md), is

    E[Z^alpha L(a+t)^j]
      =(1/2) integral_R exp(-(c+is)a) Q_j(c+is)
                         F_alpha(c+is)/sin(pi(c+is)) ds,
    Q_j(z)=prod_(ell=1..j-1)(ell-z)/(j-1)!,
    F_alpha(z)=E[Z^alpha exp(-zt)].                         (3)

Reflected shifts have a>=0; L(a-t) uses -tau in F. Factorwise principal square
roots select the analytic Gaussian branch with positive real denominators.

## 3. Explicit error budget, chosen before integration

For g_alpha=prod_i(alpha_i-1)!! and |b|<3, the diagonal Gaussian transform gives

    |F_alpha(b+is)| <= g_alpha(1-|b|/3)^(-2-|alpha|/2).

For even |alpha|<=12, g_alpha<=11!!=10395. Thus uniform bounds at b=1/2 and3/4
are M_half=10395(6/5)^8 and M_disc=10395(4/3)^8.

There is a uniform bound144 on the absolute reflected partial-fraction mass.
To verify it, put q=exp(-5), L=(1-q)^-4<1.03. Distinct pole ratios obey
rho^n/|1-rho|^(n+1)<=L for n<=3. Equation (2), composition counting, and
sum_i pi_i^m<=1 imply

    sum_(i,ell)|C_(i,ell)|
      <=kappa^k sum_(m=1..k) binom(k,m)L^(k-m)binom(k-1,m-1)<9.

Reflection multiplies absolute coefficient mass by at most2^4=16, including
the constant. No cancellation between partial fractions is used to pay errors.

For S>=40, both tails of (3), including its1/2 prefactor, are bounded by

    E_tail <=144*(3 M_half/6) exp(-pi S)
       *[(S+4)^3/pi+3(S+4)^2/pi^2+6(S+4)/pi^3+6/pi^4].

On complex s-discs of radius eta=1/4 around [-S,S], the sine denominator has
modulus>=sin(pi/4) and a valid common integrand modulus is

    M_f=M_disc*(S+6)^3/[12 sin(pi/4)].

Cauchy's derivative estimate and the Gauss-Legendre remainder yield, for
panels of width h<=eta and order n,

    E_GL <=144*2S*M_f*(h/eta)^(2n)/[(2n+1)binom(2n,n)^2].

The frozen choices are256-bit Arb, S=44, h=1/4, n=52:352 panels and18,304
nodes. The displayed uniform bounds give E_tail<1.073e-49 and E_GL<7.367e-50,
so their sum is below1.809e-49. The actual code uses tighter per-request
absolute coefficients and Gaussian moments in these same formulas.

These analytic bounds are checked before quadrature. Rounding of nodes,
weights, coefficients, exponentials, roots, and accumulation is enclosed by
Arb/Acb. A final finite/positive/radius gate requires each moment radius<1e-45.
The old S20/order24 protocol is not used for these higher-degree integrals.
Agreement between numerical orders is not an error estimate.

The formal polynomial in (1) has coefficient-l1 norm<481: the bounds
||A||coeff1<=5kappa, ||B||coeff1<=6kappa||b||1 and ||b||1<=sqrt(2/3) give

    (1/12)(1+5kappa)^4
      +(2/9)(1+5kappa)^2(1+6kappa)^2+(4/9)(1+6kappa)^4 <481.

Thus a radius1e-45 per exact input moment would contribute<5e-43 per local
fourth moment. The actual contraction also propagates A/B interval uncertainty;
its final rational-endpoint radius, rather than this coarse budget alone,
certifies the much tighter reported result. Shared uncertainties are never
replaced by independent errors or by midpoint coefficients.

## 4. From local fourth moments to omitted Dirichlet energy

The Gaussian-preserving seven-torus character projection is an L4 contraction
and commutes with homogeneous Gaussian chaos. Hence

    e=g-g_3=E_T sum_n R_n,
    ||e||4 <=sum_n ||R_n||4.

Write K4=(sum_n ||R_n||4)^2, so K4 is an upper bound for ||e||4^2.
This is an unweighted projection assertion; no rate is commuted through E_T.
For each local flip S_n, detailed balance makes r_n dmu invariant. Therefore

    delta_D^2=(1/2)sum_n E[r_n |e o S_n-e|^2]
       <=2 sum_n E[r_n |e|^2].                            (4)

The unweighted flip pullback is not assumed Gaussian-measure preserving.
All four sites have the same rate law. For p>=2, Holder and interpolation
between the known L2 and L4 norms give

    delta_D^2 <=8 (E r^p)^(1/p) eta2^((p-2)/p) K4^(2/p),  (5)

where eta2 is the existing certified upper bound for ||e||2^2. Indeed
q_p=2p/(p-1) satisfies1/q_p=(1-2/p)/2+(2/p)/4. The implementation uses
p=2,3,4, already included among the integrated moments. The resulting
upper ceilings divided by alpha^3 are respectively below

    15.030799, 3.061418, 1.391428.

In particular p=4 gives8(E r^4)^(1/4)sqrt(eta2 K4). Every input is nonnegative;
the positive logarithm/exponential evaluation retains its Arb enclosure and
takes an outward upper endpoint. A separate exact-endpoint check verifies
bound^p >=8^p (E r^p)_upper eta2^(p-2) K4^2.

For comparison the code also retains the valid but weaker rare-frame bound
8 kappa c_x[eta2+3K4], with c_x=pi0+sum_(d<0)pi_d. It follows from
r(t)<=kappa c_x(1+exp(-t)) and E exp(-2t)<=9. The coefficient3 is sqrt(9),
and8 is twice the four-site count.

## 5. Reproduction, attribution, and limitation

With the existing pinned python-flint0.9.0 environment and saved coefficient
and energy receipts, run

```text
python barker_certified_l4_moments.py
python barker_certified_l4_residual.py
```

The first command checks the generalized rate engine on powers0..4. The second
performs the full456 requested moments:210 exact k0 moments and126/70/35/15
for k1/2/3/4. It includes exact constant-rate residual-polynomial and
zero-quadratic logistic-reflection controls. Source/dependency hashes and
exact rational interval endpoints are persisted. Higher-accuracy k1/k2
moments through degree four were separately checked to lie inside all30
corresponding existing public rate/squared-rate certificates.

Brooklyn Rose Ludlow supplied the agenda and archive. The preserved R8 model
and original/transitive attribution remain as documented in RESULTS.md and
the source manifest. In session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a,
root derived/implemented the residual contraction and energy inequalities;
derivative_audit implemented the generalized partial fractions and moment
engine; continuation supplied analytic budgets and engine/interpolation QA;
codec_design_review checked the derivation, actual assembled artifacts,
exact endpoints, hashes and comparison. These are preparation contributors,
not independent lab reviewers. No formal proof-assistant build is claimed.

The remaining third-moment comparison is
|m3-m3_3|<=2sqrt(m3_3)delta_D+delta_D^2. An additive ceiling still of order
alpha^3 does not guarantee a small relative cubic-moment error. Retained
m3_3 is a separate integral; computing it alone cannot remove this ceiling.
Further projection control or additional retained chaos is needed before
this route supplies a precise third moment or positive low-damping mass.
Requested review is of (1)-(5), the explicit analytic budgets and their
implementation for the actual model. No canonical lab-state edit is proposed.
