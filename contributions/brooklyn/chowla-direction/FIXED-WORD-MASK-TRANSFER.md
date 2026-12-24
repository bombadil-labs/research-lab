# Fixed-word replacement of the original Chowla quotient masks

Contributor deduction, December 11, 2026. For every fixed integer q>=2
and fixed accuracy exponent A_*>0, the original grouped quotient masks
can be replaced by Boolean polynomials of degree O_(q,A_*)(log B), with

    E_u |Tr(H_J(u)^q)-Tr(H(u)^q)|
       =O_(q,A_*)(B^(-A_*))+X^(-1+o(1)).

The expectation is over the ORIGINAL finite interval of origins, and the
trace is unnormalized. Repeated vertices and repeated atoms are included.
The approximated matrix need not satisfy the original row cap. This
extends the first-moment replacement in
[SELECTED-FACTOR-INTERFACE.md](SELECTED-FACTOR-INTERFACE.md) to fixed
nonlinear consumers, including the second and tenth traces. It does not
prove that either trace is small or supply signed Liouville cancellation.
The order q is fixed before X tends to infinity; there is no assertion
uniform in a growing moment order.

## 1. Source, matrices and grouped polynomial

Use the original weights and regularity at OpenAI/math commit
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections):
[arithmetic.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/arithmetic.tex),
blob `5e063702f402648aaf6a954f75212e6d29bea338`, definitions of A0,K0,
regularity and the pointwise coefficient bound in equation (8); and
[graph.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/graph.tex),
blob `3fc64698f1ac27dda89aeea8ecde6067fcf49266`, equation (17).
These source interfaces were read; this note does not certify the complete
upstream proof or a proof-assistant build.

Fix 5/8<theta<2/3 and all source regularity and smooth-support parameters.
For B=floor((log X)^theta), set

    T=floor(B^.32), M=O(T), P0=B^1000, Z=exp(4B),
    Pband={primes P0<p<=Z}, R=B/log P0,
    j0=floor((1/2+tau)log R).

Average over the integers in a length-X interval I contained in a fixed
positive compact multiple of X; E_u denotes X^-1 times this sum. Offsets
of size O(M) only enlarge that fixed compact range. All statements are
for sufficiently large X, depending on the fixed parameters.

For a positive supported step h=j-i<=T, an actual coefficient record has

    a=b+hc, exp(B)<=c<=exp(2B), Tc<=a,b<=2Tc,
    a,b,c pairwise coprime, squarefree and Pband-supported,
    b | u+i, a | u+j,
    m=(u+i)/b, n=(u+j)/a, k=(cm-1)/a,
    cn-bk=1, cm-ak=1, m=n+hk,
    P=bk+2=cn+1, Q=ak+2=cm+1.

The endpoint incidences give integral k because (h,a)=1. The original
negative orientation is the reversed edge. Unsupported steps and the
diagonal have zero entries. The coefficient regularity implies at most
j0 band prime factors in each of a,b,c. Their stated size supports also
put them below Z for large B. The source caps give A(v),K(v)<=B^abar on their supports,
with fixed abar=.16 sufficient for the stipulated small tolerance.

Write the weight outside the three quotient masks as

    V_(ij,a,b,c)(u)=B^-1 A(a)A(b)A(c)
       *rho0(log c/B)*Psi_(s(u))(a/(Tc),b/(Tc))
       *chi_(ij,a,b,c)(u).

Here chi retains the original fixed [0,1] masks and incidence/support
restrictions. Fixed smooth factors have a fixed uniform bound. If the
already-paid balanced-coverage deletion and canonical prefix selector
are used, their TRUE 0/1 flags are included in chi. They are not
recomputed from an approximated matrix. Let sigma_(ij,a,b,c)(u) be the
original bounded real sign (in particular lambda(P)lambda(Q)). Define

    H_ij(u)=sum_(actual records) sigma_(ij,a,b,c)(u)
                   V_(ij,a,b,c)(u) K(k)K(n)K(m).

Reverse the same atom and masks to define H_ji=H_ij. The proof also
permits fixed bounded masks on a whole expanded word; no independence
of those masks from the origin or coefficients is assumed.

