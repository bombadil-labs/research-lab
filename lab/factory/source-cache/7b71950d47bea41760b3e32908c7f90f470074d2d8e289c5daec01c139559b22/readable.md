# AR26 immutable pinned source cache — paper 1

Anthropic, *Galactic quasi-polynomial quantum algorithms for integral and module lattices*. Source: anthropics/formal-math@487d55985d80f85f6b749248c513ec43eae38336:lattices/papers/01-quasi-polynomial-quantum-algorithms.pdf. Raw SHA-256 7b71950d47bea41760b3e32908c7f90f470074d2d8e289c5daec01c139559b22.

Nonexperimental source acquisition by W3. Selected physical pages follow the frozen SOURCE_PINS.json. Extraction is from the exact PDF object streams and embedded ToUnicode maps, not a reconstructed edition; text order and whitespace are best effort. Mathematical layout, super/subscripts, figures and glyphs marked � are not reliable in this plain-text cache. No page rendering, proof checking or formal execution was performed. Original PDF bytes are retained alongside this text. The source audit must distinguish source statements from interpretation and inspect the original when notation is decisive.

## Physical PDF page 8

•For decoding in integral lattices, for orthogonal decompositions, for isometries, and
for the orthonormal bases of Theorem 31.1 the output is correct with probability at
least 1−ε.
•The distribution of the output of a sampling algorithm is within statistical distance ε
of the discrete Gaussian; in the second row of Table 1 the lower bound for the width,
with its dependence on ε, isO(
√
m+log1/2(1/ε)), and the hypothesis on the width is
(Width for radius 1/
√
2) in Corollary 38.4 and (Width) in Corollary 1.5.
•Except for the algorithm for discrete Gaussian sampling, the algorithms in Table 2 have
zero error, that is, in every execution they terminate within the stated number of steps
and return a correct output or, with probability at most 1
2, ‘failure’ (Definition 9.8);
for Module-LWE this holds outside a set of instances whose probability is bounded in
Theorem 9.1 and Theorem C. The bound in Theorem 9.1 is less than 1if and only if
n > 10B4ln
�
13(3 /2)kln(2q)
�
, where k=d+m; the bound in Theorem C(a) depends
on a number B0≥1and exceeds exp(−kn/B 40) + p0, where p0is the probability
that the absolute value of some coefficient of the secret exceeds B0σsor that of some
coefficient of the error exceeds B0σe(Definition 12.8). A filtration is returned with a
certificate that the algorithm Verify of Theorem A accepts, whereas the algorithm of
Theorem B(d) returns no certificate (Section 13.2).
Informal outline of the methods
Class states. Parts 1 and 5 use a quantum state that is a superposition over the bases of
a lattice L; each basis is represented by its Gram matrix and its class modulo 2κN, where N
is a sublattice of finite index and κ≥2is an integer (Definitions 3.4 and 33.5). This class
state hides, in the sense of Definition 3.1, the group of the automorphisms of L/2κNthat are
induced by the isometries of Lthat map Nonto itself (Theorem 33.7). The intersection of
this group with a suitable 2-group of automorphisms of L/2κNis the hidden subgroup; an
example is the subgroup induced by the isometries hwith (h−1)L⊆2N. Generators of the
hidden subgroup are computed from copies of the class state by means of the subgroup state
conversion of Imran and Ivanyos [ II24 , Lemma 2], applied to states that hide a subgroup in
place of purifications of subgroup states; this conversion is an analogue of the combination
of states in Kuperberg’s sieve [ Kup05 ]. In Part 1, where L=J♯and N=Jfor an integral
lattice Jof rank r, the input of the circuit that prepares the class state contains a full-rank
set in J♯; if its squared norm is at most R, where R≥2, then κis chosen with 2κof the
order of Rlog2(rR), and the generators are computed from 2O(log2(rR))copies of the class
state (Proposition 3.8 and Theorem 4.11 with the parameters of Table 5.1; for Part 5 see
Theorem 31.2(a) and Theorem 34.3).
For an integral lattice Λ, a vector of norm less than 1in a coset of Λin its dual lattice
Λ♯corresponds to a vector of norm one in an integral lattice Jof rank rkΛ + 1 , hence to a
reflection hofJwith (h−1)J♯⊆2J, which induces an element of the hidden subgroup for
L=J♯and N=J. Given a full-rank set in Λ♯of norm at most 12m, where m=rkΛ, this
yields a decoder , that is, an algorithm for bounded distance decoding or for list decoding;
the quantum step of Regev’s reduction (Appendix B) is applied with this decoder in place
of the one that uses an oracle for LWE. The resulting analogue of Regev’s iterative step
replaces a full-rank set in Λ♯of norm ℓ > 12mby one of norm at most ℓ/
√
2; it uses the
decoder for a multiple ab, with a positive integer a, of the integral form bonΛ, with respect
to which the given set, divided by a, has norm at most 12m(Proposition 7.4, applied to
ab). Repeated application, starting from the basis dual to the given basis of Λ, yields a
8

## Physical PDF page 9

