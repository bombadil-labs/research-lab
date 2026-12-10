# Exact resonant projection for the original R8 Barker model

Written contributor deduction, December 10, 2026; import proposal awaiting lab assessment. This supplement specifies the exact resonant projection for the original four-site model. Its finite checker uses rational arithmetic only; the frequency-independence and Hilbert-space arguments are written proofs, not numerical quadrature, CAS output or a compiled formal proof.

## Original model and finite checker

Source: the October 8, 2026 manuscript *Round 8 — Resonant response and the final mechanism synthesis*, original filename `35_R8_RESONANT_RESPONSE_AND_FINAL_MECHANISM_SYNTHESIS.md`, SHA-256 `187bf08f7c020218af219f2006a8042cd8c58ef4c8c6c6fcba725ed2988c2482`. The [preserved excerpt](sources/R8-excerpt.md) and [source manifest](SOURCE_MANIFEST.json) identify the exact model and observable. This supplements the [zero-atom proof](README.md) without repeating that separate argument.

The construction uses source section 3.2, lines 128–187, and the actual normalized observable in section 3.3, lines 207–226, both preserved in the linked excerpt.

Use site order `(0,0),(1,0),(0,1),(1,1)`. The scalar Dirichlet Laplacian L has diagonal 4 and entries -1 on the four square edges. The eight gradient coordinates are site-major, with x then y component, and

    (D psi)_(n,i)=(psi_(n+e_i)-psi_(n-e_i))/2,

with missing neighbors zero. The original twelve-dimensional stiffness matrix is

    B = [[I+L+D^T D, -D^T],[-D,4I]].

[checks/check_resonant_projection.py](checks/check_resonant_projection.py) constructs these matrices from the coordinates, checks the gradient, Walsh and invariant-block identities below, and separately evaluates the characteristic polynomial at 13 distinct rational arguments. Since both characteristic expressions are monic of degree 12, those exact evaluations certify their polynomial equality.

From this contribution directory run `python checks/check_resonant_projection.py` without `-O`. The [saved output](checks/resonant-projection-output.json) records the executed exact checks: 13 characteristic-polynomial evaluations and all block/gradient assertions passed. No added dependency or floating-point eigensolver is used. Those finite identities do not by themselves prove the frequency-independence or infinite-dimensional projection statements below.

## Exact eigenspaces and frequencies

Write the site characters as

    u_ab(x,y)=(-1)^(a x+b y)/2,  a,b in {0,1}.

These form an orthonormal basis. Directly,

    L u_ab=ell_ab u_ab,
    ell_ab=4-(-1)^a-(-1)^b in {2,4,4,6},
    D^T D=I_4/2.

The last identity follows because each row of D contains one entry of magnitude 1/2, and each column occurs in exactly two rows. For any unit Laplacian eigenvector u with eigenvalue ell, the orthonormal vectors `(u,0)` and `(0,sqrt(2)Du)` span an invariant B-subspace. The block is

    [[ell+3/2, -1/sqrt(2)],[-1/sqrt(2),4]].           (1)

The orthogonal complement is `{0} direct-sum ker(D^T)`, dimension four, on which B=4I. One explicit orthonormal basis of that complement is `(0,sqrt(2) J D u_ab)`, where J rotates each local two-vector `(s_x,s_y)` to `(s_y,-s_x)`. Indeed the two directional difference operators commute, so `D^T J D=0`, and J preserves the gradient Gram matrix.

The complete characteristic factorization is

    det(tI-B)=(t-4)^4 (t-3)(t-9/2)
      * (t^2-19t/2+43/2)^2
      * (t^2-23t/2+59/2).                           (2)

Consequently the seven distinct harmonic frequencies and their multiplicities are:

| Group | Squared frequency | Frequency | Multiplicity |
| --- | --- | --- | --- |
| 0 | 3 | sqrt(3) | 1 |
| 1 | 9/2 | 3/sqrt(2) | 1 |
| 2 | (19-sqrt(17))/4 | sqrt(19-sqrt(17))/2 | 2 |
| 3 | (19+sqrt(17))/4 | sqrt(19+sqrt(17))/2 | 2 |
| 4 | (23-sqrt(57))/4 | sqrt(23-sqrt(57))/2 | 1 |
| 5 | (23+sqrt(57))/4 | sqrt(23+sqrt(57))/2 | 1 |
| 6 | 4 | 2 | 4 |

