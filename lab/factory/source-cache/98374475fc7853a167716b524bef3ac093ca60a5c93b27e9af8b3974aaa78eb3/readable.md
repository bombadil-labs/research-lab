# AR26 source cache — Anthropic Paper 2

Exact source: anthropics/formal-math@487d55985d80f85f6b749248c513ec43eae38336:lattices/papers/02-search-svp-to-sis-and-lwe.pdf
SHA-256: 98374475fc7853a167716b524bef3ac093ca60a5c93b27e9af8b3974aaa78eb3
Git blob: e86bf6f4ca15f0d7c3c07bf111646c84ce0369de

Scope: PDF physical pages 3–6, 29–31, 35 (114 pages total). The original full PDF is preserved as source.bin. Extraction is a best-effort source-order text rendering of page content streams using embedded ToUnicode font mappings, PDF text-position and spacing operators. Mathematical layout, superscript/subscript placement, bars, radicals, fractions, figures and line breaks may be flattened or ambiguous. Unmapped glyphs use ASCII fallback or replacement; counts are provided per page. This is an acquisition artifact, not a proof audit or a claim of exact mathematical transcription. Consult the original page and corresponding primary Lean declarations for ambiguous formulas and hypotheses. No scientific conclusion or new derivation is asserted here.

## PDF page 3 (page object 238)

Unmapped glyphs: 0/2967.

```text
Overview
Several reductions from worst-case lattice problems to SIS and to LWE query an oracle
on instances that are formed from the cosets of Gaussian samples modulo a lattice, and
decrease the width of these samples iteratively. The iterative reductions of Ajtai [Ajt96],
in the Gaussian form of [MR07, GPV08], and of Regev [Reg09], which we call Ajtai’s and
Regev’s iterations, terminate when the width reaches the smoothing parameter of the lattice,
because below it the distribution of the queries need not be statistically close to that of the
instances of the average-case problem. Hence, in a lattice of rank n, they find n linearly
independent vectors whose norms are bounded in terms of the smoothing parameter, but not
necessarily a nonzero vector whose norm is within a polynomial factor of the first minimum:
for the lattice L = Zx + TZn−1, with a short vector x orthogonal to TZn−1 and a large
number T, the norm bound that they guarantee is T, up to a polynomial factor. Search
SVP within a polynomial factor was known to reduce to SIS, by further arguments, for
special classes of lattices, such as those with λ2 ≥ poly(n)λ1, to which this lattice belongs if
T ≥ poly(n)∥x∥ (Section 1.4). We continue both iterations below the smoothing parameter,
where the oracle may behave arbitrarily: Ajtai’s iteration in Part 1 and, for queries on
random integer lattices (Definition 12.2) of the same rank as the input lattice, in Part 2,
and Regev’s iteration in Part 3.
Questions from the literature
• Lyubashevsky and Micciancio [LM09, Section 1.2] ask whether cryptography can be
based on the worst-case hardness of search SVP or CVP; see also [Pei09, Section 1.3]
and [Vai20, Open Problem 3.3]. Theorem A answers this question for the primitives
that are based on SIS. For encryption the reductions are quantum: Theorem C re-
duces search SVP to LWE with the approximation factor ˜O(n/α) and the condition
αq ≥ 2
√
n of Regev’s theorem. In [Ant26a, Corollary 12.1, Remark 12.3], by means of
Theorem 11.1 and a quantum reduction from SIS to decision LWE, the IND-CPA secu-
rity of Regev’s LWE-based cryptosystem, with Regev’s parameters and against circuits
without quantum advice, is based on the worst-case quantum hardness of search CVP
within ˜O(n3/2) (compare [Pei16, Section 2.2.2]). By [Ant26a, Remark 12.3], the same
conclusion is obtained from Theorem A and the proofs of [MM11, Proposition 4.10(ii)]
and [SSTX09, Theorem 4.1].
• A search-to-decision reduction for approximate SVP is asked for in [Reg04, Section 4.1],
[LM09, Section 1.2] and, in the same rank, in [Ben23, Open Problem 4.5]. Corol-
lary 18.2 gives a quantum reduction that, for γ ≤ nc, loses a factor ˜O(n3/2) and
increases the rank by a factor that depends only on c.
• A dimension-preserving reduction from SVPpoly(γ,n) to SIVPγ is asked for in [Sim22,
Problem 7]; Theorem B(b) gives one. Together with the reductions of [GMSS99,
Mic08, LM09, DH11], it shows that the approximate search problems SVP, SIVP,
SMP, SAP and CVP reduce to each other by classical reductions that change the
rank by at most one and achieve an approximation factor poly(n, γ) (Corollary 17.5).
• A deterministic reduction from SVPγ to SIVPγ in the same rank is asked for in [Mic08,
Open Problem 1], and a reduction to GapSVPγ is discussed in [SD16b, Section 1].
The reductions of Theorem B(b) and Corollary 18.2 do not preserve the approximation
factor. If there is a polynomial-time black-box reduction from SVPγ to SIVPγ or
to GapSVPγ in the same rank that applies to all powers of two γ between nc and
3
```

