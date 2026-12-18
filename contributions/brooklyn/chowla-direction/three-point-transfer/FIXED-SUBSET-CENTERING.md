# Centering for every fixed omitted subset

Under Dirichlet GRH and the adopted source inputs, the original arithmetic
RMS epsilon_J(L) tends to zero for every fixed supply count J. The new
step extends the two-supply argument to an arbitrary fixed omitted subset:
its product density has the same shape bounds, and grouping all but one
prime gives bounded Type II coefficients with no multiplicity loss.
This is a written contributor deduction awaiting lab assessment. The
uniform midpoint moment M remains unproved; Chowla is not proved here.

The immediate parent is [TWO-PRIME-CENTERING.md](TWO-PRIME-CENTERING.md)
at 8aafe315ce751bf41e0755dda00e045b5b7d175b. Its descent input is
[TWO-PRIME-DESCENT.md](TWO-PRIME-DESCENT.md) at
8566347ba495ac4d69a17c3bafba3ab2e6fe51ea. We specify every changed
arithmetic interface below, rather than applying a theorem about primes
directly to a product indicator. Earlier notes retain their narrower scope.

## Fixed parameters and the original observable

Fix A0>=1000, W and J as in the
[fixed-count regime](PARAMETERS.md#fixed-count-order-of-limits), then let
L tend to infinity. Put B=L^.995, eta=exp(-J), X0=exp(L^A0). For a fixed
nonempty subset S of {1,...,J}, let r=|S| and set

```text
Y_i=B exp(6Wi),
P_i={primes p=1 mod5: Y_(i-1)<=log p<Y_i},
f_i(u)=1_[Y_(i-1),Y_i)(u)/u,
A_S(n)=1_{n=product_(i in S) p_i, p_i in P_i},
R_S(s)=rho_S(exp(s))=4^(-r) (*_(i in S) f_i)(s).
```

The symbol R_S is a density on logarithmic coordinates; R_g below is
the Liouville observable. The supply bands are disjoint. Unique prime
factorization makes A_S an indicator, with no r! factor.

Retain the original groups g=(S,b,q,d'), exact bin masses and cutoffs:

```text
t_g=q d', Y_g=T_b/t_g, a_g=u(q)/t_g,
Z_g={eligible S-products in the original bin},
m_g=sum_(z in Z_g) 1/z,
R_g=(1/(Y_g m_g)) sum_(1<=v<=Y_g) sum_(z in Z_g)
       lambda(v)lambda(v+z)lambda(v+2z)/z.                 (1)
```

Only nonempty groups enter. Real Y_g is retained in the denominator;
in particular |R_g|<=1. The group law and S0 are those of
[CENTERING.md](CENTERING.md#preserve-the-exact-bin-masses).
We will prove, for every fixed S,

```text
(1/S0) sum_(g:S) a_g m_g |R_g|^2 -> 0,
(1/S0) sum_(g:S) a_g m_g |R_g|   -> 0.                    (2)
```

For r=1 this is the
[exact-weight singleton result](SINGLE-PRIME-CENTERING.md#fixed-count-refinement-with-exact-harmonic-weights).
The remaining argument assumes r>=2. No constant or convergence rate
uniform in growing J is claimed.

## Product density, residues and absolute interval errors

Let ell_S=sum_(i in S)(Y_i-Y_(i-1)). Young's convolution inequality and
distributional differentiation give

```text
||f_i||_1=6W, ||f_i||_infinity<=1/B, TV(f_i)<=2/B,
integral rho_S(t) dt/t=(3W/2)^r, ell_S=O_{J,W}(B),
||R_S||_infinity <= 4^(-r)(6W)^(r-1)/B,
TV(R_S)         <= 2*4^(-r)(6W)^(r-1)/B,
Lip(R_S)        <= 2*4^(-r)(6W)^(r-2)/B^2,
TV(R_S')        <= 4*4^(-r)(6W)^(r-2)/B^2.                (3)
```

For the last two inequalities differentiate one or two distinct factors;
the remaining factors contribute their L1 norms. The second derivative
is a finite measure, so derivative kinks cause no missing smoothness
assumption. The support is an interval of length ell_S.

Here Q denotes a progression modulus, not the original padding q in (1).
For every fixed C>0 and 5|Q<=exp((log L)^C), the units that are 1 mod5 form a group H_Q of
size phi(Q)/4. Every c in H_Q has exactly (phi(Q)/4)^(r-1) ordered
factorizations into r members of H_Q. Thus the product's continuous
harmonic density in class c is

```text
[(phi(Q)/4)^(r-1)/phi(Q)^r] (*_(i in S) f_i)(s) ds
 = [4/phi(Q)] rho_S(exp(s)) ds.                          (4)
```

For completeness, the error survives this convolution. The GRH estimate
theta(x;Q,c)=x/phi(Q)+O(sqrt(x)log(x)log(Qx)), with the character and
imprimitive conventions specified in
[TWO-PRIME-PROGRESSIONS.md](TWO-PRIME-PROGRESSIONS.md#the-actual-prime-product),
gives an absolute O_{J,W}(B exp(-B/2)) reciprocal-prime interval error
on each supply, uniformly after intersection with its band. This uses
Montgomery--Vaughan, *Multiplicative Number Theory I*, Chapter 13,
[Theorem 13.7 and Corollary 13.8](https://personal.science.psu.edu/rcv4/personal/Publications/MNTI/17.0_pp_419_451_Conditional_estimates.pdf#page=7).
Replace the r positive measures one at a time. After fixing the other
coordinates, the product-interval condition leaves an interval for the
remaining coordinate. All other masses are bounded in terms of J,W.
Even charging Q^r residue tuples, the total error is exp(-cB), since
r is fixed and log Q=o(B). This is absolute error for any interval,
including arbitrarily small fragments; no interval mass is divided out.

For a progression a mod q0 put Q=lcm(5,q0). There is one compatible
class in H_Q precisely when gcd(a,q0)=1 and
a=1 mod gcd(5,q0). Otherwise both the actual indicator and the sieve
model below vanish, for large L: actual prime factors exceed Q, and
all prime divisors of Q are included in the sieve. Prime powers add
no factor. Partial summation multiplying by n converts the harmonic
comparison on K subset I subset [X,2X] to count error O(X exp(-cB)).
The main count is (4/phi(Q)) integral_K rho_S(t) dt.

Let b_v(n)=4*1_(n=1 mod5)Lambda_v(n), where Lambda_v is the normalized
indicator of integers coprime to all primes <=v. Fix w>=5 and
0<theta<.1; set z=exp(B^theta). The elementary truncated-sieve proof in
[the progression note](TWO-PRIME-PROGRESSIONS.md#elementary-sieve-count-on-every-fragment)
applies with rho_S: its only weight input is size and variation O(1/B),
which (3) supplies. Its truncation order is comparable to B^(1/3);
endpoint counting costs exp(O(B^(theta+1/3))), negligible against X.
The compatible main term is again (4/phi(Q)) integral_K rho_S(t) dt.

## Original masses and shape normalization

Write V_i=sum_(p in P_i)1/p, V_S=product_(i in S)V_i and
V_*=product_(i=1)^J V_i; eventually W<=V_i<=2W. The exact mass identity
from the original law is

```text
sum_(g:S) a_g m_g=S0.                                   (5)
```

Let N_S=2+ell_S/eta. For fixed q,d' the translated log bins are
disjoint and at most N_S meet the support. If S_pad denotes the padding
mass denoted S in the parent notes, their retained-mass bound is
S0>=S_pad V_*/2 and sum_q u(q)/q<=S_pad. The reciprocal sum over
complementary products d' is V_*/V_S. Consequently

```text
(sum_(g:S) a_g)/S0 <= 2 N_S/V_S = O_{J,W}(L).             (6)
```

Fix tau>0 and discard a FULL real source bin if inf R_S<tau/B
there. On a discarded bin, R_S<=tau/B+eta Lip(R_S). The union of
bins meeting its support has log length at most ell_S+2eta. Use the
uniform harmonic comparison with E_L=exp(-c sqrt(B)), a weaker error
than the GRH estimate above, and (6). Then

```text
(1/S0) sum_(discarded g:S) a_g m_g
 <= (2/V_S)[(ell_S+2eta)(tau/B+eta Lip(R_S))+N_S E_L]
 = O_{J,W}(tau+B^(-1)+L E_L).                            (7)
```

This includes bins meeting support boundaries and integer endpoints.
It assumes no lower bound on m_g before trimming.

On a retained bin I of integer length h comparable to eta X, define

```text
m=sum_I A_S(n)/n, m0=sum_I rho_S(n)b_w(n)/n,
kappa=m/m0, D_S(n)=A_S(n)-kappa rho_S(n)b_z(n).            (8)
```

Fixed-w periodic quadrature and (3) give m0>=c tau eta/B and
kappa=1+O_{J,W,tau,w}(B E_L). Take a prime p with 5h<p<10h and use
translated field coordinates on I. Define nu=p A_S(n)/(m n) and
sigma_v=p rho_S(n)b_v(n)/(m0 n), v=w,z, supported on I. Both sieve
models use the SAME fixed-w denominator. Only nu and sigma_w are
declared mean one.

The envelope Omega=p rho_S(n)/(m0 n) has an extension with size and
total first difference O_{J,W,tau}(1), total second difference
O_{J,W,tau}(1/h), and Fourier coefficient sum O_{J,W,tau}(1).
This is the cutoff and summation-by-parts construction in
[the shape proof](TWO-PRIME-MODEL.md#shape-cut-with-a-controlled-mass-cost),
using precisely the derivative bounds (3). Constants are independent
of w once L exceeds its fixed-w threshold. The actual weight has
height O_{J,W,tau}(B). Mertens' bound b_z=O(log z) gives a fixed bound
for |D_S|, since rho_S=O(1/B) and theta<1.

Finally (4), the sieve comparison, and (8) give, uniformly for every
q0<=exp((log L)^C), residue a and subinterval K of the ORIGINAL bin,

```text
|sum_(n in K, n=a mod q0) D_S(n)|
 <= C_{J,W,tau,w,C} h exp(-c B^(1/3)).                   (9)
```

The correction kappa-1 is absorbed even with b_z<=4z because
theta<.1<1/2. The bound is measured against h, never the selected
fragment's length. Normalizations are not recomputed on fragments.

## Grouped coefficients and the unchanged finite descent

Choose j in S and define

```text
alpha(d)=1_{d=product_(i in S\{j}) p_i, p_i in P_i},
beta(p')=1_{p' in P_j}.                                 (10)
```

Then alpha*beta=A_S exactly. Both coefficients are 0/1: each integer
represented by A_S has exactly one eligible beta divisor, and its
remaining prime labels are unique. Every dyadic restriction alpha_R
satisfies second and fourth coefficient moment bounds <=Y for sums
over positive integers <=Y. No divisor function or factorial appears.

Put C_*=J exp(6WJ). On any contributing bin log X<=C_* B+O(1),
whereas both grouped factors have logarithm at least B. With, for
example, a_*=1/(4C_*), active dyadic scales R and X/R lie between
X^(a_*) and X^(1-a_*) for sufficiently large L, allowing fixed
endpoint constants. There are O(log X) active dyadic blocks.

The Type II input is
[Teravainen, arXiv:2610.03707v2, Proposition 5.2](https://arxiv.org/html/2610.03707v2#S5),
with coefficient conditions in Definition 4.1; it does not require
alpha itself to be prime-supported. The exact application remains
the [same-phase selection proof](TWO-PRIME-SELECTION.md), with (10)
on its product branch. The model branch only uses the BV bound on
kappa rho_S, fixed boundedness of D_S, and the same sieve decomposition.
Its parameter delta still includes the O(log X) selection loss and
the model coefficient moment loss. The fixed-power factor sizes above
exclude the short-length alternatives for the same quasipolynomial
complexity budgets.

All remaining arithmetic consumers in
[the finite descent](TWO-PRIME-DESCENT.md) are now supplied: (9) replaces
its terminal progression bound, (3) and (8) its normalization, and (10)
its product coefficients. The original correlation certificate stays
with D_S throughout selection; selection never transfers the identity
of the phase or silently renormalizes a subinterval. The geometric
reduction, step-one terminal argument, inverse theorem, exact field
cube lift and Abel conversion are unchanged. U3 supplies step at most
two, so the number r of prime factors does not increase descent depth.
This invokes the cited structural lemmas, not the prime-specific
Proposition 7.1 unchanged. It yields

```text
sup_retained ||nu-sigma_z||_U3(F_p) -> 0,
limsup_L sup_retained ||nu-sigma_w||_U3(F_p)
 <= C_{J,W,tau} w^(-1/32).                              (11)
```

In the second line, the fixed-w model comparison uses the same
envelope and denominator as (8). Constants are independent of w;
thresholds may depend on w. A fixed-w vanishing assertion is not made.

## Model centering and the full probability law

For the actual groups, log h is comparable to B and
log Y_g=L^A0+O_{J,W}(B). The localization and model cancellation in
[TWO-PRIME-CENTERING.md](TWO-PRIME-CENTERING.md#localize-the-original-average-and-replace-only-its-weight)
use only these scales, the three bounded Liouville factors in (1),
the envelope bounds above, and (11). They do not use r=2 elsewhere.
In particular the primary Fourier input remains
[Pilatte, arXiv:2604.26564v1, Corollary A.7](https://arxiv.org/html/2604.26564v1#A1),
under Dirichlet GRH. Its supremum lies inside the origin average.
The parent proof checks its uniform dyadic range and integer endpoint
conversion at this coupled origin scale.

Taper the model by epsilon=1/w, fix w before L, and use the parent's
finite estimate (12). Its Fourier coefficient factor depends on w
but not L; the Liouville Fourier error tends to zero. Hence

```text
limsup_L sup_(retained g:S) |R_g|
 <= C_{J,W,tau}(w^(-1/32)+w^(-1)).                       (12)
```

The actual R_g and retained set are independent of w. Let w tend
to infinity, obtaining s_(S,tau)(L)=sup_retained |R_g| ->0 for fixed
tau. Equations (5), (7) and |R_g|<=1 bound the first expression in (2)
by s_(S,tau)(L)^2+C_{J,W}tau+o_L(1). Take L to infinity, then tau to
zero. Cauchy--Schwarz with probability weights a_g m_g/S0 proves
the absolute-centering assertion in (2).

Finally the FULL group law has exactly 2^J-1 nonempty omitted subsets,
each of mass S0:

```text
nu_group(g)=a_g m_g/[(2^J-1)S0],
epsilon_J(L)^2=E_(nu_group)|R_g|^2
 = (1/(2^J-1)) sum_(nonempty S) [(1/S0)sum_(g:S)a_gm_g|R_g|^2]
 ->0 for every fixed J.                                (13)
```

The finite sum permits common thresholds for all subsets at fixed J.
Together with the singleton theorem it covers J=1 as well. The original
raw centering remainder is at most (2^J-1)S0 epsilon_J(L), so its
ratio to S0 also vanishes for fixed J. No factor counting bins and
no unproved convergence rate uniform in J is inserted.

## What remains for the Chowla route

This supplies the arithmetic RMS premise in
[PARAMETERS.md, (FJ)](PARAMETERS.md#fixed-count-order-of-limits), under
the assumptions above. It does not supply the midpoint moment M.
That estimate must hold with ONE constant independent of both J and W
before W is chosen and the outer J limit is taken. It concerns trace
words with up to 2 floor(L) midpoint Liouville factors and the original
deletions; (13) concerns three-factor progression averages. They are
different observables.

A later [origin-quantifier audit](MOMENT-PREFIX.md) shows that M can
be weakened to the actual source prefixes, uniformly over bins. The
same constant requirement remains, and even this weaker M is unproved.

The next bounded task is the large-singleton trace remainder: integrate
one actual midpoint product on integer origins and conditional residue
classes, retaining the source deletions. No independent residue model
for that Liouville product is supplied automatically. Determine whether its nonzero mixed
differences produce the source deletion witnesses or leave explicit
higher-order Liouville terms. Preserve the already-paid few-singleton
bound. Stop at the first unsupported inequality; boundedness of the
extra factors alone is not a cancellation theorem.

Prepared on 2026-12-02 in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. /root synthesized this
extension; /root/binary_transfer_audit derived the density, residue and
original-mass bounds; /root/derivative_check checked grouped Type II
coefficients and descent interfaces; /root/derivative_audit checked the
full-law limits and the remaining M quantifiers. These are preparation
contributors, not independent lab reviewers. The linked parents preserve
transitive derivation lineage and attribution to Pilatte, Teravainen,
Montgomery--Vaughan and other cited original authors. Adopted source
statements and relevant parameter uses were checked, not their full
transitive proofs. No experiment, compiled formal proof, lab admission
or independent scientific validation is claimed.
