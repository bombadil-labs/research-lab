# A paid selected-factor interface for the original Chowla weights

Contributor deductions, December 11, 2026. After the weighted deletion in
[BALANCED-DIVISOR-COVERAGE.md](BALANCED-DIVISOR-COVERAGE.md), the original
atoms admit a canonical four-factor representation with an exact
O(log^4 X) selection cost. Their three quotient masks admit a divisor
polynomial replacement with original-measure L1 error
O_E(B^-E)+X^(-1+o(1)), for any fixed E>0. Its moduli fit below every
selected factor. This pays a coefficient interface, not signed cancellation.

**Subsequent continuation:** [FIXED-WORD-MASK-TRANSFER.md](FIXED-WORD-MASK-TRANSFER.md)
now pays raw-polynomial replacement for every fixed-order graph trace at
the joint scale, including the unnormalized tenth trace. It supplies the
additional moment accounting requested in Section 6 below. Signed
cancellation and any growing-order statement remain unproved.

The Boolean-Möbius mechanism continues our earlier
[PRIME-CYLINDER-MASKS.md](PRIME-CYLINDER-MASKS.md). The additional accounting
here is the finite CRT remainder at the joint scale, followed by
selected-product multiplicative characters and the canonical selector.
No new origin-independent or Haar model is substituted for the atoms.

## 1. Sources, variables and scope

Adopt the weights and coefficient upper bound from OpenAI's joint-Dickman
source at commit
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections):
[arithmetic.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/arithmetic.tex),
blob `5e063702f402648aaf6a954f75212e6d29bea338`, definitions of A0,K0,
regularity and equation (7); and
[graph.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/graph.tex),
blob `3fc64698f1ac27dda89aeea8ecde6067fcf49266`, equation (17).
The relevant source arguments were read; no complete upstream proof or
proof-assistant build is independently certified here.

Fix 5/8<theta<2/3, let B=floor((log X)^theta), and keep the original
regularity parameters and smooth supports fixed. Set

    T=floor(B^.32), P0=B^1000, Z=exp(4B),
    Pband={primes P0<p<=Z}, R=B/log P0, ell=log R.

For positive h<=T, the coefficient domain is

    a=b+hc, exp(B)<=c<=exp(2B), Tc<=a,b<=2Tc,
    a,b,c pairwise coprime, rough and squarefree.

Here rough means having no prime divisor at most P0.

The actual endpoint incidence has integer quotients

    cn-bk=1, cm-ak=1, m=n+hk, u=bm, u+h=an,
    P=bk+2=cn+1, Q=ak+2=cm+1.                           (1)

Average u over a length-X interval I in a fixed positive compact multiple
of X. Then P,Q are comparable to X/T. The positive atom weight is

    w=B^-1 A(a)A(b)A(c) K(k)K(n)K(m)
       *rho0(log c/B)*Psi_s(a/(Tc),b/(Tc)),              (2)

with all original additional fixed [0,1] masks retained. Here
K(v)=R^(1/2)2^(-omega_Pband(v))*1_reg(v). The source's full prefix and
tail flags imply omega_Pband(v)<=j0=floor((1/2+tau)ell) on regular inputs.
The original coefficient cap A<=B^abar may be taken with fixed abar=.16
for large B and the stipulated small tolerance. It is only used in a
finite counting remainder.

Apply the coverage result at the RATIONAL value

    q0=ceil(sqrt B), delta=1/q0, q0>=3.

It deletes original weighted mass O(B^-1/2+1/log X)+X^(-2/15+o(1)).
This is the newly covered set at this delta, not an identification with
the slightly different delta=1/sqrt B set. Every retained P,Q has a
divisor in its inclusive band [value^delta,value^(1-delta)].

## 2. A canonical selector with logarithmic coefficient cost

For any retained integer z, list prime factors with multiplicity in
nonincreasing order. Let r be the first prefix product reaching z^(1/q0),
and set s=z/r. This is a unique numerical factorization, including ties.
If the largest prime already crosses the threshold, coverage bounds it
by z^(1-delta). Otherwise the last multiplication gives r<z^(2delta)
<=z^(1-delta). Thus both r,s lie in the covered band. Replacing the
least-divisor bookkeeping rule by this one changes no atom, weight or sign.

