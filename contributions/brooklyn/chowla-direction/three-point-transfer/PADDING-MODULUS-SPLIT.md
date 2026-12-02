# Small padding moduli in the aggregate tested moment

The cross terms with a small residual padding modulus have a negligible
absolute contribution after summing over the actual bins. This uses an
exact padding probability law, not Liouville cancellation. An aggregate
tested-moment estimate suffices for the same correlation transfer, so
this removes a sector without requiring a separate bound in every bin.

A second calculation shows that the common-bin padding law, with its
padding and output Q-degree cuts, retains mass of order at least eta/L
with exponentially large residual moduli. This lower bound does NOT
include endpoint gates, P-degree projections or prohibited-site cuts.
The remaining signed arithmetic estimate, and Chowla, are unproved.

**Subsequent conditional reduction:** [FULLY-LIT-VECTOR.md](FULLY-LIT-VECTOR.md)
absorbs the complete second row before arithmetic conditioning. Under
Dirichlet GRH and the adopted uniformity inputs, it removes all nonempty
omitted-subset terms in aggregate L2. The fully lit moment is still open.

## Setup and the exact padding law

The parent is f4e3772be2158dd1a199b01a3d425fb286607242. Use the
positive-kernel or frozen construction of
[RELATIVE-PADDING-CUTOFF.md](RELATIVE-PADDING-CUTOFF.md), and the
prefixes and kernel of [TESTED-SECOND-MOMENT.md](TESTED-SECOND-MOMENT.md).
Keep fixed J,W before L tends to infinity, eta=exp(-J), K=exp(4J),
M=M_block, S=S_pad, and B=L^.995. Source [B] remains OpenAI's manuscript at
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf).
The parent records its PDF hash. Here we use its fixed-modulus prime
number theorem (2.2), padding definitions (2.4), finite comparison
Lemma 3.1, and tilted law from Lemma 4.5. No new GRH input is used.

Under E_*H=E[w(n)H]/S choose q,q' independently conditional on n,
each with probability mu_n(q)=u(q)1_(q|n)/w(n). Thus their joint law is

```text
P(q,q')=S^(-1) E[u(q)u(q')1_(q|n)1_(q'|n)/w(n)].     (1)
```

At each padding prime r, the four selection states are independent
of those at other primes and have probabilities

```text
(both, first only, second only, neither)
 = (16,4,4,5r-4)/[5(r+4)].                            (2)
```

Indeed the tilted probability r|n is 5/(r+4), and each divisor selects
an available prime with probability 4/5. This law includes the original
single factor 1/w(n); it is not the product of two marginal padding laws.

Write q=g a and q'=g c with g=gcd(q,q'). The residual modulus relevant
to the second edge is Q_eff=c=q'/gcd(q',q). The letters a,c below are
padding integers, not the earlier midpoint shift or a constant. After
summing out g, the exact joint law of coprime squarefree a,c is

```text
P(a,c)=Z_L h(a)h(c),
h(r)=4/(5r+12), h(a)=product_(r|a) h(r),
Z_L=product_(r in Q)(1-8/[5(r+4)]) asymp L^(-6/5).    (3)
```

The neither-exclusive state has probability (5r+12)/[5(r+4)]; divide
each exclusive probability by this to obtain h(r). The asymptotic
order of Z_L follows from sum_(r in Q)1/r=(3/4)log L+O(1) and the
convergent sum of reciprocal squares. Constants are independent of d,e.

## Small residual moduli have little common-bin mass

