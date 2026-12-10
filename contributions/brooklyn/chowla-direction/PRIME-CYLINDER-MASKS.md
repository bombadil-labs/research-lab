# Controlled prime-cylinder replacement for the Chowla covariance

Written contributor deductions, December 10, 2026; awaiting lab assessment.

The main result is an arbitrarily accurate replacement of all six quotient
masks in the actual same-edge covariance by prime-cylinder polynomials of
degree O(log B), retaining every candidate, endpoint gate and arithmetic
sign. The total recordwise Fourier cost is at most exp(O(B log B)).
This pays a mask-approximation step, not the four-sign cancellation or
adaptive cut bound needed for higher-order Chowla.

Use the actual candidate weights and X-before-B order of
[TERNARY-DECORATION.md](TERNARY-DECORATION.md). Section 'Paying the complete
candidate-summed error' states the averaged and row-sum normalizations.

The hard regularity cutoff in the source's actual single factor K has
very large Fourier l1 norm. The exact-norm result below concerns K ON ITS FULL
PERIOD. It is not a lower bound for a product of quotient factors, a
restriction to a congruence subspace, or the summed joint candidate weight.

## Source and conventions

Source: OpenAI, The joint Dickman law for consecutive integers, commit
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections), arithmetic.tex blob
5e063702f402648aaf6a954f75212e6d29bea338, definitions of A0,K0 and
the subsection Regularity cutoffs and their loss, including equation (8).
The actual candidate weights are graph.tex equation (17), blob
3fc64698f1ac27dda89aeea8ecde6067fcf49266 at that same commit.

    P0=B^1000, P={p:P0<p<=exp(4B)}, N=|P|,
    R=B/log P0, ell=log R, M=product_(p in P) p.

Fix the regularity grid L>=1, tau>0 and Cstar>=1 before B tends to
infinity. The latter restriction is compatible with the source's later
choice of a sufficiently large Cstar. A prime set S is regular precisely
when the source's prefix and tail inequalities hold:

    (g/2-tau)ell <= N_g(S) <= (g/2+tau)ell, g=i/L,
    #{p in S:log p>Y_i} >= .4 log(B/Y_i)-Cstar,

where for g<1, N_g counts log p<=B^g, whereas N_1=|S|;
Y_i=2^i log P0 runs through the source's last index Y_i>=4B.
Set m=floor((1/2+tau)ell). Every regular S has |S|<=m.

On G=Z/MZ define delta_p(n)=1_(p|n), S(n)={p:p|n}, and

    K(n)=R^(1/2) 2^(-|S(n)|) 1_(S(n) regular).

For a function f on a finite abelian group use normalized coefficients

    fhat(chi)=E_(x in G) f(x) conjugate(chi(x)),
    ||f||_A=sum_chi |fhat(chi)|.

CRT identifies G with product_p Z/pZ, with normalized product measure.
The norm is submultiplicative, invariant under translation, and does
not increase under pullback by a group homomorphism. A residue-coset
indicator has A norm one, independently of its density.

## Nonempty regular family

This can be constructed without adopting a regularity-loss estimate.
Put n0=floor(ell/2). For 1<=j<=n0 let s_j=(log P0)exp(2j).
Bertrand's postulate supplies distinct primes p_j with

    exp(s_j)<=p_j<=3 exp(s_j).

For large B they all lie in P, since s_j<=B and log p_j<=B+log 3<2B.
For each fixed grid point g<1, counting s_j<=B^g, and allowing the
bounded logarithmic displacement log 3, gives

    N_g({p_j})=(1/2)log(B^g/log P0)+O(1).

Its distance from (g/2)ell is at most (1/2)log log P0+O(1), which
is smaller than tau ell for sufficiently large B. At g=1 the count
n0 differs from ell/2 by less than one.

For log P0<=Y<=B, the number with log p_j>Y is at least
(1/2)log(B/Y)-1. This is at least .4log(B/Y)-Cstar for Cstar>=1.
For Y>B the required lower bound is nonpositive. Thus S0={p_j} is
regular for all sufficiently large B, with the fixed parameters held.

Let J={p:exp(2B)<p<=exp(4B)}, and Ntop=|J|. Adding a new prime
from J to a regular set of size less than m preserves regularity:
it changes no prefix count with g<1, respects the total upper cap,
and can only improve every tail lower bound. Repeated additions give
at least one regular set of size exactly m.

## A norm-one Fourier functional

On each p-coordinate let eps_p(chi)=1 for the trivial character and
-1 for every other character. Define

    Lambda(f)=sum_chi fhat(chi) product_p eps_p(chi_p).

