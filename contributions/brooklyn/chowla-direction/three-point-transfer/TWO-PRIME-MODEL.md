# Two omitted supplies: harmonic mass and arithmetic profile

The two-prime product has a computable smooth density and a modulus-dependent
residue profile. We prove an absolute harmonic-mass comparison, including
short end fragments, uniformly for moduli bounded by any fixed power of L.
It also handles slowly varying additive and Mellin twists. This is an
elementary deduction from the prime number theorem in progressions, not a
prime-product U3 theorem or a Liouville cancellation estimate. No novelty is
claimed. Full centering and the midpoint moment M remain unproved.

This continues [the exact-weight singleton result](SINGLE-PRIME-CENTERING.md)
at `b9e28ebd4cb801d02fccce81041d4b88217e58f4`. Keep the actual groups and
weights of [CENTERING.md](CENTERING.md), with the fixed-J limit of
[PARAMETERS.md](PARAMETERS.md#fixed-count-order-of-limits). The result below
does not require GRH; earlier Liouville and singleton inputs retain their
stated GRH and source assumptions.

## Definitions and claim

Fix J>=2, W and two different omitted supplies i<j. Set B=L^.995 and
Y_k=B exp(6Wk). Supply k consists of primes p=1 mod5 with
Y_(k-1)<=log p<Y_k, as in [the pinned source definitions](FINDINGS.md#source-and-scope).
The finite exclusions dividing h*l=2 are absent at these scales. Put

```text
f_k(u) = 1_[Y_(k-1),Y_k)(u)/u,
rho(z) = (1/16)(f_i*f_j)(log z)
       = (1/16) integral_{max(Y_(i-1),log z-Y_j)}
                         ^{min(Y_i,log z-Y_(j-1))}
                         du/[u(log z-u)].                         (1)
```

The last integral is zero if its upper endpoint is at most its lower
endpoint. There is no factor 1/2: the disjoint supplies label the factors
uniquely. In particular, integral rho(z) dz/z=(3W/2)^2.

Let D>0 be fixed. The sieve/residue modulus below is called Q; it is
distinct from the source's padding-prime set and from the padding integer q.
For any integer Q with 5|Q and Q<=L^D define

```text
H_Q = {c mod Q : gcd(c,Q)=1 and c=1 mod5},
b_Q(n) = (4Q/phi(Q)) 1_{n mod Q in H_Q},
w_Q(n) = b_Q(n) rho(n)/n.                                (2)
```

Here |H_Q|=phi(Q)/4, so b_Q has mean one over a period. Q need not be
squarefree. When Q is the product of primes <=w, (2) is precisely
4*1_{n=1 mod5}*Lambda_w(n) times rho(n)/n.

Write the full product harmonic measure as
mu=sum_{r in P_i,p in P_j} (rp)^(-1) delta_(rp), and the discrete model
as mu_Q^0=sum_{n>=1} w_Q(n) delta_n. There is c>0, allowed to depend on
fixed D,J,W, such that, for all sufficiently large L, all these Q and
every real interval K,

```text
sum_{c mod Q} |mu(K intersect (c mod Q))
                  - mu_Q^0(K intersect (c mod Q))|
 <= E(L),             E(L)=exp(-c sqrt(B)).              (3)
```

Constants and starting thresholds may depend on D,J,W. Reducing c absorbs
fixed constants and powers of L. No effective numerical threshold is claimed.
Intervals may be arbitrarily short and may meet a support endpoint. This is
an interval-discrepancy statement, not total variation between the measures:
it does not compare their integrals against arbitrary bounded functions.

## Proof of the profile and the absolute error

The arithmetic input is the prime progression estimate in
[Vaughan's Math 568 instructional Chapter 11, Corollary 21, equation (36),
printed p.378](https://personal.science.psu.edu/rcv4/568s20/568chapter11.pdf#page=40).
For each fixed A>0 it bounds theta(x;Q,c)-x/phi(Q) by
O_A(x exp(-c_1 sqrt(log x))) when Q<=(log x)^A and gcd(c,Q)=1.
This is unconditional; its constants need not be effective.

Take A>D/.995. Every prime in the supplies exceeds exp(B), so the source
range includes Q<=L^D throughout partial summation. Multiplication by
1/(x log x) and integration give, uniformly for B<=u<v and reduced c,

```text
sum_{u<=log p<v, p=c mod Q} 1/p
 = (1/phi(Q)) integral_u^v ds/s
   + O_D(exp(-c_2 sqrt(B))).                            (4)
```

Endpoint atoms cost at most exp(-B). The integrated error is bounded by a
constant times integral_B^infinity exp(-c_1 sqrt(s)) ds/s, which is absorbed
by a smaller c_2. The same estimate holds after intersecting with either
supply band, regardless of the intersection's length.

For c in H_Q define the log-coordinate measure mu_(k,c) of reciprocal
primes in supply k and class c. Its continuous model is
nu_(k,c)=f_k(u)du/phi(Q). Each has total mass O_W(1); (4) bounds their
discrepancy on every interval. In a product class c in H_Q, sum the
convolutions mu_(i,a)*mu_(j,c/a) over a in H_Q. Replace the first measure
by nu_(i,a), and then the second by nu_(j,c/a). At either replacement,
fixing the other log coordinate leaves one interval. Integrating the
uniform interval error against the other positive measure gives
O_W(exp(-c_2 sqrt(B))) per pair of residue classes. No division by a
slice mass, and no assumption that a slice has positive length, occurs.

There are |H_Q| ordered residue factorizations for each c in H_Q. Thus
the continuous product main term in that class is

```text
(|H_Q|/phi(Q)^2) (f_i*f_j)(t) dt
 = (4/phi(Q)) rho(exp(t)) dt.                           (5)
```

Other classes have zero actual and model mass: all supply primes exceed Q
eventually. Summing replacement errors over all classes costs at most Q^2,
a fixed power of L. It is absorbed into the exponential in (3).

It remains to pass from (5) to the discrete model. This step preserves the
full shape of rho; freezing it across a bin is not justified near an end.
Indeed ||f_k||_1=6W and TV(f_k)<=2/B, so

```text
||rho(exp(t))||_infinity + TV_t(rho(exp(t))) <<_W 1/B.
```

The function g(z)=rho(z)/z is supported above exp(2B). Consequently
||g||_infinity+TV(g)<<_W exp(-2B). On one residue class the counting
discrepancy from dz/Q is O(1); summation by parts on any interval K
therefore costs O(||g||_infinity+TV(g)). Multiplying by 4Q/phi(Q) and
summing over |H_Q| classes gives total quadrature error
O_W(Q exp(-2B)). This too is absorbed in (3). These bounds include
the jumps from restricting to K. This completes the deduction.

## Normalization in the original group law

For each actual group g with omitted set {i,j}, let K_g be its unsplit
product bin and put

```text
m_g = mu(K_g),       m0_g = mu_Q^0(K_g),
a_g = u(q)/(q d'),   Y_g = T_bin/(q d').
```

The modulus Q is fixed for this comparison across groups. The conclusions
are uniform in its allowed range. One may include geometrically eligible
empty groups; (3) still holds. In particular |m_g-m0_g|<=E(L).

Use the existing count, with ell_ij=(Y_i-Y_(i-1))+(Y_j-Y_(j-1)) and
N_ij=2+ell_ij/eta:

```text
(sum_g a_g)/S0 <= 2 N_ij/(V_i V_j) <<_{J,W} L.
```

It follows that sum_g a_g |m_g-m0_g|/S0 <<_{J,W} L E(L).
Discard only groups for which m0_g<sqrt(E(L)). Their original actual
weighted mass divided by S0 is O_{J,W}(L sqrt(E(L))). On every remaining
group,

```text
m_g/m0_g = 1+O(sqrt(E(L))).                              (6)
```

This pays normalization and low-overlap endpoints in the original mass
law, rather than assuming a lower bound for every individual bin. It does
not authorize replacing mu by mu_Q^0 inside P(v,z). The origin cutoff Y_g
has not been altered or averaged independently of g.

## A restricted additive and Mellin comparison

There is one useful extension of (3). For a bin K_g contained in
[Z,Z exp(eta)], write e(x)=exp(2*pi*i*x) and take

```text
F(z)=e(a z/Q + beta z) z^(it),
a an integer, beta,t real, |beta| Z+|t| <= L^D.
```

On a fixed residue class the rational additive factor is constant. The
remaining smooth factor has modulus one and variation
O(|beta| Z+|t| eta) on the bin. Stieltjes partial summation in (3) gives

```text
|integral_{K_g} F(z) d(mu-mu_Q^0)(z)|
 << E(L)(1+|beta| Z+|t| eta).                            (7)
```

Thus the original a_g-weighted aggregate of these absolute errors, divided
by S0, tends to zero, uniformly in the displayed parameter ranges. The
polynomial factors are paid by E(L). This compares with a model; it does
not say either individual twisted sum is small.

The model depends on Q. A comparison using Q containing a new prime does
not automatically establish (7) with one previously chosen b_w: their
residue profiles can differ. Nor does (7) treat arbitrary additive
frequencies, rapidly varying Mellin twists or nilsequences. Those are
genuine additional analytic obligations.

## Next gate and limitations

Subsequent result: [the finite descent assembly](TWO-PRIME-DESCENT.md)
now gives the two-supply U3 replacement input under Dirichlet GRH and
the cited structural theorems. It combines this note with selection and
progression comparison. The open gates described here record the
scope before that assembly; full centering, RMS and M remain separate.

The follow-up below pays a stronger normalization and model-level
comparison. The subsequent [component-selection note](TWO-PRIME-SELECTION.md)
now handles both product and model branches while preserving the same phase.
The later [progression comparison](TWO-PRIME-PROGRESSIONS.md) pays the
larger-modulus arithmetic estimate under Dirichlet GRH. Its assembly with
geometric correlation transfer and the abelian terminal case remains open.
Do not promote interval discrepancy to product U3.

The previously checked nonabelian input is
[Teravainen, arXiv:2610.03707v2, Proposition 5.2](https://arxiv.org/html/2610.03707v2#S5).
Restricted prime indicators satisfy its coefficient moment conditions.
At fixed J,W the factor sizes are fixed positive powers of the product
scale. For fixed nilmanifold degree and dimension, bins of length at least
the product scale divided by L pay its length alternative when the
complexity and inverse correlation parameter are bounded by fixed powers
of the logarithm of that scale. More generally one must pay
log(Q_TypeII)=o(log(product scale)) for the theorem's actual Q_TypeII;
growing dimension cannot silently be included in this check.
Its other conclusion is a lower-step factorization of a correlating
nilsequence, not prime-product cancellation. Its prime/model conclusions
cannot simply be reassigned to this restricted convolution.

The alternate conditioning route also remains unpaid: holding r fixed
creates averages of lambda(v+r*m), while the used Fourier theorem is for
unit steps. An additive residue filter can lose r; embedding a normalized
slice into a field at product scale can lose sqrt(r) in U3. Neither loss
is paid by the singleton certificates. These failed substitutions are
not impossibility results for the product problem.

## Shape cut with a controlled mass cost

The exponentially small cutoff used for (6) is adequate for mass comparison,
but can permit huge pointwise heights. Even the alternative m0_g>=L^(-K),
K>1 fixed, only gives polynomial height: its discarded mass is
O(L^(1-K)+L E), and retained relative mass error is O(L^K E). A stronger
cut controls the smooth multiplier independently of L, which is useful
when a small sieve level is fixed before the scale limit.

Fix tau>0, J,W and w>=5, and put P_w=product_(ell<=w) ell. In this section
m0_g is the exact model mass for b_(P_w). Write r(s)=rho(exp(s)). In
addition to the bounds above, convolution of the distributional derivatives
gives

```text
Lip(r) <= TV(f_i)||f_j||_infinity/16 << B^(-2),
TV(r') <= TV(f_i)TV(f_j)/16 << B^(-2).                    (8)
```

These allow derivative kinks; no unproved smoothness is assumed. Work
with each full real source bin K=[a,a exp(eta)), before integer rounding.
Discard the bin if inf_{s in log K} r(s)<tau/B. On such a bin,

```text
r(s) <= tau/B + O(eta/B^2).
```

For fixed padding q,d', the log bins are disjoint. The support of r has
length O_{J,W}(B), so the continuous harmonic mass of all discarded bins
is O_{J,W}(tau+B^(-1)). Multiply by the original a_g, sum q,d', and use
S0>=S V_*/2 and V_i,V_j>=W. The original actual discarded mass obeys

```text
(1/S0) sum_{discarded g} a_g m_g
 <<_{J,W} tau+B^(-1)+L E(L).                            (9)
```

The last term uses the uniform absolute interval comparison. It also pays
integer endpoints and bins meeting a support boundary. Thus (9) bounds
the discarded centering contribution and, since |R_g|<=1, the discarded
RMS-square numerator. Division by the full-law mass (2^J-1)S0 gives its
corresponding probability-law bound. This is a mass cut, not cancellation.

Every surviving full bin has h=|K intersect Z| comparable to eta*a and
rho(n)>=tau/B. Periodic quadrature and (3), at fixed w, imply

```text
m0_g >= c*tau*eta/B,  m_g/m0_g = 1+O_{J,W,tau,w}(B E(L)). (10)
```

Here and below L is sufficiently large depending on the fixed parameters.
Choose a prime field size p with 5h<p<10h and translate its supported
coordinate to k=n-ceil(a). The two mean-one weights are

```text
nu_g(k) = p*1_{n=rp', r in P_i, p' in P_j}/(m_g*n),
sigma_g,w(k) = p*b_(P_w)(n)*rho(n)/(m0_g*n),              (11)
```

on the bin, zero elsewhere. They have heights O_{J,W,tau}(B) and
O_{J,W,tau}(log(2w)), respectively. The density envelope
Omega_g(k)=p*rho(n)/(m0_g*n), on the bin, has an extension to the field
with Fourier coefficient sum O_{J,W,tau}(1), independent of L and w
once the periodic mass estimate holds. To see this, use a smooth cutoff
equal to one on the bin and supported in a surrounding interval of
length O(h), inside the field. Equations (8), (10), and h comparable to a
give size and total first difference O_{J,W,tau}(1), and total second
difference O_{J,W,tau}(1/h). Two discrete summations by parts give a
summable inverse-square Fourier bound. The distributional estimate in
(8) pays the possible derivative kinks.

This envelope bound applies to retained FULL bins. Subintervals selected
later by an inverse or factorization argument must retain this original
normalization; they cannot be renormalized at no cost.

## Conditional comparison of sieve levels

This paragraph assumes Dirichlet GRH and the source prime-uniformity
theorem, unlike the unconditional mass statements (1)--(10). Let z>=w
be a larger sieve cutoff with z<=exp((log a)^(.1)). Write b_z for
4*1_{n=1 mod5}*Lambda_z(n), and likewise b_w. The source
[Theorem 1.1](https://arxiv.org/html/2610.03707v2#S1) and triangle give

```text
||Lambda_z-Lambda_w||_U3(K)
 << w^(-1/32)+z^(-1/32)+exp(-(log a)^c).                 (12)
```

Retained full bins have a fixed positive width ratio, so the theorem's
a^(5/8+epsilon)<=h<=a condition holds. Under GRH its exceptional models
are the pure Cramer models. A possible integer shift of a changes neither
the permitted scale nor the constants.

Apply the mod-5 mask as a sum of five integer linear phases, then transfer
the sharply supported integer cubes to F_p as in the singleton proof.
Multiplication by Omega_g costs its bounded Fourier sum. Consequently,
with the SAME denominator m0_g from the w-model,

```text
||1_K p*rho(n)(b_z(n)-b_w(n))/(m0_g*n)||_U3(F_p)
 <= C_{J,W,tau} [w^(-1/32)+z^(-1/32)+exp(-(log a)^c)].    (13)
```

No huge-primorial quadrature is used for the z-model. The bound of the
mean by U3 also bounds |m_z/m0_g-1| by the right side, where m_z is its
exact harmonic model mass. If that bound is less than 1/2, adjusting
the z-model to mean one costs at most that bound in field L1. This pays
normalization in correlations against bounded tests; it is not an
inference from small L1 to small U3.

Thus model-level replacement costs tend to zero by fixing tau, choosing
w sufficiently large, and then taking L sufficiently large and z>=w
in the permitted range. Constants may depend on tau and J. The discarded
mass (9) is then handled by taking tau to zero. This proves a comparison
between two sieve MODELS, not between the prime product and either model.

## Inverse-theorem ledger and subsequent component selection

The weights in (11) retain the actual origin prefix Y_g. The usual origin
translation over h terms costs O(h/Y_g)=O(1/X0) and produces the same
three bounded progression factors as in the singleton proof. A small U3
norm for nu_g-sigma_g,w would therefore be a sufficient replacement
input. It is still unproved.

One can also apply the following ledger to nu_g minus the z-model with
the COMMON denominator m0_g: (13) transfers a fixed failed threshold
after w is chosen sufficiently large. If log z<=B^theta for fixed
0<theta<.1, its pointwise height is still O_{J,W,tau}(B). This avoids
inferring a U3 normalization repair from the separate L1 estimate.

If that field norm exceeds a fixed epsilon>0 on a retained bin, divide
the difference by H0=C_{J,W,tau,w} B to make it 1-bounded. Exact cube
lifting gives an interval-norm lower bound at least epsilon/H0; no growing
field-modulus factor is lost. Source Lemma 3.9 then supplies degree and
step at most two, with

```text
D0 <= [log(2H0/epsilon)]^A3,
log M0, log(rho0^(-1)) <= [log(2H0/epsilon)]^A3.          (14)
```

Source Lemma 3.10 applies to this normalized difference and costs at most
(M0/rho0)^(D0^C3) in its vertical reduction. Hence the dimension is a
power of log L, while complexity and inverse correlation are generally
exp((log L)^C), not a fixed power of L. A fixed number of further costs
R -> R^((D0+2)^C) would preserve that class. This is a conditional
parameter calculation, not permission to reuse the prime-specific
step-descent Proposition 7.1 for a different arithmetic function.

The first product handoff isolated by this ledger was to select a valid Type II product
component OR a Type I model component correlated with the same new
vertical phase, while retaining correlation of the original difference
with that phase. Removing the common harmonic factor by partial summation
can select a prefix. Splitting product from model then gives a branch;
it does not guarantee the product branch. The model's trivial mass bound
cannot exclude it at the small correlation scale in (14).

The subsequent [selection statement](TWO-PRIME-SELECTION.md) pays this
step using separate progression witnesses with the same phase, including
the density envelope, dyadic factor splits, mod-5 restriction and sieve
truncation. The [progression follow-up](TWO-PRIME-PROGRESSIONS.md) now gives
the arithmetic comparison at the resulting parameter range, under Dirichlet
GRH. A complete descent with geometric transfer and the abelian terminal
case remains to be assembled. Neither full product U3, arithmetic RMS nor
M follows from these refinements.

Prepared on 2026-12-02 in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. /root derived and synthesized
the growing-modulus and twist formulation; /root/binary_transfer_audit
derived and checked harmonic convolution, residue counts and mass truncation;
/root/derivative_check checked the model, variation and uniformity;
/root/derivative_audit checked the primary progression and Type II statements.
These are preparation contributors, not independent lab reviewers. Source
authors retain their attribution. This is written mathematics, not an
experiment, compiled formal proof or full audit of the cited source proofs.

For the shape-cut follow-up, /root/binary_transfer_audit and
/root/derivative_check derived and checked the discarded mass and stable
envelope bounds; /root/derivative_audit checked the actual inverse and
vertical-reduction parameters and the missing same-phase handoff; /root
synthesized the model-level comparison and the stated limits.