full-rank set in Λ♯of norm at most 12m(Proposition 7.5), and a further quantum step
yields discrete Gaussian samples (Sections 1.2 and 26.2).
Integral forms. In Part 3 module lattices over Z[x]/(xn+ 1) are regarded as lattices
over Z[x+x−1], the ring of integers of the maximal real subfield of Q[x]/(xn+ 1) (the ring
ONwith N=⌈n/2⌉, Definition 15.6), that is, as finitely generated projective modules over
this ring with a metric , a family of positive definite forms at the real places (Hermitian
vector bundles, Definition 10.3); the canonical filtration is the same (Lemma 15.7). If a
totally positive definite integral form ϕon such a lattice, with metric h, satisfies ϕ≤eΩh
(Definition 15.8), then the slopes of all nonzero saturated submodules are at most 1
2Ω
(Lemma 15.9); for Euclidean lattices the slope is −lnnd . For such a lattice U, of rank δ
over this ring, and a partition νwith at most δparts, the Weyl module Lν(U)ofshape νis
a saturated submodule of a tensor product of exterior powers of U, with the induced metric
(Definition 15.10); for U=Zδit is the usual Weyl module of highest weight νover Z, that
is, the value at Zδof the coSchur functor Kνof [ABW82 , Definition II.1.3] (in that paper
the letter Ldenotes the Schur functors).
For every ηwith 0< η ≤1a suitable family of integral forms on Weyl modules yields
an upper bound for the canonical polygon pUthat exceeds pUby at most η; the family is
a certificate of this bound (Definition 15.13). Here pUis the least concave function with
pU(rkW)≥deg Wfor all saturated submodules WofU, where deg is the normalized
Arakelov degree (Definitions 10.4 and 10.9); for a Euclidean lattice Uthe convex canonical
polygon of [Gra84, Discussion 1.16] is the graph of −pU.
The forms are computed from samples from discrete Gaussians on the duals of the
integral lattices that are defined by integral forms computed earlier in the algorithm. The
flag vectors of a given shape are the points of the cone over the highest weight orbit, that
is, the multiples of the vectors in the orbit of a highest weight vector under the general
linear group, and the unit flag vectors are those of norm one (Definition 15.10). A majorized
form on a Weyl module is a triple (ϕ,G,s )that consists of an integral form ϕ, a metric G
with Tr(G−1ϕ)≤1and an upper bound sfor the values of Gat the unit flag vectors; the
number sis its bound (Definition 17.1). For the shapes with at most Dcolumns, where
Dis defined in Section 16.2, the existence of majorized forms with small bounds follows
from inequalities between the infima of the natural logarithms of these bounds for different
shapes (Proposition 16.6, (16.7) and Section 14.2).
These inequalities follow from properties of majorized forms, three of which are assertions
on the outputs of algorithms (Proposition 17.9 and Remark 17.10); the algorithm Approx of
Theorem 14.1, which for given Uand ηreturns a chain of terms of the canonical filtration of
Uand a certificate of an upper bound for pUthat exceeds pUby at most η, is composed of
these algorithms. It starts from the forms that a positive integral multiple of the metric of
Uthat is ON-valued on Uinduces on the Weyl modules (Construction 17.15). A square-root
step yields a majorized form on Lν(U)from majorized forms on lattices Lλ(U)with λ≤2ν
in the dominance order (Proposition 21.14); as λ= 2 νoccurs, products of forms and
square-root steps alone do not yield smaller bounds. For the shape with mcolumns of
length g, the improvement procedure (Construction 22.16 and Theorem 22.4) decreases the
bound of a majorized form, or it returns a saturated submodule of rank gofU, which in
Approx is a term of the canonical filtration (Proposition 17.14). The improvement procedure
uses ON-valued forms that vanish at all flag vectors and a rank-two algorithm over ON
(Definition 17.7), which for N≥2executes Approx over ON/2on a lattice of rank four,
and for N= 1 is given by Gauss reduction (Construction 23.4). Applied to the lattices
between pUand U, where pis the prime ideal of ONabove 2,Approx yields all terms of
the canonical filtration of U(Theorem 24.5).
9

## Physical PDF page 10

