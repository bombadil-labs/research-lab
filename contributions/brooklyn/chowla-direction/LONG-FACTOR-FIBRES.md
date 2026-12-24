# Long potential factor fibres after a paid weighted deletion

Contributor deduction, December 11, 2026. Under the adopted source sieve
and coefficient estimate below, a further original-weight deletion of
size O(B^(-1/2)+1/log X)+X^(-1/10+o(1)) removes near-square canonical
factorizations. Its fixed-cap trace cost is o(1), including the
unnormalized tenth trace. After orienting each retained factor pair,
every compatible cross-pair that occurs has a bare origin progression
with at least exp((2-o(1))*log X/sqrt B)-1 potential points.

This is a count before the remaining masks. Those masks may retain very
few points; no occupied-fibre density or signed Liouville cancellation is
proved. The result extends [BALANCED-DIVISOR-COVERAGE.md](BALANCED-DIVISOR-COVERAGE.md)
and [SELECTED-FACTOR-INTERFACE.md](SELECTED-FACTOR-INTERFACE.md), and is
compatible with the fixed-order replacement in
[FIXED-WORD-MASK-TRANSFER.md](FIXED-WORD-MASK-TRANSFER.md).

## 1. Adopted inputs, original measure and exceptional set

We adopt the reducing-weight sieve and three-coefficient bound from
OpenAI/math commit
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections):
[arithmetic.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/arithmetic.tex),
blob `5e063702f402648aaf6a954f75212e6d29bea338`, weighted-sieve lemma
and equations (7)–(8); and
[graph.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/graph.tex),
blob `3fc64698f1ac27dda89aeea8ecde6067fcf49266`, equation (17).
The relevant source arguments were inspected. This deduction is
conditional on those inputs as stated; no complete upstream proof or
proof-assistant build is independently certified here.

Fix 5/8<theta<2/3, the source regularity parameters and smooth supports.
Let

    B=floor((log X)^theta), T=floor(B^.32), P0=B^1000,
    R=B/log P0, Y=X/T.

The origin interval I has length X in a fixed positive compact multiple
of X, and E_u means X^-1 times its integer sum. For positive h<=T retain
all original atoms and fixed masks:

    a=b+hc, exp(B)<=c<=exp(2B), Tc<=a,b<=2Tc,
    a,b,c pairwise coprime, rough, squarefree and regular,
    cn-bk=1, cm-ak=1, m=n+hk, u=bm, u+h=an,
    P=bk+2=cn+1, Q=ak+2=cm+1,
    w=B^-1 A(a)A(b)A(c) K(k)K(n)K(m)
       *rho0(log c/B)*Psi_s(a/(Tc),b/(Tc)).             (1)

Rough means no prime divisor at most P0. All additional original [0,1]
masks may remain in w. The smooth factors are nonnegative and uniformly
bounded. The definitions are K0(v)=R^(1/2)2^(-omega_band(v)) and
K=K0*1_regular, with band P0<p<=exp(4B). A<=B^abar with fixed abar=.16
is sufficient for the stipulated small source tolerance. P,Q are
comparable to Y uniformly on these supports.

For 0<eta<=1/6, let E_eta(z) mean that z has ANY prime divisor pi in
[z^(1/2-eta),z^(1/2+eta)]. We first prove the uniform estimate

    E_u sum_(h,actual atoms) w*1_(E_eta(P) or E_eta(Q))
      <= C(eta+1/log X)
       + C B^(3abar-1) R^(3/2) T^2 exp(4B)
                                    X^(-1/10+eta/5).   (2)

Constants depend on fixed supports and regularity parameters, not eta.
The remainder is at most X^(-1/15+o(1)). Counting any such prime divisor
is a positive majorant, not an assertion of uniqueness.

## 2. The larger-cofactor sieve and its complete error

For P=r0*pi with pi in the exceptional band, r0 is in that band too.
There are fixed c0,C0>0, uniform in eta, with

    c0 Y^(1/2-eta)<=r0<=C0 Y^(1/2+eta),
    sum_(r0 in this interval)1/r0<=2eta log Y+O(1).     (3)

The O(1) covers rounding and eta tending rapidly to zero. It is essential
to retain the lower endpoint for the main term.

P=2 mod b and P=1 mod c force (r0,bc)=1 or no contribution. The prime
is in one reduced class pi=pi0+bc*t, and exactly

    (k,n,m)=(k0,n0,m0)+r0*(c,b,a)*t,
    u=u0+ab*r0*t.

Thus the parameter interval length L=X/(ab*r0) satisfies

    L>=X^(1/2-eta)exp(-O(B))>=X^(1/3)exp(-O(B)).        (4)

The adopted interval sieve gives C L times its product of local averages,
plus O(L^(4/5)), for at most four reducing residue conditions per prime
up to Zs<=L^c4. Its constants are uniform in their positions and
coincidences. Choose fixed c4 sufficiently small, also c4<1/8, and set
Zs=L^c4. The full K band is below Zs. Every exceptional pi is at least
a fixed multiple of Y^(1/3), hence exceeds Zs for large X. This checks
the new length range rather than reusing the small-cofactor argument.