Write p=Pminus(r), the least prime divisor of r, and let Pplus(s) be
the largest prime divisor of s, with Pplus(1)=1. The prefix is characterized
exactly by Pplus(s)<=p and r/p<z^(1/q0)<=r. The strict lower threshold
fixes how many copies of a boundary prime belong in r. Choose an integer
Y=O(X/T) bounding P,Q and define, for 2<=r<=Y,

    L(r)=min(Y+1,max(ceil_root_(q0-1)(r),
                         floor(r^(q0-1)/p^q0)+1)),
    U(r)=min(Y,r^(q0-1)).                               (3)

All operations are exact integer operations. The ceiling root is the
least j with j^(q0-1)>=r. On 1<=r,s<=Y the balanced prefix selector is

    sigma(r,s)=1_(r>=2)*1_(L(r)<=U(r))
       *[1_(s<=U(r))-1_(s<=L(r)-1)]
       *1_(Pplus(s)<=Pminus(r)).                        (4)

Define it to be zero at r=1. The lower root condition is r<=s^(q0-1);
the strict lower bound on s is the first-crossing condition; the upper
bound is s<=r^(q0-1). These encode both inclusive balance bounds.
Clipping and the row-validity flag handle empty intervals without a
negative indicator. Product-size restrictions can remain in the original
incidence, or be included in L,U by integer division.

For N=2Y+1 let H on Z/N be the indicator of representatives 0,...,Y.
For f,v in [0,Y], 1_(v<=f)=H(f-v). Its normalized Fourier coefficients
c_j satisfy

    sum_j |c_j|<=1+sum_(j=1)^Y 1/j<=2+log Y=:C_Y.       (5)

The geometric sum gives |c_j|<=1/[2min(j,N-j)] for j!=0. Therefore
each comparator H(f(r)-g(s)) separates exactly into bounded one-variable
factors with coefficient l1 norm at most C_Y. Applying this to (4) gives

    sigma(r,s)=sum_j gamma_j alpha_j(r) beta_j(s),
    |alpha_j|,|beta_j|<=1, sum_j|gamma_j|<=2 C_Y^2.       (6)

Two selectors, P=r*s and Q=v*w, cost at most 4 C_Y^4. Two coherently
paired atoms cost at most 16 C_Y^8. This is an exact finite expansion,
not a computational-efficiency or Siegel-Walfisz assertion. Multiplying
the four one-variable coefficients by their Liouville signs costs nothing.

## 3. The complete quotient-mask polynomial

For each band prime, at most one of k,n,m is divisible by it. The two
determinant equations in (1) exclude pairs involving k; m-n=hk and p>h
exclude the remaining pair. Let S be their colored disjoint prime set,
with colors 1,2,3 for k,n,m. Define on all such finite colored sets

    F(S)=2^(-|S|)*product_j 1_reg(S_j),
    g(D)=sum_(U subset D) (-1)^(|D|-|U|) F(U).           (7)

Then K(k)K(n)K(m)=R^(3/2)F(S). All regularity flags are included;
F vanishes above H0=3j0, and |g(D)|<=(3/2)^|D|. For J>=H0 put

    F_J(S)=sum_(D subset S, |D|<=J) g(D).

Boolean inversion is exact if H=|S|<=J. If H>J, F(S)=0 and

    F_J(S)=sum_(U subset S, |U|<=H0)
       F(U)(-1)^(J-|U|) binom(H-|U|-1,J-|U|).

Using binom(H,i)binom(H-i-1,J-i)<=binom(H,J)binom(J,i) gives

    |F_J(S)-F(S)|
       <=(3/2)^J binom(H,J)1_(H>J)
       <=(J+1)(3/2)^J binom(H,J+1).                    (8)

This replaces the entire K mask, not K0 with a concealed unexpanded
regularity flag. Off the regular set the polynomial need not be small
pointwise; the next bound pays it in the original arithmetic measure.

## 4. Finite CRT remainder and the joint-scale error

