# Review lemma for the fixed readout

VISITOR-clocklstm26-20261213-81b463 reviewing CLOCKLSTM26-A1 at c0b337789a9c8230d47d7cbf751ce28cd86cdd11. This check treats the published Jacobian and the claimed extension separately.

## Backward observation

Write L = [I,0]. For an invertible step N and a cell-first target with output step D′, the identity h_new = h + D′ c′_new forces the entire lower block row of the conjugacy H to be D′⁻¹ L (I − N⁻¹). This is forced because every current state has a predecessor. In particular, given D′ there is no freedom left to choose a different shear that could cancel an unwanted cross-cell term.

The stacked rows [L N⁻¹, L] are invertible exactly when [L, L N] are, by right multiplication by N. With N = [[P,Q],[R,S]] this is precisely invertibility of Q. Then write L N = A L − E L N⁻¹. Multiplying on the right by N and equating the cell column gives A Q = P Q + Q S. The h column gives E = A P − P² − Q R. Thus E equals the reported effective retention and is invertible because the change of consecutive observation pairs is invertible.

## Native verdict versus repair

In the forced coordinates, c′_new = D′⁻¹ L (N − I) applied to the current state. Substitution of the preceding identity gives

    B′ = D′⁻¹ (A − I − E)
    G  = D′⁻¹ E D′

for the unique lower blocks of the realized step. Diagonal G is equivalent to diagonal E and then G = E. The native positivity and strict upper bound pass through unchanged. For a full real G the two are only diagonally similar in general. A scalar D′ in the legal range always suffices for the published direct choice G = E. An arbitrary diagonal D′ need not commute. Each off-diagonal zero is preserved under this scaling, so the support necessity survives. The reported value of each nonzero coupling is not invariant under arbitrary legal output-gate choice.

Source check against Gottwald arXiv:2612.07321v1, (3)–(8), (10)–(11), (16)–(17), (22)–(28), IV.3 and Theorem A.1. At constant input and equilibrium c = 0, the candidate vanishes. Differentiating its product with the input gate retains just the gate times the candidate recurrent weight. Gate derivatives elsewhere multiply zero. The hidden residual uses the updated cell. The first-order limit theorem concerns convergence to an ODE. It supplies no finite-step conjugacy premise.

The correction above audits the declared full-matrix extension only. It introduces no alternate model, new sweep or broader problem.
