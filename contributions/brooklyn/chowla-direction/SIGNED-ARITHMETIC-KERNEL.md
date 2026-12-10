# Signed arithmetic kernel and conditional single-sign cancellation

Written contributor deduction, December 10, 2026; awaiting lab assessment.
This note closes the proposed integrated-kernel, adaptive sampling and
arithmetic root-comparison chain **conditional on the explicitly adopted
unsigned source estimates**. Combined with the preceding
[single-sign amplification note](SIGNED-AMPLIFICATION-TRANSFER.md), it
deduces Pouly's qualitative Question B.2 under those inputs. This is a
written transfer argument, not a fresh audit of the source's complete
unsigned proof, a compiled formal proof, or a proof of higher-order Chowla.

## Statement and dependency boundary

Use exactly the arithmetic kernel K_h^lambda defined in equation (8) of
the amplification note, obtained by inserting lambda(ab) into every
candidate of OpenAI's graph equation (17). Let
T=floor(B^.32), M=ceil(C6 T), P0=B^1000, and set

    H^lambda(w,s)_(i,k) = K_(k-i)^lambda(w+i,s)

on pairs delta T<=|k-i|<=T, with all other entries zero. Define

    ||H||cut = (1/M) max_(epsilon,zeta in {-1,1}^M)
                           |sum_(i,k) H_ik epsilon_i zeta_k|.

All regularity choices, Cstar, delta>0 and C6>1 are fixed before B tends
to infinity. The scale s ranges over the source's fixed compact set S.

**Conditional arithmetic estimate.** With the unsigned inputs listed
below and the written full signed-channel bound, we obtain

    limsup_(B->infinity) sup_(s in S) E_(w Haar)||H^lambda(w,s)||cut
        <= C exp(-c3 Cstar).                              (Klambda)

The constants C,c3 in the surviving error are independent of delta,C6
and sufficiently large fixed Cstar, with the same regularity uniformity
as the adopted cutoff estimate. Constants and thresholds in errors that
vanish with B may depend on every fixed parameter. No simultaneous event
over the continuum of scales s is asserted or needed.

The proof has three distinct stages:

1. Integrated tests of the independent-site signed kernel L^lambda are
   small. Each testing function here depends on one site only.
2. The unsigned every-type degree and integrated row-square estimates
   upgrade this to the expected fully adaptive cut norm of L^lambda.
3. Candidatewise signs survive the arithmetic auxiliary-root coupling.
   Centered fluctuations are bounded using the UNSIGNED variance envelope.

Stage 1 is given in full in the appendix. Stages 2 and 3 are proved below.
None exchanges a supremum with an expectation without justification.

### Exact sources and adopted estimates

OpenAI, *The joint Dickman law for consecutive integers*, commit
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections).
Source files and immutable blob IDs:

| File | Blob | Use |
| --- | --- | --- |
| arithmetic.tex | 5e063702f402648aaf6a954f75212e6d29bea338 | Adopted coefficient moments, sieve/regularity and unsigned exponential-sum bounds |
| graph.tex | 3fc64698f1ac27dda89aeea8ecde6067fcf49266 | Exact candidate kernels, root coupling and every-type degree bound (23) |
| moments.tex | b2a999fc1367b9b83072a5192f71849f3e03f55f | Adopted integrated row-square estimate (24) |
| channels.tex | 4c25fa61df062f91da0b334e49a4344120245c0d | Exact fair-split histogram definitions |
| kernel.tex | 1f6450cca5703bdddbe23128400498b41ae022b3 | Cutoff and Fourier decomposition, equations (33)-(39) |
| sampling.tex | a0289b32c36fec30ff6838011a4c6031b9312cc2 | Source's skeleton/concentration argument, specialized to zero comparison kernel |

The unsigned inputs are not being concealed inside a new theorem:
the appendix lists its precise four groups of arithmetic inputs.
For sampling, additionally adopt, for the nonnegative unsigned kernel L,

    E[sum_k L_ik | S_i] <= C0 for EVERY endpoint type S_i,
    sum_k E L_ik^2 <= q_B := C1 B^(-.21).                  (U)

These are graph (23) and moments (24); the second is integrated over
both endpoints, not a uniform conditional second moment. The grid must
be sufficiently fine and then its tolerance sufficiently small as required
by the source. They hold with all choices fixed and uniformly in s.
Root comparison also adopts the unsigned regularity/candidate bounds
stated in its proof: O(B^4) candidates, deterministic total matrix mass
O(B^10), and each full nonnegative root-randomized candidate weight at
most O(B^(-.07)). We audit how signs affect that construction below;
the underlying nontrivial arithmetic estimates are adopted.