For fixed a,b,c,h, endpoint incidence parametrizes u=u0+ab*t. The
quotient slopes in t are c,b,a. At a band prime every quotient hit is
one proper residue class or empty. If p|c, k is the nonzero constant
given by -bk=1; if p|b, cn=1; if p|a, cm=1. Thus coefficient-prime
exceptions never create an always-true hit. Distinct nonempty roots
remain disjoint by (1).

For every positive integer j, counting distinct colored prime subsets
by CRT therefore gives

    X^-1 sum_(u in I, endpoint incidence) binom(H(u),j)
       <=(ab)^-1 mu^j/j!+(3*pi(Z))^j/(X*j!),
    mu=3 sum_(p in Pband)1/p<=4 log B.                  (9)

The second term is the finite interval remainder, one per residue class.
The last inequality uses the prime reciprocal estimate already adopted
by the source. No independence assumption on actual integer origins is used.

Write V for (2) with its three K factors omitted. For an upper bound
discard additional [0,1] masks and bound the smooth factors. The source
coefficient estimate, summed over h and the O(B) coefficient boxes, gives

    sum_(h,a,b,c) B^-1 A(a)A(b)A(c)/(ab)=O(1),
    sum_(h,a,b,c) B^-1 A(a)A(b)A(c)
       <=C B^(3abar-1) T^2 exp(4B).                   (10)

The first uses sum_h Sigma(h)=O(T); the second is the crude actual
coefficient count. From (8)–(10),

    E_u sum_atoms V*|R^(3/2)F_J(S)-K(k)K(n)K(m)|
     <=C R^(3/2)(J+1)(3/2)^J *
       [mu^(J+1)/(J+1)! + B^(3abar-1)T^2 exp(4B)
                       *(3*pi(Z))^(J+1)/(X*(J+1)!)].   (11)

For fixed E>0 choose J=ceil(C_E log B) with C_E sufficiently large,
for example max(64(E+10),3(1/2+tau)+1). Stirling's lower factorial bound
pays the first term by O_E(B^-E). The other term is

    X^-1 exp(O_E(B log B))=X^(-1+o(1)).                (12)

This proves the claimed original weighted-average error at the joint
scale. It is uniform in additional fixed bounded masks: they are
discarded only in the positive error majorant, not in the signed sum.
Apply (11) FIRST with the actual 0/1 canonical selectors and all remaining
fixed gates. Only afterward expand the polynomial, characters and exact
selectors. Hence the O(log^4 X) selector norm is charged to the final
coefficient catalogue, not multiplied into the approximation error.

## 5. Product characters, exact costs and the factor floor

A colored set D in (7) corresponds to pairwise coprime squarefree band
divisors d1,d2,d3 of k,n,m. Its constraints are exactly

    P=2 mod b*d1, P=1 mod c*d2, Q=1 mod c*d3.            (13)

If gcd(b*d1,c*d2)>1 the term is impossible. Otherwise let U=b*c*d1*d2,
Vmod=c*d3 and A_P=CRT(2 mod b*d1,1 mod c*d2). Both required residues
are units, since b,d1 are odd. Moduli may contain prime squares; this
causes no problem. The original base endpoint congruences are included.
For P=rs,Q=vw, exact multiplicative character orthogonality gives

    1_(rs=A_P mod U)
       =phi(U)^-1 sum_chi conjugate(chi(A_P))*chi(r)chi(s),
    1_(vw=1 mod Vmod)
       =phi(Vmod)^-1 sum_psi psi(v)psi(w).               (14)

Characters vanish on nonunits. Each normalized character catalogue has
absolute coefficient mass 1. Combining (14) with the selector expansion
separates these gates into four bounded one-variable coefficients.

The full divisor coefficient catalogue and its density-weighted version
satisfy, respectively,

    R^(3/2) sum_(|D|<=J)|g(D)|
       <=R^(3/2)sum_(j<=J)binom(pi(Z),j)(9/2)^j
       <=exp(4BJ+O_E(J+log B)),
    R^(3/2) sum_(|D|<=J)|g(D)|/(d1*d2*d3)
       <=R^(3/2)product_(p in Pband)(1+9/(2p))=O(R^6).  (15)

