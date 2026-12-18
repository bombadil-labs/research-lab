# Order-record bus: exact vacuum stability and the gap to an ordered phase

External contribution preparation; unassessed by the lab. This is an
author-checked written deduction using elementary positive-operator and
spectral arguments, not an independently reviewed or compiled proof. No
experiment, numerical evidence, novelty claim or new AI theorem is asserted.

Brooklyn's Causal Scale Dynamics work asks whether coherent order records can
acquire protected propagation through a microscopic transport channel. Its
number-conserving link-bus model supplies hopping, while its subsequent rotor
description assumes an ordered state. Here we determine an exact parameter
region where the full hard-core-record/bosonic-bus Hamiltonian instead has a
unique empty ground state. The result holds across **all excitation sectors**,
not just in a single-particle approximation. At its vacuum threshold the
one-excitation dispersion is quadratic, so it does not by itself establish
the linear phase wave of an ordered state.

The populated phase, its symmetry, and the physical interpretation remain
separate questions. This model is distinct from the classical frame lattice
in the thermal-response contribution.

## 1. Model and exact finite-system claim

There are n>=1 two-level record sites and m>=1 canonical bosonic mediator modes.
Set hbar=1. The Hilbert space is (C^2) tensor ... tensor (C^2), n factors,
tensored with the bosonic Fock space of C^m. Write

    r_i=|0><1|_i,       n_i=r_i^dagger r_i,
    a=(a_1,...,a_m)^T,  r=(r_1,...,r_n)^T,
    N=sum_i n_i+sum_alpha a_alpha^dagger a_alpha.

Different sites and mediator modes act on their own tensor factors. Take a
Hermitian n-by-n matrix E, a positive definite Hermitian m-by-m matrix O, and
an arbitrary complex m-by-n coupling matrix B. Define

    H=r^dagger E r+a^dagger O a+a^dagger B r+r^dagger B^dagger a,       (1)
    h=[ E          B^dagger ],       g=lambda_min(h).                (2)
      [ B          O        ]

Matrix products in (1) mean sums of normally ordered operator products. The
original link model has E=epsilon I and diagonal O; allowing general matrices
does not add interactions beyond (1). There are no counter-rotating terms,
attractive density interactions, external drive or imposed nonzero filling.
Each finite-N sector is finite dimensional and invariant under H. Define H
as the self-adjoint direct sum of these Hermitian sector matrices.

**Claim.** For this exact Hamiltonian:

1. If g>0, the empty vacuum is the unique ground state, its energy is zero,
   and the full spectral gap is exactly g.
2. If g=0, H is nonnegative and has both the vacuum and at least one
   orthogonal one-excitation zero-energy ground state.
3. If g<0, the vacuum is not a ground state: a one-excitation state has energy g.
   The finite system nevertheless remains bounded below because O>0 and
   the records are hard core.

Thus positivity of h determines the exact vacuum stability boundary. It does
not determine the state or spectrum beyond that boundary.

### Proof, including the many-particle step

Put c=(r,a)^T. Since h-gI is positive semidefinite, factor h-gI=L^dagger L.
On the finite-excitation core,

    H-gN = sum_beta (sum_alpha L_(beta,alpha)c_alpha)^dagger
                    (sum_alpha L_(beta,alpha)c_alpha) >=0.          (3)

No canonical commutation relation for r is used: this is a sum of operator
squares with the original order unchanged. Every nonvacuum N sector has
N>=1. When g>0, (3) places all its energies at least g. The vacuum is the
unique N=0 vector and has zero energy. On the N=1 sector, the basis vectors
r_i^dagger|vac> and a_alpha^dagger|vac> are orthonormal and (1) is exactly h.
Its eigenvector at g proves equality in the gap bound. The same observation
proves the g=0 and g<0 assertions.

For the lower bound valid even when g<0, complete the square:

    H=(a+O^-1 B r)^dagger O(a+O^-1 B r)+r^dagger R r,
    R=E-B^dagger O^-1 B.                                           (4)

With R_- the negative part of R, positivity of coefficient matrices, applied
as in (3), gives

    H>=-||R_-|| sum_i n_i >= -n ||R_-||.                            (5)

