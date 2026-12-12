# Exact frame elimination for the R8 Barker resonant operator

Written contributor deduction, December 10, 2026; awaiting lab assessment.
The [source excerpt](sources/R8-excerpt.md) and [manifest](SOURCE_MANIFEST.json)
preserve the October 8 R8 model, original hash and attribution. Brooklyn Rose
Ludlow supplied the research agenda and archive. Root derived this reduction
and its exact counter in session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a.
This is preparation, not independent lab assessment. No continuous moment has
been numerically certified.

## Finite weights

Label D4 by 0,...,7 so identity is 0 and negation is a xor 4. This is a
labeling of the actual eight group elements; only equality and negation enter
the frame energy and the permitted involution. For a frame state O define

    e(O)=sum_(four interior edges ij) 1_(O_i != O_j)
          +2 sum_(four sites i) 1_(O_i != 0),
    d_n(O)=e(T_n O)-e(O),  x=exp(-beta J).

Then H_P=J e, and d_n is the number of its four neighbors equal to O_n minus
the number equal to -O_n, counting the two pinned neighbors separately.
Thus -4<=d_n<=4. Site symmetry gives one table

    N_(d,e)=#{O:d_n(O)=d, e(O)=e},
    P_d(x)=sum_e N_(d,e) x^e,   Z(x)=sum_d P_d(x).

Exact enumeration of all 4096 states gives

    Z=1+28x^4+28x^6+168x^7+133x^8+336x^9
        +1260x^10+840x^11+1302x^12,
    P_4=1+7x^4,
    P_3=12x^4+12x^6+72x^7,
    P_2=2x^4+2x^6+12x^7+54x^8+60x^9+222x^10,
    P_1=12x^6+24x^8+156x^9+180x^10+300x^11,
    P_0=6x^4+60x^7+46x^8+72x^9+576x^10+300x^11+780x^12,
    P_(-d)=x^d P_d, d=1,2,3,4.                    (1)

The identity follows without approximation from the involution O -> T_n O:
N_(-d,e+d)=N_(d,e). The checker verifies each coefficient, all four site
tables, the direct and neighbor-count energy differences, and a separately
organized conditioned-neighbor enumeration. Z(1)=4096. These are exact
integer identities; x remains an arbitrary positive real parameter.

## Continuous generator after eliminating the frames

At fixed compensated continuous coordinates y=(Q,P), put

    t_n(y)=2 beta s_n dot Dpsi_n,
    r_x(t)=kappa_B/Z(x) sum_(d=-4..4) P_d(x)/(1+x^(-d) exp(t)). (2)

This is exactly the Gibbs frame average of the original Barker rate.
In particular it is strictly positive and at most kappa_B. Formula (1) gives

    r_x(-t)=exp(t) r_x(t).                          (3)

Indeed substitute d -> -d and P_(-d)=x^d P_d; the equality holds for
negative as well as positive d. If R_n flips s_n,rho_n, the continuous Gibbs
law changes density by exp(-t_n), and t_n(R_n y)=-t_n(y). Thus (3) is
precisely continuous detailed balance.

Let J_0 embed continuous functions as frame-independent functions and let
J_0* be the Gibbs frame average. The compressed operator is

    Kbar=J_0* K J_0,
    (Kbar h)(y)=sum_n r_x(t_n(y))[h(R_n y)-h(y)].     (4)

It is a bounded self-adjoint nonpositive operator in the original continuous
Gaussian L2 space, with norm at most K0=8kappa_B. This also follows directly
from compression of the original K. Individual unweighted flip pullbacks
need not be bounded there; (4) is interpreted through the bounded reversible
operator or its Dirichlet form, not that false assumption.

Write E_T for the exact seven-torus character projection in
[RESONANT-PROJECTION.md](RESONANT-PROJECTION.md). On its frame-independent range,

    C=-E_T Kbar E_T.                                (5)

Consequently frames need never be carried as explicit variables in any
power of this resonant operator. This elimination applies to C; it is not
a claim that the original finite-strength full generator closes on continuous
observables or that frame configurations can be discarded from that dynamics.

For the normalized original linear f, its flip increment is

    ell_n=Delta_n f=-sqrt(2 beta) v_(s,n) dot (rho_n+i omega s_n).

Thus set h=Kbar f=sum_n r_x(t_n) ell_n and g=E_T h. Then

    alpha=-<f,h>,  m2=||g||^2,
    m3=-<g,Kbar g>
      =(1/2)sum_n E_G[r_x(t_n)|g(R_n y)-g(y)|^2].   (6)

Here E_G is the full original continuous Gaussian law, not a selected-mode
truncation. These follow from Cf=-g, self-adjointness, and E_T g=g. They
retain all same-frequency relative phases in the degenerate normal modes.

## Error accounting and scope

For any explicitly constructed approximation h_tilde with
||h-h_tilde||_2<=eta, define g_tilde=E_T h_tilde. Orthogonal projection gives
||g-g_tilde||_2<=eta. Since ||g||<=K0,

    |m2-||g_tilde||^2| <= 2K0 eta+eta^2,
    |m3+<g_tilde,Kbar g_tilde>| <= K0(2K0 eta+eta^2). (7)

Computing the approximation's integrals has its own error; (7) does not pay
unverified quadrature error. The rate reduction replaces the finite 4096-state
sum by nine scalar terms, independent of the continuous input. It is an exact
representation reduction, not a measured runtime speedup. No useful eta,
continuous moment enclosure, mass below alpha/2, or support at arbitrarily
small damping has been certified here.

The next calculation must either certify a useful Gaussian approximation to
h and the projected integrals, or preserve a precise obstruction. Repeated
quadrature orders alone do not certify their errors. Source beta=1,J=5 and
kappa_B=.7 remain the initial numerical target; (1)-(7) themselves hold for
beta>0, finite J and kappa_B>0.

Run `python checks/check_frame_marginal.py` without `-O` from this directory.
The [saved output](checks/frame-marginal-output.json) records the exact counts;
the [checker](checks/check_frame_marginal.py) verifies only the finite frame
identities. The continuous compression and moment formulas are written
arguments. The original model's individual sentence authors are not identified
by its metadata; no additional authorship is inferred. No novelty claim is
made for finite marginalization, detailed balance or orthogonal compression.