For each root lambda of block (1), a corresponding eigenvector is

    v_(ell,lambda,u) = (u, Du/(4-lambda))
      / sqrt(1+1/[2(4-lambda)^2]).                  (3)

None of these block roots equals 4. Taking u=u_00 and reversing the sign at lambda=3 gives precisely the source's normalized v in (B8.13): its scalar components are `-1/sqrt(6)` and its vector components are `(-1,-1,1,-1,-1,1,1,1)/sqrt(24)`. Thus the selected normal coordinate is the original force mode, not a substituted oscillator.

## All rational frequency relations

**Claim.** The seven distinct frequencies in the table are linearly independent over Q. Hence the only integer relations among the full twelve-mode frequency list come from cancellations within equal-frequency groups.

Here is an elementary squareclass proof. Let

    F=Q(sqrt(17),sqrt(57)),
    a_+=(19+sqrt(17))/4,  a_-=(19-sqrt(17))/4,
    b_+=(23+sqrt(57))/4,  b_-=(23-sqrt(57))/4.

Then `a_+ a_-=43/2` and `b_+ b_-=59/2`. The six radical squareclasses for the six irrational frequencies are therefore independent exactly when the classes

    2, 3, a_+, 43, b_+, 59                          (4)

are independent in `F*/F*^2`. The change from the original radicands to (4) is invertible over F2: replace a_- by the product a_- a_+ times the existing class 2, and similarly for b_-.

Suppose a product of the six classes (4), each with exponent 0 or 1, is a square in F. Inspect prime-ideal valuations above 43. This prime is unramified in F. It splits in `Q(sqrt(17))`, since `19^2=17 mod 43`. At one of the two primes the valuation of a_+ is 1; at the other it is 0. This follows also from `Norm_(Q(sqrt17)/Q)(a_+)=43/2` and the fact that the conjugate numerator is nonzero modulo 43. These valuations remain 1 and 0 in F, since the further extension is unramified at 43. The classes 2,3,b_+,59 have valuation zero there. At the second type of prime, the exponent of 43 must be even; at the first type, the exponent of a_+ must then also be even. Both vanish.

Repeat above 59: it is unramified in F and splits in `Q(sqrt(57))`, since `23^2=57 mod 59`. The norm of b_+ is 59/2, so the same two-valuation argument kills the exponents of 59 and b_+. No other surviving class contributes there.

The remaining assertion would say one of 2,3,6 is a square in F. But the only quadratic subfields of the biquadratic F are `Q(sqrt17)`, `Q(sqrt57)`, and `Q(sqrt969)`; none equals `Q(sqrt2)`, `Q(sqrt3)`, or `Q(sqrt6)`. Thus all six exponents vanish, proving independence.

The invertible F2 change of generators transfers this squareclass independence back to the ORIGINAL six frequency radicands

    3, 9/2, a_-, a_+, b_-, b_+.

Here [9/2]=[2]; replacing [a_-] by [2 a_- a_+]=[43] and [b_-] by [2 b_- b_+]=[59] is invertible because [2], [a_+] and [b_+] are retained. Adjoin the square roots of these ORIGINAL six radicands to F. Their independent squareclasses give a multiquadratic extension with the full sign-change group `(Z/2)^6` acting independently on these original roots. They are exactly the six irrational frequencies in the table.

In any linear relation over F between 1 and these original roots, change the sign of exactly one original root and subtract. Its coefficient is zero; repeat for each root. The remaining coefficient of 1 is then zero. The seventh frequency is the nonzero rational number 2, so the seven frequencies are Q-linearly independent. This argument does not assert that the original frequency roots are rational multiples of roots of the alternative generators (4).

In particular, if k_j are the Fourier charges of the twelve individual complex modes, then

    sum_j k_j omega_j = sqrt(3)

if and only if the total charge in group 0 is 1 and the total charge in each other frequency group is 0. Degenerate groups need not have zero charge in every individual coordinate: for example a product of one mode and the conjugate of another mode at the same frequency has total charge zero and must remain.