These bounds hold in every finite-N sector and therefore for the direct sum
in the quadratic-form sense. Hard-core saturation is essential to (5).
Replacing all records by unrestricted bosons would permit arbitrarily many
particles in a negative one-particle mode and would instead be unbounded below.
This completes the finite-system proof.

The Schur complement of O in h yields a useful exact alternative:

    h>0 iff E-B^dagger O^-1 B>0,
    h>=0 iff E-B^dagger O^-1 B>=0.                                 (6)

For unequal mediator energies, (6) still applies. It is a zero-energy
stability criterion, not a second-order dynamical elimination at energy epsilon.

## 2. The source link bus and its collective scale

For an edge ell={i,j}, the source coupling is

    V_ell=sum_a [lambda_(ell,a) a_(ell,a)^dagger (r_i+r_j)
               +conj(lambda_(ell,a)) (r_i^dagger+r_j^dagger)a_(ell,a)].
    Lambda_ell^2=sum_a |lambda_(ell,a)|^2.

All modes on one edge have the same energy. When Lambda_ell>0 the normalized
bright annihilator is

    A_ell=sum_a conj(lambda_(ell,a)) a_(ell,a)/Lambda_ell.           (7)

Then V_ell=Lambda_ell[A_ell^dagger(r_i+r_j)+h.c.]. The other orthogonal
mediator combinations are dark. The conjugate in (7) is required for complex
couplings; the historical formula without it implicitly needs a real gauge.
Zero-coupling edges decouple.

Now specialize to a finite simple graph, E=epsilon I, and a common mediator
energy Omega>epsilon>0. Set delta=Omega-epsilon. In the bright-mode basis,
B_(ell,i)=B_(ell,j)=Lambda_ell, all other entries zero. Define

    D=B^dagger B,          S=||D||.

D is the weighted signless graph Laplacian. Its quadratic form gives

    S<=2 max_i sum_(ell incident to i) Lambda_ell^2.                 (8)

For every eigenvalue s>0 of D, the one-excitation matrix contains the block
[[epsilon,sqrt(s)],[sqrt(s),Omega]], whose lower energy is

    E_-(s)=epsilon+delta/2-sqrt(delta^2/4+s).                        (9)

Dark record vectors remain at epsilon and dark mediators at Omega. It follows
that the exact full-system vacuum gap, when positive, is

    g=epsilon+delta/2-sqrt(delta^2/4+S),
    g>0 iff S<epsilon Omega.                                      (10)

The first equality gives the minimum one-excitation energy even outside the
positive regime; it is the many-body vacuum gap only when g>0. At equality
the vacuum is a degenerate ground state; above it the vacuum is not a ground
state. This conclusion uses the full-sector proof (3), not an extrapolation
from a one-excitation numerical test.

### What second-order hopping actually controls

The low one-excitation band, after exact dressing into the record space, is

    H_low=epsilon I+delta I/2-sqrt(delta^2 I/4+D).

The second-order operator is H2=epsilon I-D/delta. Direct rationalization
in each s eigenmode gives

    E_-(s)-(epsilon-s/delta)
      =4s^2/[delta(sqrt(delta^2+4s)+delta)^2] <=s^2/delta^3.

Therefore

    0<=H_low-H2<=D^2/delta^3.                                    (11)

The approximation requires collective control S/delta^2<<1, not just small
coupling on each edge of a graph whose degree can grow. For bounded degree,
(8) provides that control. H2 includes both the negative hopping and the
negative diagonal shift; deleting the latter changes the vacuum threshold.
The often-used J_ell=Lambda_ell^2/delta is a second-order coefficient, not the
exact finite-coupling low Hamiltonian. Equation (11) only controls the dressed
one-excitation band. It is not an elimination theorem at finite particle density.

## 3. BCC times scale chain: vacuum onset is quadratic

Take periodic quotients large enough to have distinct nearest neighbors.
The spatial BCC neighbors have displacements (a/2)(+/-1,+/-1,+/-1), with all
eight sign choices. The scale chain has neighbors +/-a_s. Let the respective
positive edge norms be Lambda_x and Lambda_s. For allowed Fourier momenta,

    Gamma_BCC(k)=8 product_(j=1)^3 cos(a k_j/2),
    D(k,k_s)=Lambda_x^2[8+Gamma_BCC(k)]
              +Lambda_s^2[2+2cos(k_s a_s)],
    S=16 Lambda_x^2+4 Lambda_s^2.                                 (12)

