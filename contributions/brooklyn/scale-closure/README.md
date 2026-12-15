# Periodic scale and finite-order twists: an affine compatibility bound

Written external contribution, December 15, 2026; unassessed by the lab.
Author-checked argument using the standard spectral theorem. No novelty,
independent review, numerical experiment or compiled formal proof is claimed.

Brooklyn's motivating question is whether constrained composition can make
logarithmic scale periodic, possibly with an exchange of structure and dynamics
after one period. The original idea was explicitly not a completed model.
This note checks one precise interpretation: the scale step acts on the same
states as physical translations, obeys exact affine covariance, and closes
after a finite-order internal twist. These additional hypotheses are the
present mathematical translation, not premises attributed to the original idea.

The result excludes that interpretation with nontrivial translations. In a
unitary representation it also gives a uniform operator-norm obstruction:
every positive power of the dilation stays distance two from the identity.
It does not exclude recurrent observables, RG cycles, state-specific recurrence
or a scale bundle with a different action on its fibers.

## 1. Exact affine covariance and algebraic closure

Let T(t), t in R, be a representation of the additive real group by invertible
operators on a common vector space. Let Q be invertible and q>1. Assume

    T(t+s)=T(t)T(s),   T(0)=I,
    Q T(t) Q^-1 = T(q t)                       for every t in R.    (1)

If Q^m=I for some positive integer m, iterating (1) gives
T(q^m t)=T(t). Therefore

    T((q^m-1)t)=I.

Since (q^m-1)R=R, every translation is trivial. More generally the same
conclusion holds if Q^m commutes with all translations, including a scalar
phase times I. No continuity, unitarity or faithfulness assumption is needed
for this elementary implication.

Thus a global identification Q=U with U^m=I cannot implement a nontrivial
exact dilation. For an involution exchanging two internal sectors, m=2.
This is distinct from the familiar Lie-algebra obstruction: for [D,P]=P,
the derived ideal is the translation line RP, so a Lie-algebra automorphism
cannot exchange P with D. A finite-order twist does not repair (1) merely by
being added to the notation.

If translations are only discrete, the conclusion changes. From
Q T(1) Q^-1=T(1)^q with integer q>1 and Q^m=I one gets
T(1)^(q^m-1)=I. Nontrivial finite cyclic translation images are possible.
The real-parameter hypothesis in the preceding conclusion is essential.

## 2. Uniform approximate closure: the unitary statement

**Proposition.** Let T(t) be a strongly continuous one-parameter unitary group
on a complex Hilbert space, not identically I. Let Q be unitary satisfying (1).
Then, for every positive integer m,

    ||Q^m-I|| = 2.                                                (2)

Consequently, for any unitary U on the same Hilbert space with U^m=I,

    ||Q-U|| >= 2/m.                                               (3)

The norms are operator norms over all unit vectors. Bound (3) is not asserted
optimal. It needs no commutation between Q and U.

**Proof.** Write T(t)=exp(i t P) with self-adjoint Stone generator P.
Uniqueness of the generator gives Q P Q^-1=qP, including its domain.
If E is the spectral measure of P, functional calculus yields

    Q E(B) Q^-1 = E(B/q)                                         (4)

for every Borel set B.

Since T is nontrivial, P is not zero. Replace P by -P if necessary so that
E((0,infinity)) is nonzero; (4) remains valid. The disjoint half-open intervals
[q^j,q^(j+1)), j in Z, partition (0,infinity), so some interval
B=[a,qa), a>0, has nonzero spectral projection. Choose a unit vector
v in its range.

For distinct integers j, the vectors

    v_j = Q^(jm) v

have spectral support in B/q^(jm), by (4). These intervals are pairwise
disjoint, hence the vectors are orthonormal. This includes boundary atoms
because the intervals are half-open. No differentiability or domain
membership of v is needed after passing to the spectral projections.

For N>=1 set

    w_N = N^(-1/2) sum_(j=0)^(N-1) (-1)^j v_j.