Fix actual tuple labels d,e. Let F_(d,e) be the event that (d,q),(e,q')
belong to the SAME actual S_b, including both padding-degree restrictions,
and that omega_Q(n)<=400 log L. Define

```text
J_(d,e)(T)=P(F_(d,e) and Q_eff<=T).                   (4)
```

For any T>=2,

```text
J_(d,e)(T) <= C L^(-6/5) log(2T).                    (5)
```

To prove this, common-bin membership implies
|log(ad/(ce))|<eta, since the common factor g cancels. For each fixed
c<=T, a lies in a multiplicative interval of logarithmic width 2eta.
Because h(a)<=1/a, its total weight is at most 1+2eta<=3 by the
elementary harmonic-sum bound, including intervals crossing one.
Also sum_(c<=T)h(c)<=1+log T. Apply (3), dropping coprimality,
prime-support, finite-bin and degree restrictions only in this positive
upper bound. This proves (5) uniformly even when d/e is large. No
assumption about a uniform fractional bin position is needed.

## The small sector is paid in the integer cross sum

Take T=sqrt(log L) for sufficiently large L. Let E_small,b be the sum
of absolute individual ordered cross contributions in bin b for which
at least one of q'/gcd(q,q') and q/gcd(q,q') is <=T. Count each
contribution once; a union bound will suffice. In either the H-gated
or frozen construction,

```text
sum_b E_small,b
 <= C MS L^(4/5)(20W^2)^J log(2T)+o(1)
  = o_(J,W)(LMS).                                    (6)
```

Here is the normalization and integer-comparison argument. In the
parent kernel (7), take absolute values, bound all endpoint gates by
one, and retain the common output Q-degree cutoff. Drop the output
P projection for this positive estimate. Sum over the four orientations,
and bound exact block multiplicity by M. This leaves the original
factor ML^2, the padding weight u(q)u(q')/w(x), and a_d(x)a_e(x),
where a_d=product_(p|d)|1_(p|x)-1/p|. For each b the output prefix has
length at most N_b+M, with (N_b+M)/N_b=1+o(1).

In the product model P and Q coordinates are independent. Equation
(5), uniform in d,e, pays the bin sum of the Q part with one S. For
the P part put A_i=sum_(p in P_i)|1_(p|n)-1/p|. Then

```text
sum_(d,e) E_P[a_d a_e]
 = product_i E_P A_i^2
 <= product_i(4V_i^2+V_i) <= (20W^2)^J.               (7)
```

The equality enlarges to all tuple pairs, including d=e. Use
E A_i<=2V_i, Var A_i<=V_i, and W<=V_i<=2W. Together with (5),
the two directed small-modulus conditions and orientations contribute
only absolute constants. The resulting bound is
C MS L^2(20W^2)^J L^(-6/5)log(2T).

For integer averages expand on exact output Q-divisibility states of
size at most 400 log L. On each state 1/w is a fixed bounded numerical
coefficient. Expand a_d a_e into divisibility indicators using
|1_(p|n)-1/p|=1/p+(1-2/p)1_(p|n). All coefficients are nonnegative.
The pair/bin eligibility and residual-modulus restriction are numerical,
not extra random predicates. There are exp(O(L)) numerical pair choices
and exp(O(L log L)) low-Q states; their coefficient and circuit budgets
fit the same exp(O(L^4)) allowance as the source deletion comparison.
Lemma 3.1 therefore gives a negligible aggregate error, even after the
ML^2 factor. The original long prefixes absorb endpoint rounding.
No Liouville-weighted residue identity or endpoint independence is used.

## An aggregate moment is sufficient

Let n_bin=floor(100L/eta)+1 and E_b=average_t||A_(b,t)g_t||^2 for
the construction under consideration. Instead of a separate bound on
each E_b, it is enough to prove

```text
sum_b E_b <= 2 n_bin MS K^2(C_T sqrt(W))^(2J),         (AT2)
```

with one C_T independent of J,W. Cauchy--Schwarz over origins and then
bins, the bound average||g||^2<=2MS, and the existing overlap identity give

```text
sum_b |C_b^(3,circ)|
 <= sqrt(2MS)/(2LM) * sqrt(n_bin * sum_b E_b)
    +O(n_bin exp(-L))
 <= (n_bin/L) S K(C_T sqrt(W))^J+o(1).                (8)
```

Since n_bin/L<=101/eta, this has the same fixed-count dependence as
the uniform-bin route. Divide by S V_*, with V_*>=W^J, to obtain at
most 101 eta^(-1)K(C_T/sqrt(W))^J plus the existing errors. The
order of limits in [PARAMETERS.md](PARAMETERS.md) is unchanged.

When estimating frozen cross terms, transfer their aggregate bound
back to the H-gated cross sum using the parent's weighted freezing
error (9), summed over bins, and retain the separately paid H-gated
diagonal. Choose its tolerance at fixed J,W before L. This gives an
H-gated (AT2) premise to which the already paid correlation deletion
applies. It does not identify the frozen and H-gated correlations.

Equation (6) is negligible at this aggregate scale for every fixed
J,W; no uniform per-bin X2 bound is asserted. Split the ordered cross
sum first into the union of the two small-modulus sectors and its
complement. The complement has BOTH residual padding quotients >T.
If also using the earlier near-label/shared-scalar bounds, apply their
disjoint partition only within this complement to avoid double counting.
The diagonal remains separately paid. An aggregate signed bound for
the remaining cross terms, with one absolute constant, is still needed.

## Large moduli survive the actual common-bin and degree cuts

For every fixed J,W and all actual d,e, there is an absolute c>0 such
that, for sufficiently large L depending on J,W,

```text
P(F_(d,e), both residual quotients >=exp(.4L))
 >= c eta/L.                                        (9)
```

The following construction verifies the common-bin condition instead
of inferring it from separate marginal size estimates. Split padding
primes at exp(c0 L), c0=1/1000. Allow every low-prime state from (2).
Write the low parts q0,q0'. Their expected logarithms are
(3c0+o(1))L each. Markov's inequality shows that both logs are <=L/20
with probability at least .88-o(1). Each low padding degree has mean
3log L+O(1), and the low output Q-degree mean is (15/4)log L+O(1).
Their variances are O(log L). Thus also imposing respective degree
caps 50log L, 50log L, 200log L leaves a fixed positive probability.

Above the split, require exactly one first-only prime r and one
second-only prime s, with r!=s, and no other selected prime. The
all-neither high-state probability tends to c0^(18/5)>0. Selecting
r,s instead multiplies it by 4/(5r-4) and 4/(5s-4).

For each actual bin with b eta in [L/2,3L/5], select r,s in

```text
log r in [b eta-log(q0 d),(b+1)eta-log(q0 d)),
log s in [b eta-log(q0'e),(b+1)eta-log(q0'e)).           (10)
```

Since log d,log e=O_(J,W)(B)=o(L), these windows lie in [.4L,.61L]
eventually, uniformly over the retained low data. The fixed-modulus
prime number theorem gives reciprocal mass comparable to eta/L in
each window. Removing r=s costs exponentially little. Hence each bin
supplies mass at least c eta^2/L^2. There are at least cL/eta disjoint
bins here; every completed pair has a unique bin, so summing gives
c eta/L. The padding degrees are at most 50log L+1, as required.

Conditional on neither selection at any other high prime p, its
output divisibility probability is 1/(5p-4). The total high output
degree has mean 2+O(log(1/c0)), uniformly in r,s. Consequently the
full output Q-degree cap removes only o(1) of this constructed mass.
Finally r,s exceed the low cutoff and are distinct, so the two residual
quotients contain r and s respectively. This proves (9).

Combining (5) and (9) shows that the small-modulus fraction of this
common-bin and degree-cut law is at most
C eta^(-1)L^(-1/5)log(2T), tending to zero for T<=sqrt(log L).
This fraction statement concerns F_(d,e), not the additional gates
of the tested kernel. We have NOT lower-bounded mass after endpoint
Q cuts, P projections, reciprocal rho gates or prohibited-site deletions,
and have not lower-bounded any signed Liouville sum.

## Remaining arithmetic input

The known unweighted Fourier estimate loses progression density when
applied to the remaining large residual modulus. Retaining L2 norms
gives only its square-root density; additive-character conditioning
alone loses the full modulus after normalization. These limitations
do not refute the remaining cross bound. They identify the need for
a cancellation argument averaged with the actual padding weights,
or another argument that preserves their divisibility mass.

The next check should target that weighted arithmetic estimate on the
large-modulus complement, retaining cell costs and fully lit terms.
Do not repeat the small-sector or uncut-law calculation as evidence of
new cancellation. The aggregate formulation changes the sufficient
moment hypothesis; it does not supply the missing hypothesis.

Prepared on 2026-12-02 in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. /root proposed the
low/high common-bin construction and synthesized the aggregate route;
/root/binary_transfer_audit derived the exclusive-padding law and
simple small-modulus bound and checked the lower construction;
/root/derivative_check derived the absolute aggregate small-sector
bound, integer comparison and tested transfer; /root/derivative_audit
checked the lower construction and primary Fourier limitations.
All are preparation contributors, not independent lab reviewers.
OpenAI retains attribution for the adopted source inputs; the linked
notes preserve earlier lineage. These are written source-relative
deductions, not numerical experiments, compiled formal proofs or an
independent lab assessment.
