# Single-sign amplification: exact arithmetic routing and the remaining estimate

Written contributor deduction, December 10, 2026; awaiting lab assessment.
The signed channel result does have the required sign at the arithmetic
amplification stage of Pouly's Question B.2. The fixed progression restriction,
arbitrary separate rough-part readers and a scale-dependent multiplicative
twist do not obstruct that step. We give the precise conditional transfer
below. The signed arithmetic cut-norm estimate remains an explicit premise;
this note does not claim that Question B.2 or higher-order Chowla is proved.

**Subsequent deduction, December 10:** [SIGNED-ARITHMETIC-KERNEL.md](SIGNED-ARITHMETIC-KERNEL.md)
supplies (Klambda) under its explicitly adopted unsigned arithmetic and
moment inputs, and combines it with this interface to deduce the qualitative
Question B.2 conditionally. The original premise and source boundaries below
are retained. The higher-order Chowla transfer remains unproved.

## Target, sources and adopted unsigned inputs

For y>1 define R_y(n)=product_(p>y) p^v_p(n). Fix an integer b0>=1 and
i,j in{0,1} with i+j=1. Let y1(X),y2(X) tend to infinity at arbitrary rates.
The target is

    sup_(|G|,|H|<=1, chi unitary completely multiplicative)
    | X^-1 sum_(X<n<=2X, b0|n)
        lambda(n)^i lambda(n+1)^j chi(n) conjugate(chi(n+1))
        G(R_y1(n)) H(R_y2(n+1)) | -> 0.                    (1)