The maximal slope of Lν(U)is at most the number pU(ν)of Definition 15.10 plus a
term that, for fixed δ, is logarithmic in the number of columns of ν(Theorem 25.1(a)); the
proof of Theorem 14.1 does not use this theorem.
Decoding and Module-LWE. If a point vof a module lattice Λof rank kand a target t
satisfy ∥t−v∥<1
2ndmin(Λ), then the saturated rank-one submodule that contains (t−v,1)
is the first nonzero term of the canonical filtration of the embedding lattice of rank k+ 1
over Z[x]/(xn+1) (the analogue over this ring of Kannan’s embedding) with the embedding
factor 1
2ndmin(Λ) (Definition 11.9 and Proposition 11.11). The solutions of small norm of a
Module-LWE instance of rank dwith msamples modulo qand with matrix Acorrespond
to those points of the q-ary module lattice ΛAof all pairs (y,y′)with y′≡Ay modulo
q, of rank k=d+m, that are close to a target (Section 9.5). If qsatisfies the lower
bound in Proposition 12.7 for the scaling factor ω= 1 (Definition 12.1), and η > 0, then
ndmin(ΛA)>e−ηnd(ΛA)for a uniformly distributed A, except with probability at most
12(3 /2)kln(2 q)e−ηn.
Ideals. Let mbe a fractional ideal of a number field Kof degree nas in Table 1, and ∥x∥
the norm induced by the canonical embedding. The algorithm of Theorem 26.3(a) computes
a number a≤Cn(|C|+ln2n)Nm(m)−2/n, where Nm is the absolute norm, and an integral
form bonmwith 1
3a∥x∥2≤b(x,x)≤a∥x∥2; the form is a sum of Hermitian scaled trace
forms TrK/Q
�
θcxc(y)
�
,c∈C. The coefficients θcare discrete Gaussian samples, which are
obtained from integral forms that are computed recursively, in the same way, for the ideals
mc(m)in place of m; in the base case the forms are obtained from LLL-reduced bases. If m
is the dual of an ideal Iwith respect to the trace form, further discrete Gaussian samples
yield short vectors of I(Section 26.2).
Two algorithms for ideals. For the fractional ideals of Q[x]/(xn+ 1) , where nis a
power of two, approximate SVP and SIVP are solved by two algorithms, neither of which is
a special case of the other; both use the algorithms of Part 1.
•The algorithm of Theorem 26.3(b) applies to all number fields that are Galois over a
totally real subfield. It executes the algorithm of Proposition 7.5 and the circuit of
Proposition 7.3 on lattices of rank at most n; for the field Q[x]/(xn+ 1) , whose root
discriminant is n, its approximation factor is Cn2(ln2 n)1/2.
•The algorithm of Theorem B(b), applied to module lattices of rank k= 1, has the
approximation factor (1 + o(1)) n/(2π). A module lattice Λof rank one is semistable
(Lemma 11.5(b)), so that its canonical filtration is 0⊊Λ; the algorithm uses the
canonical filtrations of embedding lattices of rank two, for the dual of Λ, which are
computed by the algorithm of Corollary 9.9, and for n≥2the Gaussian sampler is
applied to lattices of rank greater than n52·22=n208(Remark 23.9).
The proof of neither theorem uses the other theorem. On the fractional ideals of Q[x]/(xn+1) ,
discrete Gaussians are sampled by the algorithms of Proposition 30.6 and of Theorem B(d);
when both widths are measured in the norm of the canonical embedding, the lower bound for
the width in the latter is smaller by a factor of order n(ln2n)1/2(Section 30.3). The passage
from an ideal mto the ideals mc(m)and back is analogous to the proof of Proposition 19.7:
there an integral form on the tensor power L⊗Nof a lattice Lof rank one over ONis obtained
by the LLL algorithm, and an integral form on LbylogNapplications of Corollary 19.6.
The corresponding step for Weyl modules is Proposition 21.14; for lattices of rank at least
two over ONit is combined with the improvement procedure (see the paragraph on integral
10

## Physical PDF page 11

forms). For n≥2a fractional ideal of Q[x]/(xn+ 1) is a lattice of rank two over On/2, not
of rank one (Lemma 15.7).
Summands and isometries. For a pair N⊆Lof lattices of the same rank, the isometries
hofLwith (h−1)L⊆2Nare the maps that are −1on an orthogonal summand P⊆N
ofLand 1on its orthogonal complement (Theorem 33.2); the indecomposable orthogonal
summands of Lthat lie in Nare obtained from generators of the group of these isometries.
After a scaling of the form, the computation of these summands for an arbitrary pair
N⊆Lis reduced to the case of a pair J⊆J♯of an integral lattice and its dual, with an
endomorphism structure (Definition 31.3 and Lemmas 39.2 and 39.4); repeated application
of an analogue of Regev’s iterative step yields short vectors in J♯(Propositions 7.5 and 39.3).
An isometry Λ→Λ′corresponds to an involution of Λ⊥Λ′that interchanges Λand Λ′; for
aZ[ζ]-linear isometry of modules over Z[ζ]this involution lies in a 2-group of isometries
that is defined by complete flags in Λ/(1−ζ)Λand Λ′/(1−ζ)Λ′, the second of which is
the image of the first (Lemma 40.2); the algorithm fixes the first flag and runs through all
choices of the second (Theorem 40.3(b)). For a Barnes–Wall lattice Xof rank 4j≥4over
Z, scaled as in Theorem 31.7, the group P(X♯,X)of the isometries hwith (h−1)X♯⊆X
and (h−1)X⊆2X♯is isomorphic to the extraspecial 2-group of [ NRS01 , Section 2]
(Corollary 41.6); the isometries φ:X→X′satisfy φP(X♯,X)φ−1=P(X′♯,X′), and are
computed from generators of these groups (Definition 31.6, Theorem 41.3, and Section 31.3).
Logical dependence of the parts
Appendix A is used in all parts. Apart from this, the parts depend on each other as follows.
•Part 1 uses Appendix B, in Section 7, and is independent of the other parts.
•Part 2 assumes the hypothesis (Sampler) on Gaussian sampling, which follows from
Corollary 1.5 (Lemma 9.6), and uses Theorem A, which is proved in Part 3; see
Section 9.7 for the assertions that depend on these results. It uses Appendix C.1, in
the proof of Corollary 9.9 also Lemma D.5, and, in Section 13, Appendix B.
•Part 3 uses Appendices C and D and, from Part 2, Section 10, the definitions in
Sections 9.2 and 9.3 and the inequality (Wald) of Section 9.3; it does not assume
(Sampler). Section 25 uses Sections 10, 15 and 20, Lemma 16.2 and, for the second proof
of Corollary 24.8 in Section 25.6, Construction 24.6, Proposition 24.1, Theorem 24.5
and the bound for the bit length of πin Step 2 of the proof of Theorem A.
•Part 4 uses Part 1 and, in Section 28, Appendix B; Sections 29 and 30 do not use
Sections 27 and 28.
•Part 5 uses Part 1, in Section 34 also Appendix E, and, from Section 38 on, Part 4
and Appendix B.
The dependence of the main statements of Parts 2, 3 and 5 on each other is described in
Section 9.5, in Section 14.2 and at the end of Section 31.1, respectively. Figure 1 shows how
the main statements of Parts 1 to 4 depend on each other. The input of the algorithm of
Proposition 7.5 contains no full-rank set in the dual lattice; the forms and full-rank sets to
which it applies the algorithm of Proposition 7.4 are described at the end of the paragraph
on class states above (see also Section 1.1).
11

## Physical PDF page 12

