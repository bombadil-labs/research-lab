# A smaller coefficient cost for the direct quartic route

December 5, 2026. External contributor deduction for PR41, awaiting lab
assessment. This note proves a bound for the smooth Vaughan coefficient and
uses it to weaken a sufficient quartic cancellation hypothesis. It does **not**
prove that cancellation hypothesis or Chowla. No novelty is claimed for the
classical smooth-sieve Fourier argument.

## Claim and assumptions

Let X be a positive integer, L=log X, and fix 0<zeta<1 and theta>0. Put
z=exp(L^zeta), U=X^theta, W=X^(1/100). Let chi be a fixed real smooth function
on [0,infinity), equal to 1 on [0,1/2] and 0 on [1,infinity), with 0<=chi<=1.
Use Pouly's coefficient construction [P]:

    R_z(n)=1_{P^-(n)>z},  nu(n)=mu(n)R_z(n),
    f(n)=lambda(n)1_{P^+(n)<=z}1_{n<=W},
    b_U(n)=nu(n)(1-chi(log n/log U)),
    B_U=b_U*R_z*f.

Here * is Dirichlet convolution, P^-(1)=infinity and P^+(1)=1.
The main coefficient bound is

    H_U(X):=sum_{n<=2X}|B_U(n)|^2/n <<_{theta,chi} log z = L^zeta.   (1)

It holds for all sufficiently large X, without RH or a Liouville cancellation
assumption. Constants need not be uniform as theta tends to zero.

For the implication to the original triple, separately adopt the identity-form
instance of Pouly's Theorem 1.1, and take chi(t)=integral_t^infinity w(v)dv
with a nonnegative smooth w supported in [1/2,1] and integral one, as in that
source. Fix 0<theta_0<1/4 and a positive integer R,
theta_j=theta_0 2^(-j), U_j=X^theta_j, and

    V_R=(1/R) sum_{0<=j<R} b_{U_j}*B_{U_j},
    lim_{X->infinity} (1/X)sum_{X<u<=2X}|lambda(u)-V_R(u)|^2=K_chi/R. (2)

Equation (2) is an adopted source input, not a full source-proof audit. The
proof of (1) below is independent of it.

## The global smooth-divisor estimate

Define F_U(r)=sum_{d|r}mu(d)chi(log d/log U). Write T=log U=theta L and
sigma=1+1/L. We first prove

    sum_{r>=1} F_U(r)^2/r^sigma <<_{theta,chi} 1.                    (3)

This estimate covers all r; there is no short-interval counting error U^2.
Expanding the finite divisor sums and counting multiples gives exactly

    sum_{r>=1} F_U(r)^2/r^sigma = zeta(sigma) D_sigma,
    D_sigma=sum_{d,e>=1} mu(d)mu(e)chi(log d/T)chi(log e/T)/[d,e]^sigma.

Extend g(x)=exp(x)chi(x), initially for x>=0, to a compactly supported smooth
function on the real line. Such an extension exists since chi is constant
near zero and flat at 1. Use the Fourier convention

    g_hat(t)=(1/(2pi)) integral_R g(x)exp(itx) dx,
    g(x)=integral_R g_hat(t)exp(-itx) dt.

Then chi(log d/T)=integral_R g_hat(t)d^{-(1+it)/T}dt. With
u=(1+it)/T and v=(1+is)/T, Fourier inversion yields

    D_sigma=integral_R integral_R g_hat(t)g_hat(s) P_sigma(u,v) dt ds,
    P_sigma(u,v)=product_p (1-p^(-sigma-u)-p^(-sigma-v)
                              +p^(-sigma-u-v)).                  (4)

All interchanges are absolute. Indeed, writing a=1/T, the absolute double
Dirichlet series is bounded by

    product_p(1+2p^(-sigma-a)+p^(-sigma-2a))
       <=zeta(sigma+a)^2 zeta(sigma+2a) <<_theta T^3.              (5)

The transforms are integrable. This also bounds |P_sigma| uniformly in t,s.

Factor the Euler product as

    P_sigma(u,v)=H_sigma(u,v)
                 zeta(sigma+u+v)/(zeta(sigma+u)zeta(sigma+v)).     (6)

