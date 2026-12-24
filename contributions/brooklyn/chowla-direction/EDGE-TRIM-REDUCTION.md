# A small edge deletion leaves one signed simple-cycle estimate

Written contributor deduction, December 12, 2026; awaiting lab assessment.

Brooklyn Rose Ludlow's objective remains the ordinary fixed-triple Chowla
question, cancellation of `lambda(n)lambda(n+1)lambda(n+2)`, within the
broader proposed transfer of methods from the Alpöge–Claude RH development.
This note reduces a graph consumer; it does not prove Chowla or the final
signed estimate. Under the adopted inputs below, an endpoint-measurable
edge deletion costs `O(B^(-.05))` in expected normalized cut norm. For the
modified matrix, all nonsimple tenth-trace sectors can be paid or absorbed.
It suffices to bound the expected signed sum of its simple ten-cycles.

The deletion does **not** establish closeness of the old and new
unnormalized tenth traces. We compare cut norms first and study only the
new matrix's trace. Original retention/cap decisions remain fixed.

## 1. Source assumptions and the ordinary consumer

Adopt the source and finite-root comparison inputs of
[CYCLE-ANCHOR-REDUCTION.md](CYCLE-ANCHOR-REDUCTION.md) and
[SAMPLED-ROOT-TRANSFER.md](SAMPLED-ROOT-TRANSFER.md), Part A. The pinned
OpenAI source is *The joint Dickman law for consecutive integers*, commit
`3344da59991ed94f9ba711217b29c1d760badfa6`:

- [graph.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/graph.tex), weights (17)/(20), conditional means (23), polynomial catalogue bounds and raw conditional-root coupling before Bernstein; blob `3fc64698f1ac27dda89aeea8ecde6067fcf49266`.
- [moments.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/moments.tex), integrated row moment (24) and its multiplicity proof.

These are adopted source estimates, not a new independent audit or formal
compilation of the source. Fix its regularity parameters, sufficiently large
`Cstar`, block constant `C6`, smooth profiles and `eta>0` before the limit.
Use

```text
B=(log X)^theta, 5/8<theta<2/3,
T=floor(B^.32), M=ceil(C6 T), P0=B^1000,
beta<=B^(-.07), tau_B=B^(-.16).
```

Allowed position pairs satisfy `eta*T<=|i-j|<=T`. Matrices vanish on
nonpairs and the diagonal. Constants need not be uniform as `eta` tends
to zero; any small-lag deletion retains its separate cost/order of limits.

Average over `X` consecutive integer origins `u`, with `s=u/X` in the
source's fixed compact range. An unordered atom on `i<j`, `h=j-i`, is
the actual coefficient candidate `(i,j,a,b,c)`, with
`a=b+hc`, `exp(B)<=c<=exp(2B)`, `Tc<=a,b<=2Tc`, pairwise coprimality,
rough squarefreeness, coefficient/quotient regularity and original endpoint
divisibility. Distinct triples on one pair are distinct parallel atoms;
reversal is the same atom. There are no loops.

Write its positive base weight as the source (17). Off the paid site-square
event it has the form

```text
w_e^0(u)=a_e(s;S_i,S_j) K(m_e),
m_e=(c(u+i)-b)/(ab),
a_e=B^-1 A(a)A(b)A(c)K(S_i\b)K(S_j\a)
       *rho0(log(c)/B)*Psi_s(a/(Tc),b/(Tc)).                (1)
```

The functions, regularity and prime-set complements are those of the source;
the previous cycle-anchor note spells out their role. Let retained original
weights obey `0<=w_e<=w_e^0`, `w_e<=beta` and the pointwise unsigned row
cap `sum_(e incident i) w_e<=L`, with fixed `L`. This cap is an input,
not newly proved here. All prior flags may depend on the whole arithmetic
environment. For real signs `|omega_e|<=1`, the same in both orientations,
put

```text
alpha_e=w_e omega_e,
D_old,ij=sum_(e on {i,j}) alpha_e,   D_old,ii=0,
||D||cut=M^-1 max_(x,y in [-1,1]^M) |x^t D y|.             (2)
```

