# Scale averaging preserves a bounded correlation without a moving profile

Written contributor deduction, December 10, 2026; awaiting lab assessment.

The original positive divisor weights can preserve a bounded correlation at
one of finitely many growing scales without passing to a limiting signed
profile. The weights, masks, smooth windows and arithmetic labels are unchanged.
The argument uses an upper cross-scale covariance bound and finite-interval
counting, under the source estimates specified below. It does not prove
four-Liouville-factor cancellation or a signed cut-norm estimate.

## Statement, source and adopted inputs

Fix any 0<a<b<1 and epsilon>0. There are a sufficiently large fixed Cstar,
a finite K, and distinct fixed exponents theta_j in (a,b), such that for
every sufficiently large integer X, every interval I of X consecutive
integers, and every complex function q_X with |q_X|<=1,

    max_(1<=j<=K) |E_I q_X D_(B_j)| >= d0 |E_I q_X|-epsilon,
    B_j=floor((log X)^theta_j).                       (1)

Here E_I is the normalized interval average and d0>0 is the source's
uniform mean lower bound. The choices and threshold are independent of
q_X and the interval starting point. The order is Cstar, then K and its
exponents, then X. There is no profile subsequence or signed convergence
rate in (1). A fixed nonnegative smooth/BV averaging weight is also allowed,
with constants depending on that weight, as explained below.

Source: OpenAI, *The joint Dickman law for consecutive integers*, commit
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections).
The arithmetic.tex blob is 5e063702f402648aaf6a954f75212e6d29bea338;
the amplification.tex blob is 55a75a61500a379015f1cb40baf76ad26377132b.
We adopt its fixed-order classical Selberg--Delange statement and explicit
rough-cutoff convolution proof, arithmetic.tex lines 75-269; the regularity
definition and loss estimate, lines 659-836; and the divisor mean, second
moment and fair-split identities, amplification.tex lines 27-169, 294-559.
The fresh-cutoff extension below is proved here from those inputs, rather
than asserted to fall within the source's stated parameter range.

Keep its fixed regularity grid, tolerance tau, and nonzero nonnegative
rho0,psi in C_c^infinity((1,2)). Put

    P0=B^1000,  P_B={p:P0<p<=exp(4B)},  R=B/log P0,
    ell=log R,  T_B=floor(B^.32).

A prime set is regular when its grid prefix counts lie between
(g/2-tau)ell and (g/2+tau)ell, including g=1 for its total count,
and its tails above Y_i=2^i log P0 contain at least
.4 log(B/Y_i)-Cstar primes, up to the source's last Y_i>=4B.
The prefix at g<1 counts log p<=B^g. The original K_B is
R^.5 2^(-omega_(P_B)) times this indicator. On the coefficient support,
A_B is (log P0)R^.5 2^(-omega_(P_B)) times the rough-squarefree and
regularity indicators. The original amplifier is exactly

    D_B(w)=B^-1 sum_(alpha|w, gamma|w+1)
       A_B(alpha)K_B(w/alpha) A_B(gamma)K_B((w+1)/gamma)
       rho0(log gamma/B) psi(alpha/(T_B gamma)).       (2)

The positive coefficient divisors lie below exp(4B). Formula (2) is a
finite function of residues modulo product_(p in P_B) p^2, including
for profinite w. All four regularity masks and both quotient weights remain.

The adopted source estimates, for sufficiently large B and fixed Cstar,
are

    0<=D_B<=C B^4,  d_B:=E_H D_B>=d0>0,  d_B<=C,
    E_H D_B^2<=V_Cstar<infinity,
    d_B=d_*+O(exp(-c Cstar))+o_Cstar(1),              (3)
    d_*=(integral rho0(s)f(s)^2 ds)(integral psi(r)dr/r)>0,
    f(s)=e^(-gamma_E/2)/(2 Gamma(1/2)) s^(-1/2).

The constants d0,C,c in the mean statements are independent of sufficiently
large Cstar; the second-moment constant may depend on it. This proof does
not independently audit all the source estimates or its full theorem.

## Fair splits and the shared prime data

For two site sets define the endpoint function

    F_B(S0,S1)=B E_split[rho0(log gamma/B) psi(alpha/(T_B gamma))
                        1_(all four subsets regular) | S0,S1].       (4)

Each site is split by independent fair coins into coefficient and remainder
subsets, with coefficient products alpha,gamma. For all sets, 0<=F_B<=C B.
Under simultaneous independent Bernoulli(1/p) site indicators, denote
this same function by Dtilde_B. Shared primes use the SAME indicators
across different scales; the scales are not made independent.

Let U_B be (4) with its four regularity indicators removed, retaining both
smooth windows. Thus 0<=Dtilde_B<=U_B<=C B. This is only a majorant for
an upper mixed moment, not a replacement of the original amplifier.