For A=p^(-sigma-u), B=p^(-sigma-v), C=p^(-sigma-u-v), its correction factor is

    H_p=(1-A-B+C)(1-C)/((1-A)(1-B))
       =1+(AC+BC-C^2-AB)/((1-A)(1-B)).

Thus H_p=1+O(p^-2), uniformly for all real t,s, and |H_sigma| is bounded by an
absolute convergent product. No lower bound for H_sigma is required.

In the square |t|,|s|<=sqrt(T), all three zeta arguments in (6) tend uniformly
to 1. The Laurent expansion zeta(1+w)=1/w+O(1), with
Re(sigma+u+v-1)=(theta+2)/T, gives

    |P_sigma(u,v)| <<_theta (1+|t|)(1+|s|)/T.

Integrating against the rapidly decreasing transforms costs O_{theta,chi}(1/T).
Outside that square, (5) and Schwartz decay give the same bound: take, for
example, |g_hat(t)|<=C(1+|t|)^(-12), so the tail integral is O(T^(-11/2)).
Multiplication by T^3 is smaller than T^-1. Hence D_sigma<<_{theta,chi}1/T.
Since zeta(sigma)<<L, this proves (3). Only the zeta pole near 1 is used;
there is no appeal to RH or to zeros in the critical strip.

## Recovering the actual coefficient

Write n=sr uniquely, where s is its full z-smooth part and r is z-rough.
Then B_U(n)=f(s)sum_{d|r}b_U(d). When r>1, all divisors of r are rough and
sum_{d|r}mu(d)=0, giving the exact identity

    B_U(sr)=-f(s)F_U(r)  (r>1),    B_U(s)=0  (r=1).              (7)

Drop the rough restriction on r only after taking a nonnegative square.
Since n^-1<=(2X)^(1/L)n^-sigma for n<=2X, (3) gives

    H_U(X) <= (2X)^(1/L)
       (sum_{P^+(s)<=z} s^-sigma)(sum_{r>=1}F_U(r)^2/r^sigma)
       <<_{theta,chi} product_{p<=z}(1-1/p)^(-1)
       <<_{theta,chi} log z.

The last step is the classical Mertens product bound. Including r=1 in this
upper bound is harmless: its F_U-square is 1, while the actual B_U term is
zero. Removing s<=W enlarges a nonnegative sum. This proves (1).

One direct consequence is a smaller truncation cost. For any fixed C>zeta,
any |K(m,n)|<=1, and |b_U|<=1, counting m gives

    sum_{X<mn<=2X, |B_U(n)|>L^C}|b_U(m)B_U(n)K(m,n)|
       <=2X L^(-C) H_U(X) <<_{theta,chi} X L^(zeta-C)=o(X).       (8)

This replaces the crude sufficient C>4 for this coefficient family. It does
not assert a bounded coefficient or remove the remaining arithmetic signs.

## Harmonic Cauchy and the remaining four-point estimate

Set K(m,n)=lambda(mn+1)lambda(mn+2) and

    S_U(X)=sum_{X<mn<=2X}b_U(m)B_U(n)K(m,n).

Use half-open dyadic blocks (M,2M], (N,2N], retaining X<mn<=2X. Only boxes
that can contribute to S_U need be included. Define

    A_M(n)=sum_{M<m<=2M} b_U(m)1_{X<mn<=2X}K(m,n),
    E_U(M,N)=sum_{N<n<=2N}|A_M(n)|^2 = D_U(M,N)+G_U(M,N).

Here D is the diagonal sum of b_U(m)^2 with the product cut. The signed
ordered off-diagonal is exactly

    G_U(M,N)=sum_{M<m,r<=2M, m!=r} b_U(m)b_U(r) C_X(m,r;N),
    C_X(m,r;N)=sum_{n in J_X(m,r;N)}
       lambda(mn+1)lambda(mn+2)lambda(rn+1)lambda(rn+2),
    J_X(m,r;N)=(N,2N] intersect (X/m,2X/m] intersect (X/r,2X/r].  (9)