Then |Lambda(f)|<=||f||_A. Since every Fourier coefficient of delta_p
is 1/p, this functional gives

    Lambda_p(delta_p)=-1+2/p,
    Lambda_p(1-delta_p)=2-2/p.

Expanding K by its EXACT dividing-prime set and using tensorization,

    Lambda(K)=R^(1/2) product_p(2-2/p)
                sum_regular S (-1)^|S| product_(p in S) eta_p,
    eta_p=(p-2)/(4(p-1)).                                  (1)

For all sufficiently large B, 1/8<=eta_p<1/4. Set

    a_k=sum_(regular S, |S|=k) product_(p in S) eta_p.

These numbers are nonnegative, vanish for k>m, and a_m>0.

## Alternating-sum domination

For k<m, count pairs (S,p) with S regular of size k and p in J\S.
Adding p is allowed by the preceding closure observation. Their total
weight, with the new eta_p included, is at least

    eta_min (Ntop-k) a_k,  eta_min=min_(p in P) eta_p>=1/8.

Any resulting regular set of size k+1 has at most k+1 preimages.
Consequently

    a_k <= (k+1)/(eta_min(Ntop-k)) a_(k+1) <= rho a_(k+1),
    rho=m/(eta_min(Ntop-m)).                               (2)

Here rho tends to zero. Take B large enough that rho<=1/3. Iterating
(2) bounds the entire lower-degree mass by rho a_m/(1-rho), and hence

    |sum_(k=0..m) (-1)^k a_k|
       >= a_m (1-2rho)/(1-rho) >= a_m/2.                  (3)

At least one regular size-m set exists, so a_m>=eta_min^m.
Equations (1)-(3) imply

    ||K||_A >= (1/2) R^(1/2) 2^N
                  product_p(1-1/p) eta_min^m.             (4)

By the standard Mertens prime-product estimate,
product_(p in P)(1-1/p)=(1+o(1))/(4R). Since m=O(log B),

    log ||K||_A >= N log 2-O(log B).                       (5)

## Matching leading-order upper bound

The Fourier norms of delta_p and 1-delta_p are respectively
1 and 2-2/p. The exact-set expansion therefore gives

    ||K||_A <= R^(1/2) sum_regular S
                       2^(-|S|) product_(p not in S)(2-2/p)
             <= R^(1/2) 2^N sum_(k=0..m) binom(N,k)4^(-k).

Since m=O(log B), log N=O(B), and N tends to infinity,

    log ||K||_A <= N log 2+O(B log B).                     (6)

Together (5)-(6) prove

    log ||K||_A=(log 2+o(1))N,
    N=(1+o(1))exp(4B)/(4B).                               (7)

The last estimate uses the prime number theorem. In particular a
polynomial-in-B bound for the full-period Fourier l1 norm of K is false.
The hard cutoff matters: the UNTRUNCATED factor has instead the exact
norm R^(1/2) product_p(3/2-1/p). Neither norm should be substituted for
the other without proof.

## Low-degree approximants escape the exact-norm cost

The following continuation was proposed by root and independently checked
by recent_methods. For any bounded set function f on subsets of P, put
F=sup|f| and use Boolean Mobius coefficients

    c_T=sum_(U subset T) (-1)^(|T|-|U|) f(U),
    P_D(S)=sum_(T subset S, |T|<=D) c_T.

Then P_D=f on |S|<=D, |c_T|<=2^|T| F, and |P_D(S)|<=F 3^|S|.
Under the independent prime-indicator law with probabilities 1/p, let
mu=sum_(p in P)1/p=ell+log 4+o(1). For fixed r>=1 and t>0,

    ||f-P_D||_r^r
      <= (2F)^r exp[(3^r exp(t)-1)mu-tD].                 (9)

Indeed the error vanishes for |S|<=D, and otherwise its r-th power
is at most (2F)^r 3^(r|S|). Exponential Markov and the product moment
bound E exp(s|S|)<=exp((exp(s)-1)mu) give (9).

Each cylinder product_(p in T) delta_p has Fourier A norm one. Hence

    ||P_D||_A <= F sum_(j=0..D) 2^j binom(N,j).            (10)

For f=K as a set function, choose a FIXED exponent abar greater than
h0+tau log 2, where h0=(1-log 2)/2, so that source equation (8) gives
F<=B^abar for all large B.
Taking D=C_(E,r) log B gives any prescribed L^r error B^(-E), while

    ||P_D||_A <= exp(O_(E,r)(B log B)).

This is vastly smaller than the exact-mask norm (7). Thus (7) is not an
obstruction to Fourier approximation in an appropriate error norm.

## Uniform approximation on actual endpoint classes