Theorem 5.2 ∗
unimodular summands;
vectors of norm one
Proposition 6.3 ∗
decoding up to distance 12
Proposition 7.3 ∗
Gaussian sampling
Proposition 7.4 ∗
dual vectors of
norm at most 6m
Proposition 7.5
dual vectors of
norm at most 12m
Theorems 1.1 and 1.4,
Corollary 1.5
Theorem 26.1 ∗
list decoding up
to distance 1;
Gaussian sampling
Theorem 26.3
integral forms on ideals;
short vectors in ideals
Theorems B, C, D and 9.1
module lattices;
Module-LWE
Corollary 9.9
canonical filtration,
quantum algorithm
Theorem A
canonical filtration,
algorithm with a
sampling oracle
Figure 1: Dependence of the main statements of Part 4 (left), Part 1 (middle) and Parts 2 and 3
(right). An arrow means that the proof of the statement at its head uses the statement at its
tail; of the arrows that are compositions of other arrows, only the one from Proposition 7.3 to
Theorem 26.3 is drawn. In the statements marked with an asterisk, in parts (b) to (d) of Theorem 1.4
and in Corollary 1.5(b), the input contains a full-rank set in the dual lattice, of squared norm at
most Rin Theorem 5.2 and of norm at most 12min the others, where mis the rank. The arrow
from Corollary 1.5 into Corollary 9.9 stands for the hypothesis (Sampler), which the statements
on the right other than Theorem A assume. Proposition B.2, on the quantum step of Regev’s
reduction, whose proof uses none of these statements, is used in the proofs of Proposition 7.3, of
Theorem 26.1(b), of Theorem B(b) to (d) and of Theorem D(a).
Apart from definitions and cited results, the proofs of the following results use only the
sections and statements indicated.
•Rotations of Zmand the Gaussian sampler (Theorem 1.1 and Corollary 1.5): Sections 1
to 7, with Appendices A and B.
•Short vectors in ideals (Theorem 26.3): Sections 1 to 7, Sections 26.1, 29, 30.1 and 30.2,
with Appendices A and B.
•Module-LWE, given (Sampler) , Theorem A and Lemma D.5 (Theorem 9.1 and Theo-
rem C): Sections 9 to 12, with Appendices A.2, A.3 and C.1.
•Correctness of a filtration that Verify accepts (Theorem A(b)): Sections 9.2, 10 and 15,
Sections 24.1 to 24.3 and Appendix C, with Facts 20.2 and 20.8 and Lemma 20.10
and the definitions that these use.
•Orthogonal decomposition (Theorem 31.1): Sections 2 to 7, Section 27, Sections 32
to 37, Propositions 38.1 and 38.2 and Sections 39.1 and 39.2, with Appendices A, B
and E.
12

## Physical PDF page 13

Limitations
•The bounds for the numbers of steps are asymptotic. For rank m= 1024 and the
bound 12mfor the norm of the given full-rank set in the dual lattice, one execution
of the circuit of Theorem 5.2 in the decoder of Part 1 up to distance 1
2prepares about
2840copies of the class state (Section 8); in the list decoder of Part 5 up to distance
1
2, for a form 2bwith bintegral, the circuit of Theorem 37.13 prepares about 2551
copies (Section 31.5). The constants in the exponents of m∗are not made explicit; for
module lattices of ring degree n≥2and rank kthe Gaussian sampler is applied to
lattices of rank greater than n52k2(Remark 23.9). The algorithms are galactic, that is,
asymptotically fast but too slow for inputs of realistic size; in particular, they are not
practical for the parameter sets of cryptographic standards. For asymptotic families
of parameters that extend the parameter sets of ML-KEM and ML-DSA to growing n,
which are defined in Section 12.5 and are not part of the standards, see Sections 9.6
and 12.5.
•Decoding and sampling in general lattices, LWE, SIS and the lattice isomorphism
problem for general lattices are not treated. Every lattice with a rational Gram matrix
becomes integral after a scaling of the form, but the bounds for decoding and sampling
in integral lattices depend on the scaling; for a lattice of rank mthat is given as a
sublattice of Zm′with the standard inner product, for some m′≥m, such as the q-ary
lattices of LWE and SIS, a point at distance less than 1
2from a target is obtained by
rounding coordinates, and classical polynomial-time algorithms solve list decoding up
to distance 1and sample from discrete Gaussians of width at least C
√
mon the dual
lattice (Remark 1.6 and Section 26.3).
•The theorems on Module-LWE are stated for the search version; for rank d,msamples
and k=d+mthe hypotheses of Theorem 9.1 and Theorem C exclude the ratios
σ/q ≥q−d/k(kn)−1/2, in particular all ratios σ/q ≥n−1/2(Sections 9.6 and 12.5). The
approximation factor for ideals is bounded by a polynomial in the degree only if the
root discriminant is (Section 26.3).
•For modules of rank at least two over rings other than Z[x]/(xn+ 1) , with na power
of two, algorithms are given only for canonical filtrations and integral forms over
the rings ON(Part 3, Remark 24.10) and for isometries and orthogonal summands
(Theorems 31.4 and 40.3 and Corollaries 36.5 and 39.8).
•In Theorems 1.1, 1.4 and 26.1 and Corollaries 1.5 and 38.4 and for the algorithms in
Table 2 the number of qubits is bounded only by the number of steps. For the other
statements in Table 1 the quantum space (Definition 32.1) is at most βCin Theo-
rem 38.3(b), at most m2logmβCin Theorems 31.1, 31.5 and 31.7 and Corollary 39.8
and at most n2lognβCin Theorem 38.5, and the number of qubits in Theorem 26.3 is
at most T(n,β ). A number of qubits equal to the quantum space suffices if qubits
that are no longer in use are reset and used again; classical memory is not counted.
Further limitations are listed in Sections 1.3, 9.6, 26.3 and 31.5.
13