The Liouville specialization is
`omega_e=lambda(ab)lambda(c(u+i)+b)lambda(c(u+i)+b+2hc)`.
Its sign forms are not the auxiliary root `m_e` in (1). The proofs below
do not assign independent signs to any of these forms.

## 2. An endpoint-only edge gate and its deletion cost

The independent-root latent kernel `L_ij(S,T;s)` replaces `K(m_e)` in
(1) by `k_B=E K`. Form `Lbar_ij(S,T)` from the same candidate sum on
the closed coefficient windows, replacing the bounded nonnegative factor
`rho0*Psi_s` by one fixed constant dominating it for every allowed `s`.
Retain all arithmetic coefficient and endpoint-remainder conditions, and
extend symmetrically and by zero on nonpairs. Then

```text
0<=L_ij(S,T;s)<=Lbar_ij(S,T),
sup_(i,S) sum_j E_T Lbar_ij(S,T)<=L0,
sum_j E_(S,T) Lbar_ij(S,T)^2<=C B^(-.21).                 (3)
```

The last two assertions follow from the read source proofs with changed
fixed constants: graph (23) bounds smooth factors and then drops restrictions
inside precisely these closed windows; the moment proof bounds each summand
by its five truncated weights and uses the same closed-window first-
representation sum. Its tilted multiplicity estimate depends on the retained
arithmetic/regularity conditions, not derivatives or positive lower bounds
for smooth factors. This is a specific source-envelope justification, not
a general closure rule for arbitrary kernels. The second moment is integrated,
not uniformly conditional on every endpoint type.

Define the fixed symmetric endpoint gate

```text
g_ij(S,T)=1_{Lbar_ij(S,T)<=tau_B},
w_e^new=g_ij(S_i(u),S_j(u))*w_e,
alpha_e^new=w_e^new omega_e,   D_new,ij=sum_e alpha_e^new. (4)
```

The original retention decisions are not recomputed. The new matrix has
the same row and atom caps. The gate is independent of `s`; its possible
computational cost is not claimed small. Pointwise,

```text
||D_old-D_new||cut
 <= M^-1 sum_(ordered i,j) sum_(e on ij)
             w_e^0 1_{Lbar_ij>tau_B}.                    (5)
```

In the independent-site/root model, the expected right side is at most

```text
M^-1 sum_ij E[L_ij 1_{Lbar_ij>tau_B}]
 <= (M tau_B)^-1 sum_ij E Lbar_ij^2
 <= C B^(-.21)/tau_B = C B^(-.05).                       (6)
```

There is no division by the probability of a retained event or conditioning
on a rare endpoint type. Arbitrary old flags were dropped only in the
positive base-weight bound (5).

Here and below the arithmetic transfer has an explicit fixed-root budget.
The unordered candidate count is `O(B^4)`, coefficient mass
`A=sum_e a_e<=C B^10`, and `sup K<=B^.16`. Sample a candidate with
probability `a_e/A`, returning zero if `A=0`. The exact estimator for (5)
is `(2A/M) K(m_e) 1_removed`, accounting for ordered edges. For a fixed
`k<=10` atom support use `k` such samples and its bounded incidence/
orientation count. All these observables have magnitude at most `C B^102`.
Endpoint-only gates are allowed bounded tests, however discontinuous.

Part A of the sampled-root note compares with the **actual joint Haar law**
at error

```text
C B^102 [exp(-c M log B)+X^-1 exp(C_k B M log B)].         (7)
```

Only afterward apply the source's raw conditional coupling to independent
extra roots. The cycle-anchor note's failure ledger is
`C B^12(P0^-1+exp(-B))`: candidate-pair/root-site collision reciprocal sums
are `O(B/P0)` per pair, their counts are polynomial, and coincident rational
roots require a prescribed third coefficient at least `T exp(B)`. Charge
the `B^102` observable against that raw probability, safely within
`C B^200(P0^-1+exp(-B))`. The source's final cut-norm error is not used as
a probability or moment estimate. Actual site squares separately cost
`O(M/P0+M exp(4B)/X)` and extended-Haar prime squares cost `O(M/P0)`,
each multiplied by the polynomial amplitude before using (1).