At a band prime ell not dividing r0*a*b*c*(2a-b), the roots in the pi
coordinate are 0,2/r0,1/r0,(2a-b)/(a*r0). They are distinct: the other
possible collisions involve a-b=hc and ell>P0>h. Weight 0 at the prime
root and 1/2 at each of the three K roots gives average 1-5/(2ell).
At exceptional band primes drop only the K reductions. Keep the prime
exclusion at every prime not dividing bc, including divisors of r0.
Omitting exclusions at divisors of bc costs bc/phi(bc)=O(1); no
r0/phi(r0) penalty appears. The lost K factors cost at most

    exp(C sum_(ell|r0abc(2a-b),ell>P0)1/ell)
       <=exp(C log X/(P0 log P0))=O(1).

All exceptional factors are nonzero. Splitting the ordinary local factor
into the prime-exclusion and three half-weight factors, Mertens bounds
give C R^(-3/2)/log L. Multiplying the K0 normalization yields

    sum_(actual t,pi prime) K(k)K(n)K(m)
       <=C L/log L+C R^(3/2)L^(4/5).                  (5)

Regularity is only discarded in this positive majorant. For Q the prime
class is modulo ac, the origin step is still ab*r0, and the exceptional
factor is 2b-a. It cannot vanish because a=2b contradicts primitivity
and b>1. The same estimate holds.

Since log L is comparable to log X, (3) gives main term
C(eta+1/log X)/(ab) after division by X. The source coefficient estimate
used in weighted coverage gives

    sum_(h,actual records) B^-1 A(a)A(b)A(c)/(ab)=O(1).

Here O(B) dyadic c boxes cancel B^-1, and sum_(h<=T)Sigma(h)=O(T)
cancels the factor 1/T in the dyadic estimate. This pays the main term
of (2), without a K supremum loss.

For the finite remainder, enlarge the cofactor range down to 1:

    R^(3/2)X^(-1/5)(ab)^(-4/5)
          sum_(r0<=C0Y^(1/2+eta)) r0^(-4/5)
       <=C R^(3/2)(ab)^(-4/5)X^(-1/10+eta/5).          (6)

There are O(T^2 exp(4B)) total coefficient records over h. Bound their
A product by B^(3abar), keep 1/B and use (ab)^(-4/5)<=1. This gives
exactly (2). Rounding the parameter interval costs an absorbed O(1)
because its minimum length tends to infinity. Repeated prime powers,
inclusive endpoints and multiple prime divisors cause no omission:
counting representations can only increase this positive bound.

## 3. Why the canonical near-square set is covered

Apply the previous balanced coverage at the exact rational value

    q0=ceil(sqrt B), delta=1/q0.

For a covered integer z, list its prime occurrences in descending order.
Let r be the first prefix reaching z^delta and s=z/r. Both are in
[z^delta,z^(1-delta)]. If this prefix has at least two occurrences, its
last prime is at most the preceding product r_prev<z^delta. Therefore

    r<=r_prev^2<z^(2delta).                            (7)

Repeated primes and equality at the crossing threshold obey the same
strict inequality for the preceding product. If instead the prefix has
one occurrence, r is the largest prime, possibly also dividing s.

Take eta=B^(-1/2). For B>=36, 2delta<=1/2-eta. Consequently the exact
bad selector event min(r,s)>z^(1/2-eta) forces r to be the largest prime
and

    z^(1/2-eta)<r<z^(1/2+eta).                         (8)

Thus (2) pays its deletion. The implication is not an equivalence with
the ANY-prime event. Equality in the retained threshold is not deleted;
prime squares are covered by the bad event. One may instead choose the
exact rational eta=delta: the same argument and asymptotic estimates
hold. These are two different retained sets, not an identification of
their endpoints.

## 4. Original graph consumers and safe substitution order

For either shrinking eta above, the additional original deleted mass is

    e_eta=O(B^(-1/2)+1/log X)+X^(-1/10+o(1)).           (9)

Apply deletion to an atom and its reverse symmetrically, before polynomial
substitution. Keep all original degree, trimming and other masks fixed;
do not recompute them from the changed matrix. Positive deletion preserves
the original fixed unsigned row cap L0. If H_good is the retained
M-by-M signed matrix, normalized cut error is O(e_eta), and for fixed
integer q>=2, trace telescoping gives

    E|Tr(H^q)-Tr(H_good^q)|
       <= C_q L0^(q-1) M e_eta=o(1), M=O(B^.32).       (10)

Each entry of a product of q-1 capped matrices is at most L0^(q-1),
and expected deleted entry mass is O(M e_eta). Origin shifts of O(M)
only enlarge the fixed macroscopic interval. The previous balanced
coverage deletion is charged separately and also has o(1) trace cost.
This is trace comparison, not a bound for the retained signed trace.