## PDF page 4 (page object 287)

Unmapped glyphs: 2/3008.

```text
2n, for a constant c, then SVP and SIVP within polynomial factors can be solved
by quantum algorithms in time nO(logn) times a polynomial in the bit length of the
input [Ant26a, Corollary 21.3].
Informal description of the method
In each of the three parts, the reduction draws a Gaussian sample g from a closed subgroup
of a Euclidean space, that is, a random point with density proportional to e−π∥g∥2 with
respect to the Haar measure, and queries an oracle on the value at g of a function that is
invariant under the translations by a lattice Λ in this subgroup. Let Φ(g) be the conditional
probability, given g, that the oracle succeeds, that is, that the query and the answer satisfy
a fixed condition that the reduction can test, and let
G = 2π E
�
Φ(g) (ggT − EggT)
�
,
a matrix that the reduction can estimate, since g is sampled by the reduction. Two facts
hold for every oracle.
• Orthogonality (Lemma 5.5). If w lies in the span of a sublattice of Λ whose smoothing
parameter is below 1/
√
2, then Gw ≈ 0: conditioned on the query, on the answer of
the oracle and on the coset of g modulo this sublattice, g has a discrete Gaussian
distribution on this coset (compare [ALSD21, Section 1.4.2]), and, as the width of
this distribution exceeds
√
2 times the smoothing parameter of the sublattice, the first
and second moments of the component of g in the span of the sublattice are close to
those of the continuous Gaussian of the same width on this span.
• Derivative (Lemma 5.7). If g = Mty for invertible linear maps Mt that are continuously
differentiable in t, where y lies in a fixed subgroup and the conditional probability,
given y, that the oracle succeeds does not depend on t, then d
dt E Φ(g) is a linear
function of G. For instance, if g = y/σ, so that y has density proportional to e−π∥y∥2/σ2,
then trG = σ d
dσ E Φ(g). This is the formula of the likelihood ratio method [Gly90].
Let M be the lattice, of rank at most n, from which Λ is constructed. If the probability
E Φ(g) that the oracle succeeds is much smaller at some width than at a large width, then
at some intermediate width trG is at least the difference of the two probabilities, divided
by the natural logarithm of the ratio of the widths. Hence the norm of some column of G
is at least this lower bound for trG, up to a polynomial factor, and this column is nearly
orthogonal (Definition 4.1) to N, the largest sublattice of M that is smooth at a suitable
multiple of the smaller width; this argument has a counterpart in the attack of Hardt and
Woodruff on linear sketches [HW13, Sections 4 and 5]. Here smoothness at s (Definition 3.1)
is a variant of the condition that the smoothing parameter is at most s; a sum of sublattices
that are smooth at s is smooth at s. The largest smooth sublattices form a filtration that is
an analogue of the canonical filtration of Stuhler [Stu76] and Grayson [Gra84] (Remark 3.11).
The lattice M is dilated by a factor of 2 along such a column; this doubles its determinant,
and it increases norms on the span of N by a factor of at most 1 + O(n−2). Thus, if
N is replaced by its image under the dilation, det(M/N) grows by at least a constant
factor greater than 1 with every dilation. After each dilation an LLL-reduced basis of M is
computed, and its last vector is removed as long as the norm of the last Gram–Schmidt
vector exceeds a fixed bound; this preserves the inclusion N ⊆ M and bounds det(M/N)
from above. Hence O(n2) dilations occur (Theorem 4.5); a similar alternation of scalings
and LLL with removals occurs in [vHN10]. If the probability that the oracle succeeds is not
much smaller at the smaller width than at the large width, then either the answers of the
4
```