This is [Pouly, 2611.01204v1](https://hexagonmath.org/pdf/2611.01204v1),
Question B.2, with its rough-part definition from Section3.2. It is a
qualitative full-dyad assertion, not a relative estimate for a sparse window.

We use the weights and parameters of OpenAI, *The joint Dickman law for
consecutive integers*, at commit3344da59991ed94f9ba711217b29c1d760badfa6,
[build/sections](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections).
In particular T=floor(B^(.32)), P0=B^1000, and coefficient primes lie in
(P0,exp(4B)]. Write A,K for its nonnegative truncated coefficient/quotient
weights, and rho0,psi for its fixed nonnegative smooth size cutoffs. Cstar
is the fixed regularity cutoff parameter. All X-limits precede B-limits.

Adopt the following UNSIGNED source estimates, with their original weights
and parameter restrictions. Their complete proofs are not re-audited here:

- The finite-residue divisor weight

      D_B(w)=B^-1 sum_(a|w,c|w+1) A(a)K(w/a)A(c)K((w+1)/c)
                    rho0(log c/B) psi(a/(Tc))

  has mean at least d0>0 independent of sufficiently large fixed Cstar,
  bounded mean above, and L2 norm O_(Cstar)(1). It depends only on residues
  at primes exceeding P0. These are amplification equations(11)-(13).
- The Cauchy outer mass V_(B,X) has limsup_X V_(B,X)<=C4 B/T,
  with C4 independent of Cstar. The diagonal energy is o(BT) in iterated
  upper limit for labels bounded by one and unit coefficient phases. These
  are the outer-mass and truncated-diagonal bounds in the proof of
  amplification equation(15); the latter uses its total-count cutoff.
- The unsigned graph kernel has Haar mean O(Sigma(h)/T), with bounded
  ordinary averages of Sigma and constants independent of Cstar. Thus
  discarding |h|<delta T and block endpoints costs O(delta+1/C6).
  This is graph equation(18) and the passage to equation(19).

Exact source blobs: labels.tex e177dab663abc5e315a74488de49256114dfa7e3;
amplification.tex 55a75a61500a379015f1cb40baf76ad26377132b;
graph.tex 3fc64698f1ac27dda89aeea8ecde6067fcf49266. The relevant declarations
and profile, Cauchy and reindexing arguments were read. We use no centered
label marginal or short-average assertion for the new readers.

## Bounded labels and fixed multipliers

If (1) fails, choose a bad sequence X, and corresponding G_X,H_X,chi_X
whose correlations stay away from zero. Define globally for n>=1

    g_X(n)=1_(b0|n) lambda(n)^i
                     conjugate(chi_X(n) G_X(R_y1(n))),
    F_X(n)=lambda(n)^j conjugate(chi_X(n)) H_X(R_y2(n)).       (2)

Then the target summand, including its progression restriction, is exactly
conjugate(g_X(n)) F_X(n+1), and |g_X|,|F_X|<=1. These labels need not be
multiplicative, unit modulus, centered, or fixed as X varies.

Fix B first and take P0 larger than every prime factor of b0. Eventually
y1(X),y2(X)>exp(4B). For every coefficient a in the finite support,
R_y(a n)=R_y(n), with multiplicities retained, and (a,b0)=1. Hence

    g_X(am)=lambda(a)^i conjugate(chi_X(a)) g_X(m),
    F_X(am)=lambda(a)^j conjugate(chi_X(a)) F_X(m).           (3)

No uniform rate of cutoff growth is needed: each fixed B is eventually
admissible on the bad sequence. No limit of chi_X(a) is needed either.

## The positive lower bound survives

The profile construction in the last subsection of labels.tex uses only
boundedness and subsequence extraction. Apply it to (2) on the dyad(1,2].
There is a limiting bounded profinite profile W(t,w) and a nonnegative
compact smooth bump phi(t) such that

    beta=| integral phi(t) W(t,w) dt dw |>0.

The profile is fixed before B and Cstar. Define

    I_(1,X)/B=X^-1 sum_n phi(n/X)
                            conjugate(g_X(n))F_X(n+1)D_B(n).

For fixed B, finite-residue profile convergence gives its limit. Approximate
phi W in L2 by a function of t and one fixed residue modulus q. Once B is
large enough, D_B is independent of that residue under Haar measure. The
L2 bound on D_B pays the approximation error for fixed Cstar. Therefore

    liminf_B lim_X |I_(1,X)|/B >= d0 beta >0.                (4)

This is the source's profile preservation argument with a different bounded
profile. In particular the indicator b0|n is preserved in W; it is not
silently removed from the original correlation.

Put l_a=(am+1)/c and z_X(a)=lambda(a)^i chi_X(a). Expanding D_B and using
(3), the source's amplification equation(10) becomes

    I_(1,X)=X^-1 sum_c rho0(log c/B)A(c)
              sum_m K(m) conjugate(g_X(m))
              sum_(a:c|am+1) z_X(a) A(a)K(l_a)psi(a/(Tc))
                              phi(am/X) F_X(am+1).         (5)

Use the positive outer weights and |g_X(m)|<=1 in Cauchy--Schwarz. Dropping
|g_X(m)|^2 from its first factor is an inequality in the correct direction.
This gives |I_(1,X)|^2<=V_(B,X) I_(2,X), where I_(2,X) is the nonnegative
square of the inner sum in(5), with the same outer weights and normalization.
By (4) and the adopted outer-mass bound,

    liminf_B liminf_X I_(2,X)/(BT) >= c5>0,                 (6)

with c5 independent of sufficiently large fixed Cstar. Its diagonal is
negligible by the same unsigned estimate, since |z_X(a)|=1 and |F_X|<=1.
The fixed progression has now disappeared through a legitimate Cauchy bound.
It creates no additional congruence in the graph kernel.

## Exact routing of the sign and twist

Use a,b for two distinct amplifier coefficients, separate from b0. For
a-b=h c set

    u=b l_a,   u+h=a l_b.

The original coefficient support implies the coprimality needed for the
source's bijective reindexing. Take the conjugated-a, unconjugated-b term.
The coefficient phases give

    conjugate(z_X(a)) z_X(b)
       =lambda(ab)^i conjugate(chi_X(a)) chi_X(b).

Removing c and inserting b,a via(3) gives

    conjugate(F_X(am+1)) F_X(bm+1)
       =lambda(ab)^j chi_X(a) conjugate(chi_X(b))
                          conjugate(F_X(u))F_X(u+h).

The product of the two scalar factors is exactly

    lambda(ab)^(i+j)=lambda(ab).                            (7)

Every character factor, including the common c factor, cancels before the
kernel is formed. This is an identity at each X, not a limiting cancellation.
If both sites had a Liouville sign, the factor would instead be1. Indeed
G=H=1 and chi=lambda make the two-sign version of(1) identically1 on
b0|n, so that version cannot hold with the stated twist class.

## Precise remaining arithmetic premise

Define K_h^lambda(u,s) by the actual graph equation(17), inserting lambda(ab)
in EVERY candidate summand of its nonnegative kernel K_h(u,s). Explicitly,
with Psi_s(u1,u2)=psi(u1)psi(u2)phi(s/u1)phi(s/u2), it is

    B^-1 sum_(a-b=h c, pairwise coprime a,b,c, b|u, a|u+h)
       lambda(ab) A(a)A(b)A(c) K(u/b)K((u+h)/a)
       K((c(u/b)-1)/a) rho0(log c/B) Psi_s(a/(Tc),b/(Tc)).   (8)

Every quotient is defined on the indicated profinite divisibility domain.
This real finite-residue kernel obeys |K_h^lambda|<=K_h. After the source's
smooth-argument replacement, the off-diagonal part of I_(2,X)/(BT) is

    (TX)^-1 sum_u sum_(0<|h|<=T)
          conjugate(F_X(u))F_X(u+h)K_h^lambda(u,u/(TX))

up to o_X(1) at fixed B. Unit phases do not change that error estimate.

For fixed0<delta<1,C6>1, let M=ceil(C6 T). On allowed pairs
1<=r,s<=M, delta T<=|s-r|<=T, form

    H^lambda(w,t)_(r,s)=K_(s-r)^lambda(w+r,t),
    ||H||cut=M^-1 max_(epsilon,zeta in{-1,1}^M)
                                    |sum_(r,s) H_(r,s)epsilon_r zeta_s|.

Entries on other pairs are zero. The specific SUFFICIENT premise still to
be established is, for the fixed compact smooth-scale range S,

    limsup_B sup_(t in S) E_(w Haar) ||H^lambda(w,t)||cut
        <= C exp(-c Cstar),                                (Klambda)

where C,c>0 are independent of delta,C6 and sufficiently large fixed Cstar.
They may depend on the fixed smooth tests and admissible regularity grid.
This is a bound on the arithmetic finite-residue kernel, not merely the
independent site channel. The signed channel note does not prove it alone.

Conditional on (Klambda) and the stated unsigned inputs, (1) follows.
Indeed bounded complex label tests cost only an absolute factor in this
real cut norm. For each fixed B, finite-residue counting, uniformly on the
compact t-range, converts the arithmetic average of the cut norm to its
Haar integral. Removing small lags and block endpoints is bounded by the
unsigned envelope. Therefore

    limsup_B limsup_X I_(2,X)/(BT)
       <= C' exp(-c Cstar)+C0 delta+C0/C6.                  (9)

First choose Cstar large, then delta small and C6 large, so the right side
is less than c5. This contradicts(6). The bad sequence allowed arbitrary
G_X,H_X,chi_X, proving the supremum assertion if the premise holds.

No residual coarse-feature term occurs in this conditional argument: its
comparison kernel is zero. Thus it requires neither centering F_X nor a
short-average theorem for these arbitrary readers. Establishing (Klambda)
requires checking the signed integrated-kernel, sampling and root-comparison
steps with their quantitative errors and parameter dependencies. That is
the next proof obligation; a preparatory source audit is not its substitute.

## Checks and scope

Root and preparation contributors checked both one-sign choices, complex
conjugations, arbitrary scale-dependent twists, the b0 progression, profile
preservation and the positive Cauchy lower bound. No numerical experiment or
formal compilation establishes the missing cut-norm premise. This is a
conditional arithmetic transfer and an exact sign identity, not a completed
proof of the source question. Even (1) would not give the quantitative masked
eight-origin estimate needed for our higher-order Chowla direction.

Brooklyn Rose Ludlow supplied the research direction. Root assembled the
argument; /root/recent_methods independently matched the target labels and
graph routing; /root/binary_transfer_audit checked the amplification extension.
All are preparation contributors from source session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, not independent lab reviewers.
Pouly proposed the single-sign route, and OpenAI supplied the unsigned
amplification architecture. The linked earlier channel/cell notes retain
their own attribution and independent-model limitations.