For one record, let S be its colored band-prime hits in k,n,m. At a
band prime p>|h| at most one quotient is divisible by p: the two
determinant identities rule out a hit of k with n or m, while simultaneous
hits of n,m would force hk=0 mod p and give the same contradiction.
Let S_nu be the hits in its nu-th quotient and put

    F(S)=2^(-|S|) product_(nu=1)^3 1_reg(S_nu),
    g(D)=sum_(U subset D)(-1)^(|D|-|U|) F(U),
    F_J(S)=sum_(D subset S, |D|<=J) g(D).

All original prefix and tail flags remain in F. It is supported on
|S|<=3j0, |g(D)|<=(3/2)^|D|, and the true grouped mask is
Kappa=R^(3/2)F(S). For J>=3j0 the finite Boolean identity from
[SELECTED-FACTOR-INTERFACE.md](SELECTED-FACTOR-INTERFACE.md), Section 3,
gives exact equality when |S|<=J and the error bound in (3) below.
This is the same Boolean-Mobius mechanism as
[PRIME-CYLINDER-MASKS.md](PRIME-CYLINDER-MASKS.md).

Define H_J by replacing ONLY K(k)K(n)K(m) in each entry of H by
P_J=R^(3/2)F_J(S). All signs, records, domains and fixed masks remain
identical. In particular H_J is symmetric, but its entries can change
sign and it is not assumed to inherit any row bound.

## 2. Actual fixed-length tuple and its endpoint class

Use the variables and matrices of Section 1. Fix an integer q>=2
before X grows; q=2 and q=10 are the current cases. Let a closed word have vertices
i_0,...,i_(q-1) in[1,M], i_q=i_0, with M=O(T), and nonzero supported
steps h_j=i_(j+1)-i_j. A zero or unsupported edge contributes nothing.
Orient each edge using the original positive/negative-shift convention.

For every edge choose its ACTUAL coefficient record (a_j,b_j,c_j),
a_j-b_j=h_j c_j, and endpoint constraints

    b_j | u+i_j, a_j | u+i_(j+1).

All a_j,b_j,c_j are rough squarefree regular coefficients below exp(4B)
for large B. Compatible tuples give one class u=u0+D*t, where

    D=lcm(a_0,b_0,...,a_(q-1),b_(q-1))<=exp(O_q(B)).    (1)

No records or origins are sampled independently. Repeated vertices and
repeated atoms remain included. The source quotient slopes on this class
are D/b_j,D/a_j,c_j*D/(a_j*b_j), with the appropriate order of the three
quotients. Each is an integer. Every prime dividing a slope belongs to
the union of prime supports of ALL a_j,b_j,c_j. That union has at most

    K0=3q*j0                                           (2)

primes. At such primes there may be deterministic-present quotient bits;
do not reuse the single-record claim that every constant quotient is
nonzero after this stronger endpoint conditioning.

For each ONE record, its three quotient hits remain mutually exclusive
at a band prime, by its two determinant identities and p>|h_j|. At primes
outside the union in(2), there are at most three proper residue roots.
Thus its total colored hit count H is bounded for factorial-moment
purposes by K0 deterministic bits plus the proper-root hits.

## 3. Finite-origin fixed moments of the mask error

Let Kappa=K(k)K(n)K(m), P_J=R^(3/2)F_J(S), and e=P_J-Kappa for one
record, using the grouped Boolean polynomial defined in Section 1. Put j=J+1. Its pointwise bound is

    |e|<=R^(3/2)(J+1)(3/2)^J binom(H,j).               (3)

On the endpoint class(1), finite CRT and the binomial convolution give
for every integer k>=0

    X^-1 sum_(u in I,class) binom(H(u),k)
      <= (K0+mu)^k/(D*k!)
          +(K0+3*pi(Z))^k/(X*k!),
    mu=3 sum_(p in band)1/p=O(log B).                  (4)

