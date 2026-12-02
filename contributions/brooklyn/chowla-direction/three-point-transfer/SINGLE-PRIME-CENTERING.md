# A conditional single-prime-bin centering estimate

**Source-based contributor deduction, conditional on Dirichlet GRH and
the cited source theorems; awaiting lab assessment.** For a single omitted
prime supply, we obtain uniform cancellation in each sufficiently long
actual bin. The bound does not pay the sum over the growing number of
supplies, handle omitted products, or prove the midpoint moment M or
Chowla. This continues [CENTERING.md](CENTERING.md) at
`0b6c4f84d33d036c644bb01c8403e818ddd3410c`. No novelty is claimed.

## Sources and the change of scale

We use [B], the immutable ordinary-two-point manuscript pinned in
[FINDINGS.md](FINDINGS.md), for supply definitions (2.1)--(2.5), its fixed
modulus-five prime number estimate (2.2), and S0>=S V_*/2. We use the
modified parameters of [PARAMETERS.md](PARAMETERS.md): fixed W, kappa>0,
J=floor(kappa loglog L), eta=exp(-J), and X0=exp(L^A0), A0>=1000 fixed.
The source mass machinery remains an attributed input.

Two further primary inputs are:

- [Joni Teravainen, arXiv:2610.03707v2, Theorem 1.1](https://arxiv.org/html/2610.03707v2):
  the interval U3 norm of von Mangoldt minus its Siegel model is bounded
  by O(w^(-1/32)+exp(-(log x)^c)) for x^(5/8+epsilon)<=h<=x and
  2<=w<=exp((log x)^(.1)). Under GRH the model equals
  Lambda_w(n)=(Q/phi(Q))1_{gcd(n,Q)=1}, Q=product_(ell<=w) ell,
  for sufficiently large w: the model's exceptional real zero would
  exceed 1/2, which GRH excludes.
- [Cedric Pilatte, arXiv:2604.26564v1, Corollary A.7](https://arxiv.org/html/2604.26564v1#A1):
  under GRH, the inside-supremum averaged linear Fourier correlation of
  Liouville on length h=(log y)^psi is O(hy/sqrt(log psi)), when
  psi tends to infinity and psi<=(log y)^(1-c0) for fixed c0>0.

We checked these statements, model definitions and the quantitative
parameter uses needed below, not their full proofs or a formalization.
The prime theorem is applied near the **shift prime a**, not near the
much larger Liouville origin Y. Its fixed-power interval restriction fits
the first scale. This does not repair the failed direct full-nilsequence
application at the Liouville scale.

## Actual bins and the scoped conclusion

Fix an unsplit group g with omitted subset I={i}. Its eligible shifts are
the primes z=1 mod5 in the intersection of the i-th supply and the actual
bin. Rounding that intersection gives an integer interval
`I_g=[a,a+h)`, with

```text
m_g = sum_{z prime in I_g, z=1 mod5} 1/z,
R_g = (1/(Y_g m_g)) sum_{1<=v<=Y_g}
        sum_{z prime in I_g, z=1 mod5} lambda(v)lambda(v+z)lambda(v+2z)/z.
```

All these primes exceed 5, so the source exclusion of primes dividing
lh=2 imposes no further restriction. The actual bin relation gives
X0 exp(-eta)z<Y_g<=X0 z. Also log a is between L^.995+o(1) and L+o(1).
Call a group good if h>=a/L. Its bin width gives
h/a<=exp(eta)-1+O(1/a)=O(eta). For all sufficiently large L good groups
have nonzero prime mass. We prove, uniformly over these groups,

```text
|R_g| << (loglog L)^(-1/32).                              (SP)
```

Constants may depend on the fixed source parameters. This is a uniform
single-bin estimate, not the original total centering estimate.

## Localize at the width of the prime interval

Translate the v-average by m=1,...,h and write z=a+k, 0<=k<h.
Choose a prime field size p with 5h<p<10h. On F_p use

```text
f0_v(m) = 1_[1,h](m) lambda(v+m),
f1_v(t) = 1_[1,3h](t) lambda(v+a+t),
f2_v(t) = 1_[1,5h](t) lambda(v+2a+t),
nu_g(k) = p/(m_g(a+k)) 1_{0<=k<h, a+k prime, a+k=1 mod5}.
```

Here E_k nu_g(k)=1. The translated R_g is

```text
(p/h) (1/Y_g) sum_{v<=Y_g}
 E_{m,k in F_p} f0_v(m) f1_v(m+k) f2_v(m+2k) nu_g(k),       (1)
```

up to an absolute error at most (h+1)/Y_g=O(1/X0). Supported terms do not
wrap. Real Y_g uses integer summation with denominator Y_g. Offsets a,2a
in the last two functions do not affect their bound by one. Thus the field
has size comparable to h, eliminating an inverse-bin-width normalization
loss that would arise from retaining a field of size comparable to a.

For any weight e on F_p, boundedness of these three factors gives

```text
|E_{m,k} f0(m)f1(m+k)f2(m+2k)e(k)| <= ||e||_U3.            (2)
```

No boundedness assumption on e is needed. For a direct box-CS proof set
k=b+c+d and m=-c-2d. The other three forms omit b,c,d respectively;
three applications of Cauchy--Schwarz leave the cube of e.

## Replace primes before smoothing the model

Fixed-modulus PNT and partial summation give, for good groups,

```text
m_g = h/(4a log a) (1+O(eta+L exp(-c sqrt(log a)))).
```

The normalization uses the actual left endpoint a. On this interval
a log a/((a+k)log(a+k))=1+O(eta). Consequently, in normalized field L1,
nu_g may be replaced by

```text
nu_Lambda(k) = (4p/h) 1_[0,h)(k) 1_{a+k=1 mod5} Lambda(a+k)
```

at cost O(eta+L exp(-c sqrt(log a))+a^(1/2)(log a)^2/h).
The last term bounds the added prime powers; all these errors are uniform
and tend to zero. This L1 comparison is enough in (1), so it requires no
claim that a small L1 error has a small U3 norm.

Apply the prime theorem with x=a-1, length h and fixed epsilon=1/8.
The inequality h>=a/L implies h>=x^(3/4) eventually; h<=x also holds.
Restricting to n=1 mod5 does not increase the integer interval U3 norm:
expand that indicator into five linear phases with total coefficient
magnitude one. Linear phases are isometries for this norm. For a sequence
supported on h consecutive integers, the integer-to-field cube identity
holds when 5h<p<10h: every square-face discrepancy has magnitude less
than 2h<p, so modular faces lift to integer faces. The normalization
factor is at most one. This justifies the restriction without treating
e(n/5) as a character of F_p.

It follows from (2) that replacing nu_Lambda by

```text
sigma(k) = (p/h) 1_[0,h)(k) b_w(a+k),
b_w(n) = 4 1_{n=1 mod5} Lambda_w(n)                       (3)
```

costs O(w^(-1/32)+exp(-(log a)^c)) in (1). The bounded p/h factor is
included in the constant. This replacement is performed with sharp
support, before the model is tapered; its error is not multiplied by
a smoothing Fourier norm.

## Pay the residue profile and endpoint cutoff

For w>=5 the positive Q-periodic b_w has mean one and exact periodic
Fourier coefficient sum

```text
sum_r |c_r| = 5*2^(pi(w)-1),
b_w(n) = sum_{r mod Q} c_r e(rn/Q).                       (4)
```

Indeed the factor at 5 is 5 times the indicator of one residue; each
other prime ell contributes ell/(ell-1) times its nonzero-residue
indicator, whose Fourier coefficient sum is two. The Chinese remainder
theorem multiplies these sums. This preserves the source's mod-5 bias.

Let 0<epsilon<1/4. Taper 1_[0,h) to a nonnegative cutoff equal to one
except within epsilon*h of each endpoint, with slopes O(1/(epsilon*h)).
Call the tapered profile sigma_epsilon. Since b_w is nonnegative and its
sum over a full period is Q, this changes sigma's normalized L1 mass by
O(epsilon+Q/h).

For each real frequency theta, the tapered envelope times e(theta k)
has field Fourier coefficient sum O(1+log(1/epsilon)), uniformly in
theta,p,h. To see the absence of a log h loss, its normalized Fourier
coefficients, with r the circular distance to p*theta, are bounded by
O(min(1,(1+r)^(-1),epsilon^(-1)(1+r)^(-2))). These three bounds follow
from the L1 size, total first difference O(1), and total second difference
O(1/(epsilon*h)); summing at r<=1, 1<r<=1/epsilon and r>1/epsilon
gives the stated logarithm. A piecewise-linear taper suffices. Thus
sigma_epsilon's Fourier coefficient sum is
O(2^pi(w)(1+log(1/epsilon))). Its non-field residue frequencies cause
no extra log p loss.

For normalized field Fourier transforms, expansion and Parseval give

```text
|E f0(m)f1(m+k)f2(m+2k)sigma_epsilon(k)|
 <= ||hat(sigma_epsilon)||_1 sup_xi |hat(f0)(xi)|.         (5)
```

For a fixed sigma frequency, the two remaining Fourier factors have
sum of products at most one by Cauchy--Schwarz; multiplication by two
permutes F_p. Multiplying (5) by p/h leaves the normalized, inside-supremum
linear Fourier average of the first Liouville factor.

## Quantitative substitution and prefix conversion

Write
`F(Y,h)=(Yh)^(-1) sum_{v<=Y} sup_alpha |sum_{m=1}^h lambda(v+m)e(alpha m)|`.
For actual good groups, log Y=L^A0+O(L) and
L^.995-O(log L)<=log h<=L+O(1). Discard v<=Y/(log L)^2, at cost
O((log L)^(-2)), and decompose the remaining prefix into dyadic blocks.
On every such block the Fourier theorem's parameter satisfies

```text
c L^.995/log L <= psi=log h/loglog y <= C L/log L,
log psi comparable to log L,  psi<=(log y)^(1/2).
```

These inequalities pay the quantitative hypotheses uniformly. The proof
of Corollary A.7 uses delta=C/sqrt(log psi); its extraction requirements
are uniformly separated at these parameters. Dyadic block lengths sum
to at most Y, so no number-of-blocks factor occurs. Endpoint shifts cost
O((1+loglog L)/Y). Therefore F(Y,h)<< (log L)^(-1/2).

Set w=(loglog L)/100 and epsilon=(log L)^(-1/8), for L sufficiently large
that w>=5. Then Q<=w^w, so Q/h is negligible, and
2^pi(w)<=2^w=(log L)^(log 2/100). Combining (1)--(5) gives

```text
|R_g| << w^(-1/32) + eta + epsilon
       + 2^pi(w)(1+log(1/epsilon))(log L)^(-1/2)
       + exp(-(log a)^c) + L exp(-c sqrt(log a))
       + a^(1/2)(log a)^2/h + Q/h + X0^(-1).
```

All terms are O((loglog L)^(-1/32)) for fixed positive kappa, proving (SP)
relative to the stated source inputs and GRH.

## Small fragments and the remaining loss

For fixed i,q,d', only the two supply-end intersections can fail h>=a/L:
a complete multiplicative bin has width at least eta*a-O(1), larger
than a/L eventually. Each bad interval has harmonic prime mass at most
h/a<1/L, even without a prime theorem. Summing the original weights gives

```text
sum_bad a_g m_g / S0 <= (4/L) sum_i 1/V_i <= 4J/(WL).      (6)
```

Do not delete whole dyadic groups because of artificial splitting slivers;
this argument used the unsplit prime interval throughout.

Every fixed omitted subset contributes exactly S0 to the mass identity.
Hence singleton groups have probability mass J/(2^J-1) in CENTERING's
full law nu. Most of that law remains outside this pilot. Even the direct
singleton centering contribution is bounded here only by

```text
|sum_{|I|=1} a_g m_g R_g|/S0
 << J (loglog L)^(-1/32) + J/(WL).                        (7)
```

For J=floor(kappa loglog L), this sufficient bound does not tend to zero.
It is not a lower bound or evidence that the actual contribution diverges.
The next question is whether the residual model/prime comparison cost can
be reduced enough to pay this J factor. Multiple omitted supplies and M
are separate obligations. No choice of parameters is silently changed.

## Fixed-count refinement with exact harmonic weights

The preceding quantitative pilot let J grow. For the fixed-J order of
limits in [PARAMETERS.md, (FJ)](PARAMETERS.md), eta=exp(-J) is constant,
so its O(eta) freezing error cannot simply be dropped. We now remove that
error rather than assume it vanishes. The source theorems and GRH remain
the same. For each fixed J, good bins still satisfy a/L<=h<a/2 eventually.

Put r(n)=1/(n log n) and use the exact, positive model mass

```text
m0 = sum_{n in I_g, n=1 mod5} Lambda_w(n) r(n)
   = (1/4) sum_{n in I_g} b_w(n) r(n).
```

Periodic summation and partial summation give

```text
m0 = (1/4) integral_a^(a+h) dt/(t log t) + O(Q/(a log a))
   = (1/4) log(log(a+h)/log a) + O(Q/(a log a))
   comparable to h/(a log a),                            (8)
```

uniformly when Q/h tends to zero. Indeed b_w has period sum Q, so every
partial sum of b_w-1 has magnitude O(Q). This supplies the needed
normalization without replacing the harmonic weight by a constant.

On 0<=k<h define omega(k)=a log a/((a+k)log(a+k)). Extend omega to a
smooth function on the circle F_p by a cutoff equal to one on [0,h]
and supported in [-h,2h], interpreted periodically, with 5h<p<10h.
Since h<a/2, its size, total first difference and total second difference
are O(1), O(1), O(1/h). Its normalized field Fourier coefficients are
O((1+|xi|)^(-2)), where |xi| uses centered field representatives, so their
sum of magnitudes is O(1). Multiplying a field
function by this extension therefore multiplies its U3 norm by at most
an absolute constant: expand in field characters and use the triangle
inequality and invariance under linear phases.

Apply that multiplier to the already transferred, sharply supported
mod-5-restricted Lambda-minus-Lambda_w discrepancy. With
delta_G=w^(-1/32)+exp(-(log a)^c), its weighted U3 norm is O(delta_G).
The bound of the mean by U3, and the prime-power error, imply

```text
m_g/m0 = 1+O(delta_G+a^(1/2)(log a)^2/h).                 (9)
```

For clarity, the prime-power mass is bounded by O(a^(-1/2)log a);
division by (8) gives the displayed safe relative bound. No inference
from small L1 to small U3 is used.

Replace the earlier sharp model (3) by the exactly normalized profile

```text
sigma_exact(k) = p/(m0(a+k)log(a+k))
                 * 1_[0,h)(k) 1_{a+k=1 mod5} Lambda_w(a+k).
```

It has field mean one. First compare the prime weight to the weighted
Lambda expression normalized by m0, paying (9) and prime powers in L1;
then pay the weighted Lambda-to-model discrepancy in U3. The resulting
replacement cost is O(delta_G+a^(1/2)(log a)^2/h), with no eta term.

Taper only this model as before. Its smooth harmonic envelope has size
O(1), total first difference O(1), and total second difference
O(1/(epsilon*h)), so the same Fourier coefficient bound and endpoint
cost O(epsilon+Q/h) apply. The Liouville prefix estimate is unchanged:
for fixed J, log a is of order L^.995 with constants allowed to depend
on J,W, and log Y=L^A0+O(L). The same choices of w and epsilon give

```text
sup_{good singleton groups} |R_g| << (loglog L)^(-1/32)
for each fixed J and all sufficiently large L.           (10)
```

All small-group costs in (6) remain valid. Consequently

```text
|sum_{|I|=1} a_g m_g R_g|/S0 -> 0  as L->infinity
for every fixed J.                                     (11)
```

For completeness, the singleton contribution to the full RMS square is
at most J/(2^J-1) times the square of the good-bin bound, plus
4J/((2^J-1)WL) for bad groups, and hence also tends to zero. This does
not control the other omitted subsets. It removes the pilot's rate
obstacle in the fixed-count regime, not the missing multi-supply or
moment inputs in (FJ).

The exact-weight refinement was derived by /root/derivative_check and
synthesized and checked by /root in the source session below. Its actual
normalization and scope were also checked by the preparation contributors.

## Preparation checks and attribution

Written on 2026-12-02 in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`: /root synthesized the source
substitution, L1 conversion and proof; /root/derivative_check derived
width localization, model smoothing and finite interfaces;
/root/derivative_audit checked the primary theorem, GRH model and Fourier
parameter dependencies; /root/binary_transfer_audit checked harmonic
mass and discarded-fragment bookkeeping. All are preparation contributors,
not independent lab reviewers. Original source authors retain attribution.
This is written mathematics, not a numerical experiment, full source-proof
audit or compiled formal proof.
