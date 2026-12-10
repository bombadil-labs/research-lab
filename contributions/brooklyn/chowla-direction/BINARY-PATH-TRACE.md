# The binary trace bound retains the unsigned mass

Written contributor deduction, December 10, 2026; awaiting lab assessment.
No new four-sign cancellation, numerical experiment or formal proof build.

This is an actual operator estimate for the candidate family in
[TERNARY-DECORATION.md](TERNARY-DECORATION.md). Its exact cost is comparable to unsigned candidate
mass. It identifies a limitation of one nuclear-norm/Bessel domination,
not a limitation of every possible use of binary cancellation.

## Fixed-B arithmetic and the matrix

Fix B, its regularity parameters, and an oriented gap 0<h<=T. There are
finitely many candidates e=(a,b,c), with a=b+hc and the original supports
and coprimalities. Keep their complete nonnegative weights W_e(u,s),
including all endpoint and quotient gates and the factor 1/B.

Associate to e the two primitive positive-slope forms

    L_v(u)=cu+b, L_w(u)=cu+b+2hc,
    epsilon_e=lambda(ab).

Equal primitive forms are a single vertex. For large positive u all
vertex values are positive. Put V_v(u)=lambda(L_v(u)). The exact identity is

    K_h^dec(u,s)=sum_e epsilon_e W_e(u,s)V_v(u)V_w(u).

Let A_h(u,s) be the real symmetric matrix with entry
epsilon_e W_e(u,s)/2 at (v,w) and (w,v), zero diagonal, and zero elsewhere.
Thus

    K_h^dec(u,s)=V(u)^t A_h(u,s)V(u).

The root graph is a disjoint union of finite paths. Indeed equality of
primitive forms forces equal c and equal intercept. For each c an edge
joins b to b+2hc, with at most one candidate at each b; it is a subgraph
of integer chains with fixed step 2hc. Different c cannot share vertices.
There are no parallel edges or cycles. A weight may vanish on a residue
state; this only deletes edges from this fixed forest.

For fixed s, every W_e depends on u through finitely many residue classes.
One possible common period is

    Q_h=lcm_e(ab) * product_(p in P) p.

The endpoint tests have period ab. On translating u by ab times the
prime product, each of u/b, (u+h)/a and (cu-b)/(ab) changes by a multiple
of every p in P. This proves the asserted period, including quotient
prime-power effects. Its numerical size is irrelevant to a fixed-B inner
limit, but this observation supplies no useful joint B,X rate.

Write A_h(r,s) for the matrix on a residue r modulo Q_h and
K_h(r,s)=sum_e W_e(r,s) for its unsigned mass.

## Conditional binary orthogonality

Adopt the same pinned ordinary affine binary theorem as the published
ternary note. For every fixed residue r modulo Q_h and distinct vertices
v,w, the pulled-back forms L_v(r+Q_h z), L_w(r+Q_h z) are nonproportional.
Consequently their conditional ordinary correlation tends to zero. For
v=w the product is identically one. In matrix notation, at this fixed B,

    E_(u/X in a fixed positive-length interval, u=r mod Q_h) V(u)V(u)^t -> I.

This convergence permits any fixed matrix coefficient test. It is not an
assertion about independent signs, products of four coordinates, or a
uniform rate when B grows with the origin length.

For a real symmetric matrix A, write |A|=(A^2)^(1/2) and
||A||_* = tr|A|. The spectral theorem gives the pointwise domination

    |V^t A V| <= V^t |A| V.

Applying conditional binary orthogonality therefore proves

    limsup E_(u=r mod Q_h) |K_h^dec(u,s)| <= ||A_h(r,s)||_*.

The expectation on the left is normalized by the number of origins in
the fixed residue class. For the unconditioned origin average, every
class has density 1/Q_h; these densities must be retained.

## Smooth origin weights and the actual normalization

A precise integrated version is useful. Let I be a fixed compact interval
of positive real numbers; let chi be bounded, continuous and nonnegative
on I; and let s=s(x) be continuous with values in the fixed source support.
All are fixed while X tends to infinity. Then

    limsup_(X->infinity) (1/X) sum_(u/X in I)
         chi(u/X)|K_h^dec(u,s(u/X))|
      <= (1/Q_h) sum_(r mod Q_h) integral_I
         chi(x)||A_h(r,s(x))||_* dx.                     (1)