The genuinely signed input is the preceding
[full channel bound](SIGNED-PRIME-PRODUCT-CHANNEL.md),

    kappa_B = sup_(d<=B)||U_d^lambda||_(2->2) << B^(-1/80),

including residue-constant modes and arbitrary complex inputs.
It rests on the preceding [cell argument](SIGNED-PRIME-PRODUCT-CELLS.md).
These are written contributor deductions with their own source boundaries.
Neither source formalizations nor these new deductions were compiled here.

## 1. Integrated independent-site estimate

Let L^lambda be graph equation (20) with lambda(ab) inserted per candidate;
the appendix gives its exact formula. It is real symmetric, supported on
allowed pairs, and |L^lambda_ik|<=L_ik. The appendix proves, for all bounded
real single-site functions g_i,h_k,

    (1/M)|sum_(i,k) E[L^lambda_ik g_i(S_i)h_k(S_k)]|
        <= E0+o(1),  E0=C exp(-c3 Cstar),                  (I)

uniformly in the tests and s. The surviving constant has the uniformity
required by (Klambda). The new full-channel norm permits comparison to
zero before the source's coarse-feature projection. Thus there is no
coarse-feature term or short-average hypothesis to pay later.

## 2. Sampling permits fully adaptive testing signs

Write E_ik=L^lambda_ik and H_ik=L_ik, so |E_ik|<=H_ik and H is nonnegative
and symmetric. We give the specialization of the source sampling proof,
rather than assume that (I) applies to labels depending on all sites.

### Degree event and integrability

Set D_i=sum_k H_ik and d_B=K B^.07 for fixed K>0.
Conditional on S_i the off-diagonal summands are independent. From (U),

    E Var(D_i | S_i) <= q_B,
    E D_i^2 <= C0^2+q_B,
    P(max_i D_i>d_B) <= 4M q_B/d_B^2 = O(B^(-.03)).

The last estimate holds for sufficiently large B with d_B>=2C0.
Also Markov gives

    P((1/M)sum_(i,k) E_ik^2 > B^(-.20)) = O(B^(-.01)).

Let G_B be the intersection of the two good events. For
A_B=(1/M)sum_(i,k)|E_ik|, Jensen across rows gives
E A_B^2<=C0^2+q_B. Therefore any event of probability o(1) contributes
o(1) to E A_B, by Cauchy--Schwarz. All bounds are uniform in s.
Deleting a deterministic subset of vertices preserves these bounds with
the original normalization M. Conditioning on only the deleted site's
types does not change the independent laws on the remaining vertices.

### A small column set approximates an optimizer

For a fixed realized matrix on G_B, take optimizing column signs zeta_k
and put r_i=sum_k E_ik zeta_k. Sample m=floor(M B^(-.18)) columns without
replacement. The unbiased estimate rhat_i=(M/m)sum_(j in J)E_ij zeta_j
has variance at most (M/m)sum_k E_ik^2. Since

    |r|-r sign(rhat) <= 2|r-rhat|,

the expected normalized loss from using sign(rhat_i) is at most

    2 sqrt((M/m) B^(-.20)) = O(B^(-.01)).

Some J attains this loss. Deleting all ordered pairs incident to J costs
at most 2m d_B/M=O(B^(-.11)). With R the remaining vertices and signs
sigma_j on J, this proves

    ||E||cut <= Z_(J,sigma,S_J) + O(B^(-.01))+O(B^(-.11)),
    Z = (1/M)sum_(k in R)|sum_(i in R)E_ik g_i(S_i)|,
    g_i(v)=sign(sum_(j in J)E_ij(v,S_j) sigma_j).           (S1)

The sign at zero is +1. This is a deterministic existence statement;
we have not conditioned the random site law on an optimizer.

### Conditional mean for a fixed assignment

Fix deterministic J,sigma and then condition only on S_J=t. The g_i
in (S1) are now fixed single-site functions. For k in R define

    a_k(v)=sum_(i in R, i!=k) E_(S_i)[E_ik(S_i,v) g_i(S_i)].

Choose h_k(v)=sign a_k(v); put both test families zero on removed indices.
Equation (I) gives (1/M)sum_k E|a_k(S_k)|<=E0+o(1), uniformly in J,sigma,t.
Given S_k, the centered summands over i are independent, so (U) and
symmetry bound their integrated absolute fluctuation by sqrt(q_B).
Consequently

    E[Z | S_J=t] <= E0+o(1)+sqrt(q_B)=E0+o(1).             (S2)