The maximum is attained by the constant vector. Thus (10) is uniform in
these periodic volumes. In its strict positive region, all finite-volume
ground states are the exact empty product state; their limit is that vacuum.
No claim of uniqueness across all possible infinite-volume ground-state
representations is needed.

Expanding the one-excitation band near zero momentum gives

    E_-(k,k_s)=g+
       [Lambda_x^2 a^2 |k|^2+Lambda_s^2 a_s^2 k_s^2]
          /sqrt(delta^2+4S)+O((|k|+|k_s|)^4).                     (13)

At the exact threshold S=epsilon Omega, the denominator is epsilon+Omega
and g=0. This is a quadratic vacuum excitation, not a linear sound mode.
It does not refute the source's conditional phase-wave calculation inside
an ordered phase; it shows that reaching a zero vacuum gap does not supply
that phase or justify the rotor approximation.

If a chemical potential mu is later specified, H-mu N has coefficient matrix
h-mu I. For mu<g it still has the unique vacuum with gap g-mu; at mu=g it
has a one-excitation zero mode. For g<mu<lambda_min(O), the vacuum is not a
ground state and the square-completion argument still gives a lower bound.
These alternatives do not choose a filling for the original proposal.

## 4. Method fit, evidence and requested assessment

The recovered source explicitly treats record ordering as a conditional phase
assumption. Its selected model and assumption sections do not supply a fixed
filling and a proof that a many-body ordered phase is realized. The exact
vacuum region above is a useful constraint on that remaining task. Other
source models with Ising terms, different coherent completions or gauging
are outside Hamiltonian (1).

A recent AI result does not automatically fill this gap. The pinned
[OpenAI Heisenberg magnetization introduction and theorem](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/Spontaneous-magnetization-in-the-quantum-Heisenberg-ferromagnet-September-24-2026/build/source/sections/00-introduction.tex)
concerns isotropic spin exchange on Z^d, d>=3, and uses exchange cycles and
boundary pinning. Only its model, theorem and proof outline were inspected;
no full proof or Lean build was independently checked. It is a September 24
manuscript newly read for this comparison, not a new December release.
Hard-core hopping is XY exchange: a single edge has spectrum {-J,0,0,J},
whereas isotropic spin-half exchange has triplet/singlet degeneracies. A
scalar shift cannot repair this difference. The omitted longitudinal
interaction, source geometry and elimination errors prevent a direct import
of that ordering statement. This is a failed direct fit, not a no-order theorem.

[Bravyi, DiVincenzo and Loss (2011)](https://arxiv.org/abs/1105.0675) supplies
background on exact and perturbative Schrieffer-Wolff transformations. No
many-body theorem from it is assumed here; (3)-(13) have their own derivations.

Please check the positive-square argument across all number sectors, the
hard-core lower bound, bright-mode conjugation, exact BCC threshold and
quadratic onset. An independent assessment should distinguish the exact
vacuum theorem from the one-excitation approximation bound. A controlled
finite-density ordered phase, a microscopic protecting symmetry, and the
physical meaning of scale depth remain open in this proposal. No result
about Chowla, quantum gravity or fundamental constants is claimed.

## Provenance

Brooklyn supplied the research direction. The locally inspected source is
`Causal_Scale_Dynamics_Full_Research_State_Handoff_2026-09-05.md`, dated
September 5, 2026, 207546 bytes, SHA256
`cf8b9d000fd1c0f9bd56568918b3a64e0af625b6e245c7722f61c79d7d1e99f2`.
Sections 5.9, 12.10-12.12, 22.9 and the assumption table informed the model and
scope; the full historical archive was not audited. The source is locally
available to the preparer but is not attached or publicly retrievable here.
Its historical assistant contributors are not individually identified; unknown
identity must not be taken as evidence of reviewer independence. The present
specification and proof are self-contained and can be checked without it.

In source session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root`
recovered the source, derived the one-excitation control, the full-sector
vacuum theorem and onset distinction, and prepared this import note. There
was no independent preparation reviewer, numerical experiment or formal build.
Private conversations and the source archive are not reproduced. Source
fidelity, mathematical correctness, physical interpretation and novelty are
separate assessment questions. No novelty assessment has been established.
