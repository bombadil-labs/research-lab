# Explicit cubic coefficients for the actual R8 Barker projection

Contributor derivation, December 10, 2026, 18:51 rotation; packaged with the
subsequent validated implementation in [RESULTS.md](RESULTS.md).
Author: codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a /root/continuation.
Brooklyn supplied the research objective; root derived the exact frame
compression. This derivation and the subsequent calculation are contributor
preparation, not independent lab assessment.

Original R8 sections 3.2-3.3, equations B8.7-B8.15, are preserved in the
[source excerpt](../sources/R8-excerpt.md) and [manifest](../SOURCE_MANIFEST.json);
the original file is `35_R8_RESONANT_RESPONSE_AND_FINAL_MECHANISM_SYNTHESIS.md`,
SHA-256 187bf08f7c020218af219f2006a8042cd8c58ef4c8c6c6fcba725ed2988c2482.
Use [RESONANT-PROJECTION.md](../RESONANT-PROJECTION.md),
[FRAME-MARGINAL.md](../FRAME-MARGINAL.md), and
[HERMITE-BOUNDS.md](../HERMITE-BOUNDS.md) for the proved projection, frame weights,
and truncation-error interface. Inner products are conjugate-linear in
the first argument throughout.

## 1. Fixed exact mode basis, including all degeneracies

Sites are n=(0,0),(1,0),(0,1),(1,1), in that order. Coordinates Q=(psi,s)
place four scalar coordinates first, followed by site-major (sx,sy).
L has diagonal 4 and -1 on square edges. The rows of D, in order, are

    ( e1, e2, -e0, e3, e3, -e0, -e2, -e1 )/2.

Here e0,...,e3 are scalar-coordinate row vectors. Put

    B=[[I+L+D^T D,-D^T],[-D,4I8]],
    u_ab(n)=(-1)^(a n_x+b n_y)/2,
    ell_ab=4-(-1)^a-(-1)^b.

For a block eigenvalue l associated to ell_ab, define

    V(l,u)=(u, Du/(4-l))/sqrt(1+1/[2(4-l)^2]).

The exact ordered real orthonormal columns v_j of V are:

| group | l=omega_g^2 | columns, in order |
| --- | --- | --- |
| 0 | 3 | -V(3,u_00) |
| 1 | 9/2 | V(9/2,u_00) |
| 2 | (19-sqrt17)/4 | V(l,u_10), V(l,u_01) |
| 3 | (19+sqrt17)/4 | V(l,u_10), V(l,u_01) |
| 4 | (23-sqrt57)/4 | V(l,u_11) |
| 5 | (23+sqrt57)/4 | V(l,u_11) |
| 6 | 4 | (0,sqrt2 J D u_ab), ab=00,10,01,11 |

J acts on each two-vector by J(x,y)=(y,-x). The negative sign in group 0
matches the original v exactly; write that column v0, and omega=sqrt3.
This fixes arbitrary eigensolver phases and all bases inside degeneracies.
Let Omega=diag(omega_j), with positive square roots in this column order.

Under the original Gaussian Gibbs law, set

    X_j=sqrt(beta) omega_j v_j^T Q,
    Y_j=sqrt(beta) v_j^T P,
    z_j=(X_j-i Y_j)/sqrt2.

All X_j,Y_j are independent standard real Gaussians. The original
observable is f=i z0. The seven frequency groups are rationally independent
as proved in the projection note; equal-frequency internal modes must all
remain.

For implementation it is convenient to phase ALL 28 cubic basis vectors
by i, retaining an orthonormal basis with real coefficients below:

    chi_1=f=i z0,
    chi_(0,0,0)=i z0(|z0|^2-2)/sqrt2,
    chi_(g,j,k)=i z0(z_j conjugate(z_k)-delta_jk), g!=0,
                   j,k in frequency group g.                 (1)

There are 1+sum_g multiplicity(g)^2=29 vectors. If using the unphased
cubic basis in HERMITE-BOUNDS instead, its coefficient is i times the
real coefficient in (1). Changing the basis phase without changing the
coefficient phase would give the wrong polynomial.

## 2. Exact four-dimensional conditioning data

For site n let F_n be the 4-by-12 map

    F_n Q=(s_n,Dpsi_n),
    U_n=sqrt(beta) F_n Q=A_n X,
    A_n=F_n V Omega^-1,   Sigma_n=A_n A_n^T.

Let P_n be the 12-by-12 coordinate projector onto the site's two s
coordinates, and define real mode vectors

    w_j^(n)=v_j^T P_n v0,
    b_j^(n)=(omega/omega_j) w_j^(n).

Then the actual increment and local rate argument are

    ell_n=Delta_n f=-sqrt2 [w^(n) dot Y+i b^(n) dot X],
    t_n=U_n^T J4 U_n,       J4=[[0,I2],[I2,0]],
    L_n(U)=omega v0_(s,n) dot U_(s).