## PDF page 5 (page object 329)

Unmapped glyphs: 2/3310.

```text
oracle yield, as in the known reductions, short vectors whose span contains N, or, in Parts 1
and 3, another matrix formed from second moments has a nonzero column that is nearly
orthogonal to N, in which case M is dilated along this column (Sections 1.3 and 18.2).
In Parts 1 and 2, if the span of the short vectors is a proper subspace of spanM, then M
is dilated along a nonzero vector of spanM that is orthogonal to this subspace, hence to N
(Algorithm 6.4); in Part 3 the span of the short vectors is spanM (Proposition 22.2). After
each dilation the iteration starts again, at a width that is determined by the reduced basis of
M, and the width is not decreased below a multiple of a fixed number s, to which the bound
for the norm of the last Gram–Schmidt vector is proportional. For each s, the statements
above on dilations and removals, and hence the bound O(n2), hold with N replaced by the
image, under the dilations applied so far, of the largest sublattice of the input lattice that is
smooth at s; this image is contained in N at all these widths. Polynomially many numbers
s are used (Section 1.3 and Corollary 4.6).
The three parts differ in the oracle or circuit and in the query (Table 1).
Part 1. The point g is an n × m matrix whose columns are discrete Gaussian samples
divided by their width, ggT is the n × n matrix product, and the oracle solves
SISn,m,q,β (Definition 1.1). Up to the division by the width, Λ consists of the matrices
whose columns lie in M; Lemma 5.5 is applied to the sublattice of those whose columns
lie in N, and it gives Gw ≈ 0 for w in the span of N.
Part 2. Up to a translation and a scaling, the point is a Gaussian matrix centered at a
multiple of the identity, and the query is a random sublattice of M, or the dual of
this sublattice, in the coordinates defined by the columns of this matrix. Here Λ
depends on the query; on the set where the matrix is close to its center, the conditional
probabilities of the values of the point, given the query, are approximately proportional
to those of a discrete Gaussian on a coset of Λ (Theorem 14.4). In the reductions that
use small widths (Section 17), an answer is called valid (Algorithm 14.1) only if it
yields both a short nonzero vector of the random sublattice of M and n short linearly
independent vectors of its dual; together they form a primal–dual pair (Definition 17.1).
Part 3. The point is (z/σ, e/χ), where z is a discrete Gaussian sample of width σ and e
a Gaussian error of width χ, as in Regev’s classical step [Reg09, Lemma 3.11]; the
coset of this point modulo Λ can be identified with a pair of the form of an LWE
sample, associated with a target x close to the dual lattice M∗ (Definition 20.6, where
M is called X); the dual of Λ is the embedding lattice for x and M∗ (Kannan’s
embedding, Lemma 20.7). The oracle is replaced by a circuit that is a distinguisher,
Φ(g) is the conditional probability of acceptance (Definition 20.8) given g, and G
is replaced by the second-moment difference Γ = G/E Φ(g), where g consists of m
independent points gi of this form and ggT =
P
i gigTi (Definition 20.4). The last
column of Γ determines the error vector of x, that is, its difference from a nearby
vector of the dual lattice, up to a vector whose component in the span of N is small.
This gives a decoder (Definition 19.3), that is, an algorithm for the Gaussian decoding
problem [PRSD17, Definition 2.13] with discrete instead of continuous Gaussian error
vectors; this problem is an average-case form of bounded distance decoding. The
decoder is tested on error vectors that the reduction samples. The decoder passes the
test only with small probability unless its success probability is close to 1; if S > 0 is
its success probability at width s (Definition 19.3), then 1/S is an upper bound for
the Gaussian mass
P
w∈M∗ e−π∥w∥2/s2 of the dual lattice, and this bound replaces the
promise in Regev’s quantum step [Reg09, Lemma 3.14] that the first minimum of the
dual lattice is large (Theorem 19.6). For continuous Gaussian error vectors this upper
5
```