For k=0 use the interval count<=X/D+1. For k>0, choose i deterministic
bits and k-i distinct proper-root primes. Their density contribution is
at most binom(K0,i)mu^(k-i)/(D*(k-i)!), while the residue counting error
has the analogous bound with3*pi(Z). Summing i and using
binom(K0,i)<=K0^i/i! proves(4). This upper bound is uniform in the tuple,
including coefficient-prime degeneracies. It charges the finite endpoint
class rather than replacing its distribution by Haar.

For every fixed integer 1<=p<=q,

    binom(H,j)^p
      <=sum_(k=j)^(pj) binom(H,k)binom(k,j)^p
      <=sum_(k=j)^(pj) 2^(pk)binom(H,k).               (5)

Group ordered p-tuples of j-subsets by their union to obtain the first
inequality; no independence is used. When j>=2*2^p*(K0+mu), its main
term in(4) is bounded by

    sum_(k=j)^(pj) [2^p(K0+mu)]^k/k!
      <=2[e*2^p(K0+mu)/j]^j.

After multiplying the factor in(3)^p, choose
J=ceil(C_(q,E) log B) with a sufficiently large FIXED constant for any
desired E>0. This is also >=3j0. Uniformly for every tuple and p<=q,

    X^-1 sum_(u in I,class) |e(u)|^p
       <=B^-E/D + X^-1 exp(O_(q,E)(B log B)).          (6)

The finite remainder uses only degrees<=q(J+1); its prime catalogue
and all prefactors have logarithm O_(q,E)(B log B). The constant can be
large and depends on q,E; there is NO uniform growing-q statement.

## 4. Product replacement retains the 1/D density

The true grouped mask has the pointwise bound
0<=Kappa_i<=B^(3abar), from the three original regularity caps. Expand

    product_i(Kappa_i+e_i)-product_i Kappa_i
       =sum_(empty!=S subset{1,...,q})
                  product_(i in S)e_i * product_(i notin S)Kappa_i.

For r=|S|, arithmetic-geometric mean gives
product_(i in S)|e_i| <=r^-1 sum_(i in S)|e_i|^r.
Using(6) for each r<=q, the total ORIGINAL finite-interval error for this
tuple is at most

    C_q B^(3abar(q-1)-E)/D
      +X^-1 exp(O_(q,E)(B log B)).                    (7)

There is no square-root or qth-root loss in the finite remainder. All
remaining original signs, true0/1 canonical selectors, fixed pair/word
masks and bounded smooth weights can be retained: bound their absolute
value before (7). No approximated-row cap is assumed.

## 5. Total endpoint representation density for a fixed word

Let V be the distinct offsets in the word. At an offset v, let d_v count
the number of endpoint divisors incident there, including multiplicities.
Thus sum_v d_v=2q. Each squarefree coefficient a_j,b_j is a band-supported
divisor of u+v. Ignoring all further restrictions, the number of possible
ordered endpoint divisor choices is at most

    product_(v in V) 2^(d_v*omega_band(u+v)).

The endpoint choices determine c_j=(a_j-b_j)/h_j uniquely since h_j!=0.
Thus there is no additional coefficient multiplicity. Exact finite Haar
counting, used only to sum the algebraic densities1/D, gives

    sum_(compatible coefficient tuples)1/D
      <=product_(p in band)(1+kappa_word/p)
      <<_q R^(kappa_word),
    kappa_word=sum_(v in V)(2^d_v-1)<=2^(2q)-1.         (8)

For large B, P0>M, so distinct offsets give distinct residue roots modulo
every band prime. At any such root exactly one vertex contributes its
factor2^d_v, proving the local factor in(8). This finite Euler product
does NOT replace the arithmetic origin sum: its remainder was already
paid separately in(6). No Liouville or candidate independence is asserted.
Repeated vertices simply change d_v. For q=2 the two endpoint degrees
are2 and kappa_word=6, recovering the prior covariance ledger.

For loopless closed words one can sharpen the crude exponent to
2(2^q-1): each d_v<=q, and convexity gives
2^d_v-1<=(d_v/q)(2^q-1). Either fixed bound suffices here.

## 6. Fully replaced fixed trace: every cost charged

