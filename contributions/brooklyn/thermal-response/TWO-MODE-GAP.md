# A gap for the leading quadratic current

For the exact [baseline Hamiltonian](README.md) at its source parameter point,
the leading quadratic current evolved by the harmonic Hamiltonian about `E=I`
has no frequency near the lower scalar mode for all sufficiently small external
momenta, uniformly in lattice size. Its quadratic harmonic equation has a
uniformly bounded inverse. This is a written deduction, not a justified
low-temperature expansion of the full coupled Gibbs dynamics or a no-damping
theorem. The nonlinear near-real-frequency problem remains open.

## Current and harmonic bands

Write `E=I+F`, `d=Dpsi`. The mixed potential expands exactly as

    |Ed|^2/2-r dot Ed=|d|^2/2-r dot d+d dot Fd-r dot Fd+|Fd|^2/2.

The scalar equation is

    psi_ddot=-(1+A_lat)psi-D*[d-r+J2+J3],
    J2=(F+F^T)d-F^T r,       J3=F^T Fd.                    (1)

The vector equation has quadratic force `Fd`. Pure-frame cubic terms do not
enter (1) directly, but matter to later dynamics. Since `D*` has symbol
`-i s(k)^T`, the quadratic scalar force is `i s(k)^T J2,k`: it vanishes
identically at external k=0. We study the current before that gradient and
continue to small nonzero k. With normalized Fourier coordinates,

    J2,k=N^(-1/2) sum_p [(F_p+F_p^T)i s(k-p)psi_(k-p)
                         -F_p^T r_(k-p)].                 (2)

Let H2 be the quadratic Taylor Hamiltonian at `psi=r=0,E=I`, retaining all
unit quadratic momenta. Write `ell(p)=4 sum_i sin^2(p_i/2)` and
`u(p)=sum_i sin^2(p_i)`, so `0<=ell<=8`, `0<=u<=2`.
For `F=[[x,y],[z,w]]`, `V2=8(x^2+w^2)+3(y+z)^2+(y^2+z^2)`.
The four frame frequencies are therefore

    Omega_M(p)=sqrt(ell(p)+M),       M in {2,14,16,16}.      (3)

The squared masses 2 and 14 belong to antisymmetric and symmetric
off-diagonal frames; x and w have squared mass 16. The scalar/vector matrix
is `B(p)=ell I_3+[[1+u,i s^T],[-i s,4 I_2]]`, with frequencies

    omega_t=sqrt(ell+4),    omega_±=sqrt(ell+alpha_±(u)),
    alpha_±(u)=(5+u ± sqrt((u-1)^2+8))/2.                 (4)

At u=0 the vector frequencies coincide; (4) still applies without a singular
longitudinal eigenvector. Differentiation gives `1/3<=alpha_±'<=2/3`, hence

    1<=alpha_-<=2,       4<=alpha_+<=5,
    sqrt(ell+1)<=omega_b<=sqrt(ell+5),   b in {-,t,+}.      (5)

These bounds cover the whole Brillouin torus, not a momentum grid.

## Uniform two-mode exclusion

At total momentum zero the harmonic product frequencies in (2) are
`nu=±Omega_M(p)±omega_b(-p)`. All bands are even. Every positive sum is at
least `sqrt(2)+1`. For low-frame differences, (5) gives

    |Omega_2-omega_b| <= sqrt(5)-sqrt(2) < 1.              (6)

The two directions are bounded by `sqrt(ell+5)-sqrt(ell+2)` and
`sqrt(ell+2)-sqrt(ell+1)`. Both decrease with ell, and the first has the
larger bound at zero. For M=14 or 16,

    Omega_M-omega_b >= sqrt(ell+14)-sqrt(ell+5)
                     >= sqrt(22)-sqrt(13) > 1.            (7)

Set

    delta=min{1-sqrt(5)+sqrt(2), sqrt(22)-sqrt(13)-1}>0.    (8)

Positivity follows from `sqrt(5)<1+sqrt(2)` and
`sqrt(22)>1+sqrt(13)`. The sum bound and (6)-(7) give `||nu|-1|>=delta`.
Vanishing coefficients only remove frequencies. The current is not
identically zero: antisymmetric `F=[[0,a],[-a,0]]` gives `J2=Fr`;
internal momentum along the first axis and transverse `r=(0,r2)` yield
first component `a r2`. A diagonal frame also couples through
`J2,1=2x D1 psi-x r1`. Band availability alone does not prove spectral weight.

Use torus distance and the representative of k nearest zero.
Since `|grad ell|<=2 sqrt(2)`, `|grad u|<=sqrt(2)` and every frequency in
(4) is at least one, all scalar/vector branches are Lipschitz with
`C=4 sqrt(2)/3`. Replacing `omega_b(-p)` by `omega_b(k-p)` changes a signed
sum by at most `C|k|`; also `|omega_-(k)-1|<=C|k|`. Thus

    ||nu|-omega_-(k)| >= delta-2C|k| >= delta/2
    for |k|<=delta/(4C).                                  (9)

This holds for all available finite-torus momenta and the continuous Bloch
family, with constants independent of L.

## A bounded harmonic inverse

Fix T>0 and the Gaussian law proportional to `exp(-H2/T)`, distinct from the
full coupled Gibbs law. The finite-dimensional space of bilinear polynomials
with one frame coordinate/momentum and one scalar/vector coordinate/momentum,
at total momentum k, is invariant under its Koopman generator L0. On its
complexification `A0=iL0` is self-adjoint, with only the signed frequencies
above. Equation (9) and `omega_->=1` imply

    |nu^2-omega_-(k)^2|
      =||nu|-omega_-(k)| (|nu|+omega_-(k)) >= delta/2.

Within this space each current component has a unique solution to

    (L0^2+omega_-(k)^2)Y_k=J2,k,
    ||Y_k||_(L2(H2,T)) <= (2/delta)||J2,k||_(L2(H2,T)).    (10)

The projected quadratic scalar/vector force obeys the same conclusion:
both J2 and Fd lie in this bilinear space. This bounds an inverse operator,
not a nonlinear perturbation series or its remainder.

## Remaining obligation and provenance

The first quadratic-current harmonic denominator is controlled. The full
flow includes J3, nonlinear frame dynamics and repeated interactions; their
frequency shifts and higher-order resonances are not excluded. The full
periodic Gibbs law also does not select E=I. No canonical nonlinear normal
form, uniform long-time approximation or interacting spectral gap is proved.

Next derive the effective cubic force after eliminating the quadratic
forcing, separating frequency-renormalization terms from genuine multi-mode
resonances. A finite-temperature pole still needs a selected state and
uniform nonlinear remainder control near the real axis.

The [four-wave follow-up](FOUR-WAVE-RESONANCE.md) supplies one such actual
resonant coefficient after the quadratic correction. Its nonzero value
prevents extending this inverse to eliminate every cubic term; the thermal
remainder and pole obligations remain open.

The Hamiltonian and prepared Hessian come from R3 sections4.2-4.6, with exact
file hash and historical attribution in the [README](README.md#provenance-and-requested-review).
The bands reproduce that source; the current expansion, exclusion, small-k
extension and bounded inverse are the present deduction.

Brooklyn supplied the agenda and source. In session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root/derivative_audit` and
`/root/codec_design_review` derived and cross-checked the current and bands;
`/root` developed the small-k extension and inverse consequence and prepared
this note. These are same-session preparation contributors, not independent
lab reviewers. No recent AI theorem is used or novelty asserted.

Please check (1)-(10), especially the polynomial-space restriction and the
harmonic/full-thermal distinction. No code or empirical outputs are needed
to check this written claim.