## PDF page 6 (page object 407)

Unmapped glyphs: 2/2426.

```text
bound is known [CDLP13, Section 3, Lemma 3.4]. If the decoder does not pass the
test, then the test yields an error vector on which the decoder fails, and this gives
a nonzero vector that is nearly orthogonal to N; the lattice M is dilated along this
vector.
Part Oracle or circuit Query Result
1 solves SIS m discrete Gaussian samples
over q−1M, modulo M
short vectors whose span
contains all sublattices of M
that are smooth (Definition 3.1)
at a suitable multiple of the
width of the samples
2 finds short vectors of a
lattice drawn from Wn
(Definition 12.2) or its
dual
a random sublattice of M, or
the dual of this sublattice, in
the coordinates defined by
the columns of a Gaussian
matrix
the same, if each answer also
yields n short linearly
independent vectors of the dual
of the random sublattice
3 solves search or
decision LWE
discrete Gaussian samples
over q−1X and Gaussian
errors, modulo the dual of
the embedding lattice
a decoder for X∗, hence short
vectors of X whose span
contains all sublattices of X
that are smooth at a suitable
multiple of the width of the
samples
Table 1: The oracle or circuit of each of the three parts; M and X are the lattices from which the
queries are constructed.
Main results
Table 2 lists the main results; the precise statements, with all hypotheses, are in the
introductions of the parts. The worst-case problems, SIS, oracles, solvers and the smoothing
parameter ηε are defined in Section 1.1; Hermite-SVP, its variant HSVP± for a lattice or
its dual, and the distribution Wn of random integer lattices in Definitions 12.1 and 12.2;
circuits, quantum advice (for short, advice) and coherent calls in Section 19.1; and LWE
(with continuous Gaussian errors), δ-solvers and δ-distinguishers in Definition 20.1. Linearly
independent vectors v1, . . . , vn of a lattice L of rank n approximate the filtration by minima
of L within γ if every x ∈ L is a linear combination of those vi whose norm is at most γ∥x∥
(Definition 1.2); such vectors yield solutions of search SVP, SIVP and the successive minima
problem SMP with approximation factor γ, or, for short, within γ. We write log = log2;
the letter C denotes absolute constants; and δ is a lower bound for the success probability
or the advantage of the oracle or circuit. In the rest of the Overview, the letter g denotes
the approximation factor of Hermite-SVP or, together with g∗, a bound for primal–dual
pairs (Definition 17.1), and not a Gaussian sample. The symbols ˜O and poly are defined in
Section 2.1.
The following remarks complement Table 2.
• The algorithms of Theorem A(a) and Theorem C find vectors of a given lattice L of
rank n such that every sublattice L′ ̸= {0} of L lies in the span of those of norm at
most c ηε(L′), where c = Cβ
√
n and ε = (δ/(nm))C in Theorem A, and c = Cn/α
and ε =
�
δ/(nmln(2/α))
�C in Theorem C.
• For earlier results related to Theorem B, among them [Lov86, Ajt96, Cai03, Mic08,
TWL15, SD16a, dBDPMW20], see Section 12.3.
6
```

## PDF page 29 (page object 1348)

Unmapped glyphs: 6/2575.

