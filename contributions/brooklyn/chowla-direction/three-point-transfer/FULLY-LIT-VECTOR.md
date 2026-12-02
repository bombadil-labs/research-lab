# Reducing the tested vector to its fully lit part

Under Dirichlet GRH and the adopted prime-product uniformity inputs,
the centered tested vector differs negligibly, in aggregate squared
norm, from the vector obtained by requiring every selected tuple prime
to divide the departure site. The endpoint gates, padding and original
blocks are retained. This removes all nonempty omitted-subset terms
from the tested vector at fixed J,W.

It does not bound the resulting fully lit vector. The remaining
aggregate moment estimate, its uniform constant, and Chowla are unproved.
The result is a source-relative written deduction, not a formalization
or an independent assessment of the adopted analytic inputs.

## Objects and claim

The parent is 49791372de40d6a078024cc5a338282601a5df35. Keep the actual
prefixes, projections, test vector and parameters of
[TESTED-SECOND-MOMENT.md](TESTED-SECOND-MOMENT.md), and use the H-gated
construction of [RELATIVE-PADDING-CUTOFF.md](RELATIVE-PADDING-CUTOFF.md).
Write M=M_block, S=S_pad and N=N_b within a fixed bin. Fix J>=1,W>=10
before L tends to infinity. Thus eta=exp(-J), K=exp(4J), M=ceil(exp(103L)),
N_b=floor(X0 exp(b eta)), and log X0=L^A with A>=1000.

Let Z_c,b,t=(A_c,b,t g_t) be the centered projected row vector, where
g_t=P_t Qcut sqrt(w)lambda. Define Z_lit,b,t using the SAME matrix
formula, midpoint twist, padding, projections and H gates, but replace
only c_d(x)=product_(p|d)(1_(p|x)-1/p) by 1_(d|x) on a d-edge.
This is symmetric because d divides the edge displacement. It does
not replace the numerical label d in any gate or Liouville factor.

The claim is

```text
sum_b average_(0<=t<N_b) ||Z_c,b,t-Z_lit,b,t||_2^2
 = o_(J,W)(L M S).                                    (1)
```

The norm is the original unnormalized Euclidean norm on I_t. There is
one S, and the statement is aggregate over bins. It gives no convergence
rate uniform in growing J or W, and no bound for all test vectors.

## Analytic inputs and fixed-width cells