The true retained selector is a fixed 0/1 mask. Apply
[FIXED-WORD-MASK-TRANSFER.md](FIXED-WORD-MASK-TRANSFER.md) to H_good
with polynomial degree chosen for this fixed q and aggregate accuracy.
It pays replacement without requiring a row cap for the polynomial
matrix. Only after these comparisons expand the exact selector below.
No Fourier coefficient norm multiplies either approximation error.

## 5. Exact orientation and the extra separation cost

Orient the selected factors as rho=min(r,s), sigma=max(r,s). Equality
cannot survive the retained threshold for z>1 and eta>0. If sigma_pref
is the original canonical prefix indicator, the oriented retained gate is

    [sigma_pref(rho,sigma)+sigma_pref(sigma,rho)]
       *1_(sigma>=ceil(rho^kappa)),
    kappa=(1+2eta)/(1-2eta).                           (11)

The two prefix branches cannot both be 1, by uniqueness of the numerical
prefix. This is a true 0/1 flag, not double-counted factorization.

Let Ystar be an integer upper bound O(X/T) for the products and factors,
and C_Y=2+log Ystar. The preceding prefix expansion costs 2 C_Y^2 per
branch. For G(rho)=min(Ystar+1,ceil(rho^kappa)), the additional comparison
is the row flag 1_(G<=Ystar) times H(sigma-G) on Z/(2Ystar+1), where H
indicates representatives 0,...,Ystar. Its normalized Fourier coefficient
l1 norm is at most C_Y. Therefore the exact costs are at most

    one product: 4 C_Y^3;
    both products: 16 C_Y^6;
    fixed q-atom word: 16^q C_Y^(6q).                 (12)

All separated one-variable factors have magnitude at most 1. This fits
the fixed-word exp(O_(q,E)(B log B)) catalogue, but does not separate the
remaining common-origin masks or prove a coefficient uniformity theorem.
For eta=1/q0, the threshold is integer-only: G is the least integer j
with j^(q0-2)>=rho^(q0+2), capped at Ystar+1. For eta=B^(-1/2), (11)
defines an exact mathematical cutoff; no floating-point certification
of real-power rounding is asserted.

## 6. Exact progression and its potential length

Write P=r*s, Q=v*w with r<s, v<w, using the smaller factors after this
orientation. The original identities give

    (r,b)=(v,a)=(rv,c)=1,
    d=gcd(r,v)=gcd(ar,bv), d|2h,
    bk=-2 mod r, ak=-2 mod v, ak=-1 mod c.

For a compatible cross-pair these congruences give one class
k=k0+(crv/d)*ell. In the ORIGINAL origin coordinate, exactly

    u=u0+D*ell, D=ab*rv/d=ab*lcm(r,v),
    s=s0+(bcv/d)*ell, w=w0+(acr/d)*ell.                (13)

The c factor from integrality of the original origin has already been
paid; the determinant-only line is larger. On an origin interval of
length X the bare progression count N_pot satisfies |N_pot-X/D|<=1.
The original relation a*r*s-b*v*w=2hc and all four Liouville signs are
unchanged. Paired records retain their original common-origin constraint.

For every cross-pair that occurs at a retained origin, let C_*>=1 be a
fixed constant with P,Q<=C_* X/T. Retention and ab<=4T^2 exp(4B) imply

    X/D >= [d/(4 C_*^(1-2eta))]
                 X^(2eta) T^(-1-2eta) exp(-4B).       (14)

Thus N_pot is at least this expression minus 1. For either shrinking eta
above and theta<2/3, its main term is at least

    exp((2-o(1))*log X/sqrt B).                        (15)

It exceeds exp(C B log B) for every fixed C. All four selected factors
also retain the previous lower floor exp((1+o(1))*log X/sqrt B), exceeding
the source prime band. A single retained occurrence supplies the size
bound for its pair, but other points of the progression may fail the
selector, regularity or trimming gates. No positive retained proportion
is asserted. This removes the short POTENTIAL-fibre obstruction only;
weighted moving-coefficient signed cancellation remains unpaid.

For two records sharing the original origin, their compatible bare
progressions intersect with step lcm(D,D'); if incompatible, the
intersection is empty. Separate lower bounds for X/D and X/D' do not
guarantee a long common-origin intersection: their least common multiple
can be much larger than either modulus. Thus the single-record potential
length bound is not a density estimate for the paired nonlinear consumer.

## 7. Preparation and attribution

The separate selector, larger-cofactor sieve and nonlinear-consumer
arguments received contributor preparation checks against their actual
written artifacts. The uniform estimates above use the adopted source
sieve and coefficient bound, not numerical cancellation experiments.
This is not independent laboratory validation or a new proof of Chowla.

Brooklyn Rose Ludlow supplied the research agenda. Root proposed the
near-square deletion route; codec_design_review derived the re-summed
weighted sieve; continuation derived the canonical orientation, gate
budget and exact progression; derivative_audit independently checked
these and assembled the consumer proof. The precursor source authors and
contributors retain the attribution in the linked coverage, selected-factor
and fixed-word notes. Source session:
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`.