```text
(a) Let s > 0 with i = rk L(s) ≥ 1, and s = si(L) ≤ s; so L(s) = L(s), both being
primitive of rank i. Some d ∈ D satisfies s ≤ ηε(Z)d ≤ 2s. By Theorem 4.5(c), the
run for this d returns vectors of norm at most 2γ0 ηε(Z)d ≤ 4γ0s whose span contains
L(ηε(Z)d) ⊇ L(s).
(b) The probability that an i-th call is made and that its answer is the first that is not
correct is at most ϵ, for every i ≤ 9n4.
5 Gaussian samples modulo a lattice
Informally, the query of a reduction is a function of a Gaussian sample that the reduction
draws, and this function is invariant under the translations by a lattice. Hence, for every
oracle, the conditional distribution of the sample, given its coset modulo this lattice and the
answer, is a discrete Gaussian on this coset. By scaling we may assume that the width is 1.
Definition 5.1 (Gaussian distribution on a closed subgroup, mixture of discrete Gaussians).
Let V be a Euclidean space. For a closed subgroup G of V, let DG be the distribution on G
whose density with respect to the Haar measure is proportional to ρ. For a random element
g of V, an event A and a lattice N ⊂ V, we say that, on A, g is distributed as a mixture
of discrete Gaussians (of width 1) on cosets of N [ALSD21, Section 4.1] if the measure
X 7→ Pr[A and g ∈ X] on V has density ρ with respect to a measure that is invariant under
the translations by N. If A is the sure event, we say that g is distributed as such a mixture.
If, on A, g is distributed as a mixture of discrete Gaussians on cosets of N, then its
conditional distribution, given A and the coset g + N, is the discrete Gaussian on this coset
(Lemma 5.2); so the conditional distribution of g given A is a mixture of these discrete
Gaussians. If, on A, g is distributed as a mixture of discrete Gaussians on cosets of N, then
also as a mixture of discrete Gaussians on cosets of every sublattice of N. If g ∼ DG for a
closed subgroup G that contains N, and the function x 7→ Pr[A | g = x] is invariant under
N, then, on A, g is distributed as a mixture of discrete Gaussians on cosets of N.
Lemma 5.2 (Conditional distribution given the coset). Suppose that, on A, g is distributed
as a mixture of discrete Gaussians on cosets of N. For a measurable function φ ≥ 0 on V,
let ¯φ(x) be the mean of φ under DN+x. Then E[φ(g)ψ(g) 1A] = E[¯φ(g)ψ(g) 1A] for every
measurable function ψ ≥ 0 that is invariant under N.
In words: given A and the coset g + N, the point g has the distribution DN+g; its
component orthogonal to spanN is determined by the coset, and its component in spanN
has a discrete Gaussian distribution on a coset of N. This conditioning argument is standard;
compare [MR07, Lemma 5.7].
Proof. Let m be the invariant measure, and w(x) = ρ(N + x). Then
R
¯φ ψ ρ dm is the sum
over y ∈ N of
Z
φ(x + y)ρ(x + y)w(x)−1ψ(x)ρ(x)dm(x) =
Z
φ(x)ρ(x)w(x)−1ψ(x)ρ(x − y)dm(x),
as m, ψ and w are invariant; and
P
y ρ(x − y) = w(x).
The first two parts of the next lemma are variants of [MR07, Lemma 4.2], and the third
is a variant of [Reg09, Lemma 3.15].
Lemma 5.3 (Discrete Gaussians above the smoothing parameter). Let Λ be a lattice with
span W, let ¯ε be a number with ρ√2(Λ∗ \ {0}) ≤ ¯ε ≤ 1
2, let c ∈ W, and let x ∼ DΛ+c.
(a) ∥Ex∥ ≤ 0.7 ¯ε.
29
```

## PDF page 30 (page object 1378)

Unmapped glyphs: 23/2097.