In particular b dot X=L_n(U) is already measurable in U. If
l_n=(omega v0_(s,n),0,0) is the four-component column, then b=A_n^T l_n.
For any exact nonsingular square root H_n H_n^T=Sigma_n, put

    U_n=H_n zeta, zeta~N(0,I4),
    G_n=H_n^-1 A_n,
    m=G_n^T zeta, R=G_n^T G_n,
    L_n=l_n^T H_n zeta.                                     (2)

Here G_n G_n^T=I4 and R is a rank-four orthogonal projector in mode space.
Thus E[X|zeta]=m, Cov(X|zeta)=I-R, and (I-R)b=0. All these are finite
algebraic identities, not fitted covariance approximations.

## 3. An exact H_n with the same diagonal t at every site

The scalar Schur complement of B is

    S=L+11 I4/8,
    Cov(psi)=S^-1,
    Cov(s,psi)=D S^-1/4,
    Cov(s)=I8/4+D S^-1 D^T/16

in dimensionless sqrt(beta) coordinates. Hence, with W_n=D_n S^-1 D_n^T,

    Sigma_n=[[I2/4+W_n/16,W_n/4],[W_n/4,W_n]].               (3)

Write sigma_n=(-1)^(n_x+n_y). Direct character diagonalization of S gives

    W_n=[[a,sigma_n b],[sigma_n b,a]],
    a=(1/27+2/43+1/59)/2,
    b=(1/27-2/43+1/59)/2.

Its two eigenvalues and a fixed orthogonal eigenbasis are

    nu_A=1/27+1/59=86/1593,  e_A=(1,sigma_n)/sqrt2,
    nu_B=2/43,              e_B=(1,-sigma_n)/sqrt2.           (4)

To construct a square root H_n initially use independent standard
S_A,V_A,S_B,V_B and set, in spatial directions e_A,e_B,

    v_a=sqrt(nu_a) V_a,
    s_a=S_a/2+sqrt(nu_a) V_a/4,       a=A,B,
    U_n=(e_A s_A+e_B s_B, e_A v_A+e_B v_B).

This exactly realizes (3). In each (S_a,V_a) block the quadratic t is

    sqrt(nu_a) S_a V_a+(nu_a/2)V_a^2,
    C_a=[[0,sqrt(nu_a)/2],[sqrt(nu_a)/2,nu_a/2]].

Its exact eigenvalues and normalized eigenvectors are

    tau_(a,+/-)=[nu_a +/- sqrt(nu_a^2+4nu_a)]/4,
    o_(a,+/-)=(sqrt(nu_a)/2,tau_(a,+/-))
               /sqrt(nu_a/4+tau_(a,+/-)^2).                 (5)

The two eigenvectors are orthogonal because their numerator dot product
is nu_a/4+tau_(a,+)tau_(a,-)=0. Replace each (S_a,V_a) by the matrix with
these two columns times two fresh standard coordinates. The resulting
4-by-4 map to U_n is the H_n used from now on. Fix zeta coordinate order
(A+,A-,B+,B-). Exactly,

    t_n=sum_(i=1..4) tau_i zeta_i^2,                         (6)

with the SAME four tau_i at all four sites. Equations (3)-(6) avoid a
numerical eigensolver for the local quadratic and establish the shared
integration law rather than assuming site contributions equal.

## 4. Conditional complex Wick rule and its simplification

Condition on zeta in (2). All m_j are real and

    E[z_j|zeta]=E[bar z_j|zeta]=m_j/sqrt2,
    Cov(z_j,z_k|zeta)=Cov(bar z_j,bar z_k|zeta)=-R_jk/2,
    Cov(bar z_j,z_k|zeta)=delta_jk-R_jk/2,
    E[ell_n|zeta]=-i sqrt2 L_n,
    Cov(z_j,ell_n|zeta)=+i w_j,
    Cov(bar z_j,ell_n|zeta)=-i w_j.                          (7)

Cov here is the BILINEAR centered product E[(A-EA)(B-EB)], without adding
complex conjugation. The last two identities use (I-R)b=0. Momentum Y
remains an independent standard Gaussian after conditioning; discarding
it instead of contracting it would omit every w term below.

For implementation of a general four-factor conditional expectation:
E[ABCD] is the product of four means, plus the six terms consisting of
one covariance times the other two means, plus the three products of
two pair covariances. Applying that rule to the conjugate of (1) times
ell_n, including its Wick subtraction, gives the following short formulas.

Define, with all quantities carrying the current site's superscript,

    P_(n,j,k)(zeta)=
       L [m0 mj mk-R_0j mk-R_0k mj-R_jk m0]
       +w0 [mj mk-R_jk]
       +wj [m0 mk-R_0k]
       -wk [m0 mj-R_0j].                                   (8)

For g=0 set j=k=0 and n_g=sqrt2; for g!=0 set n_g=1. The special case is

    P_(n,0,0)=L[m0^3-3R_00 m0]+w0[m0^2-R_00].             (9)

Thus the extra Wick subtraction in group 0 and its norm sqrt2 are both
paid explicitly. The minus sign on the final wk term in (8) is forced
by Cov(z_k,ell)=+i wk, as opposed to Cov(bar z_j,ell)=-i wj.

