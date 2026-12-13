# RH26-A3 — A lift-dependent thickness, and a conditional obstruction

**Frozen experiment**: exact packet 2bbc5269a27b151c71396991c887bfd316dd1522, program 171a333a0c62e38063e47d9e3e367877dcf2deca. W2; independent review pending. No formal Lean compilation or claim of RH equivalence.

## Result and proof
Use D_i=s_(i+1)-s_i and radius-one ECA rule in 4l+2c+r order. The unique multilinear integral interpolation of the truth table is obtained by subset Möbius inversion. Work on Z/2^r, r=1..4, binary starting states, n=6,8,12. For fixed s, let L_s(H)=D H(s)-H(Ds); linear in the *map* H because D is linear. Thus G(E+2H)=G(E)+2L_s(H) exactly over Z; reduction commutes with evaluation. H=1 gives L=-1 at every coordinate; H=l,c gives zero (linear circulant maps commute); H=lc has L mod 2 at i equal to s_i+s_(i-1)s_(i+1), by expansion. These were the frozen perturbations.

If G(E) is even, b_s=G(E)(s)/2 mod2 changes by L_s(H) mod2. Thus the first coefficient itself is not intrinsic. But its coset in F2^n / image(L_s) *is* invariant under the declared additive lift group. The coefficient can vanish for some allowed lift iff b_s lies in that image. This is a statewise existential test, not a single global lift simultaneously working on all states.

Optional labeled extension: span images of all eight multilinear monomials. Since H evaluated mod2 on both s and Ds only depends on its Boolean truth table, this span covers **all even-coefficient perturbations 2H with H an integer local polynomial**, also all differences of multilinear integer lifts with the same mod2 truth table. It does NOT cover every polynomial lift agreeing with the truth table on binary inputs: e.g. c(c-1) is even-valued on integer arguments but not coefficientwise even. No claim of a general coordinate-free invariant.

## Exact execution
Run python3 a3.py to regenerate full JSON histograms, exact witnesses and assertions. Executed on 17,664 rule/state pairs; 243,796 assertions including truth-table checks, independent Boolean mismatch evaluator, exact perturbation identities, modular evaluation and odd-unit conjugacy. The checks for perturbations and conjugacy are conditional on G mod2=0. No floating point. For each rule/n row below: counts among binary zero defects, histogram of clipped valuation at r=4 in order v=1,2,3,4 (4 means >=4), then count of nonzero cosets for declared span and full eight-monomial span. r=1..3 are the corresponding clipped histograms.

|rule|n|conditional|base|+2|+2lc|declared obstruction|all multilinear obstruction|
|---|---:|---:|---|---|---|---:|---:|
|54|6|16|14,0,0,2|16,0,0,0|14,0,0,2|14|8|
|54|8|32|30,0,0,2|32,0,0,0|30,0,0,2|30|18|
|54|12|152|150,0,0,2|152,0,0,0|150,0,0,2|150|104|
|90|6|64|48,8,0,8|61,3,0,0|59,3,0,2|45|0|
|90|8|256|224,18,0,14|252,4,0,0|254,0,0,2|220|0|
|90|12|4096|3944,104,0,48|4089,7,0,0|4091,3,0,2|3937|0|
|110|6|4|2,0,0,2|4,0,0,0|2,0,0,2|2|2|
|110|8|4|2,0,0,2|4,0,0,0|2,0,0,2|2|2|
|110|12|4|2,0,0,2|4,0,0,0|2,0,0,2|2|2|
|150|6|64|60,2,0,2|58,6,0,0|59,3,0,2|54|0|
|150|8|256|252,2,0,2|252,4,0,0|254,0,0,2|248|0|
|150|12|4096|4092,2,0,2|4086,10,0,0|4091,3,0,2|4082|0|

+2l and +2c leave all vectors unchanged. Statewise changed valuations at r>=2 for +2 and +2lc, respectively: 54 (2,0) for all n; 90 (19,17),(36,30),(159,153); 110 (2,0) for all n; 150 (10,5),(8,2),(14,5). No change at r=1. Histograms alone can hide statewise changes.

## Small witnesses and essential falsifier
1. Rule 90, n=6, s=000001: canonical G=0 exactly; E+2lc gives G=(0,0,0,0,0,2). Not an artifact of a constant offset. Rule 90 and 150 are linear over F2 but their canonical Boolean-valued integer polynomials are not linear over Z. The integer-linear lift (l+r, or l+c+r) agrees modulo 2 and commutes exactly with D. It is a multilinear allowed lift, explaining the zero full-span obstruction for these controls.
2. Rule 110, n=6, s=010101: canonical G=(0,-2,0,-2,0,-2), first coefficient alternating. All eight monomial images mod2 are zero or all-ones: on s the neighborhoods alternate 010,101, and on Ds mod2 all neighborhoods are 111. Hence D H(s) mod2 is constant and H(Ds) mod2 constant. Alternating b cannot be removed by any coefficient-even translation-equivariant local perturbation. This analytic witness holds for every even n>=4 (same neighborhoods). Rule 54 s=000101 has G=(0,0,-2,-2,-4,-2), b mask 44; monomial image masks in order 0..7 are [63,0,0,28,0,0,56,24], whose span omits 44.
3. **Beyond the allowed group:** on the alternating Rule 110 witness, D s=(1,-1,1,-1,1,-1). Take E'=E-c(c-1), a polynomial with *identical* values on the binary cube. H0=c(c-1) vanishes on s and evaluates to (0,2,0,2,0,2) on Ds. Therefore G(E')=G(E)+H0(Ds)=0 exactly. The conditional obstruction is killed by changing polynomial extension, even without changing binary values at all. This is a direct algebraic falsifier of an unrestricted lift-invariance interpretation. Coordinate-specific constant perturbations likewise fill the whole output space if translation equivariance is abandoned. 
4. Genuine coordinate conjugacy is different: multiplication by unit u=3 and E^u(x)=u E(u^-1 x) transforms G into uG at transformed state since D commutes with u. The clipped valuation is preserved, verified at every r on every conditional state. Cyclic reindexing likewise permutes G. Neither means E+2H is a conjugacy.

## Source and prior-art separation
Alpöge's announcement p.3 describes an invariant derivation at inert primes of a CM curve, separately from the later theta-lift chain. Rubinstein et al. v2 I.3 (I.9), III.12 Cor Le16 and Le18 (III.419–420) use a height-two formal group and an integral comparison coordinate; the odd-function valuation lower bound is floor(np/(p²-1)). III.5 p.86 describes the conditional local integrality hypothesis (B), not a derivation from Boolean nilpotence. I.4.1 explains theta derivatives as weighted lattice sums, and the exposition does not prove (M) outright. These are source statements, not results of the CA experiment. Our elementary linear-cokernel calculation illustrates why the permitted arithmetic lift class is part of any claim of intrinsic multiplicity. It does not supply the CM structure, p-adic growth rate, automorphic bridge or a theorem about RH.

Standard Boolean interpolation and quotient linear algebra are prior art; the exact finite comparison and counterexamples are the explanatory contribution. No novelty priority claim. The strongest finding is the contrast between a rigorous restricted obstruction and its explicit failure for a wider polynomial extension. Stop this bounded test; no new task proposed. Review should independently verify the two witnesses, rerun counts and scrutinize the lift-class restriction before synthesis.