Adopt the source-relative uniformity arguments in
[FIXED-SUBSET-CENTERING.md](FIXED-SUBSET-CENTERING.md), including its
Type I/II descent and model comparison, and the exact-weight singleton
argument in [SINGLE-PRIME-CENTERING.md](SINGLE-PRIME-CENTERING.md#fixed-count-refinement-with-exact-harmonic-weights).
The source pins are retained there. The Liouville Fourier input is
[Pilatte 2604.26564v1, Corollary A.7](https://arxiv.org/html/2604.26564v1#A1),
under Dirichlet GRH, in the inside-supremum form already checked in
[TWO-PRIME-CENTERING.md](TWO-PRIME-CENTERING.md).
The padding, degree and row inputs remain OpenAI [B] at
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf),
with the PDF hash recorded in the parent notes.

Fix a gate-freezing tolerance eps>0 and divide each original log bin
into m=ceil(eta/eps) equal cells of width ell=eta/m. Both gates on
each edge are frozen as in the relative-cutoff note. All these choices
are fixed before L; ell is a positive constant in this limit.

The weight/model proof is applied on this cell grid with eta replaced
by ell. This is NOT restriction of an already proved U3 estimate:

- For two or more omitted supplies, use the same product density,
  derivative bounds, progression comparison and fixed-power Type II
  factors. On a retained full bin its density infimum is at least
  tau/B, so the same is true on each cell. The model mass is at least
  c tau ell/B, and integer interval length h is comparable to ell a.
  The original-interval progression errors, inverse/descent budgets
  and Fourier-envelope estimates remain valid at this fixed positive
  width. Constants and thresholds may depend on ell,J,W,tau.
- Bad parent bins have total harmonic group mass O_(J,W)(tau)S0+o(S0).
  Subdivision does not increase that mass. For singleton supplies,
  discard supply-end slivers shorter than a/L on the cell grid; there
  are only two such possible slivers per translated supply, and their
  original weighted mass is o(S0). Use the exact harmonic singleton
  model, so no fixed-width freezing error is introduced in the weight.

Consequently, on retained cells I=[a,a+h), for an odd prime 5h<p<10h,
the normalized harmonic weight nu and fixed-sieve model sigma_w satisfy

```text
limsup_L sup_retained ||nu-sigma_w||_U3(F_p)
 <= C_(J,W,ell,tau) w^(-1/32).                        (2)
```

The model has mean one, a controlled harmonic envelope, and the same
fixed-w denominator throughout comparison. Its taper of width zeta h
costs O_(J,W,ell,tau)(zeta+Q_w/h) in normalized L1, where Q_w is the
product of primes at most w. Its Fourier coefficient sum is at most
C_(J,W,ell,tau) 2^pi(w)(1+log(1/zeta)). No log p loss is inserted.
As before, fix w before L; (2) does not assert fixed-w vanishing.

## A localized estimate with arbitrary endpoint functions

Let k=q d', and let Z be the omitted products in one retained cell,
with m_Z=sum_(z in Z)1/z. Write z=a+j, 0<=j<h, and
nu(j)=p 1_(a+j in Z)/(m_Z(a+j)). In the actual ranges a>=h eventually,
log h is comparable to B=L^.995, and

```text
ka,kh <= exp(100L+O(1)) << M,
log(N/k)=L^A+O(L).                                    (3)
```

For arbitrary functions |F_t|,|G_t|<=1, with F_t(v)=0 unless kv is in
I_t, put

```text
S_t=sum_v sum_(z in Z) F_t(v)lambda(v+z)G_t(v+2z)/z.   (4)
```

Only positive supported arguments enter. In the application G_t also
has the same block support. We prove, uniformly in these functions,

```text
(1/N)sum_(t=0)^(N-1) |S_t|
 <= (M/k)m_Z s_(J,W,ell,tau)(L),   s(L)->0.            (5)
```

Extend the endpoint functions by zero and average the EXACT change
v=u+j0 over 1<=j0<=h. On F_p define

```text
f0,t,u(j0)=1_[1,h](j0) F_t(u+j0),
f1,u(j0)=1_[1,3h](j0) lambda(u+a+j0),
f2,t,u(j0)=1_[1,5h](j0) G_t(u+2a+j0).
```

Then, with normalized field averages,

```text
S_t=(m_Z p/h) sum_u E_(j0,j in F_p)
       f0,t,u(j0) f1,u(j0+j) f2,t,u(j0+2j) nu(j).     (6)
```

There is no prefix-translation error: the sum over u is over all
integers and the zero-extended functions carry the actual domain.
Only

```text
U_t=[ceil((t+1)/k)-h, floor((t+M)/k)-1]
```

can contribute. Thus |U_t|<=M/k+h+1 and, for every integer u,
sum_(t<N)1_(u in U_t)<=M+kh. The clean middle Liouville arguments in
(6) are positive because u>=1-h and a>=h.

The same finite-field generalized von Neumann inequality used in the
parent weight comparison holds for arbitrary bounded f0,f1,f2. Replacing
nu by sigma_w and then tapering costs, after averaging t, at most

```text
C m_Z(M/k+h+1)
 *[||nu-sigma_w||_U3+zeta+Q_w/h].                     (7)
```

For each model Fourier mode, Parseval and Cauchy--Schwarz may select
the MIDDLE factor's Fourier supremum; multiplication by two permutes
the odd field. The other two factors contribute L2 norms at most one.
The resulting majorant is independent of t. Define

```text
F_H(y)=(1/H) sup_alpha |sum_(j=1)^H lambda(y+j)e(alpha j)|,
Yplus=ceil((N+M)/k+a+3h+3).
```

The model contribution to average_t|S_t| is at most

```text
3 C_model m_Z * (M+kh)/N
    *sum_(y=1)^Yplus F_(3h)(y).                       (8)
```

This uses the overlap bound BEFORE discarding the blocks. Since
(M+kh)Yplus/N=(M/k)(1+o(1)), Corollary A.7 applies on the same long
prefix scale as in the parent and makes its normalized Fourier average
tend to zero. It does not require a Fourier theorem on individual
blocks of length M/k. Set zeta=1/w; first let L tend to infinity with
w fixed, then let w grow. Equations (2), (7), (8) prove (5).

For negative orientations, start with the analogue
sum_(v,z) F_t(v)lambda(v-z)G_t(v-2z)/z. Substituting v=u+2z
gives sum_(u,z) G_t(u)lambda(u+z)F_t(u+2z)/z. Both actual
endpoint block supports are retained, so this is the positive-orientation
statement with the endpoint functions swapped. No Liouville value at a
nonpositive argument is required.

## Use the difference row itself as the bounded endpoint

Temporarily use the frozen matrices and set D_fr=Z_c,fr-Z_lit,fr.
At a retained output the original P-degree cap gives

```text
sum_d 1_(d|x)=product_i omega_(P_i)(x)<=(6W)^J.
```

Thus the lit row has the supported bound
2 exp(2D_H eps)K|g_t(x)|(6W)^J, where D_H is the absolute logarithmic
derivative constant of the kernel, not the difference vector. The
centered row has the corresponding bound with (8W)^J. Consequently

```text
|D_fr,t(x)| <= R_* |g_t(x)|,
R_*=4 exp(2D_H eps)K(8W)^J.                           (9)
```

Define beta_t(x)=D_fr,t(x)/(R_*|g_t(x)|), and zero where g_t is zero.
It is one bounded function of x and t. It is independent of the dummy
label selected when expanding the FIRST copy of D_fr in its squared
norm. Dependence on the Liouville sequence is allowed in (5).

That first copy has exactly the nonempty omitted-subset expansion

```text
c_d(x)-1_(d|x)
 =sum_(nonempty omitted S) (-1)^|S|/z *1_(d'|x),
d=d'z.
```

For its padding q set k=q d', x=kv. The omission sign cancels
lambda(z) in lambda(qd); the two scaled midpoint/endpoint factors
contribute lambda(k)^2=1. The remaining fixed sign is lambda(k),
and the harmonic coefficient is 1/z. Pairing with R_*|g| beta cancels
the square-root weight and leaves R_* L u(q), rather than two separately
estimated padding rows. All remaining gates separate into bounded
endpoint functions after freezing. The endpoint factor may contain
lambda(v+2z); the middle lambda(v+z) remains clean.

Applying (5), a retained group costs at most
R_* L M [u(q)/(qd')]m_Z s(L). For each fixed omitted subset the exact
mass identity is

```text
sum_(b,q,d',cells) [u(q)/(qd')]m_Z=S0.                 (10)
```

Cells partition the original mass, so their count is not multiplied
into (10). Uniformity in (5) is for fixed ell and all actual groups.
The finitely many omitted subsets and two orientations therefore cost
at most 2R_*LM(2^J-1)S0 s(L). Bad groups use the trivial bound
|S_t|<=(M/k+1)m_Z; since k/M tends to zero, their cost is
O_(J,W,eps)(tau LMS)+o(LMS). Use S0<=S V_* and keep J,W fixed.
Let L tend to infinity, then the auxiliary w grow as above, then
tau tend to zero. This proves

```text
sum_b average_t ||D_fr,b,t||_2^2=o_(J,W,eps)(LMS).     (11)
```

The full second row was absorbed before conditioning. No q' residue
restriction or separate estimate on its tuple e is reintroduced.

## Remove the gate-freezing parameter

The original H-gated difference D_Hvec=Z_c-Z_lit does not depend on eps.
Pointwise relative gate comparison, for the centered and lit rows
separately, gives

```text
|D_Hvec,t(x)-D_fr,t(x)|
 <=4K(8W)^J(exp(2D_H eps)-1)|g_t(x)|.                 (12)
```

There are n_bin=O(L/eta) bins and average||g_t||^2<=2MS. Thus the
sum of squared errors in (12), divided by LMS, is O_(J,W)(eps^2).
Use the triangle inequality in the direct-sum L2 space over bins,
origins and sites. First take L to infinity with eps fixed, using
(11), and only then let eps tend to zero. This proves (1) for the
actual H-gated construction. No growing-J uniformity is asserted.

## The remaining sufficient estimate

By the same direct-sum triangle inequality, it is now enough to prove

```text
sum_b average_t ||Z_lit,b,t||_2^2
 <=2 n_bin MS K^2(C_lit sqrt(W))^(2J),                (LIT)
```

with one C_lit independent of J,W. The error (1) can be absorbed after
fixing J,W, for example with C_T=C_lit+1 in the aggregate AT2 premise
of [PADDING-MODULUS-SPLIT.md](PADDING-MODULUS-SPLIT.md). The H-gated
correlation deletion and the earlier conditional centering transfer
then apply as before. We have NOT proved (LIT).

Every selected prime divides the departure site in this remaining
operator. Its midpoint Liouville twist is still present. No arbitrary
sign contraction, independent-residue model for Liouville, or bound
for this operator on all vectors follows. Earlier sector identities
for the centered cross kernel are not automatically identical formulas
for the lit operator. The next check must address (LIT) itself.

Prepared on 2026-12-02 in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. /root proposed absorbing
the difference row and removing freezing by an iterated limit;
/root/derivative_audit derived the localized endpoint estimate and
checked the direct-sum argument; /root/derivative_check checked the
expansion, cell requirements, exact mass ledger and freezing errors;
/root/binary_transfer_audit checked an alternative block-boundary
argument retained in the local checkpoint. All are preparation
contributors, not independent lab reviewers. Source and transitive
attribution is retained in the linked notes. No numerical experiment,
compiled formal proof or independent lab assessment is claimed.