```text
(b) The trace norm of E[xxT] − 1
2πIdW is at most 0.5 ¯ε.
(c) If ¯ε ≤ 0.009, then Pr[x ∈ X] ≤ 0.72 for every affine subspace X ⊊ W.
Proof. Let Z(c) = ρ(Λ + c) = det(Λ)−1 P
w∈Λ∗ ρ(w)e2πi⟨w,c⟩ (Fact 2.3(a)); so Z(c) ≥
(1 − ¯ε)/detΛ. Differentiating the two expressions for Z once and twice with respect to c,
we get
−Z Ex = i
det Λ
X
w
w ρ(w)e2πi⟨w,c⟩, Z E
h
xxT − IdW
2π
i
= − 1
det Λ
X
w
wwTρ(w)e2πi⟨w,c⟩.
As t e−πt2/2 < 0.35 and t2e−πt2/2 < 0.24 for t ≥ 0, we have ∥w∥ρ(w) ≤ 0.35ρ√2(w) and
∥w∥2ρ(w) ≤ 0.24ρ√2(w), and ∥w∥2 is the trace norm of wwT; this gives (a) and (b).
(c) The subspace lies in a hyperplane {y ∈ W : ⟨y, p⟩ = t0} for a unit vector p ∈ W. The
probability in question is at most Eexp(−π(⟨x, p⟩ − t0)2). As t2 + (t − t0)2 ≥ 2 (t − 1
2t0)2,
this is at most ρ
�
S(Λ + c − 1
2t0 p)
�
/Z(c) for the map S = IdW + (
√
2 − 1)ppT. The lattice
SΛ has determinant
√
2 detΛ, its dual is S−1Λ∗, and ρ(S−1w) ≤ ρ√2(w) for all w ∈ Λ∗;
so the numerator is at most (1 + ¯ε)/(
√
2 detΛ), by Fact 2.3(a), and the ratio is at most
(1 + ¯ε)/(
√
2 (1 − ¯ε)) < 0.72.
For the first claim of part (b) of the next corollary compare [Reg09, Corollary 3.16,
Lemma 3.17].
Corollary 5.4 (Smooth lattices). Let Λ be s-smooth of rank r ≥ 1, and let ε′ = (1 +ε)r −1.
(a) If µ ≥ 1 and σ ≥
√
2µ s, then ρ√2
�
(σ−1Λ)∗ \ {0}
�
≤ ε′µ2.
(b) If ε′ ≤ 0.009, then the vectors of Λ of norm less than
√
2r s span the space spanΛ.
Moreover, λi(X) <
√
2nsi(X) for every lattice X of rank n with (1 + ε)n ≤ 1.009,
and for all i.
Proof. (a) The dual of σ−1Λ is σΛ∗, and ρ√2(σw) = ρ√2/σ(w) ≤ ρ1/(µs)(w). By Fact 2.3(d)
and Lemma 3.2(e), ρ1/(µs)(Λ∗ \ {0}) ≤ ρ1/s(Λ∗ \ {0})µ2 ≤ ε′µ2.
(b) By (a) and Lemma 5.3(c), a sample from DΛ,√2s lies in a given proper subspace of
spanΛ with probability at most 0.72; and its norm is at least
√
r ·
√
2s with probability at
most B(1)r < 0.18 (Fact 2.3(b)). For the last claim, let Λ = X(si(X)), of rank at least i.
The following lemma estimates second moments of a random element that, on an event,
is distributed as a mixture of discrete Gaussians on cosets of a lattice. For g ∼ DV and
the sure event, the left side of its inequality vanishes; this is Stein’s identity (Gaussian
integration by parts) for an affine function.
Lemma 5.5 (An approximate form of Stein’s identity). Let g be a random element of a
Euclidean space V with E∥g∥2 < ∞, let N be a lattice with span W such that, on an event
A, g is distributed as a mixture of discrete Gaussians on cosets of N, and suppose that
¯ε = ρ√2(N∗ \ {0}) ≤ 1
2. For all unit vectors p ∈ W and p′ ∈ V, and all c ∈ V,
���E
h�
⟨p, g⟩⟨p′, g + c⟩ − ⟨p, p′⟩
2π
�
1A
i��� ≤ ¯ε E
��
1 + |⟨p′, g⊥ + c⟩|
�
1A
�
,
where g⊥ is the component of g orthogonal to W.
30
```

## PDF page 31 (page object 1393)

Unmapped glyphs: 1/2628.