Thus the absolute cost for these specified gates is at most
exp(O_E(B log B))*4C_Y^4. The smaller bound in (15) is useful only for
an arithmetic error that actually retains the appropriate residue density.
An absolute error uniform in the modulus cannot be assigned that gain.

Moreover U*Vmod<=2T*exp(6B+4BJ). Every selected factor is at least

    exp((1+o(1))*log X/sqrt B),

and B log B=o(log X/sqrt B) for fixed theta<2/3. All these moduli and
their product therefore fit below every factor by more than any fixed
power. This is a modulus-length comparison, not a theorem that the factors
are band-rough or have fixed-power-in-X lengths.

## 6. The remaining signed incidence and consumer

After these paid changes the four signs are lambda(r)lambda(s)lambda(v)
lambda(w), with separated twists, but they still satisfy

    a*r*s-b*v*w=2hc,
    c'*b*(v*w-1)=c*b'*(v'*w'-1) for paired origins.      (16)

All remaining original coefficient, smooth and trimming masks stay on
this incidence. In particular it is not a free rectangular sum. There
is also a useful exact restriction: gcd(P,Q)|2h, since it divides 2hc
and both P,Q equal 1 modulo c. Every cross gcd between a selected factor
of P and one of Q therefore divides 2h. This does not make their signs
independent.

Bound (11) pays every bounded linear test and direct normalized cut
comparison by its absolute entry-mass error. Uniform shifts of the origin
by O(T) can be enclosed in the same macroscopic interval. The canonical
selector is exact and adds no approximation error. The preceding coverage
deletion retains its separately proved consumer budget.

The polynomial replacement need not inherit the original graph row cap:
F_J may be large where F=0. Thus (11) does not automatically justify
squaring two replaced rows or replacing every factor of a trace. A bounded
original second row can test one replacement; a fully replaced nonlinear
consumer needs further moment or cap accounting. No adaptive gate is
recomputed here.

For a concrete source-fit boundary, [Pascadi, arXiv:2611.34917v1,
Corollary 1.5 and Theorem 5.3](https://arxiv.org/html/2611.34917v1#S5.SS3)
allow two arbitrary sequences and two fixed smooth slots in their
determinant application. Their Poisson step uses decay from the smooth
slots. Our four Liouville-bearing coefficients do not supply it. Their
signed main term, comparable-length assumptions and our remaining masks
also need treatment. No application of that theorem is claimed.

The improvement is specific: canonical selection now has a logarithmic
separation cost, all three K masks have a paid finite-origin replacement,
and their moduli fit the factors. Four-sequence signed cancellation remains
open; the subsequent fixed-word note pays fixed-order nonlinear replacement.

## 7. Checks and attribution

The selector's exact integer controls checked 39,996 integers/parameter
pairs and 193 cyclic comparator cases. The Fourier l1 and asymptotic
error bounds are the written proofs above, not numerical certification.
Root also checked 20,430 covered integer/parameter cases, 189,868 candidate
selector pairs, 1,280 Boolean identities and 5,524 finite Fourier controls.
These finite controls validate algebra, not the asymptotic source input.
Preparation contributors checked the selector and mask proofs, including
coefficient-prime degeneracies and the nonlinear warning.

Brooklyn Rose Ludlow supplied the research agenda. OpenAI retains credit
for the adopted weights, regularity architecture and coefficient bound;
Pascadi for the cited source estimate. The earlier prime-cylinder method
was developed by `/root`, `/root/recent_methods` and checked by
`/root/binary_transfer_audit`, as recorded in its linked note.
In contributor session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`,
`/root` directed the selected-factor route and scope checks;
`/root/continuation` derived the canonical prefix and exact comparator
expansion; `/root/derivative_audit` derived the joint-scale CRT mask
accounting and product-character interface and checked the selector;
`/root/codec_design_review` checked both reductions and the source-fit
boundary. These are contributor preparation checks, not independent lab
assessment, a novelty claim, full upstream validation or a Chowla proof.