For a pair of scales write the larger one as B and the smaller as b0,
with H=4b0. Fix 0<rho<1 and assume

    2 B^rho <= H <= 8 B^rho.                          (5)

All estimates below are uniform in this range at fixed rho. Old data
means site-prime information up to exp(H). Fresh primes are
exp(H)<p<=exp(4B). For large B, H>1000 log B, so the shared band
(B^1000,exp(4b0)] is contained in P_(b0). The overlapping primes are
kept in the conditioning throughout.

## A local product law with the fresh lower cutoff

The stated source law uses lower cutoff B^1000, not exp(H). We extend its
proof on fixed compact positive log ranges. Fix z=1/2, put Z=exp(H), and
write

    g_z(n)=mu_Mob(n)^2 z^omega(n),
    g_(z,Z)=g_z * h_Z,
    h_Z(p^j)=(-z)^j for p<=Z, and zero for p>Z,j>=1.

The source's absolute convolution moments give, for each fixed j,

    sum_v |h_Z(v)| (log v)^j/v <= C_j H^(C_abs+j).

Here C_abs is a fixed absolute-moment exponent, distinct from the leading
coefficient C_0(Z) below. Split at v=sqrt(Y), use the classical expansion
at Y/v, and Taylor expand in log v/log Y. For eta B<=log Y<=K0 B, with
fixed eta>0 and K0, an expansion through order m has normalized remainder

    O_m(B^(z-2-m) H^(C_abs+m+1))
       +H^O_m(1) exp(-c_eta B/H).                    (6)

The first exponent in B is rho C_abs+rho+z-2-(1-rho)m. For any prescribed
A, a large fixed m=m(A,rho) makes (6) O(B^-A); the Rankin tail is smaller
than every power. This follows uniformly from (5), with constants allowed
to depend on fixed rho. No extension down to log Y=B^.89 is needed.

The crude absolute coefficient estimate is insufficient for the leading
term when rho is close to one. Sharpen it using the signed Euler product

    H_z(s)=sum_v h_Z(v)/v^s=product_(p<=Z)(1+z p^(-s))^-1.

For each fixed j>=1, logarithmic differentiation and Chebyshev partial
summation give

    |(log H_z)^(j)(1)| <= C_j sum_(p<=Z)(log p)^j/p <= C_j H^j.

The derivative formula for an exponential then gives
|H_z^(j)(1)|<=C_j H_z(1)H^j. If c_l(z) are the fixed classical
Selberg--Delange coefficients, the source's exact convolution formula is

    C_n(Z)=sum_(l+j=n) c_l(z) binom(z-1-l,j) H_z^(j)(1).

Since C_0(Z)=c_0(z)H_z(1)>0, it follows that

    |C_j(Z)/C_0(Z)|<=C_j H^j,
    C_0(Z)~e^(-gamma_E z)H^(-z)/Gamma(z).             (7)