To justify this, dominate by V^t|A_h(r,s(x))|V. For each residue, the
entries of this finite matrix are continuous in x and bounded. Approximate
them uniformly on I by step functions. Binary cancellation on each step
interval kills the off-diagonal terms; the diagonal terms contribute the
trace. The uniform approximation error tends to zero after the finite
steps and residues have been handled. This argument does not require a
new smoothness estimate for the matrix absolute-value operation.

The usual source smooth cutoffs and a constant s are included. Finite
combinations of fixed interval indicators can also be handled by the
same argument. The finitely many gaps at fixed B may be summed before
the inner X limit; no uniform-in-B convergence rate is inferred.

## Exact cost of this domination on the actual forest

At every residue and smooth parameter,

    (1/2) K_h(r,s) <= ||A_h(r,s)||_* <= K_h(r,s).          (2)

For the upper bound, the single-edge matrix has eigenvalues
+W_e/2,-W_e/2 and hence nuclear norm W_e. Sum these bounds by the triangle
inequality.

For the lower bound, color the edges of each path alternately with two
colors, and select the heavier color in that component. The selected
edges form a matching whose weight is at least half of the component's
total weight. Let J be the symmetric matrix supported on this matching,
with entries epsilon_e at both orientations of each selected edge. Its
nonzero blocks are [[0,epsilon_e],[epsilon_e,0]], so ||J||_op<=1. Nuclear
norm duality gives

    ||A_h||_* >= tr(A_h J) = sum_(selected e) W_e
                                  >= (1/2)sum_e W_e.

No probabilistic hypothesis is used in this pointwise comparison.

The coefficient signs are also invisible to this particular norm. Choose
one sign at a vertex of each path and extend recursively by

    sigma_w=epsilon_e sigma_v.

The resulting diagonal sign matrix S satisfies

    S A_h S = A_h^+,

where A_h^+ has entries W_e/2. Hence A_h and A_h^+ have the same singular
values. The switching depends only on candidate labels, not on u or s;
zero weights cause no difficulty. This is a forest gauge identity, not
an independence assertion about the original coefficient signs.

## Averaged comparison and its precise limitation

Let U_h be the integral/Haar average of K_h on the right-hand side of
(1), with the same chi and s(x), and let C_h be the same average of
||A_h||_*. Equation (2) gives exactly

    U_h/2 <= C_h <= U_h.                                 (3)

These inequalities also hold after summing gaps, applying a positive
gap weight, or taking the h-average with its original 1/T factor. The
adopted source bound E K_h << Sigma(h)/T supplies the corresponding
upper bound for C_h. We do not assert a positive lower bound for U_h:
if unsigned mass itself is small, the comparison retains that fact.

Where U_h is nonzero, however, the cost C_h/U_h of the proved domination
lies between 1/2 and 1. Thus this nuclear-norm/Bessel route cannot provide
a vanishing gain RELATIVE TO the unsigned mass as B grows. This statement
concerns the cost of the bound, not a lower bound on the actual signed
correlation. The latter may be much smaller than C_h.

The next arithmetic input would have to improve on this domination for
the actual sign vector, or use an averaging mechanism not encoded by its
conditional two-coordinate Gram matrix. Four-coordinate laws, additional
structure in the signed aggregate, or a justified joint parameter regime
are possible avenues, but none is proved here. Generic independent-sign
models are not used to establish any of (1)-(3).

Source scope: the candidate construction is graph.tex, equations (17)-(18),
from OpenAI's *The joint Dickman law for consecutive integers*, commit
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6),
blob 3fc64698f1ac27dda89aeea8ecde6067fcf49266. The conditional orthogonality
adopts *Ordinary two-point correlations of multiplicative functions*,
Theorem 1.1 at that same commit, with the exact fixed-progression scope
recorded in the preceding decoration note. These source proofs have not
been independently audited in full here. The linear algebra above is an
elementary written deduction, with no novelty claimed for trace duality.

Brooklyn supplied the research objective. Root selected the actual
operator test; binary_transfer_audit derived this bound and its exact
cost; derivative_audit checked the actual matrix and smooth/residue
normalizations. These are preparation contributors from session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, not independent lab reviewers.
