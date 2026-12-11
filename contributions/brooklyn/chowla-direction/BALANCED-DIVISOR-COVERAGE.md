# Balanced-divisor coverage with the original candidate weights

Contributor deduction, December 11, 2026. This pays an unsigned reduction:
outside a small amount of the ORIGINAL weighted candidate mass, both
Liouville arguments admit a selected factorization whose four factors
exceed the source prime band. Signed cancellation remains unproved.

We adopt the bounded-dimension reducing-weight sieve and coefficient bound
from OpenAI's joint-Dickman source at commit
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections):
[arithmetic.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/arithmetic.tex),
blob `5e063702f402648aaf6a954f75212e6d29bea338`, weighted-sieve lemma and
equations (7)-(8); and
[graph.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/graph.tex),
blob `3fc64698f1ac27dda89aeea8ecde6067fcf49266`, equation (17).
The relevant source arguments were inspected, but no complete source proof
or proof-assistant build is independently validated here.

## 1. Actual weight and the bound

Keep positive h<=T and pairwise coprime, rough, squarefree a,b,c, with

```
a=b+hc, exp(B)<=c<=exp(2B), Tc<=a,b<=2Tc,
cn-bk=1, m=n+hk, u=bm, u+h=an.
w=B^-1 A(a)A(b)A(c) K(k)K(n)K(m)
       *rho0(log c/B)*Psi_s(a/(Tc),b/(Tc)).                 (1)
```

All original regularity/support gates remain in w. Additional retained
factors in [0,1] can only decrease the positive estimates. Let I have length
X in a fixed positive compact multiple of X, as required by the original
smooth supports after writing ambient X=T*x_source. Write E_u for the uniform average on I. Then
P=bk+2=cn+1 and Q=ak+2=cm+1 are comparable to Y=X/T.
Use T=floor(B^.32), P0=B^1000, R=B/log P0.

Fix theta with 5/8<theta<2/3 and let X tend to infinity with
B=floor((log X)^theta). This is a joint limit, not an iterated limit
holding B fixed. Then B=o(log X) and log X/(P0 log P0)=o(1).
For all sufficiently large X, uniformly for 0<delta<=1/3,

```
E_u sum_h sum_atoms w*1_{P or Q has no divisor
                         in [value^delta,value^(1-delta)]}
 <= C*(delta+1/log X)
    + C B^(3*abar-1) R^(3/2) T^2 exp(4B)
                         X^(-(1-delta)/5).               (2)
```