For varying `s`, the gate remains fixed. On the fixed closed-window catalogue,
`sum_e |partial_s a_e|<=C B^10`: differentiate only
`Psi_s(x,y)=psi(x)psi(y)phi(s/x)phi(s/y)`, with `1<=x,y<=2`, never divide
by a vanishing smooth factor. The positive fixed-support polynomial has
Lipschitz bound `C B^102`. Freeze coefficients on `B^130` common bins at
cost `O(B^-28)`; their lengths `X/B^130` still pay (7) uniformly in starts.
All resulting transfer errors are `O(B^-20)` at the stated joint scale.
Consequently

```text
E ||D_old-D_new||cut <= C B^(-.05)+O(B^-20).              (8)
```

This is a normalized-cut deletion, not a small unnormalized-trace change.

## 3. Pay every extra edge beyond one cycle and a rooted forest

At frozen `s`, the new latent kernel `K_ij=g_ij L_ij` obeys
`0<=K_ij<=tau_B`, the every-type row bound `L0` and integrated square
sum `C M B^(-.21)`. Let `H` be a fixed connected loopless multigraph
with `k<=10` distinct edges, `v` vertices and at least one cycle. Choose
a simple cycle (or two distinct parallel edges), and attach a forest rooted
in its vertices reaching all others. This spanning subgraph has exactly
`v` edges; `k-v` edges remain.

Sum positive products over injective assignments of abstract vertices to
actual positions and distinct actual atoms on the edges. Enlarge retained
weights to `g_ij w_e^0` and use the fixed-`k` transfer above. Distinct atoms
have independent extra roots after the paid coupling. Their candidate sum
is bounded by the product of latent entries on `H`; dropping distinct-atom
restrictions adds only nonnegative terms. In particular a parallel pair
does not replace an actual repeated-root second moment by two independent
means: its atoms are distinct before this enlargement.

Next enlarge to a formal sum allowing abstract vertices to have equal
position labels. They still receive separate independent type variables.
These extra terms are a positive bound, not the arithmetic law of a repeated
site. Bound each of the `k-v` surplus entries by `tau_B`, and integrate
forest leaves successively with the every-type row bound. The remaining
cycle is bounded by the weighted site-type operator: norm at most `L0`,
Hilbert–Schmidt square at most `C M B^(-.21)`. Its nonnegative cycle sum
is at most `L0^(ell-2) C M B^(-.21)`, including odd lengths. Hence

```text
E positive_H <= C_H tau_B^(k-v) M B^(-.21)+O(B^-20).      (9)
```

For a ten-step word with distinct-atom multiplicities `m_e` totaling ten,
extract the pointwise factor `beta^(10-k)` **before** transfer. It follows
that the mean absolute contribution of that pattern is at most

```text
C_H beta^(10-k) tau_B^(k-v) M B^(-.21)+O(B^-20).         (10)
```

There are finitely many ten-step patterns. This includes noncactus supports;
no articulation-type independence or growing-order moment is assumed.

## 4. The two possible supports before backtrack absorption

Expand the ordinary unnormalized trace `Tr D_new^10` into actual atom
walks. The cycle-anchor note already pays `k<=8` at `O(B^(-.03))` in
mean absolute value; adding the gate only decreases positive weights.

For `k=10`, every edge occurs once, so the connected support is Eulerian
and `v<=10`. If `v<=9`, (10) gives
`tau_B M B^(-.21)=O(B^(-.05))`. If `v=10`, every degree is two,
so the support is the simple ten-cycle.

For `k=9`, one atom occurs twice and eight once. Its odd subgraph is
Eulerian and nonempty, so `v<=9`. If `v<=8`, (10) gives
`beta tau_B M B^(-.21)=O(B^(-.12))`. If `v=9`, the connected support
is unicyclic. The doubled edge is a bridge, and the eight odd edges form
the unique simple cycle; thus the bridge is a pendant attached to an
eight-cycle. Parallel-atom identities are retained in this classification.

Let `S10(u)` be the exact signed sum of all rooted simple ten-cycle atom
words of `D_new`, and `S9(u)` the exact sum of eight-cycle words with one
doubled pendant. Both retain all original weights, signs and flags plus
the new gate. We have

```text
Tr D_new^10 = S10+S9+R,       E|R|<=C B^(-.03).          (11)
```

Neither signed sum is asserted pointwise nonnegative.