## Physical PDF page 43

•Amodule lattice ofring degree nand rank kis a Euclidean lattice Λof rank kn,
with rational inner products, together with an isometry ζofΛonto itself such that
ζn=−1; the element xofRacts on Λasζ.
•Asubmodule is a sublattice Wwith ζW =W; its rank is (rkW)/n. A primitive
sublattice that is a submodule is called a saturated submodule .
•For a Euclidean lattice X̸= 0 letnd(X) = ( detX)1/rkXbe its normalized determinant ,
ndmin(X)itsminimum normalized determinant , that is, the minimum of nd(W)over
the sublattices W̸= 0, and ηdet(X)the maximum of nd(X/W )over the primitive
sublattices W̸=X. The lattice Xissemistable ifndmin(X) = nd( X).
•Among the sublattices W̸= 0 with nd(W) = ndmin(X)there is one that contains all
the others ([ Stu76 ], [Gra84 , Discussion 1.16, Theorem 1.18]); it is the destabilizing
sublattice ofX(the universal destabilizing subobject of [ And09 , Definition 3.3.1];
compare [Che10, Section 2.2.1]), and it is equal to Xif and only if Xis semistable.
•The canonical filtration ofXis the chain 0 = X0⊊X1⊊···⊊Xs=Xin which
Xi/Xi−1is the destabilizing sublattice of X/X i−1; the Xiare its terms .
Thus the rank of a module lattice or of a submodule is its rank over R, whereas rkdenotes
its rank as a Euclidean lattice, over Z. The rationality of the inner products is a condition
on the inputs of algorithms; without it the definition is equivalent to that of [ dBPTW26 ,
Section 2.3.2] for the field K. In [ Gra84 ] sublattices are primitive by definition, and in
[dBPTW26 , Definition 5.1] the word ‘destabilizing’ refers to all submodules of sufficiently
small normalized determinant. Semistability and the canonical filtration of a module lattice
are those of the underlying Euclidean lattice. As ζis an isometry, the terms of the canonical
filtration of a module lattice Λare saturated submodules (Theorem 10.1); hence Λis
semistable if and only if nd(W)≥nd(Λ) for all submodules W̸= 0. A module lattice (Λ,ζ)
is given by the Gram matrix of a Z-basis and the matrix of ζin this basis; the module
lattices in the inputs of algorithms and in queries (Definition 9.10) are nonzero, so that
k≥1, and knis at most the bit length of (Λ,ζ). The class of xis denoted by ζas well;
thus R=Z[ζ]and K=Q(ζ), and ζ=−1in ring degree 1.
Submodules, quotients by saturated submodules and duals of module lattices are module
lattices of the same ring degree. If n≥2, then (Λ,ζ2)is a module lattice of ring degree n/2
and rank 2kwith the same vectors and the same norm. The finitely generated R-modules
M⊆Kℓ, with the Euclidean norm of the vector of coefficients, which is n−1/2times the
norm induced by the canonical embedding, are module lattices. For example, Rkis isometric
toZkn, and its canonical filtration is 0⊊Rk.
9.3 Sampling oracles and expected numbers of steps
The algorithm for the canonical filtration is a classical algorithm that calls an oracle for
Gaussian sampling.
Convention 9.4 (Forms and dual lattices) .Let Λbe a free Z-module of finite rank, and S
a positive definite symmetric bilinear form on ΛR= Λ ⊗R.
•Let Λ∨=Hom (Λ,Z), a lattice in the dual space Λ∗R, and let S−1be the dual form on
Λ∗R.
•For symmetric forms, S≥S′means that S−S′is positive semidefinite.
43

## Physical PDF page 92

(d) Oracle calls. Every call is made on a sampling instance (Definition 9.5) of rank at
most m∗and of at most (m∗β)Cbits.
(e) Running time. If the sampling oracle is Gaussian, the expected number of steps, a
call counting as one step, conditionally on all that precedes the execution, is at most
2Clog22N(m∗β)C.
The lattice Uneed not arise from a module lattice (Definition 15.6). Applied to the
lattices between pUand U, where pis the prime ideal above 2(Lemma 15.3), Theorem 14.1
yields Theorem A (Section 24). The proof of Theorem 14.1 is in Section 23; there Approx
over ON/2is applied to restrictions of scalars of lattices over ON.
14.2 Informal outline
Majorized forms and weak duality. Let ϕbe a totally positive definite integral form
on a lattice (Σ,T)over O, that is, an O-valued symmetric bilinear form that is positive
definite at all real places; in Part 3 an integral form is always such a form (Definition 15.8).
Ifϕ≤eΩT, then 2µ(W)≤Ωfor all sublattices W̸= 0 (Lemma 15.9); for O=Zthis holds
because the Gram determinant of ϕonWis a positive integer.
For a shape ν=
�
gagωgwith ωg= (1 g,0δ−g), that is, a partition with agcolumns
of length g, let Lν=Lν(U)be the lattice of tensors in
�
g(∧gU)⊗agthat lie in the span
of the flag vectors , the multiples of the tensors
�
g(x1∧ ··· ∧ xg)⊗agfor the bases (xi)
ofUE(Definition 15.10). A majorized form onLνis an integral form ϕtogether with a
metric Gsuch that, at every real place, Tr(G−1ϕ)≤1and G(p,¯p)≤eΩfor the unit flag
vectors p, the flag vectors over Cof norm one; eΩis its bound (Definition 17.1). The first
inequality implies ϕ≤G; the converse does not hold if rkLν≥2. Let H(ν)be the infimum
of the natural logarithms of the bounds. For a saturated submodule Wof rank gofUthe
saturated rank-one submodule (∧gW)⊗mofLm,g=Lmωgis spanned by a flag vector; hence
2mdeg W≤H(mω g)(weak duality , Theorem 15.12).
Thus, for a finite set Wof saturated submodules that contains 0and U, the existence of
majorized forms on the Lm,g,0< g < δ , with bounds at most exp(2m(pW(g) +η))implies
that pU≤pW+η; this inequality implies that Wcontains every nonzero proper term of
the canonical filtration whose rank gsatisfies µg(U)−µg+1(U)>2η(Lemma 10.13). It
remains to show that H(mω g)<2m(pU(g) +η)for a suitable mand all 0< g < δ , and to
compute the forms.
The bootstrap argument. The function Hsatisfies the following inequalities (Re-
mark 17.10); here cϕ=O(log2N),z′(l) = O(log2N+δ2log(1 + l)), and cQ=O(log2N+
δ2+ loglog D)for a given number D.
•Subadditivity. H(ν+ν′)≤H(ν) +H(ν′).
•Rank-one bound. H(k ωδ)≤2kdeg U+cϕ.
•Square-root bound. H(ν)≤1
2max λH(λ) + z′(ν1), the maximum over the shapes
λ≤2νin the dominance order.
•Weighted bound. H(mω g)≤max
�
2mpU(g),ln
�
αwαexp(1
2H(ν(α)))
�
+cQ+ 2 for
large even m≤D, with coefficients wαthat depend on δ,g,mand αonly; ν(α)
arises from 2mω gby replacing pairs of columns of lengths g,g by pairs of columns of
lengths g−c,g+c, for the lengths cof the columns of α, and the sum is over certain
partitions α̸=∅with |α|even (Definition 16.3).
92