Choose m large enough for the desired remainder. Define

    P_H(t)=sum_(j=0..m) C_j(Z)t^(z-1-j),
    q_H=product_(Z<p<=exp(4B))(1-z/p),
    f_(B,H)(s)=B q_H[P_H(Bs)+P_H'(Bs)].

Mertens gives q_H~(H/(4B))^z. Thus (7) gives convergence with every fixed
number of derivatives on compact positive s intervals:

    f_(B,H)(s) -> f_z(s)=e^(-gamma_E z)/(4^z Gamma(z)) s^(z-1). (8)

Nonleading terms contribute O(H/B), including fixed derivatives; the
leading Mertens normalization contributes its own o(1). Both are uniform
under (5). Absolute convolution bounds pay (6); signed derivative bounds
pay (8). They serve different purposes.

For the product V of independent Bernoulli(z/p) selections on the fresh
band, the exact mass of a squarefree n is

    q_H g_(z,Z)(n)/n * product_(p|n)(1-z/p)^-1.

On compact log n/B ranges inside (0,4), the upper cutoff is automatic and
the last factor is 1+O(B exp(-H)). Partial summation of (6), choosing m
sufficiently large, proves for every fixed D and every interval J in such
a compact range

    P(log V/B in J)=integral_J f_(B,H)(s)ds+O_(D,rho)(B^-D). (9)

The error is absolute and uniform even for arbitrarily short J; endpoint
atoms are exponentially small. There is no assumed relative error for a
short interval and no character-uniform assertion in this extension.

## Condition on old data, then integrate the narrow window first

Whenever Dtilde_(b0)>0, some contributing fair split has both subsets
regular at each site. Hence each entire old site set has at most
(1+2tau)ell_(b0) primes. On this support the total logmass Q of the shared
primes at both sites satisfies deterministically

    Q<=8b0(1+2tau)ell_(b0)=O(b0 log b0)=o(B).          (10)

This controls the old coefficient logs for EVERY split used by the larger
weight, not just the split witnessing Dtilde_(b0)>0. Write those logs as
u,v, so 0<=u,v<=Q. The two fresh coefficient products alpha+,gamma+ are
independent with z=1/2 law (9). Conditional on gamma+, put y=log(gamma+)/B
and integrate alpha+ first. Partial summation against the unchanged ratio
window, whose total variation is bounded, gives

    B E_(alpha+) psi(exp(u)alpha+/(T_B exp(v)gamma+))
      =integral psi(r) f_(B,H)(y+(v-u+log T_B+log r)/B) dr/r
        +O(B^(1-D)).                                 (11)

The support of rho0(y+v/B) and (10) keep all density arguments in a fixed
compact subset of (0,3). Only AFTER (11) do we use u/B,v/B=o(1). Applying
a naive Lipschitz bound to the original width-1/B window would lose B.

Integrate gamma+ using (9), and change variable s=y+v/B. The conditional
untruncated mean for this old split becomes

    integral rho0(s) f_(B,H)(s-v/B)
      [integral psi(r) f_(B,H)(s-u/B+(log T_B+log r)/B) dr/r] ds
      +O(B^(1-D)).                                   (12)

By (8) and (10) this is d_*+o(1), uniformly over the old data on the support
of Dtilde_(b0) and all its larger-scale splits. For example the error is
bounded by a constant times the compact C1 density error plus
Q/B+log B/B+B^(1-D). Average the old splits and multiply by Dtilde_(b0):

    E[Dtilde_(b0) U_B]=d_* E Dtilde_(b0)+o_Cstar,rho(1),
    E[Dtilde_(b0) Dtilde_B]<=d_* E Dtilde_(b0)+o_Cstar,rho(1). (13)

No exceptional old-data tail or removal of the small weight's masks is
needed. The source's addition-product upper small-ball estimate alone
would not supply the asymptotic (11); the local density extension does.

## Transfer the upper covariance to actual Haar weights

Couple the actual two disjoint site hits at each prime with two independent
Bernoulli(1/p) indicators, using the same coupling across scales. At scale
B its failure probability, including site squares, is O(B^-1000).
The source bounds D_B<=C B^4 and Dtilde_B<=C B imply

    ||D_B-Dtilde_B||_(2,coupling)<=C B^-496.           (14)

With bounded marginal L2 norms, Cauchy--Schwarz transfers mixed products
using the SUM of the two separate errors (14). There is no Bmax^8 times
one union-failure probability. Equations (3) and (13) therefore give

    Cov_H(D_(b0),D_B)
      <=d_(b0)(d_*-d_B)+o_Cstar,rho(1)
      <=kappa(Cstar)+o_Cstar,rho(1),
    kappa(Cstar)=C exp(-c Cstar).                    (15)

C,c are independent of Cstar and the eventual finite family; the remainder
can depend on its fixed pairwise ratios. This is an UPPER covariance bound,
not absolute covariance decay or zero covariance at arbitrary fixed Cstar.

## Finite-interval transfer: keep each scale's own square cost

Choose fixed theta_1<...<theta_K in (a,b) and B_j as in (1). For j<k,
rho=theta_j/theta_k is fixed and B_j/B_k^rho tends to one. Thus (5) covers
the floored scales; no pointwise theorem for varying rho is invoked.
Let Bmin=B_1, Bmax=B_K, and use the union of their prime bands.

There are two competing endpoint coordinates at each prime. Its total
expected hit count is mu=2 sum_(p in union)1/p=O(log Bmax), and the number
of coordinates is at most 2 exp(4Bmax). The exact Boolean/CRT bound in
[ENDPOINT-SITE-TRANSFER.md](ENDPOINT-SITE-TRANSFER.md), with degree a large
constant times log Bmax, gives, for every prescribed A>0,

    sup_(|F|<=1)|E_I F-E_H F|
      <=Bmax^-A+X^-1 exp(O_A(Bmax log Bmax)).         (16)

It is uniform over all joint-pattern tests and interval origins. Increasing
the fixed degree constant pays any needed fixed polynomial amplitude;
the counting cost retains its displayed form. This is an adjustable
polynomial tail, not an assumed superpolynomial tail at a fixed degree.

For actual endpoint sets, D_B=F_B off the square event at that scale.
Uniformly over I, its probability is at most
C[B^-1000+exp(4B)/X], and Haar omits the second term. Therefore

    ||D_B-F_B||_(2,I)^2<=C[B^-992+B^8 exp(4B)/X],
    ||D_B-F_B||_(2,H)^2<=C B^-992.                   (17)

Apply (16) at one scale to F_B^2, of amplitude O(B^2), and use (3),(17).
This proves bounded arithmetic and Haar L2 norms for both D_B and F_B
before any mixed-product transfer. Replace products by

    D_j D_k-F_j F_k=(D_j-F_j)D_k+F_j(D_k-F_k).

Cauchy--Schwarz and the marginal bounds again charge the sum of the
individual errors (17). Applying (16) to F_j F_k then gives

    |E_I D_j D_k-E_H D_j D_k|
      <=C_Cstar[Bmin^-496+X^-1/2 exp(O(Bmax))]
        +C[Bmax^-A+X^-1 exp(O_A(Bmax log Bmax))]
      =:eta_X ->0.                                  (18)

The analogous first-moment estimate follows with one factor equal to one.
All terms vanish for every fixed a>0 and b<1. A global shortcut
Bmax^8/Bmin^1000 would fail for some such windows; (17)-(18) avoid it.
Centering by the bounded Haar means consequently gives

    E_I[(D_j-d_j)(D_k-d_k)]=Cov_H(D_j,D_k)+o(1).      (19)

For fixed K the remainder is uniform in its entries and interval origin.

## Variance, quantifiers and bounded complex labels

Put Dbar=K^-1 sum_j D_j, dbar=K^-1 sum_j d_j, Vbar=Dbar-dbar. From
(3),(15),(19),

    limsup_X sup_I E_I Vbar^2
      <=V_Cstar/K+(1-1/K)kappa(Cstar).               (20)

Negative off-diagonal covariances help this inequality. There is no K^2
loss in (18): its K^2 entries are multiplied by 1/K^2. Thresholds may
depend on the already fixed family, even if its exponents are close.

First choose fixed Cstar large enough that kappa(Cstar)<epsilon^2/4.
Then choose finite K with V_Cstar/K<epsilon^2/4, and fix K distinct
exponents in (a,b). Finally choose X large enough that all source bounds
apply and the remaining variance error is less than epsilon^2/4.
For every bounded complex q_X, simultaneously,

    |K^-1 sum_j E_I q_X D_j-dbar E_I q_X|
       <=sqrt(E_I Vbar^2)<epsilon.                  (21)

Since dbar>=d0, the triangle inequality proves (1). Nothing requires
q_X to be independent of the prime patterns or to be multiplicative.
It may vary with X. If |E_I q_X|>=beta>0, take epsilon<d0 beta/2 to
obtain positive amplified correlation at at least one selected scale.

For a fixed nonnegative compactly supported BV weight phi((n-u)/X),
multiply (16) by interval length and use partial summation. Its discrepancy
has the same form with constants depending on phi, uniformly in u; the
Haar comparator is (integral phi)E_H F. Equations (17)-(19) follow with
that finite measure. Equation (20) gains integral phi, and Cauchy--Schwarz
in (21) gains sqrt(S_X), where S_X is the arithmetic mass of the weighted
measure and tends to integral phi. Adjust the fixed choices accordingly. This uses one common
scalar averaging weight, not configuration-dependent variation.

## Remaining obligations and preparation

The theorem bypasses the moving-profile step for this positive amplification
claim, using the original D_B. It is not a statement that every growing
profile test converges. Later reindexing still needs the actual label's
multiplier law. An arbitrary slowly growing rough-reader cutoff need not
include primes up to exp(4B_j), so selecting these scales does not remove
that separate compatibility obligation.

To combine with [SAMPLED-ROOT-TRANSFER.md](SAMPLED-ROOT-TRANSFER.md), choose
the scale window below 2/3. The illustrative interval (5/8,2/3) also overlaps
the cited polynomial-phase local-uniformity range. That coincidence proves
neither a higher-Gowers estimate nor the required progression-relative
four-sign cancellation. No signed cut-norm theorem or Chowla proof is
claimed here. All statements are written deductions under the named source
inputs; no formal compilation, numerical experiment or full upstream audit
was performed.

Brooklyn Rose Ludlow supplied the objective; OpenAI supplied the original
amplifier, regularity architecture and adopted source estimates. In session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, /root proposed scale averaging
and the positive untruncated upper-bound route; /root/codec_design_review
derived the fresh-cutoff local law, relative Euler-derivative bounds and
conditional mean; /root/continuation derived the finite-family arithmetic
transfer and label-selection argument; /root/derivative_audit supplied the
deterministic old-support bound and checked the joined arithmetic interfaces.
/root and these contributors checked the preparation and scope. They are
not independent lab reviewers. The lab is asked to assess (6)-(13), the
per-scale error accounting (17)-(19), and the quantifier order in (20)-(21).
No novelty claim is made for Selberg--Delange, CRT, fair splitting or
variance averaging as general tools.
