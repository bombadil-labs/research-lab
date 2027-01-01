# Local derivative energy and retained chaos

December 10, 2026, 19:51 rotation. Root derivation in session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a` for the fixed R8 Barker model.
The validated implementation and numerical bounds are recorded separately
in [RESULTS.md](RESULTS.md). This is contributor preparation awaiting lab
assessment.

Use the exact local diagonal coordinates of
[barker-cubic-coefficients.md](barker-cubic-coefficients.md) and the
[source excerpt](../sources/R8-excerpt.md). The local summand has the form

    h_n = r(t)(a eta + i b dot zeta),
    t = sum_i tau_i zeta_i^2,

where eta and the four zeta coordinates are independent standard real Gaussians, a^2=1/6, and b=-sqrt(2) H_n^T l_n. The sign chosen for eta is immaterial. G_n has orthonormal rows, so the gradient energy in these five coordinates is the full Gaussian gradient energy of h_n.

Let M0=E r, Mi=E[r zeta_i^2], Mij=E[r zeta_i^2 zeta_j^2]. The squared norms of the degree-one and degree-three chaos projections are exactly

    E1 = a^2 M0^2 + sum_i b_i^2 Mi^2,
    E3 = sum_i b_i^2 [ (Mii-3Mi)^2/6
                       + sum_(j!=i) (Mij-Mi)^2/2 ]
         + a^2 sum_i (Mi-M0)^2/2.

Indeed the nonzero linear coefficients are a M0 and i b_i Mi. The potentially nonzero cubic coefficients are i b_i(Mii-3Mi)/sqrt(6) on He3(zeta_i), i b_i(Mij-Mi)/sqrt(2) on zeta_i He2(zeta_j), and a(Mi-M0)/sqrt(2) on eta He2(zeta_i). These are 20 cubic directions. The other 15 cubic directions in five variables vanish by independent coordinate parity. Thus the retained derivative energy is E1+3E3, not just the energy of the resonant subspace.

Direct differentiation gives

    S_n = E[4(r')^2 |diag(tau)zeta|^2
                     (a^2+(b dot zeta)^2)
             +4rr'(b dot zeta)(b dot diag(tau)zeta)
             +r^2(|b|^2+a^2)].

Gaussian integration by parts yields

    4 tau_i E[zeta_i^2 rr'] = E[(zeta_i^2-1)r^2].

The boundary terms vanish because r and r' are bounded. Taking the coordinate-even part of the preceding integrand therefore gives the positive formula

    S_n = a^2 E[r^2] + sum_i b_i^2 E[zeta_i^2 r^2]
          +4 sum_j tau_j^2 [a^2 E[zeta_j^2 (r')^2]
                       +sum_i b_i^2 E[zeta_i^2 zeta_j^2 (r')^2]].

Only five r^2 moments and fourteen (r')^2 moments are needed. No mixed rr' integration remains. The exact rate's rational partial fractions reduce both scalar functions to logistic powers up to four, so the validated one-dimensional engine can also evaluate them with charged coefficients.

For the public posterior bound at degree three, the residual uses S_n-E1-3E3 and L_3=5:

    ||g-g_3||^2 <= (4/5) sum_n (S_n-E1_n-3E3_n).

Use a certified upper bound for S_n and lower bounds for E1,E3. Interval inconsistency is a failed check, not permission to clip a negative residual to zero. The alpha/29-coefficient errors remain separate, and m3 still requires its own Dirichlet integral and energy-norm error. These formulas alone do not decide whether the degree-three truncation is accurate enough for a spectral-mass certificate.
