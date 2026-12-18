# The midpoint moment needs only the actual origin prefixes

The sufficient moment input M in [FINDINGS.md](FINDINGS.md#3-a-separate-missing-input-the-twisted-graph-moment)
asks for more origin uniformity than the Chowla transfer uses. It is enough
to bound the same twisted moment on the actual prefixes [0,floor(T_j)),
uniformly over the source bins. Arbitrary translated origin intervals are
unnecessary for this implication. This is a source-relative quantifier
reduction, not a moment estimate or a Chowla proof.

We also write the exact singleton integration on those prefixes. It leaves
a weighted correlation with different affine slopes and potentially 2k
Liouville factors. The new [fixed-J RMS result](FIXED-SUBSET-CENTERING.md)
does not estimate that expression. The reduction and this explicit remainder
determine the next arithmetic question without inventing a residue model.

**Later alternative:** [TESTED-SECOND-MOMENT.md](TESTED-SECOND-MOMENT.md)
uses the actual test vector to bypass the high moment altogether. Its
diagonal contribution is bounded; a signed weighted four-factor cross
estimate would suffice. That estimate remains unproved. The prefix-only
high moment studied here remains an alternative sufficient premise.

## Source and restricted sufficient premise

The parent is c02e9c8cde79fe947037ee21bf731b2bcc2c1897. Source [B] is
OpenAI's September 24, 2026 manuscript at
[openai/math commit 3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf),
PDF SHA-256 ccb6f339a7505db7ab158dae4b739164ed8dda32be4012b0310198dd32f5c70a.
The inspected declarations are (2.5), (5.5)--(5.8), and Propositions 8.3--8.4,
especially (8.9)--(8.13). Earlier source-adaptation assumptions remain those
of [PARAMETERS.md](PARAMETERS.md#fixed-count-order-of-limits).

Fix A,W and J, then let L grow, with

```text
X0=exp(L^A), eta=exp(-J), K=exp(4J),
k=floor(L), M_block=ceil(exp(103L)),
T_j=X0 exp(j eta), N_j=floor(T_j), 0<=j eta<=100L.
```

Use exactly the source bin matrices, cutoffs, deletions and unnormalized
Hilbert--Schmidt norm, inserting the midpoint twist defined in FINDINGS.
The following weaker premise suffices in place of M:

```text
(1/N_j) sum_(t=0)^(N_j-1) ||H3_j(t)^k||_HS^2
 <= [K(C_M sqrt(W))^J]^(2k)                       (M_prefix)
```

for every actual bin j and all sufficiently large L. ONE C_M must work
independently of both J and W. Starting thresholds may depend on the fixed
parameters, but must hold simultaneously for the actual bins at that scale.
The prefix is not replaced by a block of length M_block.

## Why the transfer uses no other moment averages

Source Proposition 8.4 uses precisely blocks
I_t={t+1,...,t+M_block}, 0<=t<N_j. Applied to this prefix, (M_prefix) and
Markov give the spectral-radius estimate of Proposition 8.3 outside a
fraction exp(-2k) of its origins. The deterministic absolute-entry bounds
survive the midpoint signs. The same abstract nonbacktracking transfer
therefore gives the projected matrix norm bound on its good blocks, with
C3=3 max{2,2 sqrt(8),e C_M}, still independent of J,W.

The averaged test-vector norm in (8.9) does use translated intervals:
for each internal block site it sums the truncated untwisted weight over
N_j origins. This uses the existing source Corollary 3.3, not a new
Liouville-twisted moment statement. Thus it does not restore the stronger
origin requirement on (M_prefix). The vector's Liouville factor disappears
from its squared norm.

The exceptional-block quadratic-form bound (8.10) is deterministic.
The overlap count m_N(n,r) in (8.12) is the same for the twisted form.
Its comparison with the prefix correlation uses only the absolute row
bound and the endpoint error (8.13). All relevant sites are positive
and at most N_j+M_block; log N_j=L^A+O(L). Consequently the fixed-count
implication (FJ) is unchanged with M_prefix replacing M. No estimate for
origins far beyond this range is needed.

## Exact integration of one singleton on integers

Fix a numerical trace word, including its initial block site. Write its
steps D_i=2 epsilon_i q_i d_i, epsilon_i in {-1,1}, its departure offsets
xi_i, and its midpoint offsets mu_i=xi_i+epsilon_i q_i d_i. The offsets
include the initial block site, so the actual arguments are t+xi_i and
t+mu_i. Its twist is

```text
Theta_w(t)=chi_w product_(i=1)^(2k) lambda(t+mu_i),
chi_w=product_i lambda(q_i d_i).                         (1)
```

Repeated midpoint offsets of even multiplicity cancel exactly. The set
of remaining offsets has even cardinality, at most 2k. If it is empty,
Theta_w is constant and the binary centering applies, as already noted
in [SINGLETONS.md](SINGLETONS.md#what-still-needs-arithmetic).
Closure alone does not assert that it is empty.

Let p be a singleton prime in step i. Since p divides q_i d_i,
mu_i=xi_i mod p for either orientation. Set I={0,...,N_j-1},
I_*={t in I:p divides t+xi_i}, and let H(t) contain the FULL remaining
weighted expression, including the twist and all deletions. Conditional
means over an empty set are defined as zero. Direct counting gives

```text
E_I[(1_(t in I_*)-1/p) H(t)]
 = (1/p)(E_(I_*)H-E_I H)
   + (|I_*|/N_j-1/p) E_(I_*)H,
||I_*|/N_j-1/p| <= 1/N_j.                              (2)
```

Thus the endpoint error is at most ||H||_infinity/N_j. It is negligible
even after the source's recorded scalar-expansion budget, because
log N_j=L^A+O(L), A>=1000, whereas that budget is exp(O(L^2 log L)).
This is one integration on the original prefix, not successive
conditioning on a huge primorial.

In the forced term put t=ps-xi_i. Complete multiplicativity gives exactly

```text
Theta_w(ps-xi_i)
 = -chi_w lambda(s+epsilon_i q_i d_i/p)
     product_(a!=i) lambda(ps+mu_a-xi_i).                (3)
```

Every other weight and deletion remains evaluated at ps-xi_i, and s
ranges over the interval specified by ps-xi_i in I. This is one slope-one
factor and up to 2k-1 slope-p factors, before any repeated-factor
cancellation. The prime, offsets and number of factors all vary with L.
Neither a fixed-affine-pair theorem nor the original three-factor RMS
estimate applies without additional uniformity and control of the weights.

If other residue conditions t=b mod Q are imposed first, with (Q,p)=1,
the analogous coefficient discrepancy is at most 1/|I intersect (b+QZ)|
per nonempty conditional mean. The weighted error also carries
||H||_infinity; recombining classes can cost O(Q ||H||_infinity/N_j).
The full residue modulus
need not be short, so this is not a justified route to iterating (2).

## The summation budget remains part of the arithmetic question

Let a_w(t) be the original untwisted word contribution, with external
site/copy indices included in the word sum. The remaining sufficient
quantity after the [few-singleton bound](SINGLETONS.md) is

```text
E_j(L)=sum_(w:S1(w)>L^(1/4)) |E_(0<=t<N_j) a_w(t)Theta_w(t)|.
```

It suffices to prove E_j(L)<=K^(2k) W^(Jk) exp(C0 Jk), uniformly over
the actual bins, with absolute C0. Adding the already-paid contribution
then only enlarges the absolute moment constant. Factors outside the
2k-th power depending on fixed J,W, or relative exp(o_{J,W}(L)) losses,
can be absorbed by increasing the threshold and an absolute constant.
Uncontrolled factors C(J,W)^(2kJ) cannot be absorbed in this way.

Source (5.5) bounds the total absolute coefficient mass of its raw test
expansion by exp(O(L^2 log L)). A new uniform error e_L for each expanded
test must therefore be multiplied by that mass before comparison with
the target. For example e_L=exp(-L^3) is safely sufficient, but an
unspecified o(1) is not. This is a sufficient error budget, not a necessary
rate for all possible approaches. A method retaining cancellation or
reciprocal weights through summation can have a better budget.

## Next bounded arithmetic check

Equations (2)--(3) stop at a genuine unestimated correlation. The source
deletion-witness proof starts from a mixed difference of deletion
indicators. With actual midpoint factors, a difference can also come
from those factors while the deletion stays unchanged. The exact
integration alone does not recover the source witnesses or prove M_prefix.

The next check should preserve the word sum while investigating whether
the midpoint factor can be approximated, under the original residue
tests, by a bounded conditional mean that is independent of sufficiently
many singleton coordinates. Such independence would leave those
coordinates available to the witness-cover argument. It has not been
established for Liouville. Check the actual integer-origin comparison and
aggregate error before using any formal independent-coordinate identity.
If no such estimate can be supplied, retain that limitation rather than
publishing a relabeled moment premise as progress.

Prepared on 2026-12-02 in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. /root identified the
excess origin quantifier and synthesized the note; /root/derivative_audit
verified the prefix-only transfer and aggregate error budget;
/root/binary_transfer_audit derived the integer conditioning and
mixed-slope identity; /root/derivative_check checked deletion-witness
scope and midpoint parity. These are preparation contributors, not
independent lab reviewers. The source construction and transfer remain
attributed to OpenAI [B]; linked notes preserve earlier lineage. No new
experiment, compiled formal proof or full transitive source-proof audit
was performed. The moment and Chowla remain unproved.
