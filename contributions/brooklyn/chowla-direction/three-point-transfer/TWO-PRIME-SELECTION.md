# Selecting a product or model component with the same phase

The normalized two-prime difference can pass to an admissible Type II
product component or Type I model component without changing its correlated
phase. The two correlation witnesses may be different subprogressions of
one ambient interval. Keeping that distinction pays the previously missing
selection step. It does not prove cancellation or complete arithmetic
step descent.

This continues [the shape-cut normalization and inverse ledger](TWO-PRIME-MODEL.md#shape-cut-with-a-controlled-mass-cost)
at `d6557fe0642ca95e53a7ed63c05e83b986bcacba`. Keep fixed J,W,tau,w,
the actual retained full bin, original harmonic mass and coupled Liouville
prefix. The selection argument itself uses the unconditional sieve
truncation below. Its use after the preceding model-level replacement
retains that replacement's Dirichlet GRH assumption. No novelty is claimed.

## One interval and two correlation witnesses

Let I=(X,X+H] intersect Z be a retained full product bin. Here X is the
product-shift scale, not the much larger Liouville-origin scale; H is
comparable to eta*X and H<=X. Put B=L^.995. Let

```text
A(n) = 1_{n=rp, r in P_i, p in P_j},
b_z(n) = 4*1_{n=1 mod5} Lambda_z(n),
D(n) = A(n)-kappa*rho(n)*b_z(n),
kappa = m_g/m0_g.                                      (1)
```

Disjoint supply labels give A(n) in {0,1}. The denominator m0_g is the
exact small-w model mass; the intermediate z-model retains this SAME
denominator. Thus the normalized field difference on I is exactly
p_field*D(n)/(m_g*n). Earlier estimates give kappa=1+o(1), positive,
and the BV norm of kappa*rho on I is O_{J,W}(1/B). Use
||v||_BV=||v||_infinity+TV(v). Fix any V>=1 bounding that norm.

Let F(n) be the SAME 1-bounded phase throughout; later it will be the
nilsequence or vertical nilcharacter supplied by the inverse argument.
Suppose that for a nonempty arithmetic progression P0 contained in I,

```text
|sum_{n in P0} D(n)F(n)| >= gamma*H,    0<gamma<=1/10.    (2)
```

All maximal sums below mean maxima over arithmetic subprogressions of
the original I. We keep certificate (2) on P0 even if a component is
selected on another progression. We do not claim that both correlations
hold on the later progression.

The normalized inverse correlation supplies such a certificate with a
paid loss. If its absolute sum on I is at least chi*H, then

```text
|sum_I (X/n)D(n)F(n)| >= chi*m_g*X*H/p_field.
```

The positive decreasing factor X/n has boundary-plus-variation factor at
most one in Abel summation (last value plus total variation). A prefix
P0 of I therefore has raw-difference sum at least that size. One may set
gamma=min(1/10,chi*m_g*X/p_field). On shape-retained bins,
m_g*X/p_field is comparable to 1/B with constants depending on J,W,tau.
Consequently a quasipolynomial inverse-correlation loss stays
quasipolynomial. For log z<=B^theta, theta<.1, |D(n)|=O_{J,W}(1), so this
prefix has length at least a fixed multiple of gamma*H. We nevertheless
keep I, not that prefix, as the ambient interval for the source theorems.

## A quantitative selection statement

Use the pure Cramer model Lambda_z. For
2<=z<=exp((log X)^(.1)) and H>=X^(1/2), the source
[Lemma 6.1](https://arxiv.org/html/2610.03707v2#S6.SS1)
provides an arithmetic function a_z supported on [1,X^(1/3)] with

```text
sum_{d<=Y}|a_z(d)|^2 <= C_s Y (log(2z))^2,  Y>=1,
sum_{n in I}|Lambda_z(n)-(a_z*1)(n)|
 <= C_s H exp(-(log X)^(4/5)).                          (3)
```

Increasing an absolute C_s if necessary does not change the statement.
Let N be the number of dyadic blocks meeting the first prime supply
with a possible product in I, so N=O_{J,W}(log X). Suppose

```text
C_s exp(-(log X)^(4/5)) <= gamma/(16V).                  (4)
```

Choose a positive parameter delta with

```text
delta <= min{1/10, gamma/[32V(N+1)],
                    1/[C_s(log(2z))^2]}.               (5)
```

Then there is an arithmetic function f satisfying one of the following:

- f is a Type II sum from one dyadic block of the first prime supply,
  with coefficient bounds in source Definition 4.1 and a maximal
  correlation at least delta*H with F on I.
- f=a_z*1 is a Type I sum with coefficient support X^(1/3), the same
  parameter delta, and a maximal correlation at least delta*H with F
  on I.

The original certificate (2), with its SAME F and P0, is retained in
both cases. This is the selection claim; it includes the model branch.

### Product branch

Triangle applied to (2) gives either

```text
|sum_{P0} A(n)F(n)| >= gamma*H/2
```

or the analogous inequality for kappa*rho*b_z. In the first case write
A as the sum of its N dyadic pieces alpha_R*beta, where alpha_R indicates
r in P_i intersect (R,2R] and beta indicates p in P_j. Both are bounded
by one, so for all Y>=1 their second and fourth coefficient moments
are at most Y. One piece has correlation at least gamma*H/(2N) on P0.
This is at least delta*H, and its coefficient inequalities are stronger
than the required delta^(-1) and delta^(-2) bounds. No supply restrictions
are dropped and no unordered-factor multiplicity is introduced.

### Model branch

If the model correlation is at least gamma*H/2, partial summation of the
BV factor kappa*rho along P0 produces a prefix P1 of P0 with

```text
|sum_{n in P1} b_z(n)F(n)| >= gamma*H/(2V).
```

This prefix is an arithmetic progression. Since b_z is exactly
4*1_{n=1 mod5}*Lambda_z, the progression
P2=P1 intersect (1+5Z) witnesses

```text
|sum_{n in P2} Lambda_z(n)F(n)| >= gamma*H/(8V).          (6)
```

It is nonempty by (6). There is no additive-character expansion and no
change to F. Apply (3) on the ORIGINAL I; its total L1 error also bounds
the error on P2, however short P2 might be. Conditions (4) and (6) yield

```text
|sum_{n in P2} (a_z*1)(n)F(n)| >= gamma*H/(16V)
                                               >= delta*H. (7)
```

Now a_z*1 meets source Definition 4.1(i): (3) and (5) give the coefficient
second-moment bound, while the constant second factor has variation norm
one on the single residue class modulo one. No claim that D correlates
on P1 or P2 was made; its correlation on P0 is still (2).

## Matching the structural consumers

The source classes are [Definition 4.1](https://arxiv.org/html/2610.03707v2#S4).
The Type I structural theorem is Proposition 4.3, not Proposition 4.1.
Its maximal-progression hypothesis accepts the witness in (7). The
nonabelian Type II theorem is Proposition 5.2; it accepts the dyadic
product branch and the analogous maximal witness. For either application
the phase must satisfy the theorem's actual vertical hypotheses: fixed
degree, last lower-central subgroup one-dimensional, nonzero vertical
frequency, and complexity/Lipschitz/frequency bounds included in M.
In particular enlarge M so that the required |xi|<=M/delta holds.

For this parameter application take V=1 once L is sufficiently large,
as permitted by ||kappa*rho||_BV=O(1/B), and choose delta equal to the
minimum in (5). Take log z<=B^theta with fixed 0<theta<.1 and
gamma^(-1), M <=exp((log L)^C), D_nil<=(log L)^C.
Conditions (3)--(5) permit delta^(-1)<=exp((log L)^(C')): N and
(log(2z))^2 are polynomial in L, and the sieve error is smaller than
the required quasipolynomial correlation. The source length parameters
are bounded by

```text
R_I = (M log X/delta)^(D_nil^C0),
R_II = (M/delta)^(D_nil^C1),
log R_I, log R_II <= (log L)^(C2).                       (8)
```

At fixed J,W, an active dyadic product factor scale R lies between
X^c and X^(1-c) for some fixed c>0, after harmless constant enlargements.
Indeed both factor logarithms are bounded below by B and above by a
fixed multiple of B. Thus H comparable to eta*X eventually satisfies

```text
H > R_I X^(1/3),
H > R_II max(R,X/R).                                    (9)
```

The short-length alternatives are excluded. With the vertical hypotheses,
the Type I branch therefore supplies a factorization through a subgroup
of smaller step; the Type II branch does so when its step is at least
two. This is structural factorization, not yet a cancellation estimate.

For an abelian Type II branch, source Lemma 6.7 separately needs both
the component maximal correlation and the original arithmetic-difference
correlation against the SAME polynomial phase. The selection above pays
that compatibility. Its additional range and high-frequency hypotheses
must still be checked for the chosen parameters; it is not a theorem
about arbitrary nilsequences.

## Remaining step and stopping point

Subsequent result: [the finite descent assembly](TWO-PRIME-DESCENT.md)
now pays the geometric and abelian obligations below and obtains a
two-supply U3 comparison under Dirichlet GRH and the cited structural
inputs. This selection statement remains only one part of that proof.

To continue descent, the geometric factorization must be converted into
a smaller-step correlation of the ORIGINAL D while paying subdivision,
smooth-factor freezing, rational-period and basis-change losses. The
source's last geometric step in Proposition 7.1 is a candidate template;
that proposition is stated for a different arithmetic function and is
not applied unchanged here. Preserve P0's certificate until a valid
transfer has been shown. Do not renormalize descendants for free.

The subsequent [progression comparison](TWO-PRIME-PROGRESSIONS.md) proves,
under Dirichlet GRH, the arithmetic gate described below. The geometric
transfer and abelian terminal case must still be assembled with this
selection statement before concluding a cancellation estimate.

The arithmetic gate was comparison on the resulting partial
progressions, whose moduli and inverse correlation parameters can be
exp((log L)^C). The published polynomial-modulus product profile does
not cover that range. A GRH progression estimate and a sieve calculation
for the intermediate model must retain the restricted supply density,
nonreduced residue classes, harmonic normalization and original mass law.
The follow-up pays these arithmetic obligations; their use in the complete
descent still needs to be matched to the geometric transfer.

No product U3 estimate, two-supply Liouville cancellation, full arithmetic
RMS, midpoint moment M or Chowla proof is established here.

Prepared on 2026-12-02 in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. /root synthesized the finite
selection statement; /root/binary_transfer_audit checked common-factor
removal, exact supplies and separate correlation witnesses;
/root/derivative_check derived a compatible mod-5 Type I representation
and checked the model branch; /root/derivative_audit identified the
simpler progression restriction and checked the precise source consumers
and parameter ranges. All are preparation contributors, not independent
lab reviewers. Original source authors retain attribution. Written
mathematics; no experiment, compiled formal proof or full source-proof audit.
