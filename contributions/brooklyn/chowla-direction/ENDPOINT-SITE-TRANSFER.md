# Endpoint-site comparison with a growing auxiliary scale

Written contributor deduction, December 10, 2026; awaiting lab assessment.
This unsigned comparison handles every bounded function of the endpoint
prime-divisibility sets. It replaces a full-period counting bound by a
quantitative estimate that allows B to grow with the averaging length.
It does not transfer the decorated kernel, its extra root data, or the
signed correlation profile needed for Chowla.

## Setup and exact finite-interval bound

Use the source parameters P0=B^1000, z=exp(4B),
P={primes p:P0<p<=z}, T=floor(B^.32), and M=ceil(C6 T), with C6 fixed.
Assume M<P0. For an interval I of N consecutive integers, put

    E={(i,p):1<=i<=M, p in P},   L=|E|,
    H(n)={(i,p):p divides n+i},  K(n)=|H(n)|.

Let P_I be the law of H(n) for uniform n in I. Let P_H be its law when
n has independent uniform residues at the primes in P. Within a prime,
the sites are disjoint, since p>M. This Haar site law is distinct from
the model with all site indicators independent. Write

    mu=M sum_(p in P) 1/p.

For a coordinate set U, the event U subset H is either incompatible
(two sites at the same prime) or one CRT class modulo the product of
its distinct primes. Uniformly over the starting point of I,

    |P_I(U subset H)-P_H(U subset H)| <= 1/N.

Summing containment events of size j gives

    E_H binom(K,j) <= mu^j/j!,
    E_I binom(K,j) <= mu^j/j! + binom(L,j)/N.             (1)

The first inequality follows by bounding the elementary symmetric sum
in M/p by the corresponding power sum divided by j!.

Let F be any real function on configurations with |F|<=1. Its Boolean
coefficients and their degree-k truncation are

    c_U=sum_(V subset U) (-1)^(|U|-|V|) F(V),
    |c_U|<=2^|U|,
    P_k F(H)=sum_(U subset H, |U|<=k) c_U.

Boolean inversion gives P_k F(H)=F(H) if K<=k. If K>=k+1, then

    binom(K,j) <= binom(k+1,j) binom(K,k+1), 0<=j<=k.

The triangle inequality therefore yields, for every configuration,

    |F(H)-P_k F(H)| <= (1+3^(k+1)) binom(K,k+1).         (2)

Using (1) to bound both remainders, and the CRT discrepancy to compare
the polynomial terms, proves the explicit estimate

    |E_I F-E_H F|
      <= 2(1+3^(k+1)) mu^(k+1)/(k+1)!
       + [sum_(j=0)^k 2^j binom(L,j)
          +(1+3^(k+1)) binom(L,k+1)]/N.                 (3)

Thus (3) bounds twice total variation, uniformly over ALL such F.
No polynomial assumption on the original test F was made. In particular,
F may choose signs or take a nonlinear maximum after observing every
endpoint site set. The finite polynomial is only a proof device.

## Quantitative range

Choose k+1=ceil(C mu), for fixed C>3e. The elementary factorial bound
r!>=(r/e)^r makes the first term of (3) exp(-c_C mu). Since
L<=M exp(4B) and the reciprocal-prime estimate gives mu~M log B,

    sup_|F|<=1 |E_I F-E_H F|
      <= exp(-c B^.32 log B)
         + N^-1 exp(O(B^1.32 log B)).                   (4)

All constants are independent of the interval's starting point. For
N comparable to X and B=floor((log X)^theta), any fixed

    0<theta<25/33

makes the second term X^(-1+o(1)). The first term is smaller than every
fixed inverse power of B. This is a quantitative joint-scale statement;
it does not follow merely by exchanging two limits in the source.

For comparison, the full prime-product period Q=product_(p in P) p
has log Q~exp(4B). Direct period counting is far too expensive in this
range. That is a limitation of counting all residue classes, not an
obstruction to comparing the coarser divisibility patterns: (3) bypasses it.

At each prime, coupling the disjoint-site Haar indicators to M independent
Bernoulli(1/p) indicators costs O(M^2/p^2). Summing gives an additional
O(M^2/P0) error for the fully independent-site law. A test of amplitude
A_B multiplies every error by A_B. Every fixed polynomial amplitude is
allowed in (4); for the additional independent-site coupling one must
also require A_B M^2/P0 -> 0. For example A_B=O(B^a) with a<999.36 suffices.

Equation (3) is for a fixed test, uniformly over that test. It does not
permit arbitrary origin-dependent selection F_n. If a family F_s has a
polynomial uniform Lipschitz bound in s, freeze s on J polynomially many
macroscopic bins. The additional errors are O(Lip(F)/J) and a factor J
in the X^-1 term. A suitable polynomial J preserves the stated range.
Amplitude and position-variation bounds must be checked for an application.

## What this does and does not transfer

The source's latent site-only matrix is determined by the endpoint sets.
Its bounded tests, including adaptive cut norms after the necessary
amplitude and smooth-position bounds, fall within (3). This pays an
unsigned comparison that the fixed-B source handled qualitatively.

The original arithmetic edge matrix also uses extra root tests selected
from the endpoint configuration. Total variation of the endpoint sets
alone does not compare their joint law with those roots. It does not give
uniform conditional laws on rare endpoint configurations. A concrete
next target is a growing-order moment estimate for the centered root
matrix, retaining the adaptively selected candidates, all coefficient
costs and all approximation errors. Products of O(M) degree-O(log B)
masks suggest O(M log B) selected primes, but this degree count is not
a proof of the required moment or coefficient bound.

There is a separate signed issue. The amplification's limiting profile
is the signed correlation tested against phi(t)D_B(w). Its fixed-B
compactness argument supplies no rate for the moving test D_(B(X)).
Endpoint-site TV does not compare that signed joint measure. Complete
multiplicativity retains coefficient signs exactly, but does not pay
this profile step. The sparse lattice in the actual parallelogram sum
also remains. Neither (3) nor a choice of theta proves its cancellation.

## Sources and preparation

Source architecture: OpenAI, *The joint Dickman law for consecutive
integers*, commit
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6).
The parameter and regularity definitions are in arithmetic.tex, blob
5e063702f402648aaf6a954f75212e6d29bea338. The endpoint model, fixed-B
finite-residue comparison and independent-root comparison are in
graph.tex, blob 3fc64698f1ac27dda89aeea8ecde6067fcf49266. The signed-profile
limitation concerns amplification.tex's preservation argument. The
finite-interval Boolean/CRT proof above is a written deduction, not an
independent audit of those complete source proofs or a formal build.
No novelty is claimed for Boolean inversion, CRT counting or truncation.

Brooklyn supplied the research objective. Root proposed the joint-scale
test and checked the Boolean remainder and scope; continuation derived
the quantitative endpoint comparison; derivative_audit reviewed the
finite counting argument; binary_transfer_audit identified the separate
moving-profile obligation. These are preparation contributors from
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, not independent lab reviewers.