Here A<=B^abar is any fixed valid cap for large B (abar=.16 is sufficient
with the source's fixed sufficiently small regularity tolerance).
Constants depend on fixed theta, supports, smooth bounds and the fixed
regularity parameters, not delta,X or B. The error is
X^(-2/15+o(1)). In particular shrinking delta
pays original weighted coverage, without a K supremum loss in the main
term. This does not establish a signed estimate or separability of gates.

## 2. Source weights

The source definitions are

```
A0(a)=(log P0)*R^(1/2)*mu^2(a)*2^-omega(a)*1_rough,
A=A0*1_regular,
K0(v)=R^(1/2)*2^-omega_P(v), K=K0*1_regular,
P={primes P0<p<=exp(4B)}.
```

Here mu is the Moebius function, omega counts distinct prime divisors,
omega_P restricts that count to the indicated prime band, and rough means
no prime divisor<=P0. The regularity flags are precisely the source's
fixed prefix-count and tail-count flags. Their detailed shape is not used
in the coverage upper bound: they are retained in the original weight,
and only discarded in positive majorants. Their only quantitative input
is the stated source cap for A. The smooth factors in (1) are
nonnegative and have a fixed uniform upper bound.

## 3. Exact cofactor progression

For 0<delta<=1/3, absence of a divisor in the inclusive balanced band is
equivalent to a unique prime pi>value^(1-delta). If all prime factors are
below value^delta, multiply them until first crossing that threshold;
the resulting divisor is below value^(2delta)<=value^(1-delta).
Conversely a larger prime has cofactor below value^delta and precludes
all divisors in the band.

For bad P=r*pi, r<=C Y^delta and

    r*pi=2 mod b, r*pi=1 mod c.                           (3)

Since b is odd, r is a unit modulo bc and pi lies in one reduced class
pi0 modulo bc. Otherwise there is no contribution. Writing pi=pi0+bc*t,

```
k=(r*pi-2)/b        =k0+rc*t,
n=(r*pi-1)/c        =n0+rb*t,
m=(a*r*pi-2a+b)/(bc)=m0+ra*t,
u=bm               =u0+abr*t.                           (4)
```

Hence I gives a t interval of length L=X/(abr), up to O(1) rounding.
Uniformly L>=X^(1-delta)*exp(-O(B)), so log L is comparable to log X.
Dropping other actual gates is permitted for this positive upper bound.

## 4. Four-form weighted upper sieve

The adopted arithmetic weighted-sieve lemma bounds an interval count by
`C L*product(local averages)+O(L^(4/5))` for at most four reducing residue
conditions per prime and sieve limit Z<=L^c4. Choose fixed c4<=1/10
below the source constant. The full K
band exp(4B) is below Z=L^c4, whereas the actual bad prime pi>Z. Thus its
primality permits excluding pi=0 modulo every prime<=Z.

This input is uniform in the locations and coincidences of the specified
residue classes; no bound on the affine coefficients themselves is needed
once they are converted to their residue classes. The number of classes
is always at most four. Replacing the real length L by its ceiling changes
the displayed bound by an absorbed O(1), since L tends to infinity
uniformly over all parameters under consideration.

Keep this prime exclusion at every prime not dividing bc, including
primes dividing r. At primes dividing bc the progression is a unit and
the condition is absent. This costs only bc/phi(bc)=O(1), by roughness.

At a band prime ell not dividing rabc(2a-b), the four roots in the pi
coordinate are

    0, 2/r, 1/r, (2a-b)/(ar).                            (5)

They are distinct, since the other potential collision involves a-b=hc
and ell>P0>h. Give weight 0 to the prime root and weight 1/2 to the three
K roots; their exact average is 1-5/(2ell). At exceptional band primes
drop only the K reductions, keeping the prime exclusion when nondegenerate.
Their total multiplicative loss is bounded by

    exp(C sum_{ell|rabc(2a-b),ell>P0}1/ell)
      <= exp(C log X/(P0 log P0))=O(1).                  (6)

No r/phi(r) factor occurs: prime exclusions at small divisors of r remain
present, and K has no factors below P0. Factoring ordinary band averages
as `(1-1/ell)*(1-3/(2ell))*(1+O(ell^-2))`, Mertens' bounds give product
at most `C/(log L)*R^(-3/2)`. Multiplying by the K0 normalization yields

    sum_(actual t,pi prime) K(k)K(n)K(m)
       <= C L/log L + C R^(3/2)*L^(4/5).                 (7)

For bad Q interchange the endpoints. The exceptional factor becomes
2b-a, which cannot vanish since a=2b contradicts gcd(a,b)=1 on these
supports. Its absolute size is exp(O(B)). The prime progression is modulo
ac, and u=b(Q-1)/c again has step abr. All estimates are unchanged.

## 5. Sum the actual weights, including errors

Sum (7)/X over r<=C Y^delta, using log L>=c log X:

```
sum_r (L/X)/log L <= C*(delta+1/log X)/(ab),
sum_r R^(3/2)*L^(4/5)/X
 <= C R^(3/2)*X^(-1/5)*(ab)^(-4/5)*Y^(delta/5).            (8)
```

On each dyadic c~C box, source equation (7) and ab~T^2 C^2 give

    sum_(a=b+hc) A(a)A(b)A(c)/(ab) <= C*Sigma(h)/T.

There are O(B) boxes, canceled by 1/B in (1). Here
Sigma(h)=product_(p|h)(1+C2/p) for a fixed source constant C2, with
sum_(h<=T)Sigma(h)=O(T). Thus the main term is C(delta+1/log X), with
no residual power of B or T. For the error, count O(T exp(4B)) coefficient
triples per h and O(T^2 exp(4B)) in total. Bound the coefficient product
by B^(3abar), retain 1/B, and use (ab)^(-4/5)<=1 and
Y^(delta/5)<=C X^(delta/5). This proves exactly the remainder in (2).
The union of the P and Q exceptions costs only a constant factor.

## 6. Consumer, useful factor range, and scope

Put D_h=sum_atoms w*lambda(P)*lambda(Q), and assume the original unsigned
row cap sum_h sum_atoms w<=L_B. Deleting the bad atoms gives D_good,h.
The difference between E_u sum_h |D_h|^2 and E_u sum_h |D_good,h|^2 is
at most 2L_B times the right side of (2); the h-averaged version has an additional1/T. No adaptive
cap is recomputed. For constant L_B and any delta->0 the former is o(1).
For polynomial L_B its explicit factor must be paid by delta.

A useful choice is delta=B^(-1/2) and 5/8<theta<2/3. Then
the total original bad mass is O(B^(-1/2)+1/log X)+X^(-2/15+o(1)).
Even an additional M=O(T)=O(B^.32) consumer factor is paid:
O(B^(-.18)+T/log X)+X^(-2/15+o(1)) tends to zero. All four selected
factors, the divisor and complementary divisor of P and Q, are at least

    exp((1+o(1))*log X/sqrt(B)) >> exp(4B),

because 1-theta/2>theta. A least-divisor selector makes each factorization
unique outside the deleted mass. This is a factor-size statement, not
a quantitative Type II theorem.

For a fixed capped symmetric M-by-M signed graph H, let H_good delete
these atoms while keeping all other masks fixed. If both unsigned row
caps are the fixed constant L, the direct normalized cut change is at most
M^-1 sum_ij |(H-H_good)_ij|. Its expected value is O(e_B), where e_B is
the right side of (2). Telescoping ten matrix factors also gives

    |Tr(H^10)-Tr(H_good^10)|
      <= 10 L^9 sum_ij |(H-H_good)_ij|.

Indeed each entry in a product of nine capped matrices is at most L^9 in
absolute value. Since each of the M rows has expected deleted mass O(e_B),
the expected trace difference is O(L^9 M e_B), paid by the chosen delta.
Origin shifts by O(M) only enlarge the fixed macroscopic interval; the
same coverage bound applies. This is a deletion estimate, not a small
bound for the retained trace. Recomputing degree gates, heavy records or
other adaptive masks is a different operation and is not covered.

The source selectors, h dependence, quotient regularity and common
origin remain. Writing P=d_P e_P and Q=d_Q e_Q with the least-divisor
rule preserves the two signs exactly as
lambda(d_P)lambda(e_P)lambda(d_Q)lambda(e_Q). The new factors satisfy

    a*d_P*e_P - b*d_Q*e_Q = 2hc,
    c'*b*(Q-1) = c*b'*(Q'-1)   for a common origin.

The next unpaid estimate is cancellation with these actual joint weights
and selected-factor gates. A shrinking delta supplies no fixed-power
factor theorem for free. In particular this note does not remove the
coefficient-separation or common-origin energy requirements of a proposed
dispersion argument. An h-averaged unsigned square may already be o(1)
under the row cap; that alone would not prove signed cancellation.

## 7. Preparation checks and attribution

Two preparation contributors checked the actual four-root argument,
normalization, total errors and consumer costs. Exact local controls
checked 9,999 integers for the delta=1/3 divisor criterion, 7,842 ordinary
prime local averages and 3,042 exceptional-prime majorants for both P and
Q. These controls verify finite algebra, not the asymptotic sieve input.
The source bytes were checked against the pinned blobs; the local copies
differed only by one additional terminal newline.

Brooklyn Rose Ludlow supplied the research agenda. Source authors retain
credit for the adopted sieve and coefficient bounds. Contributor session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`: `/root` proposed factoring
both decorated arguments and the coverage target, checked local algebra,
and chose delta=B^(-1/2); `/root/codec_design_review` derived the weighted
four-root sieve and total bound; `/root/continuation` derived a scalar
fallback and checked the weighted proof and consumer costs;
`/root/derivative_audit` independently checked the progression, local
factors, uniformity and total error. This is contributor preparation,
not independent lab assessment, a novelty claim or a Chowla proof.