```text
Proof. By Lemma 5.2, applied to the positive and the negative part, the product ⟨p, g⟩⟨p′, g+
c⟩ may be replaced by its mean under DN+g. Under this distribution g⊥ is constant,
and x = g − g⊥ has a discrete Gaussian distribution on a coset of N in W. We have
⟨p, g⟩⟨p′, g + c⟩ = ⟨p, x⟩⟨p′, x⟩ + ⟨p, x⟩⟨p′, g⊥ + c⟩. By Lemma 5.3, the mean of the first
product differs from ⟨p, p′⟩/2π by at most 0.5 ¯ε, and the mean of ⟨p, x⟩ is at most 0.7 ¯ε in
absolute value.
In Parts 1 and 2 the Gaussian sample is a linear map X ∈ V ⊗ E, and the reduction
forms the vector Xζ from an answer ζ ∈ E of the oracle.
Lemma 5.6 (Avoidance of a subspace). Let V and E be Euclidean spaces, let X be a
random element of V ⊗ E, let W be a subspace of V , c ∈ V ⊗ E and ζ ∈ E \ {0}, and let N
be a lattice with span W ⊗ E and ρ√2(N∗ \ {0}) ≤ 0.009 such that, on an event A, X is
distributed as a mixture of discrete Gaussians on cosets of N. For every linear subspace S
of V that does not contain W we have Pr[A and (X + c)ζ ∈ S] ≤ 0.72 Pr[A].
Proof. By Lemma 5.2 it suffices to bound the probability of the event (X + c)ζ ∈ S under
DN+X0, for every X0 ∈ V ⊗ E. Under this distribution X⊥ = X − πWX is constant, and
this event occurs if and only if πWX lies in the set of all x ∈ W ⊗E with xζ ∈ S−(X⊥+c)ζ.
This is an affine subspace or empty, and it is not W ⊗ E, because every vector of W is of
the form xζ with x ∈ W ⊗ E, and W ̸⊆ S; apply Lemma 5.3(c).
The next lemma expresses the derivative in t of an expectation under a density propor-
tional to ρ(Mty − c), for linear maps Mt, as a covariance with a quadratic function.
Lemma 5.7 (Derivative of an expectation). Let G be a closed subgroup of a Euclidean space
V, let Φ: G → [0,1] be measurable, c a vector of a Euclidean space V′, and let Mt: V → V′ be
invertible linear maps that are continuously differentiable in a real parameter t. For each t let
y be a random element of G whose density with respect to the Haar measure is proportional
to ρ(Mty − c), and let x = Mty − c and τ = 2π⟨x, ˙MtM−1t (x + c)⟩, where ˙Mt = d
dtMt. Then
F(t) = E Φ(y) is continuously differentiable, and F′(t) = F(t)E τ − E[Φ(y)τ].
Proof. The number F(t) is the ratio of
R
G Φ(y)ρ(Mty − c)dy to the same integral with
1 in place of Φ, and d
dtρ(Mty − c) = −2π⟨x, ˙Mty⟩ρ(x) = −τ ρ(x). The integrals may be
differentiated under the integral sign, because the derivatives of the integrands are bounded
by Gaussian functions times polynomials, locally uniformly in t.
The random variable −τ is, up to an additive term that does not depend on y, the logarithmic
derivative in t of the density of y, that is, the score function; the lemma is the formula of
the likelihood ratio method [Gly90].
6 Ajtai’s iteration below the smoothing parameter
6.1 Trials
The reductions of this part, and that of Theorem 17.2, use an oracle through a procedure
with the following three properties.
Definition 6.1 (Trial). Let n ≥ 2 and 0 < ε ≤ 1
12, and let b, P > 0 be rational numbers
with bP ≥ 1. Let B ∈ Qn×k, where k ≥ 1, be a basis of a lattice M, let s ≥ ∥ ˜B∥/2b be
rational, and N = M(s/P). A trial for (B, s) with parameters (κ, K), where 0 < κ ≤ 1 ≤ K,
is a randomized procedure that returns a matrix R ∈ Rn×n with columns in spanM and,
possibly, a vector u ∈ M with ∥u∥ ≤ bs, such that
(Orthogonality) ∥E[R]Tw∥ ≤ κ∥w∥/(100n2) for all w ∈ spanN;
31
```

## PDF page 35 (page object 1521)

Unmapped glyphs: 15/2533.