Fix a compatible candidate pair with all six scalar A factors nonzero.
Let d=lcm(ab,a'b') and let u=u0+d z be its endpoint congruence class.
The six quotient arguments in the two copies of graph equation (17)
are integer affine forms in z. Their slopes are

    d/b, d/a, cd/(ab), d/b', d/a', c'd/(a'b').              (11)

All are integers: the source has (a,b)=(a',b')=1 and the endpoint
conditions ensure the constant terms are integral as well. Every prime
dividing any slope in (11) lies in the union of the prime supports of
a,b,c,a',b',c'. These coefficients are rough, squarefree and less than
exp(4B) on the source support for large B. Their regularity bounds each
support by m, so that union has at most 6m primes.

Under Haar z, for each ONE quotient its p-divisibility indicator is
deterministic when p divides its slope, and otherwise Bernoulli(1/p).
Those indicators are independent across primes. At most 6m bits can be
deterministic-present. No independence between different quotient forms
is asserted or needed. Consequently its count k satisfies

    E exp(s k) <= exp[6m s+(exp(s)-1)mu], s>0.             (12)

The same approximation P_D, evaluated at that quotient's prime set,
therefore has conditional error

    ||K-P_D||_(L^r of endpoint class)^r
      <= (2F)^r exp[6m(r log 3+t)
                    +(3^r exp(t)-1)mu-tD].               (13)

For every fixed E,r, D=C_(E,r)log B with a sufficiently large constant
makes (13) at most B^(-Er), UNIFORMLY over compatible candidate records.
The constant also depends on the fixed regularity parameters and abar.
This is a proved conditional approximation, not a conditional independence
model for Liouville signs.

Let K_1,...,K_6 be the six quotient factors and P_1,...,P_6 their
approximants. With individual conditional L6 error at most B^(-E),
the triangle inequality gives ||P_i||6<=B^abar+B^(-E)<=2B^abar for large B.
Telescoping the products and applying Holder to each six-factor term
then gives

    E_endpoint |product_i K_i-product_i P_i|
       <= 6 B^(-E)(2B^abar)^5.                            (14)

This bound needs no independence between the six quotients and remains
valid after multiplication by any bounded sign, including the actual
four-sign parallelogram. Smooth weights cost their sup norm.

## Paying the complete candidate-summed error