## Physical PDF page 93

Suppose that H(ν)≤2pU(ν) + Af(ν) + c(ν1)for all ν̸= 0 with aδ= 0 and at most D
columns, where pU(ν) =
�
gagpU(g),f(ν) =
�
gagtg, and c(l) = O(log2N+δ2(1+ logl));
that is, Hsatisfies (Shape bound) forAand pU(Definition 16.5). The first and third
inequalities do not yield a smaller A, as λ= 2 νoccurs in the maximum. In the fourth
inequality, however, 2mω gdoes not occur, and in ν(α)each replacement decreases fby
2c2, because tg−c+tg+c= 2 tg−2c2. If αhas acolumns, then H(ν(α))≤2H((m−
a)ωg) +H(ν(α)−2(m−a)ωg). By induction on m, this inequality and the decrease of f
yield bounds for H(mω g)in which the coefficient of mis smaller than 2pU(g) +Atg. The
summands with |α| ≤m1/4are bounded by means of the first inequality of (16.5) , and those
with |α|> m 1/4by means of the second one and of the decrease of f(Lemmas 16.7 and 16.8).
Hence the assumed bound holds with a smaller Afor the shapes mω gwith large m, then,
by subadditivity, for all νwith aδ= 0 and with more than 1
2Dand at most Dcolumns,
and, by the square-root bound, for all ν̸= 0 with aδ= 0 and at most Dcolumns. Iteration
yields the assumed bound with A=η/(4τ), for a Dwith logD=O(log2N+δ2+log(1/η))
(Proposition 16.6).
The algorithm. The polygon pUis not part of the input. The algorithm maintains a
chain Wof terms of the canonical filtration and, for all ν̸= 0 with aδ= 0 and at most
Dcolumns, majorized forms on the Lνsuch that the natural logarithms of their bounds
satisfy (Shape bound) forAand for pWin place of pU. Initially W={0,U},A≤βC, and
the form on Lνis the one induced by bh, where his the metric of Uand bis the least
positive integer for which bhisO-valued on U(Construction 17.15, Steps 1 and 2 of the
proof of Theorem 17.16). In an outer iteration the forms are replaced by forms such that
the natural logarithms of their bounds satisfy (Shape bound) with (1−1
4τ)Ain place of
A, as in the proof of Proposition 16.6; whenever a term W /∈ W of the canonical filtration
is found instead (Proposition 17.14), it is added to Wand the computation is repeated.
After O(δ2log(2β/η ))outer iterations the forms on the Lm,g for a suitable mconstitute
a certificate (Theorem 17.16). The analysis applies Lemmas 16.8 and 16.9, from which
Proposition 16.6 is deduced, to the natural logarithms of the bounds of the computed forms
(Proposition 17.14); the inequalities for Hstated above are consequences of the properties
of the algorithms described below (Remark 17.10).
Auxiliary results.
•Randomized rounding. An integral form on a lattice Σover Odefines an integral
lattice over Zwhose dual is identified with the module Σ∨=Hom O(Σ,O)ofO-valued
functionals (Lemma 19.2), and a sample from a discrete Gaussian on this dual is
anO-valued functional that approximates the center of the discrete Gaussian. A
randomized rounding draws such samples until the error passes a test (Proposition 19.3);
for a majorized form with metric Gand bound eΩ, and for the discrete Gaussian
that is defined by a suitable multiple of G, the error of a sample at finitely many
given unit flag vectors is, with probability at least 3
4, at most eΩ/2, up to a factor
that is polynomial in Nand logarithmic in the number of these vectors (proof of
Proposition 19.3). In an outer iteration every randomized rounding on a lattice Lλ
uses a majorized form that is obtained from the forms at the beginning of the iteration
and from new forms computed before it (Constructions 17.12 and 17.13).
•Square-root steps. A multiple xTof the metric TofLν, as a functional on Lν⊗Lν,
is rounded along a filtration whose successive quotients are mapped into lattices Lλ,
λ≤2ν(Theorem 20.16), as in the nearest plane algorithm [ Bab86 ] and its randomized
93