```text
Proposition 7.2 (Properties of the trial for SIS). Let the oracle for SISn,m,q,β have success
probability at least δ, let b ≥ β
√
n and P ≥
√
2 be rational, and let
q ≥ 2b
q
ln(2n + 4)/π and 0 < ε ≤ δ
105 n3m2.
Then Algorithm 7.1 is a strong trial for every pair (B, s) as in Definition 6.1, with parameters
(b, P), κ = 0.4δ and K = 13 (Υ + 1)T.
Proof. The discrete Gaussian distributions of step 2 satisfy the condition of Fact 2.3(e),
because σ ≥ s ≥ ∥ ˜B∥/2b ≥ q−1∥ ˜B∥
p
ln(2n + 4)/π. If χ = 1, the coefficients of u in the
basis B are integers; so u ∈ M. The entries of XXT, X′X′T and ˆuˆuT are at most ∥X∥2F or
∥X′∥2F in absolute value, which gives (Boundedness). Let W = spanN, where N = M(s/P);
we may assume that N ̸= {0}, as otherwise (Orthogonality) and (Subspace avoidance) are
vacuous. Until the last part of the proof we ignore the replacement of R by 0 in step 5 of
the algorithm.
Invariance under a lattice. Consider steps 2 and 3 at a width σ = µs, µ ≥ 1. Then X is
a sample from DΓ for the lattice Γ = σ−1q−1M ⊗ Zm, and X′ is an independent copy of
X. The instance depends on yi only modulo M. Hence, on every event that is determined
by the instance and by the answer, X is distributed as a mixture of discrete Gaussians on
cosets of the lattice σ−1M ⊗Zm ⊆ Γ, and as one on cosets of its sublattice N = σ−1N ⊗Zm,
whose span is W ⊗ Rm. The lattice N ⊗ Zm is (s/P)-smooth (Lemma 3.2(d)), of rank at
most nm, and σ ≥
√
2µ s/P. By Corollary 5.4(a)
ρ√2(N∗ \ {0}) ≤ ε′µ2, where ε′ = (1 + ε)nm − 1 ≤ 2nm ε ≤ 2δ
105 n2m. (7.1)
The derivative. Let F(σ) = Pr[χ = 1] and G(σ) = 2π E[χ(XXT−X′X′T)] = 2π (E[χXXT]−
F(σ) E[XXT]). The samples (yi) take values y in a lattice that does not depend on σ, with
probabilities proportional to ρ(y/σ), and the conditional probability of χ = 1 given the
samples does not depend on σ either. Hence Lemma 5.7, for the parameter lnσ and c = 0,
gives σF′(σ) = trG(σ). The conditional expectation of R given b = 1 is
R Υ
0 G(seλ)dλ,
whose trace is F(s+) − F(s).
Large widths. For σ = s+ the lattice M is σ-smooth (Lemma 3.2(c)). Therefore the Gaussian
masses under ρσ of the cosets of M in q−1M lie in σk
detM [1 − 2nε,1 + 2nε] (Lemma 3.2(e),
Fact 2.3(a)), the instance is within statistical distance 4nmε ≤ 0.01δ of a uniform one, and
F(s+) ≥ 0.99δ.
Proof of (Orthogonality). Let w ∈ W and v ∈ V be unit vectors, let ¯ε = ε′µ2, and let
e1, . . . ,em be the standard basis of Rm. Then wTXXTv =
P
i⟨w ⊗ ei, X⟩⟨v ⊗ ei, X⟩. The
inner products of the v ⊗ ei with the component of X orthogonal to N are ⟨v′ ⊗ ei, X⟩,
where v′ = v − πWv; their squares have expectations at most 1/2π, by Fact 2.3(c). Hence
Lemma 5.5, for the event χ = 1 and c = 0, gives
��wT E[χ(2πXXT − mId)]v
�� ≤ 2πm · 1.4 ¯ε ≤ 9m¯ε.
The same bound holds with 1 in place of χ, by the same lemma for the sure event; so
∥G(µs)Tw∥ ≤ 18m ε′µ2. For the events that the answer is a given solution z, Lemma 5.5
for the unit vectors w ⊗ z/∥z∥ and v ⊗ z/∥z∥ gives likewise, after summation over z,
��wT E[χ(2πˆuˆuT − Id)]v
�� ≤ 2π ¯ε E
�
1 + ∥XTv′∥
�
≤ 9m¯ε.
As exp(2λ) ≥ 1 + 2λ, we have
R ∞
0 ε′ exp(2λ)dλ ≤ ε′/(2ln(1/ε′)) ≤ ε′/10. Averaging over b
and using wTπV = wT and n ≥ 2, we get ∥E[R]Tw∥ ≤ 1
2 (1.8 + 7.2)m ε′ ≤ 10−4 δ/n2.
35
```