This uses the integrated row-square bound exactly as stated. It never
requires a bound on the conditional row-square sum for every S_k.

### Concentration and the finite union

Fix J,sigma,t as above. On the induced good-degree set G_R, two
configurations u,v differing in coordinates A satisfy

    |Z(u)-Z(v)| <= 4d_B |A|/M.                            (S3)

Indeed only pairs incident to A change; bounding their absolute
contributions in both configurations by H pays at most four endpoint
degree sums. This includes changes in g_i. No path staying inside G_R
is required.

Fix epsilon>0 and a constant L'>E0+2+epsilon. The function min(Z,L')
on G_R has a nonnegative, clamped McShane extension to all configurations,
with Hamming Lipschitz constant c_B=4d_B/M:

    Ztilde(u)=min(L', inf_(v in G_R)
                         [min(Z(v),L')+c_B d_H(u,v)]).

The good set is nonempty for sufficiently large B. All site spaces are
finite. This extension equals min(Z,L') on G_R, stays in [0,L'], and
by (S2) has conditional mean <=E0+o(1), because P(G_R^c)=O(B^(-.03)).
McDiarmid therefore bounds its excess probability, at any fixed positive
threshold above E0, by exp(-c_epsilon M/B^.14).

There are N_B<=binom(M,m)2^m deterministic subset/sign assignments and

    log N_B = O(B^.14 log B) = o(M/B^.14),  M/B^.14 ~ B^.18.

For each assignment first integrate the uniform conditional exponential
bound over t; then union-bound these tails. The original full degree
event implies G_R for EVERY J simultaneously by nonnegativity of H.
Thus its polynomial failure probability is counted only ONCE, not N_B
times. Combining with (S1) gives ||E||cut<=E0+epsilon+o(1) with probability
1-o(1). The bounded second moment of A_B removes the exceptional part.
Taking a limsup and then epsilon down to zero proves

    limsup_B sup_s E_independent ||L^lambda||cut <= E0.     (S4)

Uniform expectations suffice; this is not a common good event for all s.

## 3. Arithmetic root comparison preserves the candidate signs

We now check the signed modification of graph (21). Conditional on the
endpoint types, each unordered candidate e has a fixed sign
tau_e=lambda(a_e b_e). Write W_e>=0 for its weight with an independent
auxiliary root set; w_e=E_root W_e. The mean unsigned kernel is L and
the signed mean is L^lambda. Reversing an edge interchanges a,b, so the
sign is unchanged.

For i,k=i+j the exact auxiliary quotient and rational root are

    m=[c(u+i)-b]/(ab)=[c/(ab)](u-r), r=b/c-i=a/c-k.

The source's couplings keep the numerical candidate and hence its sign:

- Since p>P0>M, the actual endpoint hits are disjoint residue classes.
  Coupling them to independent Bernoulli(1/p) site sets costs
  O(M^2/P0). Site squares have probability O(M/P0).
- Coincident rational roots for different unordered pairs force a
  prescribed coefficient at a third site; its probability is <=1/(Tc)
  with c>=exp(B). The polynomial candidate union pays this.
- A forced hit at a third occupied site, or distinct roots coinciding
  modulo a noncoefficient prime, requires that prime to divide a nonzero
  integer of logarithmic size O(B). The reciprocal sum of its prime
  divisors above P0 is O(B/P0).
- At p dividing ab, the test p|m depends on a uniform next p-adic digit
  and has probability 1/p; at p dividing c it is impossible. Suppress
  these tests in both models at O(B/P0) per candidate. Expose the higher
  digit BEFORE paying the site-square event; do not condition it on
  absence of squares.
- At other occupied primes the actual root test is zero. Discarding
  independent comparison hits costs in expectation at most the
  deterministic candidate bound times M sum_(p>P0)p^(-2). This remains
  valid when candidate choices depend on endpoint types.
- At remaining unoccupied primes, distinct allowed root classes have
  probabilities 1/(p-M). Coupling to independent 1/p tests costs
  O((M+N_cand)^2/p^2), with N_cand=O(B^4).

Using the adopted polynomial matrix-mass bounds, these exceptional events
cost in expected cut norm at most

    O(B^50/P0+B^50 exp(-B)).                              (R1)

Signs do not alter any success event and cannot increase the absolute
weights used on failures. This is a signed extension of the source
construction, not an assumption of independence of actual roots.

Conditional on the independent endpoint types, root sets of distinct
unordered candidates are independent and 0<=W_e<=b_B=O(B^(-.07)).
For fixed cut signs the centered unnormalized sum is

    sum_(e={i,k}) tau_e(epsilon_i zeta_k+epsilon_k zeta_i)(W_e-w_e).

Its summands have absolute value <=2b_B and total variance at most

    4b_B sum_e w_e <= C b_B V,  V=sum_(i,k)L_ik.           (R2)

The variance envelope is the UNSIGNED V, never the potentially cancelling
sum of L^lambda. Bernstein followed by a union over <=2^(2M) cuts and
integration of the resulting tail yields

    E_root ||root-randomized signed matrix-L^lambda||cut
        <= C[sqrt(b_B V/M)+b_B].                          (R3)

For example the unnormalized tail at level
C[sqrt(b_B V(M+y))+b_B(M+y)] is O(exp(-y)); divide by M and integrate.
By (U), E V/M<=C0, so Jensen makes the averaged error
O(B^(-.035)+B^(-.07)). Combining with (R1) gives

    E_Haar||H^lambda||cut <= E_independent||L^lambda||cut
        +O(B^(-.035)+B^(-.07)+B^50/P0+B^50 exp(-B)).       (R4)

The error vanishes for every fixed parameter choice, uniformly in s.
Equations (S4) and (R4) establish (Klambda) under the stated inputs.

## 4. Conditional consequence and the remaining Chowla gap

Also adopting the unsigned positive-amplification inputs listed in
SIGNED-AMPLIFICATION-TRANSFER.md, its argument now yields the following
qualitative statement. For fixed b0>=1, i,j in {0,1} with i+j=1, and
arbitrary y1(X),y2(X) tending to infinity,

    sup_(|G|,|H|<=1, chi unitary completely multiplicative)
    |X^-1 sum_(X<n<=2X, b0|n)
       lambda(n)^i lambda(n+1)^j chi(n) conjugate(chi(n+1))
       G(R_y1(n)) H(R_y2(n+1))| -> 0.                     (B2)

Here R_y(n)=product_(p>y)p^v_p(n); readers and twists may vary with X.
This is the proposed answer to [Pouly's Question B.2](https://hexagonmath.org/pdf/2611.01204v1),
conditional on the displayed unsigned source estimates and the linked
written signed deductions.

To check the final limit order, fix one admissible regularity grid and
tolerance first. A failure then gives the preceding note's positive c5
lower bound for I2/(BT). Bounded complex labels cost only a
fixed factor in the real cut norm. At fixed B, ordinary finite-residue
counting turns the scale average into Haar expectation integrated over s.
No independence of labels and sites is needed. The unsigned omitted-lag
and endpoint bounds then give

    limsup_B limsup_X I2/(BT)
        <= C' exp(-c3 Cstar)+C0 delta+C0/C6.

First fix the sufficiently fine regularity grid and sufficiently small
tolerance: the explicit choices after moments equation (29) impose no
condition on Cstar. Arithmetic equation (9) then has an absolute c3 and a
coefficient independent of Cstar. Choose sufficiently large fixed Cstar,
then small fixed delta and large fixed C6. The right side is smaller than
c5, a contradiction. Inner
X-limits always precede B-limits; no quantitative convergence in X is
obtained by this argument.

This does NOT establish the growing-coefficient masked quartic or
eight-origin bound needed for our higher-order Chowla direction.
Full-dyad o(X) cancellation alone supplies no relative saving on a
shrinking or sparse window. There is also no claim for two Liouville
signs with arbitrary chi: chi=lambda and G=H=1 makes that summand one.
No use of RH or GRH enters this transfer.

### Requested assessment and provenance

Please check the complete chain, particularly the appendix's box and
denominator normalization, the adaptive-label union bound, the unsigned
variance envelope and the order/uniformity of parameter choices.
A failure of an adopted unsigned estimate is a failure of this conditional
application; that source dependency has not been independently eliminated.

Brooklyn Rose Ludlow supplied the research direction. Pouly proposed the
single-sign target and route. OpenAI supplied the unsigned architecture,
arithmetic inputs and sampling construction, which itself credits the
cut-sampling literature. Root assembled the signed deduction and sampling
specialization; /root/recent_methods supplied the integrated-kernel draft;
/root/binary_transfer_audit supplied the root-comparison audit. All agents
are preparation contributors in source session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, not independent lab reviewers.

## Appendix: complete integrated-kernel derivation

## Source and inputs

Source: OpenAI, *The joint Dickman law for consecutive integers*, commit
`3344da59991ed94f9ba711217b29c1d760badfa6`,
`preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/`.
The local `joint-dickman-kernel.tex` was reread through the histogram and
denominator estimates. Its pinned blob is
`1f6450cca5703bdddbe23128400498b41ae022b3`; the channel-definition blob is
`4c25fa61df062f91da0b334e49a4344120245c0d`.

Fix the source's admissible regularity grid and tolerances, its nonnegative
smooth functions, the regularity cutoff Cstar, a lag cutoff 0<delta<1, and
C6>1. Let B tend to infinity with all these fixed. Put

    P0=B^1000, T=floor(B^.32), M=ceil(C6 T), Q=B^.4,
    I=[1/2,3], Delta=|I|/ceil(|I| B^1.1).

Thus Delta is comparable to B^-1.1. No nontrivial coarse partition is needed.
The source's scale parameter s ranges over its fixed compact support S.
The independent site S_i includes every prime P0<p<=exp(4B) with probability
1/p. Sites are independent. The residue measure on G_d=(Z/dZ)^times is
UNIFORM PROBABILITY; the logarithmic measure on I is Lebesgue measure.

Adopt the following unsigned source inputs with their displayed uniformity.
They have not been independently reproved in this draft:

1. The exact fair-split identity A0(b)K0(S_i\b)=B 2^(-|S_i|),
   k_B=E K(S_i)<=E K0(S_i)<<1, and the split-mass bound
   nu_(1/2)(n)<<A0(n)/(Bn) on the supported coefficient sizes.
2. Arithmetic equation (5): first and second coefficient moments giving
   sum_(n~N) A0(n)<<N and sum_(n~N) A0(n)^2<<N B^(1/4+o(1)).
3. Arithmetic equations (7),(9), including the conditional unselected-site
   regularity bound used in kernel equation (33). They give the positive
   excluded mass C Sigma(h)/T [r_B+exp(-c3 Cstar)], where r_B->0 for fixed
   regularity choices and Cstar, and C,c3 are independent of delta,C6,Cstar.
   The ordinary means T^-1 sum_(1<=h<=T) Sigma(h) are bounded.
4. The unchanged A0(c) exponential-sum estimates used in kernel equations
   (36),(37): the Montgomery--Vaughan minor-arc estimate, and arithmetic
   equation (1) on major arcs, with error O(Y B^-50), main coefficient
   mu_Mob(q)/phi(q), and uniformly smooth density m_B on the relevant
   logarithmic compact set. These include the stated uniform smooth-norm
   bounds, allowing smooth partial summation and Schwartz transforms.

For unsigned histogram domination it suffices to know

    sup_(d<=B) ||U_d 1||_2 << 1.                            (A)

This follows from the source's unsigned channel equation (31). It also
follows directly from equation (3) of our signed-channel note: for every
fine cell J contained in I, its unsigned split mass in a unit residue is
O(Delta/phi(d))+O(B^-80). Division by Delta/phi(d) bounds U_d1 pointwise
by an absolute constant for large B. Thus no unsigned residue contraction
or coarse-feature approximation is adopted here.

The new signed input is the full channel bound from
`SIGNED-PRIME-PRODUCT-CHANNEL.md`, with the same site and output norms:

    kappa_B := sup_(d<=B) ||U_d^lambda||_(2->2)
             << B^-1/80.                                  (B)

In particular this includes residue-constant modes. Its constants and the
fine partition are independent of Cstar,delta,C6.

## Claim and definition of the signed perturbation

For an allowed pair k=i+h, delta T<=|h|<=T, define L^lambda_ik by inserting
lambda(ab) in EVERY candidate summand of source graph equation (20):

    L^lambda_ik(S_i,S_k;s) = (k_B/B) sum_candidates
        lambda(ab) A(a)A(b)A(c)
        K(S_i\b) K(S_k\a) rho0(log c/B) Psi_s(a/(Tc),b/(Tc)),

where for h>0, b is a subset product of S_i, a is a subset product of S_k,
a-b=hc, and all the source's coprimality and regularity restrictions are
retained. Extend by symmetry to negative h and by zero to nonallowed pairs.
The unsigned L is a pointwise envelope: |L^lambda_ik|<=L_ik.

For arbitrary real single-site tests g_i,h_k of absolute value at most one,
possibly depending on B and their position, we claim

    sup_tests (1/M) |sum_(i,k) E[L^lambda_ik g_i(S_i)h_k(S_k)]|
       <= C exp(-c3 Cstar)+o(1),                           (C)

uniformly for s in S. The coefficient C is independent of delta,C6,Cstar.
The o(1) may depend on all the fixed parameters. The pairwise argument also
works for complex tests, but the real version is sufficient for sampling.
This is an INTEGRATED test estimate, not a statement about optimizing signs
chosen after all sites are sampled.

## 1. Remove cutoffs using the unchanged positive envelope

Write

    gamma_g^lambda(n)=E[g(S)lambda(b)1_(b=n)]
                     =lambda(n) gamma_g(n).

Here b is a fair split of S. Thus |gamma_g^lambda(n)|<=nu_(1/2)(n) for
|g|<=1, even for complex g. The two endpoint split identities give the
factor (k_B/B)B^2=k_B B. Dropping an indicator costs at most its unsigned
excluded mass, since |lambda(ab)g(S_i)h(S_k)|<=1. Kernel equation (33)
therefore carries over with precisely the same bound

    C Sigma(h)/T [r_B+exp(-c3 Cstar)].                      (D)

For completeness, the source obtains this from O(B) dyadic boxes c~Y,
a,b~TY, each of positive mass O(Sigma(h)/(BT)); a regularity failure
inserts r_B+O(exp(-c3 Cstar)). Conditional on a selected endpoint product,
the unselected primes have probabilities 1/(2p-1) off its support and
zero on its support. The adopted conditional failure bound is uniform
in that selected product. These facts do not use h>=delta T or M; hence
the coefficient of the surviving cutoff loss is independent of delta,C6.
The untruncated weights and k_B<<1 make it independent of Cstar as stated
in the source. The error r_B is allowed to depend on Cstar.

Removing pairwise gcd restrictions costs O(B^-998) per edge. Indeed any
failure forces a common prime of a and b because a-b=hc and P0>h. Its
probability is at most sum_p 1/(4p^2)<<P0^-1. For fixed a,b there is at
most one c, and the remaining integrand is bounded by
O(B sup_c A0(c))=B^(3/2+o(1)). Multiplication by the candidate sign cannot
increase this bound. The resulting unrestricted expression is exactly

    k_B B sum_(a-b=hc) gamma_g^lambda(b) gamma_h^lambda(a)
             A0(c) rho0(log c/B) Psi_s(a/(Tc),b/(Tc)).       (E)

No sign is inserted into A0(c), and no arithmetic estimate for a signed
c-sum is being invoked.

## 2. Separate the smooth factors and account for discarded arcs

Use the source's smooth dyadic partition in c, writing its size as Y to
avoid confusing it with the original counting scale X. There are O(B)
boxes, with log Y in [0.9B,2.2B], c~Y and a,b~N_Y:=TY. A separated
smooth term is w1(a/N_Y)w2(b/N_Y)w3(c/Y). Its Fourier-series coefficient
decays faster than any fixed power of the separation index, uniformly in
the box and s; each fixed-order smooth norm of the factors grows at most
polynomially in that index. Every bound below uses finitely many such norms.
Choose the coefficient decay order larger than those losses plus four,
so the sum over separation indices converges absolutely. This also permits
bounding each box using a common smooth-norm constant before summing boxes.

For one separated term define

    S1(alpha)=sum_a gamma_h^lambda(a)w1(a/N_Y)e(a alpha),
    S2(alpha)=sum_b gamma_g^lambda(b)w2(b/N_Y)e(b alpha),
    S3(alpha)=sum_c A0(c)w3(c/Y)e(c alpha).

Its exact integral is k_B B integral_0^1 S1(alpha)S2(-alpha)S3(-h alpha).
The mass envelope and adopted first/second moments give

    integral_0^1 |Si|^2 << B^(-7/4+o(1))/(TY),
    sup_alpha |Si(alpha)| << B^-1, i=1,2.                  (F)

These are source equation (35) and its adjacent trivial-sum bound, with
no positivity requirement on the endpoint coefficients.

On the h alpha circle, use arcs of radius B^13/Y around reduced u/q,
q<=B^12. Their disjointness follows since Y is exponential in B. The
unchanged S3 has minor-arc bound Y B^(-1/2+o(1)). More generally a region
where |S3|<<Y B^(-a+o(1)) costs, by (F), at most

    B * Y B^(-a+o(1)) * B^(-7/4+o(1))/(TY)
      = B^(-3/4-a+o(1))/T

in one box. On summing the O(B) boxes this becomes
B^(1/4-a+o(1))/T. Consequently:

| Discarded term | a in the preceding calculation | All-box error |
|---|---:|---:|
| Minor arcs | 1/2 | B^(-1/4+o(1))/T |
| Major-arc main term with q>Q=B^.4 | .4 | B^(-.15+o(1))/T |
| Major-arc approximation error | 50 | B^(-49.75+o(1))/T |

For the second row use 1/phi(q)<=B^(-.4+o(1)) when Q<q<=B^12.
These calculations apply the bounds to the union of the discarded arcs;
they do not multiply the L2 estimate by the number of arcs. All are
uniform in the bounded tests. The S3 minor/major estimates are the adopted
unsigned estimates, not new consequences of the signed channel.

The surviving lifts are exactly

    d=hq, h' mod d with (h',q)=1,
    alpha=h'/d+xi/(hY), |xi|<=B^13, q<=Q.

There are h phi(q) lifts at q, and d<=TQ<=B^.72<B. The factor Y in
the S3 main term cancels the Y in d alpha=d xi/(hY). With

    W_Y(xi)=integral w3(z)m_B(log(Yz)/B)e(-xi z) dz,

the surviving expression is

    (k_B B/h) sum_(q<=Q) mu_Mob(q)/phi(q)
       sum_(h' mod hq, (h',q)=1) integral_R W_Y(xi)
         S1(h'/d+xi/(hY)) S2(-h'/d-xi/(hY)) dxi.           (G)

The W_Y are uniformly Schwartz with the described smooth-norm control.
Extending xi to all R has arbitrarily small polynomial cost: (F), the
count h phi(q), and the O(B) boxes bound its total by O(Q) times a
Schwartz tail integral beyond B^13. Choose its order to obtain, for
example, O(B^-100)/T. There is no uncontrolled lift or box factor here.

## 3. Exact histogram normalization and interpolation error

For a fine cell J and residue r,

    (1/phi(d)) integral_J U_d^lambda g(x,r) dx
      = E[g(S)lambda(b)1_(log b/B in J, b=r mod d)].         (H)

Replace the first endpoint sum in (G) by

    (1/phi(d)) sum_(r in G_d)e(h'r/d)
       integral_I U_d^lambda h(x,r) F_(Y,xi)(x) dx,

where F_(Y,xi)(x)=w1(exp(Bx)/N_Y)e(xi exp(Bx)/(hY)). The second
endpoint has the corresponding opposite phases. Let I_Y be an enlarged
logarithmic window containing all fine cells meeting the smooth support.
Then |I_Y|<<1/B. The I_Y have bounded overlap over dyadic Y, because their
centers have separation log(2)/B and Delta=o(1/B). All lie inside I.

The discrete Fourier Parseval identity, with a residue vector extended
by zero off G_d, is

    sum_(h' mod d) |phi(d)^-1 sum_r e(h'r/d)v_r|^2
      = [d/phi(d)] phi(d)^-1 sum_r |v_r|^2.

Taking v_r=integral_(I_Y) V(x,r)F(x) dx gives exactly source equation (39):

    sum_(h' mod d) |phi(d)^-1 sum_r e(h'r/d) integral V F|^2
      <= [d/phi(d)] |I_Y| ||F||_infinity^2
                                     ||V||_(L2(I_Y x G_d))^2.           (I)

The probability normalization of the residue norm is essential here.

On I_Y, exp(Bx)~TY and h>=delta T, so

    ||F'||_infinity <<_(delta,w) (1+|xi|)B,
    oscillation on a fine cell <= a_B(xi)
        :=C_(delta,w)(1+|xi|)B Delta.

Subtract the cell average of F from its value at the actual split product.
Since |lambda(b)h(S)|<=1, the replacement-error residue vector, after
factoring out phi(d)^-1, is bounded absolutely by

    a_B(xi) integral_(I_Y) U_d1(x,r) dx.

The actual endpoint sum is bounded in the same way without a_B, using
||F||_infinity instead. The replaced signed endpoint also has this unsigned
bound, since |U_d^lambda h|<=U_d1 pointwise for |h|<=1. Thus (I) bounds
the squared frequency sums of these quantities by

    C [d/phi(d)] B^-1 ||U_d1||_(L2(I_Y x G_d))^2

with the additional factor a_B(xi)^2 for an error. These estimates need
no regularity of g or h and no positivity of U_d^lambda.

Replace the product one factor at a time in (G). Cauchy--Schwarz over h'
is valid on the restricted frequency set because its squared sums can
be enlarged to all h' mod d. Multiplication by B/h cancels the window
factor B^-1. Summing boxes uses

    sum_Y ||U_d1||_(L2(I_Y x G_d))^2 << ||U_d1||_2^2 <<1,

by bounded overlap and (A), not a separate bound for each of O(B) boxes.
Schwartz integration absorbs 1+|xi|. At a fixed q, the TOTAL histogram
error is therefore

    (C_delta/h) [1/phi(q)] [hq/phi(hq)] B Delta.            (J)

This is the full box/interpolation ledger. In particular neither B nor
the residue count is omitted or paid twice.

## 4. Bound the retained signed histograms directly

For the replaced main expression apply (I) with V=U_d^lambda h and
V=U_d^lambda g, respectively. Cauchy--Schwarz in frequencies, followed by
Cauchy--Schwarz over boxes and bounded overlap, bounds the product of
local norms by

    C ||U_d^lambda h||_2 ||U_d^lambda g||_2
       <= C kappa_B^2 ||h||_2 ||g||_2 <= C kappa_B^2.

Again the B/h prefactor cancels |I_Y|<<B^-1. Schwartz integration and the
separation-index sum have the same finite smooth-norm losses as before.
At fixed q the retained signed main term is bounded in absolute value by

    (C_delta/h) [1/phi(q)] [hq/phi(hq)] kappa_B^2.           (K)

We have not projected away residue constants. We have not evaluated a
Ramanujan sum, inverted the remaining archimedean weight, or introduced
coarse features. Full signed-channel smallness bounds the entire expression.

The denominator sum costs only a logarithm. The elementary inequality
hq/phi(hq)<=[h/phi(h)][q/phi(q)] gives

    sum_(q<=Q) [1/phi(q)] [hq/phi(hq)]
      <= [h/phi(h)] sum_(q<=Q) (q/phi(q))^2/q
      << [h/phi(h)] log(2Q).                              (L)

To check the mean-value step, expand (n/phi(n))^2=sum_(d|n)b(d), where
b is nonnegative and supported on squarefree integers, b(p)=(1-1/p)^-2-1.
Then sum_d b(d)/d=product_p(1+b(p)/p)<infinity, proving
sum_(q<=Q)(q/phi(q))^2<<Q. Partial summation proves (L).

Combining (J)--(L), the total surviving-arc bound per edge is

    (C_delta/h) [h/phi(h)] log(2Q) [B Delta+kappa_B^2].      (M)

Since B Delta~B^-1/10 and kappa_B^2<<B^-1/40, this is a uniformly
vanishing multiple of 1/T for delta T<=h<=T. No power Q=B^.4 is lost.

## 5. Sum the edge bounds in the correct block normalization

For every positive allowed lag and bounded endpoint pair, the preceding
argument gives the following explicit ledger:

    |E[L^lambda_(i,i+h) g(S_i)h_test(S_(i+h))]|
      <= C Sigma(h)/T [r_B+exp(-c3 Cstar)] + O(B^-998)
       + [B^(-1/4+o(1)) + B^(-.15+o(1)) + B^(-49.75+o(1))]/T
       + O(B^-100)/T
       + (C_delta/h)[h/phi(h)]log(2Q)[B Delta+kappa_B^2].    (N)

Negative lags follow by symmetry.
For each positive lag there are at most M pairs; division by M and inclusion
of both lag signs costs at most twice the sum of the displayed edge bounds.
In particular there is no multiplicative C6.

The adopted bounded mean of Sigma controls (D). The other lag sum is

    sum_(delta T<=h<=T) [1/h][h/phi(h)]
       <= (delta T)^-1 sum_(h<=T) h/phi(h) <<_delta 1.

The last mean follows, for example, from the second-moment divisor expansion
used above and Cauchy--Schwarz. Therefore the normalized integrated supremum
is at most

    C exp(-c3 Cstar) + C r_B
      + O(T B^-998)
      + B^(-1/4+o(1))+B^(-.15+o(1))+B^(-49.75+o(1))+O(B^-100)
      + C_delta log(2Q)[B Delta+kappa_B^2].                 (O)

Every term after the first tends to zero with all auxiliary choices fixed.
This proves (C). It also proves uniformity in s on the fixed compact range,
because all separation, smooth, Fourier and arithmetic bounds above were
uniform there. The only nonvanishing coefficient is inherited from (D);
it is independent of delta,C6,Cstar. Thresholds and vanishing errors need
not be independent of those fixed parameters.


The signed kernel is never treated as positive. Cutoff and interpolation
errors use unsigned envelopes; Parseval and Cauchy--Schwarz use absolute
squares; the third Fourier sum remains unsigned. The integrated statement
(C) above is (I) in the main text. Sampling and arithmetic comparison are
supplied in Sections 2 and 3, rather than assumed from this appendix.
