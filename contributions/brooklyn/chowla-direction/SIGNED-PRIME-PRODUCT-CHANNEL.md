# The signed fair-split channel is small in full operator norm

Written contributor deduction, December 10, 2026; awaiting lab assessment.
The [signed cell estimate](SIGNED-PRIME-PRODUCT-CELLS.md) implies a bound
for every square-integrable input of the independent prime-site channel,
including its residue-constant output modes. This verifies the model-channel
consequence in Pouly2611.01204v1, Appendix B, equation (10). The arithmetic
amplification and application to the eight-origin family remain unproved here.

## Definition and claim

Retain B,P0=B^1000,a=log(P0)/B=1/R from the cell note. Let S contain each
prime P0<p<=exp(4B) independently with probability1/p. Given S, retain each
of its primes independently with probability1/2, and call their product b.
The domain measure on S is this probability law. For1<=d<=B let G_d be the
unit residue group with UNIFORM PROBABILITY, including the one-point case d=1.
Let I=[1/2,3] have Lebesgue measure. Partition I into equal cells of length
Delta comparable to B^(-11/10), with fixed comparison constants and consistent
endpoints. A cell A=J times{r} has product measure

    mu = Delta/phi(d).

Define the step-function channel

    U_d^lambda g(x,r) = mu^(-1)
        E[g(S) lambda(b) 1_(log(b)/B in J_x, b=r mod d)].      (1)

Both site and split are averaged. The claim, with the stated domain and
range L2 norms, is

    sup_(1<=d<=B) ||U_d^lambda||_(2->2) << B^(-1/80).          (2)

This includes arbitrary complex inputs g that may depend on B and d. It
is not merely a bound for a fixed test or for nonconstant residue modes.
The sufficiently-large-B threshold may be ineffective. No RH/GRH is used.

## Unsigned estimates needed for the discarded region

Write nu_z for the product law with independent inclusion probability z/p,
where z=1/4 or1/2. The following bounds suffice:

    P_nu_z(log(E)/B in J, E=r mod d)
       << |J|/phi(d)+B^(-80), J contained in[2/5,3],          (3)
    P_nu_z(log(E)/B<=theta) << theta^z,
       theta=B^(-1/10).                                    (4)

These do not assume a general local limit theorem at the bottom of the prime
band. Here is a derivation using the same split as the cell proof. Put
h=B^(-1/2), Q=exp(sqrt(B)), and retain the primes up to Q exactly. Their
unsigned log size has mean O(h) and tail above1/10 of O(exp(-1/(10h))).
The marked high-prime coupling from that proof applies unchanged to either
fixed z and has arbitrary polynomial accuracy on compact log intervals.

For the UNSIGNED continuum high product, its cumulative mass below4 is
(h/4)^z G(x/h), with G=1 on[0,1] and vG'(v)=zG(v-1) thereafter.
Positivity makes G increasing, so G(v-1)<=G(v) and G(v)<=v^z for v>=1.
Its density is therefore at most C x^(z-1) away from zero. For x in J and
a low log size at most1/10, the shifted argument is at least3/10. This
density is uniformly bounded there; the positive high count makes the
product of the independent uniform residue marks uniform. The high atom
at zero is excluded. Integrating the exact low law, bounding its tail, and
paying the same unsigned endpoint-coupling errors proves (3).

For (4), write t_p=log(p)/B. Exponential Markov gives

    P(log(E)/B<=theta)
       <= exp(1-z sum_(t_p>=theta)(1-exp(-t_p/theta))/p).

At the chosen theta, a<theta eventually. The prime number theorem and partial
summation give sum_(t_p>=theta)1/p=log(4/theta)+O(1), while
sum_(t_p>=theta)exp(-t_p/theta)/p=O(1). All relevant primes are at least
exp(B theta), so these estimates are uniform in B. This proves (4).
We only need this specified theta(B); no all-theta uniform assertion is made.

## The two-split kernel

Put p_A^lambda(S)=E_split[lambda(b)1_A|S], which is real. For a step output F,

    (U_d^lambda)* F(S) = sum_A p_A^lambda(S) F_A.

Consequently U_d^lambda(U_d^lambda)* has step kernel

    K^lambda(A,A') = E[p_A^lambda(S)p_A'^lambda(S)]/mu^2.      (5)

At a single prime, the categories shared by two independent fair splits,
exclusive to the first, and exclusive to the second have probability1/(4p)
each and are mutually exclusive. Couple these to three independent Bernoulli
indicators of the same marginal probabilities. Their discrepancy is O(p^-2),
so the total failure probability is O(P0^-1). The two products can therefore
be replaced by CE1,CE2, where C,E1,E2 are independent with law nu_(1/4).