## 5. All 29 coefficients, and only 15 shared integrals

Use the exact nine-channel rate from the frame note:

    x=exp(-beta J), pi_d=P_d(x)/Z(x),
    r(t)=kappa sum_(d=-4..4) pi_d/[1+x^(-d) exp(t)].

Then h=Kbar f=sum_n r(t_n)ell_n and g=E_omega h=-Cf. Since each basis
vector belongs to the projected space, <chi,g>=<chi,h>. In the phase
convention (1), every coefficient below is REAL:

    a_1=-sum_(n=0..3) E_zeta[r(t)(m0 L_n+w0)],             (10)
    a_(g,j,k)=-(1/(2 n_g))sum_(n=0..3)
                          E_zeta[r(t) P_(n,j,k)(zeta)].    (11)

The first is exactly -alpha, by the original definition. Do not replace
the sum over n by four times one site's coefficient: fixed normal-mode
basis vectors transform inside their degenerate groups. Equations (2)-(5)
specify each site explicitly, so all four contributions can simply be
added as polynomials before integration.

Every integrand polynomial in (10)-(11) has degrees 0,2,4 only. In (6),
r(t) and the Gaussian law are invariant under each separate sign change
zeta_i -> -zeta_i. Every monomial with an odd power of any coordinate
therefore integrates to zero exactly. Consequently ALL 29 coefficients
share precisely the following sufficient set of 15 real moments:

    M0=E r(t),
    Mi=E[r(t) zeta_i^2],                         1<=i<=4,
    Mij=E[r(t) zeta_i^2 zeta_j^2],                1<=i<=j<=4. (12)

These are four-dimensional integrals under N(0,I4), with the four exact
quadratic coefficients (5). A dictionary of polynomial coefficients in
four variables can implement (8): expand, discard odd-coordinate powers,
and contract with (12). No angular integration, 24-dimensional quadrature,
frame enumeration inside the integral, or general polynomial projection
is required at this degree. Sharing certified moment intervals is valid;
correlations between their errors cannot be assumed absent.

The exact projected polynomial is

    g_3=a_1 chi_1+sum_(g,j,k) a_(g,j,k) chi_(g,j,k),
    ||g_3||^2=a_1^2+sum_(g,j,k) a_(g,j,k)^2.                (13)

It supplies a lower bound for m2. The omitted Hermite tail and m3 energy
remain separate obligations under HERMITE-BOUNDS. Equations (10)-(13) alone
do not establish mass below alpha/2.

## 6. Explicit finite tail budget for interval integration

A certified calculation can integrate on the ball ||zeta||<=R0, enclose
its compact-domain integrals, and pay the exterior using r<=kappa. A box
containing that ball has no larger omitted tail. With Z~N(0,I4), define

    T_(2k)(R0)=E[||Z||^(2k) 1_(||Z||>R0)]
      =2^k Gamma(k+2,R0^2/2),               k=0,1,2.        (14)

Gamma here is the upper incomplete gamma function; Gamma(2)=1. For these
integer arguments it is explicit:

    Gamma(k+2,z)=(k+1)! exp(-z) sum_(m=0..k+1) z^m/m!.

Thus omitted tails of M0,Mi,Mij are bounded respectively by
kappa T0, kappa T2, kappa T4. For a tighter direct coefficient bound put
lbound_n=||H_n^T l_n|| and W_njk=|w0|+|wj|+|wk|. Since each column of G
has norm<=1 and |R_jk|<=1, (8) gives

    |P_njk(zeta)|<=lbound_n(s^4+3s^2)+W_njk(s^2+1),
    s=||zeta||.

Hence the exterior error in a cubic coefficient is at most

    kappa/(2n_g) sum_n[
         lbound_n(T4+3T2)+W_njk(T2+T0)].                    (15)

For (10) it is at most

    kappa sum_n[lbound_n T2+|w0|T0].                         (16)

For j=k=0, W_n00 can be sharpened to |w0| by using (9). All matrix/radical,
frame-probability and exponential evaluations on the compact region must
also be exact or rigorously enclosed. These analytic tails make the
integrals certifiable; agreement among quadrature orders is not a bound
on their discretization errors.

## 7. Algebraic consistency checks and scope

As an identity check, replace r(t) by an arbitrary constant r0. Then h
is linear, so every cubic coefficient must vanish. In (8) the first term
is a linear form times a third Wick polynomial under the covariance R;
its expectation is zero. Each remaining centered quadratic also has mean
zero. Thus (11) vanishes identically. Also E[m0 L]=b0=w0, giving

    a_1=-2r0 sum_n w0=-2r0/3,

since each w0=||v0_(s,n)||^2=1/12. This verifies the degree-one sign and
the cubic subtractions without any nonlinear numerical experiment.

The derivations above are exact linear algebra, Gaussian conditioning and
Wick contraction. The full normal basis and source f phase are fixed;
all four sites and degenerate-mode cross terms remain. The accompanying
[results](RESULTS.md) now provide validated coefficient enclosures using
these formulas. They are not a formal proof compilation and do not establish
positive spectral mass below a specified positive threshold.