Outside the grouped quotient masks, q atoms contribute q factors1/B,
3q scalar A factors and bounded fixed smooth/mask factors. The former
are bounded by C_q B^(3abar*q-q). For each fixed word the number of
coefficient records per edge is O(T exp(4B)), hence the total number of
tuples is exp(O_q(B)). Combining(7)–(8), and then at most M^q vertex
words, gives the explicit upper certificate

    E_u |Tr(H_J(u)^q)-Tr(H(u)^q)|
      <=C_q M^q B^((6q-3)abar-q-E) R^(Cq)
         +X^-1 exp(O_(q,E)(B log B)),                 (9)

where Cq=2^(2q)-1 is safe, or2(2^q-1) for loopless words. The polynomial
M^q has been absorbed in the displayed finite remainder. H_J uses the
raw Boolean polynomial, with the SAME original graph masks and domains.
It need not have a row cap and is not clipped. The signs and endpoint
constraints are exactly the originals throughout the expansion.

Since M=O(B^.32), R<=B, take E larger than
Cq+(6q-3)abar-q+.32q plus any desired accuracy exponent. For fixed q,
(9) is O(B^-A)+X^(-1+o(1)) for every fixed A>0, with J still a fixed
multiple of log B. In particular this pays an UNNORMALIZED tenth-trace
replacement. It does not prove that either tenth trace is small.

For q=2 the analogous same-origin sum of squared edge kernels is covered
by the same argument. Normalizing it by a block factor or by the number
of shifts only improves the bound. If q grows with B or X, neither the
constant in J nor the tuple Euler exponent is controlled by this result.

## 7. Safe order and the analytic boundary

1. Apply the already paid balanced-coverage deletion at delta=1/ceil(sqrt B),
   keeping the graph's original masks fixed; reroute each retained atom
   with the exact canonical prefix selector.
2. Choose the Boolean degree for the fixed nonlinear order q and desired
   aggregate accuracy, not merely its first-moment degree.
3. Prove(9) with the TRUE selectors and all fixed masks still present,
   using their boundedness and uniqueness. No Fourier-selector norm
   multiplies this approximation error.
4. Only after this comparison, expand the polynomial, product characters
   and exact selector in the remaining signed expression. For fixed q
   their combined absolute catalogue is exp(O_(q,E)(B log B)) times
   a fixed power of log X. This does not supply the arithmetic estimate.

The factor floor still dominates all resulting moduli for theta<2/3:
q is fixed, so the total logarithmic modulus remains O_(q,E)(B log B).
No new origin support gate, clipping factor or adaptive trimming is needed.
The existing four-sequence smooth-slot mismatch and actual common-origin
coupling remain in the signed consumer. The new result is nonlinear
REPLACEMENT at fixed order, not signed cancellation or a uniform tower of
moment estimates.

## 8. Finite controls and attribution

The accompanying local preparation checks covered 2,480 subset-union
inequalities, 2,880 finite-CRT moment cases, four endpoint-density
controls, three actual candidate-density cases with values 1/35, 0 and
1/35, and 363 product-replacement controls. These are finite exact checks
of the accounting identities and degeneracies. They are not a substitute
for the uniform proof above, an arithmetic cancellation experiment, or
an independent laboratory review.

The Boolean conditional-count and endpoint-divisor architecture continues
[PRIME-CYLINDER-MASKS.md](PRIME-CYLINDER-MASKS.md), including contributions
from root, recent_methods and binary_transfer_audit. The present increment
is the fixed-power finite-CRT estimate on a shared endpoint class, together
with the total fixed-word coefficient-density bound. It builds on
[SELECTED-FACTOR-INTERFACE.md](SELECTED-FACTOR-INTERFACE.md) and the deletion
in [BALANCED-DIVISOR-COVERAGE.md](BALANCED-DIVISOR-COVERAGE.md).

Brooklyn Rose Ludlow supplied the research agenda. Root proposed the
fixed-power and tuple-density route; derivative_audit derived and assembled
the finite accounting; continuation and codec_design_review contributed
preparation checks. The original source authors retain credit for their
weights, regularity and graph construction. Source session:
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. This draft is contributor
preparation, not a claim of independent laboratory review or a new proof
of Chowla's conjecture.