## Exact seven-torus projection, including frames

Choose the orthonormal real normal coordinates from (3) and the transverse basis. For each mode j put

    z_j=sqrt(beta/2) (omega_j q_j-i p_j).

Under harmonic Hamiltonian evolution, `z_j(t)=exp(i omega_j t) z_j(0)`. Each z_j is an independent standard circular complex Gaussian under the original continuous Gibbs factor. The source's f equals `i z_0` with the sign choice matching (B8.13).

Let `R_phi`, phi in `[0,2pi)^7`, multiply every z_j in frequency group g by `exp(i phi_g)`. This acts on real phase space by the corresponding oscillator rotations. The compact torus action preserves the actual Gaussian Gibbs law. For h in the original Gibbs L2 space, define its stationary frame average at fixed compensated continuous coordinates:

    (P_frame h)(Q,P)
       =sum_(O in D4^4) mu_P(O) h(O,Q,P),
    mu_P(O)=Z_P^-1 exp[-beta H_P(O)].

This is a weighted sum over all 8^4 frame configurations, including the source's pinned-boundary frame energy. It is **not** an unweighted frame average when J is nonzero. Holding Q,P fixed means holding `(psi,s,p,rho)` fixed: the compensated frame generator leaves these coordinates unchanged.

The exact orthogonal spectral projection onto `L0 h=i sqrt(3) h` is

    (E_omega h)(Q,P)
       = integral_[0,2pi)^7 exp(-i phi_0)
           (P_frame h)(R_phi(Q,P)) dphi/(2pi)^7.     (5)

The formula is an L2/Bochner torus integral; it does not require pointwise smoothness or a truncated polynomial expansion.

**Why (5) is the desired projection.** The source has `L0=A+Q_P`, where A is skew-adjoint harmonic flow, Q_P is a finite reversible irreducible frame generator, and the two commute. The real part of the eigenvalue equation for a purely imaginary eigenfunction forces the nonpositive Q_P Dirichlet form to vanish. Irreducibility therefore forces frame independence. On the continuous factor, Fourier decomposition under the compact seven-torus action diagonalizes A by total group charges. The independence proof above says that the unique group-charge vector with eigenfrequency sqrt(3) is `(1,0,0,0,0,0,0)`. The character integral (5) is exactly its orthogonal projection. Equivalently one can use the strong mean-ergodic limit, but (5) avoids any claim that a finite time average is exact.

The range is infinite dimensional: action functions, same-frequency relative phases, and all other zero-charge combinations survive. Averaging twelve independent oscillator angles would discard valid invariants in the multiplicity-two and multiplicity-four groups and would give the wrong projection.

For the next moment task, the exact identity is now

    C f=-E_omega Kf,
    m2=||E_omega Kf||^2.

Formula (5) specifies the operator needed there. It does not yet bound quadrature errors, justify a finite harmonic/action truncation, evaluate m2 or m3, or certify mass below alpha/2. For general h the weighted frame average is retained. For the resonant Barker operator, [FRAME-MARGINAL.md](FRAME-MARGINAL.md) eliminates the frame sum exactly in favor of nine rate terms. Continuous integration or a justified alternative is still required.

## Preparation and assessment boundary

Brooklyn Rose Ludlow supplied the source–kinetic research agenda and historical archive. The October manuscript supplies the model and observable; its header does not identify individual sentence authors, and no further authorship is inferred. Its complete weak-flip response theorem is a separate adopted source result, not certified by this supplement.

In session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, /root/continuation recovered the exact normal modes, derived the squareclass and projection argument, and wrote the original rational checker. /root and /root/derivative_audit checked the derivation; /root/codec_design_review clarified the return to the original radical generators, prepared this supplement, and reran the adopted checker. These are preparation contributors, not independent lab reviewers. No priority claim is made for oscillator diagonalization, multiquadratic character arguments or compact-group projection.

The lab is asked to assess the squareclass valuations and generator change, the preservation of equal-frequency relative phases, and the frame-weighted projection (5). This specifies the next moment calculation's operator but certifies no Barker moment, quadrature bound, observable mass below a positive threshold, or physical finite-strength response.
