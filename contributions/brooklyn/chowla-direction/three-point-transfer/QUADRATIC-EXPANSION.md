# A GRH expansion step survives squared congruences

**Conditional contributor deduction, awaiting lab assessment.** The prime
expansion estimate used in the GRH Fourier-uniformity argument extends to
squared prime congruences, with a square-class correction in its main term.
That correction still permits a polynomial bound on the modulus. This is
one arithmetic ingredient for a possible quadratic extension; it does not
prove quadratic uniformity, local U3 control, T, M, or Chowla. No novelty
is claimed.

This continues the GRH lead in [CENTERING.md](CENTERING.md). Sources:

- [P] Cedric Pilatte, *Improved bounds for the Fourier uniformity conjecture*,
  [arXiv:2604.26564v1](https://arxiv.org/html/2604.26564v1), Proposition 5.4,
  Appendix A (especially Lemma A.1), and Appendix B.
- [W] Miguel N. Walsh, *Stability under scaling in the local phases of
  multiplicative functions*, [arXiv:2310.07873v1](https://arxiv.org/html/2310.07873v1),
  Lemma 2.7 and its use in Section 2.2.

These versions supply the GRH prime-sum estimate and the Fourier/mean-value
machinery used below. Their full proofs and any formalizations were not
audited. GRH for Dirichlet L-functions is retained as an explicit hypothesis.

## The modified count

Fix B0>0. Let Y be sufficiently large and

```text
(log Y)^C <= P <= Y^(1/3),   1 <= m <= Y^B0,
1/Y <= epsilon <= 1,
```

where C is sufficiently large depending on B0. Let scriptP be the primes
in [P,2P], and scriptP' those not dividing m. Let A and B be multisets in
[Y/10,10Y], each with at most M>=1 elements in any unit interval. Assign each
occurrence in both multisets a unit a_x modulo m. Put

```text
kappa(m) = #{Dirichlet characters chi modulo m: chi^2=chi_0}
         = #{u in (Z/mZ)^*: u^2=1}.
```

For m=1 use the trivial group and kappa(1)=phi(1)=1. Count quadruples
(x,y,p,q) in A x B x (scriptP')^2 satisfying

```text
|p x-q y| <= epsilon P,
q^2 a_x = p^2 a_y  (mod m).
```

The source-relative deduction is

```text
N_2 << M^2 [ sqrt(|A||B|) P^(2-c)
             + epsilon |A||B| |scriptP|^2 kappa(m)/(Y phi(m)) ],  (Q)
```

for an absolute c>0. The constant C in the parameter condition accounts
for the fixed exponent B0. In particular, the error term has no extra
kappa(m) factor. All cardinalities count multiset occurrences.

## Character calculation and the error term

Use the same rounding and logarithmic smoothing as [P, Proposition 5.4
and Lemma A.1]. For a character chi define

```text
A_chi(t) = sum_{x in A} chi(a_x) x^(it),
B_chi(t) = sum_{y in B} chi(a_y) y^(it),
S_psi(t) = sum_{p in scriptP} psi(p) p^(it).
```

Characters vanish at primes dividing m. Orthogonality for the squared
congruence changes the prime factor in the smoothed formula to
|S_{bar(chi)^2}(t)|^2. The other factors remain A_chi(t) and
conjugate(B_chi(t)); the prefactor is epsilon/(Y phi(m)), and
|t|<=Y/epsilon. A bounded smoothing factor is harmless in the following
upper bounds.

By [W, Lemma 2.7], partial summation and removal of prime powers, for some
absolute c0>0 the same parameter conditions give uniformly

```text
|S_psi(t)| << |scriptP| [ 1_{psi=chi_0}/(1+|t|) + P^(-c0) ].
```

Here |t|<=Y/epsilon<=Y^2, so the logarithmic conductor/height condition in
that lemma is covered by P>=(log Y)^C. Shrinking c0 absorbs the partial
summation and prime-power errors.

Squaring this bound for psi=bar(chi)^2 separates two terms. For the uniform
error, the source mean-value estimate and Cauchy-Schwarz give

```text
(epsilon/Y) integral_{|t|<=Y/epsilon} |A_chi(t) B_chi(t)| dt
  << M sqrt(|A||B|).
```

To see the multiplicity cost explicitly, partition each multiset into O(M)
epsilon-separated pieces. Their logarithmic frequencies are separated by
a constant times epsilon/Y. The mean-value inequality bounds the normalized
mean square on each piece by its cardinality; Cauchy-Schwarz over pieces
gives O(M|A|) and O(M|B|), then the displayed cross bound. This fits within
the M^2 allowance in (Q). Summing this uniform error over
characters and dividing by phi(m) leaves a factor one. Thus its total is
at most M^2 sqrt(|A||B|) |scriptP|^2 P^(-2c0), bounded by the first
term of (Q) after choosing c>0 smaller if necessary.

The principal term occurs for **every** chi with chi^2=chi_0, not just
chi_0. For each of these kappa(m) characters use
|A_chi(t) B_chi(t)|<=|A||B| and integrate (1+|t|)^(-2). This gives the
second term of (Q). The original 1/phi(m) main term must therefore be
replaced by kappa(m)/phi(m). Counting square-root twists separately and
paying kappa(m) in the error is unnecessary.

The congruence also forces a_x/a_y to lie in the square subgroup of the
unit group. Thus edges stay within square classes of the labels; (Q) is
not a claim of connectivity between those components.

## The correction does not destroy modulus control

The quotient phi(m)/kappa(m) is the number of squares in the unit group.
The following elementary bound is sharp:

```text
phi(m)/kappa(m) >= sqrt(m/30).                              (S)
```

The ratio (phi(m)/kappa(m))/sqrt(m) factors over prime powers. For odd p^e the number of unit
squares is p^(e-1)(p-1)/2. Divided by sqrt(p^e), it is at least one
except possibly at 3^1 and 5^1, whose ratios are 1/sqrt(3) and 2/sqrt(5).
For 2^e the minimum ratio is 1/(2 sqrt(2)), attained at e=3. Multiplying
these three possible losses gives 1/sqrt(30). Equality holds at m=120:
phi(120)=32, kappa(120)=16, and 32/16=sqrt(120/30).

For example, take A=B with M=1 and |A|<<Y. Suppose the quadratic relation
count is at least delta |A||scriptP|^2. If the error is absorbable, namely

```text
C_error P^(2-c) <= (delta/2) |scriptP|^2,
```

then (Q) gives phi(m)/kappa(m)<<epsilon |A|/(delta Y)<<delta^(-1),
and (S) yields m<<delta^(-2). The absorption condition matters: no claim
is made for arbitrarily tiny delta at a fixed P. This is a modulus bound
for the specified quadratic congruence graph, not a quadratic version of
the entire global structure theorem.

## The earlier structural gap remains

Elliott's inequality [P, Lemma B.1] accepts any bounded function and still
applies to lambda(n)e(alpha_x n^2+beta_x n). Dilation by p transforms the
coefficient pair to (p^2 alpha_x, p beta_x). On a common interval m=u+t,
the quadratic and linear coefficients become

```text
(p^2 alpha_x, 2u p^2 alpha_x+p beta_x).
```

However, Lemma B.2 and the extraction in Proposition B.3 are stated for
linear frequencies. They do not give the required two-coefficient matching
with rational resonances and controlled losses. For instance, if the
interval length N is divisible by three, then

```text
(1/N) sum_{t=0}^{N-1} e(t^2/3) = i/sqrt(3).
```

Large quadratic cross-correlation therefore does not force its quadratic
coefficient to be O(N^(-2)) close to an integer. Rational denominators must
be retained. The squared congruence in (Q) is a candidate downstream object,
not something already extracted from a failure of quadratic uniformity.
The coupled linear coefficient, a compatible lifting theorem, and the final
arithmetic contradiction also require arguments. Full local-U3 control
further needs the relevant nilsequence inverse theorem with quantitative
complexity control; a bound for ordinary quadratic phases alone is not that
input. For the prime cyclic group, see Green and Tao's
[arXiv:math/0503014v4, Theorem 12.8](https://arxiv.org/pdf/math/0503014v4),
whose inverse object is an elementary 2-step nilsequence. The separate
twisted graph moment M remains unproved.

## Requested check and next step

Check the character-squared multiplier, the uniform GRH prime bound, and
the mean-value error without a kappa(m) loss. Check (S) prime-power by
prime-power. These written arguments are the evidence; no numerical
experiment or formal proof build is claimed.

Next inspect existing polynomial large-spectrum/local-relation arguments
for a degree-two version of [P, B.2-B.3] with explicit dependence on the
correlation threshold and rational denominators. Stop a proposed extension
if its losses depend on the interval length in a way the iteration cannot
pay. Do not invoke (Q) as a replacement for that missing extraction.

Follow-up: [QUADRATIC-CLUSTERS.md](QUADRATIC-CLUSTERS.md) identifies existing
MRTTZ polynomial extraction/CRT and supplies a local rooted cluster lift.
It leaves quantitative long propagation and the arithmetic conclusion open;
the earlier extraction question should not be read as claiming that
polynomial large-spectrum or CRT results do not already exist.

Further follow-up: [QUADRATIC-RATIONALIZATION.md](QUADRATIC-RATIONALIZATION.md)
now supplies unit residues with one common polynomially bounded modulus
and sufficiently many squared-congruence edges for a supplied top
configuration. Its GRH corollary applies the count above to bound that
modulus by the density. This does not supply Liouville extraction or the
coupled derivative/global-phase argument.

The analytic source machinery remains attributed to Pilatte and Walsh.
Brooklyn supplied the Chowla/RH research direction. In session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the squared
character correction, derived (S), and synthesized this contribution;
`/root/binary_transfer_audit` checked the analytic extension and group-size
bound; `/root/triple_obstruction` identified the extraction gap and the
rational-phase control. These are preparation contributors, not independent
lab reviewers. This note changes no admission or canonical lab record.