On successful coupling the products, signs and residues agree. On failure
the difference of two signed indicators is at most2. Since mu^-2<<B^(42/10)
and the entire output space has measure |I|=5/2, Schur's bound gives an
operator error O(B^5/P0). This counts the full cell normalization.
In the independent model the signs satisfy exactly

    lambda(CE1)lambda(CE2)=lambda(E1)lambda(E2).              (6)

This also holds if independent products share primes. No sign is absorbed
into the arbitrary input g, and no positivity of the signed kernel is assumed.

## Small exclusive products: both sides of Schur's bound

Consider the positive kernel restricted to log(E2)/B<=theta, with total
probability sigma_theta<<theta^(1/4) by (4). Its row integral at A is at most

    sigma_theta * P(CE1 in A)/mu.

The marginal law of CE1 differs from nu_(1/2) by O(P0^-1) in total variation,
by the same primewise coupling. Thus (3) bounds the row by
C sigma_theta+O(B^-70+B^5/P0).

For the column at A'=J' times{r'}, omit the restriction on CE1 and condition
on E2=e with log(e)/B<=theta. The condition on C becomes

    log(C)/B in J'-log(e)/B,  C=r'e^(-1) mod d.

For sufficiently large B, theta<=1/10, so this shifted interval lies in
[2/5,3]. Its probability is at most C mu+O(B^-80) by (3). Averaging over
the low-E2 event and dividing by mu bounds the column by
C sigma_theta+O(B^-70). Interchanging the exclusives gives the transposed
bound. The union is dominated by the sum of these two positive kernels.

The absolute value of the SIGNED low-exclusive kernel is bounded entrywise
by that positive union majorant. Thus |T_low F|<=T_majorant |F| for complex
F, and the two-sided Schur estimate proves

    ||T_low|| << theta^(1/4)+B^-70+B^5/P0.                   (7)

A bound on discarded probability alone would not prove (7).

## Large exclusives: use the signed cell estimate

Retain log(E1)/B,log(E2)/B>theta and fix C=c. Each translated, truncated
exclusive log cell is an interval contained in[theta,3] of length at most
Delta. The cell note bounds its signed probability, in the required rotated
unit residue, by

    C mu kappa+B^-80,  kappa=R^(-1/2)theta^(-5/4).

The exclusives are independent conditional on C. Multiply these two bounds,
average over C, and divide by mu^2. Since mu^-1<<B^(21/10) and kappa<=1
eventually, the retained kernel is bounded pointwise in absolute value by
C kappa^2+O(B^-70). Its output measure remains5/2, independently of d.
Another Schur bound therefore gives

    ||T_high|| << R^-1 theta^(-5/2)+B^-70.                   (8)

Combining the coupling, (7) and (8),

    ||U_d^lambda||^2
       << R^-1 theta^(-5/2) + theta^(1/4)
          + B^-70 + B^5/P0
       << B^(-1/40).                                      (9)

Indeed the first term is1000(log B)B^(-3/4), while theta^(1/4)=B^(-1/40).
Taking a square root proves (2). The source's slightly looser expression
with(theta+1/R)^(1/4) follows as well for this chosen theta.

## Source match, checks and arithmetic boundary

The source for the target channel is Pouly,
[*Joint cofactor signs in prime-factor windows on consecutive integers*,
2611.01204v1](https://hexagonmath.org/pdf/2611.01204v1), Appendix B, equations
(8)-(10). The unsigned two-split and two-sided Schur architecture comes from
OpenAI, *The joint Dickman law for consecutive integers*, September24,2026,
[channels.tex at commit3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/channels.tex),
blob4c25fa61df062f91da0b334e49a4344120245c0d. Its unsigned contraction
projects out residue-constant modes; the signed estimate (2) controls the
whole channel. The cell proof and (3)-(4) provide the scalar estimates used
in this derivation, rather than an unaudited adoption of its entire arithmetic
local-law section.

This is a written norm deduction, not a formal build or numerical experiment.
The original paper's kernel, sampling and arithmetic amplification require
separate source matching. In particular the desired arithmetic identity must
produce exactly the candidate sign lambda(ab). If two label transformations
both supply that sign, they cancel it. A small independent signed channel
does not by itself identify which arithmetic quantity it estimates.
Qsmooth,Qmu,LIT and ordinary higher-order Chowla remain unproved.

Brooklyn Rose Ludlow originated the broader research direction. Root assembled
the proof and supplied the compact unsigned-law derivation. In source session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, binary_transfer_audit checked the
signed adjoint, both Schur sides, complex-input domination, coupling and
normalizations; recent_methods investigated the next source-kernel interface.
These are preparation contributors, not independent lab reviewers. The earlier
cell note retains its own contributor lineage and classical-source attribution.