## Physical PDF page 94

variants [ Kle00 ,GPV08 ]. If xexceeds a constant multiple of the sum of the bounds for
the errors, whose logarithms are half of the logarithms of the bounds of the majorized
forms on the Lλup to error terms, the result is an integral form (Proposition 21.14).
•Improvement of the bound. The bound of a majorized form on Lm,g is decreased
step by step, over a fixed ring O. For Lm,g the successive quotients are mapped
into the lattices Lν(α)and L2m,g, and the forms Fwhose component [F]∅onL2m,g
is zero are those that vanish at all flag vectors (Theorem 21.2, (Flag vectors) of
Proposition 21.13). Randomized roundings on Lm,g and on the Lν(α)yield such a
form q, with values in O, and an O-valued functional χfor which K=q+χ2/k2
is, for some k>1, positive definite and satisfies Tr(G−1K)≤1for a metric Gwith
small values at the unit flag vectors; the form Kneed not be O-valued. For a random
O-valued functional ξ, sampled by means of the integral form q+χ2, arank-two oracle
(Definition 17.7) returns a small integral form honO2with h◦(ξ,χ)≥χ2/k2for
the map (ξ,χ):Lm,g → O 2, and q+h◦(ξ,χ)is the required form; or it returns a
saturated rank-one submodule of O2of large degree, which yields a linear equation for
the submodules (∧gW)⊗mof large degree. If most samples yield rank-one submodules,
there is such a W, and the equations determine it (Section 22).
•The tower of rings. The calls to the rank-two oracle are answered by a rank-two
algorithm (Definition 17.7). For N= 1 it is given by Gauss reduction. For N≥2the
lattice O2with the given metric is, by restriction of scalars, a lattice of rank four over
ON/2, on which Approx over ON/2yields an integral form and terms of the canonical
filtration; if the form is not small, the first nonzero term has positive slope and yields a
saturated rank-one submodule of O2. The bound for the form, that of Theorem 14.1(c),
does not depend on the rank-two algorithm over ON/2(Proposition 23.5).
•Determination of the filtration. For a term Wof the canonical filtration of U, the
canonical filtration of the lattice W+pUhas the same terms of rank at most rkWas
that of U, and µj(W+pU) = µj(U)−1
Nln2forj > rkW; therefore certificates for
the lattices between pUand U, with η < 1
2Nln2, determine the canonical filtration of
U(Theorem 24.5).
Organization and dependence of the main statements.
•Integral forms, the lattices Lνand certificates are defined in Section 15; Section 16
concerns inequalities for real functions on shapes.
•In Section 17 the algorithm Approx is defined, and it is analyzed for a given rank-two
oracle (Theorem 17.16) by means of five properties of majorized forms (Proposi-
tion 17.9) and of Lemmas 16.8 and 16.9 (Proposition 17.14). The case N= 1,δ= 2
is described in Section 18.
•Of these properties, (Rank one) is Proposition 19.7; (Square root) is Proposition 21.14,
whose proof uses Theorem 20.16, Lemma 21.9 and Corollary 19.6; and (Improvement)
is Theorem 22.4, which is deduced in Section 22 from Proposition 22.11, whose
proof uses Propositions 21.13, 22.6 and 22.8 and Lemma 22.9. They are proved by
randomized roundings (Section 19) along filtrations of tensor products of the Lν
(Sections 20 and 21).
•Rank-two algorithms are constructed, and Theorem 14.1 is proved, in Section 23; bit
lengths and numbers of steps are bounded in Appendices C and D. Parts (a) to (c) of
94

## Physical PDF page 95

Theorem 14.1 are Theorem 17.16, which holds for every rank-two oracle. Hence, for
N≥2, the assertions on the outputs of the rank-two algorithm over ONfollow from
Theorem 17.16 over ON/2; only the bounds for the sampling instances and for the
number of steps are proved by induction on N(Proposition 23.5 and Lemma 23.6).
With Proposition D.4 these bounds yield parts (d) and (e).
•Theorem A is deduced from Theorems 14.1 and 24.5 and Proposition 24.1 in Sec-
tion 24. Apart from definitions, the proof of its part (b) uses only Sections 10 and 15,
Sections 24.1 to 24.3 and Appendix C, with Facts 20.2 and 20.8 and Lemma 20.10.
•Theorem 25.1, which bounds the least operator norm of an integral form on Lν(U)
from above in terms of pU(ν), is proved in Section 25; for fixed Nand δthe natural
logarithm of this bound agrees with the lower bound of Theorem 15.12, up to a term
that is logarithmic in ν1, if the lengths of the columns of νare ranks of terms of the
canonical filtration. It is compared with Theorem 14.1 in Section 25.1, and it yields a
second proof of Corollary 24.8 (Section 25.6).
14.3 Running time, related work and notation
Running time. The rank-two oracle is called on inputs whose bit length is bounded in
terms of N,δand ηalone. Therefore, for N≥2, the expected number tN(β′)of steps of the
rank-two algorithm over ON, on inputs of at most β′bits, is at most (2Nβ′)c(1+ tN/2((2N)c))
for a constant c(Lemma 23.6); this yields the factor 2Clog22Nin Theorem 14.1.
Related work. For lattices of rank one the passage to a high tensor power and back
is analogous to the method of [ GS02 ,LS14 ] for recovering a generator fof a principal
ideal, up to a root of unity, from a basis of the ideal and the relative norm f¯f; see the
end of Section 19.4. The orbit of a highest weight vector in projective space is defined by
a system of quadrics [ Lic82 ]; for filtrations by the order of vanishing compare the slope
method [ Bos96 , Sections 4.3 and 5.3]. The estimates of Theorem 20.16 use the norms of
the highest weight vectors in the tensor product of an irreducible representation and an
exterior power [ KO17 , Proposition 4.5]. The recursion along the tower of rings, in which a
lattice of rank two is regarded as a lattice of larger rank over the next smaller ring, follows
that of the heuristic reduction algorithm of [ KEF19 , Section 1.1]. To our knowledge the
properties (Square root) and (Improvement) of majorized forms on the Lν, the bootstrap
argument, and the construction of rank-two algorithms in the sense of Definition 17.7 by
this recursion are new.
Notation. The principal notation of Part 3 is listed in Table 14.1. In this part, unless
stated otherwise, Nis the degree of E;δis the rank of U;νand λare shapes, and m
and Dnumbers of columns; Tis the metric of a lattice ΣorLνover O;sis the bound
of a majorized form, Ha function on shapes and Aa number as in Definition 16.5; and
the Rαare linear maps. The letter Mdenotes a lattice over Oor the number defined
in Section 16.2; Kis a metric in Sections 17, 18 and 22; H′is a function on shapes in
Section 16 and a metric in Sections 18 and 22; and in Sections 18 and 22, qis a symmetric
form, ra power of two and λa positive number. In Section 20, µis a shape, Ta tableau,
and Aa set or an equivariant map. A place of a number field is always an Archimedean
place (Definition 10.3). The determinant of a Euclidean lattice is its covolume (Section 9.2),
and ρSis as in Convention 9.4.
95