Distinct rows in one dyadic block make the four forms pairwise
nonproportional: m=r, m=2r and r=2m are excluded. This removes exact
degeneracies, not correlations. The moving interval and growing slopes remain.

For each n, (X/n,2X/n] meets at most two dyadic m blocks. Cauchy with the
weights 1/n and n therefore gives

    |S_U|^2 <= H_U sum_{n<=2X, B_U(n)!=0} n|sum_M A_M(n)|^2
            <=4 H_U sum_{(M,N)} N E_U(M,N).                     (10)

In (10), first restrict to the actual B-support and then enlarge the
nonnegative energies to whole contributing boxes. No independence between
coefficients and Liouville values is assumed. Since b_U(m)=0 for m<=sqrt(U),

    sum_{(M,N)} N D_U(M,N)
       <=sum_{m>sqrt(U)} |b_U(m)|^2 sum_{n<=2X/m} n
       <=4X^2 sum_{m>sqrt(U)}m^-2 <<X^2 U^(-1/2).

Combining with (1), and writing G_+=max(G,0), proves

    |S_U|^2/X^2 <<_{theta,chi} L^zeta
       [U^(-1/2)+X^(-2)sum_{(M,N)}N(G_U(M,N))_+].              (11)

Thus the sufficient aggregate target is

    L^zeta X^(-2)sum_{(M,N)}N(G_U(M,N))_+ ->0.                 (Qagg)

For each fixed R this is required for every U_j in its finite family.
The product restriction gives X/4<MN<2X and O(log X) boxes. A stronger,
uniform sufficient condition is

    (G_U(M,N))_+ <=delta_R(X)M^2N,
    delta_R(X)>=0,    L^(1+zeta)delta_R(X)->0.                 (Qnew)

In particular delta_R=O_R(L^-D) suffices when D>1+zeta. If a candidate
estimate is available with a fixed D>1 and with the corresponding rough
support, choose a fixed 0<zeta<min(1,D-1) before the limits. There is no claim
that an estimate proved for one zeta transfers to another.

Under Qagg, (11) gives S_{U_j}/X->0 for fixed R. Applying Cauchy to (2) in
the original triple bounds its limiting absolute dyadic mean by
sqrt(K_chi/R). Let R tend to infinity afterwards. Splitting ordinary initial
segments into dyadic intervals then gives ordinary triple cancellation.
Neither Qagg nor Qnew is established here. The earlier crude direct-Cauchy
criterion required L^5 delta_R->0; (Qnew) is a genuine weakening of that
sufficient rate, not a measured rate for the arithmetic correlation.

## Checking boundary and next step

The coefficient estimate and inequalities (3)--(11) are written deductions.
No numerical experiment, Lean compilation, full proof audit of [P], or
independent lab review is claimed. The new bound does not change the earlier
fully lit vector reduction or prove its missing LIT premise.

The next substantive task is an estimate for the signed family (9), preferably
the aggregate Qagg rather than a pointwise bound for every row pair. Any use of
a theorem on averages over shifts or affine coefficients must pay for our
particular weights, moving intervals and growing slopes. Repeating the finite
SVD grid or further rearranging this energy does not establish cancellation.

Attribution: source session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`.
Pouly supplies the adopted decomposition and coefficients. `/root` derived
the global smooth-divisor estimate and assembled the note;
`/root/binary_transfer_audit` derived the harmonic box aggregation and checked
the Euler-product proof; `/root/derivative_check` checked the global moment,
interchanges and coefficient identity. These are preparation contributors.

[P]: https://hexagonmath.org/pdf/2611.01200v1

[P] Brice Pouly, *Averaged Vaughan decompositions for a quartic Liouville
correlation*, hexagon:2611.01200v1, PDF SHA256
`5f14d500f33e176b767238f565f57123e93ae46225b4af6495139bde4f36b428`.
Definitions and the statement of Theorem 1.1 were checked. For classical
background on smooth Mobius divisor moments, see Granville, Koukoulopoulos
and Maynard, [*Sieve weights and their smoothings*](https://dms.umontreal.ca/~andrew/PDF/sieveweights.pdf),
Introduction. Their finite-interval moment theorem is not being silently
extended to short intervals here: (3) is proved directly above.