It has norm one, and Q^m shifts v_j to v_(j+1). The two end coefficients
have magnitude N^(-1/2), and the N-1 interior coefficients of
(Q^m-I)w_N have magnitude 2N^(-1/2). Therefore

    ||(Q^m-I)w_N||^2 = (2+4(N-1))/N = 4-2/N.

Letting N tend to infinity gives ||Q^m-I||>=2. The reverse inequality follows
from unitarity. Finally the telescoping identity

    Q^m-U^m = sum_(j=0)^(m-1) Q^(m-1-j)(Q-U)U^j

gives 2=||Q^m-I||<=m||Q-U||, proving (3). QED.

The witnesses use arbitrarily many separated momentum bands. Thus (2) is not
a lower bound on closure error for one prepared state, a fixed finite window,
a restricted observable or an experimentally accessible energy band.

## 3. What this changes for a twisted scale proposal

A boundary rule Psi(s+L)=U Psi(s), U^m=I, is not inconsistent on its own.
The obstruction appears only if the physical scale step Q is identified
with U on the whole same state space AND is required to obey (1).

For such an exact affine interpretation, replacing exact closure by a small
uniform operator-norm error is insufficient: Q^m remains at distance two.
A viable different interpretation must specify what is changed, for example
closure of selected observables, an effective coarse-grained state, or a
scale-dependent fiber action. None is constructed or ruled out here.
Neither CPT nor a rough three-decade recurrence supplies the missing action.

This does not address PR119's separate hard-core/bosonic vacuum theorem,
prove a chiral model, or supply a Chowla correlation estimate.

## 4. Fit to recent arithmetic methods and prior context

The new OpenAI manuscript
[Simultaneous adelic comparison and arithmetic tensor geometry](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/Simultaneous-adelic-comparison-and-arithmetic-tensor-geometry-December-14-2026/build/main.tex),
Sections I2-I3, describes finite-field probe profiles on a logarithmic-radius
circle with period log q. The construction uses residue labels over F_q,
Frobenius and a window-energy condition for descent through R/pR.
Its periodic-maximum identification concerns probe classes; it is not a
finite-order unitary dilation of a physical real-translation representation.
The definitions, statements and I3 proof were read; the full dependency chain
was not verified. This note's proposition does not adopt or require that
manuscript's theorem.

[Sornette's review](https://arxiv.org/html/cond-mat/9707012v2) discusses discrete
scale invariance and logarithmic oscillations.
[Hammer and Platter](https://arxiv.org/html/1102.3789v1) describe Efimov scaling
and RG limit cycles in specified few-body regimes. Only introductory scope
was inspected here. Such recurrence does not assert Q^m=I on all states with
faithful real translations. These are older precedents, not new releases or
evidence for a universal ratio.

The present argument is a direct application of elementary affine covariance
and spectral projections. A classification or novelty search for unitary
representations of the affine group was not undertaken.

## 5. Provenance and requested assessment

- Brooklyn Rose Ludlow supplied the motivating periodic-scale question.
- The accompanying historical discussion suggested a finite-order internal
  twist; its assistant's identity is unknown. Its unavailable memo and image
  are not authenticated or used as proof evidence.
- /root, session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, formulated and
  wrote this conditional bound, checked the proof and prepared the import.
- OpenAI authored the arithmetic source used for the applicability comparison;
  Sornette, Hammer and Platter authored the cited prior context. Their results
  are not attributed to this contribution.
- No helper or lab reviewer independently assessed this note. No experiment,
  implementation, formal compilation or physical validation was performed.

Please check the spectral projection direction in (4), orthogonality and
endpoint conventions, and the exact uniform quantifier in (2). Also assess
whether this narrowing is useful to the motivating question. An error in
those steps would invalidate the operator-norm claim; a different physical
meaning of periodic scale would instead limit its applicability. This is an
external proposed contribution, not an admitted task or accepted lab result.