Define the unsigned mass

    S_B=(1/(T B^2)) sum_h sum_compatible_pairs
          [A(a)A(b)A(c)A(a')A(b')A(c')/d]
          *sup_s |rho0(log c/B)rho0(log c'/B)
                   Psi_s(a/(Tc),b/(Tc))
                   Psi_s(a'/(Tc'),b'/(Tc'))|.             (15)

The h-range is the original positive allowed range; adding both orientations
changes only an absolute constant. The smooth sup norms are fixed source-
parameter constants. The following endpoint-count argument, supplied by
root and independently checked here, bounds the FULL representation mass.

For fixed h let N_h(u) be the number of original coefficient candidates
whose endpoint divisibilities hold at u, retaining fixed coefficient
supports but dropping quotient gates and the u-dependent smooth factors
already bounded by their supremum in (15). The pair (a,b) determines c
because a-b=hc. Each a,b is squarefree with all its prime factors in P.
Therefore

    N_h(u)<=2^(omega_P(u)+omega_P(u+h)).

Every compatible ordered candidate pair has one residue class modulo
d=lcm(ab,a'b'), of density 1/d. Thus

    sum_compatible_pairs 1/d=E N_h(u)^2
      <=E 4^(omega_P(u)+omega_P(u+h))
      =product_(p in P)(1+6/p) << R^6.                   (16)

For the last equality, h<=T<P0 makes the two roots 0 and -h distinct
modulo every p in P. The local count is one with probability 2/p and
zero otherwise. CRT gives the product, and the prime harmonic estimate
gives its O(R^6) bound. No independence between complete Liouville signs
or between candidate records is used.

The six scalar A factors are bounded by B^(6abar). Averaging over h
and retaining both 1/B factors proves

    S_B << B^(6abar-2) R^6.                               (17)

At each fixed B, finite-period averaging on each endpoint class has
density 1/d. Combining (14)-(17), the limsup_X of the TOTAL absolute
substitution error is at most

    C B^(11abar-2-E) R^6.                                (18)

Finite-origin convergence here is asserted only after B and its finite
candidate family are fixed. Smooth weights are bounded before averaging;
an origin interval of any fixed multiple of X merely changes C.
No X-uniform period estimate is claimed. Since R<=B, choosing
E>Derr+11abar+4 makes (18)=O(B^(-Derr)) for any prescribed Derr>0.

The displayed normalization is (1/T) sum_h. For an unaveraged row sum
sum_h, multiply (18) by T<=B^(.32). Choosing E>Derr+11abar+5 safely pays
this as well. Averaging over block sites adds no further loss.

This proves a full same-edge candidate-pair mask replacement, even against
arbitrary bounded arithmetic signs. It is a covariance-level substitution,
not a bound for all higher trace words or an adaptive cut supremum. It
proves no cancellation of the remaining four Liouville factors and does
not alter the source parameter order.

## What this does and does not cost in the joint pushforward

Each same-edge candidate pair in graph.tex equation (17) contains six
quotient-K factors, six scalar A factors, two 1/B factors and all original
gates. On a compatible endpoint congruence class, quotient arguments
become integer affine functions of the progression variable. Fourier
pullback and a coset indicator give a valid unnormalized gate bound
at most U_B^6, where U_B=||K||_A. This is an UPPER bound, not an equality
or a lower bound for a restricted product.

The elementary support count per h is O(T exp(4B)) candidates and
O(T^2 exp(8B)) ordered candidate pairs. The source pointwise bound
A<=B^a, a=h0+tau log 2+o(1), therefore gives a representation-preserving
projective test-norm bound, averaged over h with factor 1/T,

    J_B <= C B^(6a-2) T^2 exp(8B) U_B^6,
    log J_B <= 6N log 2+O(B log B).                        (19)

Here smooth-weight sup/BV costs are fixed source-parameter constants.
J_B is a sum over the ORIGINAL candidate records, each with its original
u-population normalization. The triangle inequality charges every
representation; no representation multiplicity has been discarded.

After the PAID replacement (18), the same recordwise upper bound uses
||P_D||_A instead of U_B. Thus for any fixed requested error exponent,
the approximated projective norm is at most exp(O(B log B)). This is a
proved upper bound; it does not assert a matching lower bound or small
polynomial cost. Conditional evaluation and integer-affine pullback do
not increase the Fourier norm of an individual approximant.

It is NOT automatically a Fourier density norm against a normalized full
(t,D,K)-rectangle. Changing from the original u-average and sums of
candidate records to such an ambient average requires its box-volume/X
factor, including delta-slice and progression populations. For boxes with
t-length O(exp(4B)X) and shift lengths O(T exp(4B)), a crude extra factor
O(T^2 exp(12B)) can arise. Those factors are lower order in the logarithm
than U_B^6, but may not be omitted. Interval cutoffs and smooth weights
also require their stated Fourier/BV bookkeeping in a particular embedding.

There is NO lower bound here for the norm of the fully summed pushed
weight Gamma(t,D,K). Candidate summation, signs, shared roots and
restricted subspaces could reduce that norm. Formula (7) rules out a
small Fourier norm for the individual full-period K only. Formula (19)
is a conservative factorwise route, not the optimal norm of Gamma.

In the X-first order, even this large finite cost at each fixed B could
be absorbed by a proved uniform phase-twisted four-form o_X(1) estimate
for that fixed B. Such an estimate is not supplied by the adopted binary
theorem. If the available discrepancy were only a B-dependent power
saving after taking limsup_X, the factorwise bound (19) would not pay it.
The existing local-U2 range statements likewise do not automatically
cover the original fixed-B shift windows. None of these observations
is a global impossibility theorem for a redesigned amplification.

NEXT: use the independently parametrized fibers and the PAID approximated
weight to obtain a genuine joint (t,D,K) average, with all gates and the
correct ambient density, and an applicable discrepancy estimate for its
restricted test class. The mask error is paid by (18); four-sign arithmetic
cancellation is not. Do not infer the summed norm from K's sup norm, or
infer a lower bound for Gamma from (7). No higher-order Liouville
cancellation has been proved here.

Preparation attribution: recent_methods derived the exact Fourier-mask
theorem and conservative projective bound; root proposed the low-degree
approximation and supplied the total endpoint-mass bound. Both checked
the conditional slopes and Holder upgrade. Root checked the source
regularity definition and requested this complete local proof. Source
proofs and higher-order arithmetic cancellation are not independently
certified here.

Brooklyn Rose Ludlow supplied the research direction. OpenAI supplied the
source weights and regularity architecture. Root proposed the prime-cylinder
approximation and endpoint-mass argument; /root/recent_methods supplied the
exact Fourier-mask theorem and conditional approximation derivation;
/root/binary_transfer_audit checked the full proof and normalization. These
are preparation contributors from session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, not independent lab reviewers.
No numerical experiment, formal compilation, full upstream-proof audit,
or higher-order Chowla proof is claimed.