## 5. Absorb the doubled pendant without a new signed theorem

Put `D=D_new` and define the atom-resolved nonnegative diagonal weight

```text
a_i=sum_(e incident i) (alpha_e^new)^2 <= beta L,
F0=Tr(diag(a) D^8)=sum_i a_i (D^8)_ii.                  (12)
```

This is a sum of atom squares, not the square of a sum over parallel atoms.
For general `|omega_e|<=1` the squared signs are included; for Liouville
signs it equals the sum of squared positive weights. Since `D` is real
symmetric, `D^8` is positive semidefinite, giving

```text
0<=F0<=beta L Tr D^8.                                  (13)
```

Expand `F0` into an eight-step atom walk starting at `i` and one incident
atom traversed out and back. Let `F` restrict the eight-step walk to a
simple eight-cycle and the extra atom to a new leaf outside that cycle.
Every rooted word counted by `S9` is a cyclic rotation of exactly this
unique pendant excursion, and it has ten distinct rooted rotations. Thus
`S9=10F`. There is no factor for independently reversing the same atom.

Every term of `F0-F` is an already-paid ten-step pattern. If the full word
has at most eight distinct atoms, use the prior bound. Otherwise it has
nine (the appended atom is doubled); failure of the stated simple-cycle/
new-leaf restriction forces at most eight distinct vertices, and (10)
applies. This covers atom reuse, parallel choices and repeated vertices.
Therefore

```text
E|F0-F|<=C B^(-.03),
Tr D^10=S10+10F0+R1,       E|R1|<=C B^(-.03).           (14)
```

Write `Q=E Tr D^10>=0`. The finite-dimensional power-mean inequality on
the real eigenvalues, followed by Jensen, yields

```text
E Tr D^8 <= M^(1/5) Q^(4/5),
Q <= |E S10|+10 beta L M^(1/5) Q^(4/5)+C B^(-.03).      (15)
```

Young's inequality bounds the middle term by `Q/2+C_L beta^5 M`.
Since `beta^5 M=O(B^(-.03))`, it is absorbed:

```text
E Tr D_new^10 <= C_L |E S10|+C_L B^(-.03).              (16)
```

Only an expected **signed** simple-cycle sum remains: the absolute value
in (16) is outside the complete coefficient/position/origin sum. Replacing
it by the sum of termwise absolute values would lose the needed cancellation.

Finally `||D_new||cut<=||D_new||op<=(Tr D_new^10)^(1/10)`.
Combining (8), (16) and Jensen gives the precise sufficient consumer bound

```text
E ||D_old||cut <= C B^(-.05)+O(B^-20)
                  +(C_L |E S10|+C_L B^(-.03))^(1/10).  (17)
```

Add any earlier cap/exceptional deletion costs when relating this to an
earlier matrix. No comparison of old/new unnormalized traces was used.

## Scope, lineage and requested assessment

The remaining estimate `E S10=o(1)` is unproved. It concerns the actual
modified matrix at common arithmetic origins with its original masks and
signs, not an independent-sign model or an unweighted cycle average. This
positive reduction and absorption do not establish Chowla, a uniform binary
estimate for growing coefficients, or a general trace-transfer theorem.
No cavity Taylor consumer or recomputed adaptive cap is asserted here.

OpenAI supplied the source graph, weights, regularity, conditional-mean,
moment and coupling arguments. Brooklyn Rose Ludlow supplied the research
objective. In preparation session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` proposed the
initial type/cactus route and the pendant/Schatten/Young absorption;
`/root/derivative_audit` derived the stronger latent-edge deletion and
general support-graph bound; `/root/codec_design_review` checked the
envelope, fixed-root and atom-resolved absorption interfaces;
`/root/continuation` assembled this public statement and checked the
ordinary consumer, exact atom-square signs and remainder classification.
The linked predecessors retain earlier contributor attribution.

These are contributor-declared preparation roles, not lab registration,
independent lab validation or human peer review. No novelty claim is made
for truncation, operator moment bounds or Young's inequality. We ask the
lab to assess the source-envelope interface, transferred deletion cost,
general support bound, exact factor ten and absorption, while preserving
the unresolved signed simple-cycle obligation. No experiment or compiled
formal proof is claimed.