## Physical PDF page 100

Thus Lm,g is the intersection of (∧gU)⊗mwith the span over Eof the powers wm=w⊗m
of the decomposable vectors w∈ ∧ gUE. Moreover L0=O, the lattice Lm,δ = (∧δU)⊗m
has rank one, and Lν(Zδ), without the metric, is the usual Weyl module of highest weight
νover Z, that is, the coSchur functor Kν(Zδ)of [ABW82 , Definition II.1.3] (compare
Lemma 20.10). In particular Lm,1consists of the symmetric tensors in U⊗m; it is the m-th
divided power of U(see [ ABW82 , Section I.4] for free modules), and in general it is not the
symmetric power. The Schur functors, which are denoted by the letter Lin [ABW82 ] and
include the symmetric powers, are dual to the coSchur functors; there the Schur functor
dual to Kνis indexed by the partition conjugate to ν[ABW82 , Proposition II.4.1]. The
space Vν(F)is the Cartan component of Tν(U)⊗F, that is, its irreducible subrepresentation
of highest weight ν. The flag vectors of shape νover a field F⊇Eare the multiples of the
vectors in the orbit under GL(U⊗F)of a highest weight vector of Vν(F)(Section 20.1);
the name is that of [Mey09, Definition 19].
Lemma 15.11 (Products; chains of saturated submodules) .Let ν=
�
gagωgand ν′be
shapes.
(a) Lν+ν′is a saturated submodule of Lν⊗OLν′, with the induced metric, and its unit
flag vectors are products p⊗p′of unit flag vectors.
(b) Let (Wg)be a chain of saturated submodules of U, one of rank gfor every gwith
ag>0. Then
�
i∧ciWciis a saturated rank-one submodule of Lν, spanned by a flag
vector over E, of degree
�
gagdeg Wg. In particular, for a saturated submodule Wof
rank g,(∧gW)⊗mis a saturated rank-one submodule of Lm,g of degree mdeg W.
Proof. (a) A flag vector of shape ν+ν′is the tensor product of flag vectors of shapes ν
and ν′that are formed from the same basis. For such flag vectors pand p′over Cand a
real place v, the number Tv(p⊗p′,p⊗p′)is the product of Tv(p,¯p)≥0and Tv(p′,p′)≥0;
if it is 1, then cpand c−1p′are unit flag vectors for a suitable c > 0. As Lνand Lν′are
saturated, hence direct summands, in Tν(U)and Tν′(U), their tensor product is a direct
summand of Tν+ν′(U), and it contains Lν+ν′.
(b) As the successive quotients of the chain are projective, U=
�
aaaeawith Wg=�
a≤gaaea. Therefore
�
i∧ciWciis a direct summand of rank one of Tν(U), spanned over E
by the flag vector
�
i(e1∧···∧ eci). Its degree is given by (Tensor products) of Lemma 10.5,
asdeg ∧gWg= deg Wg.
15.3 Weak duality and certificates
Let (U,h )be a lattice of rank δ≥1over ON, and Tthe metric of the lattices Lν(U).
Theorem 15.12 (Weak duality) .Let ϕbe a totally positive definite integral form on
Lν(U),ν=
�
gagωg, and Ωvreal numbers with ϕv(p,p)≤eΩvfor every place vand
every real unit flag vector patv. Then 2
�
gagdeg Wg≤mean vΩvfor every chain (Wg)
of saturated submodules of U, one of rank gfor every gwith ag>0. In particular
2
�
gagdeg Wg≤ln∥ϕ∥T.
Proof. The saturated rank-one submodule Yof Lemma 15.11(b) is spanned by a flag
vector over E; hence Yvis spanned by a real unit flag vector, and ϕv≤eΩvTvonYv. By
Lemma 15.9(a), 2
�
gagdeg Wg= 2 deg Y≤mean vΩv. The last assertion is the case
Ωv= ln ∥ϕ∥T.
Definition 15.13 (Certificate of a bound for the polygon) .Let δ≥2, let Wbe a finite
set of saturated submodules of Uthat contains 0and U, and 0< η ≤1. A certificate that
100
