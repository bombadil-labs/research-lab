# Candidate Lean proof target: marked exact-cover deletion

**Upstream pin:** `3456e5e75cf8d4cd558955a5c7638fba2d68f464`.

Given `{n : Side} {G : Gauge}` and `(A : Activities G n)`, `(p : BudgetPoint)`, `(H : A.ForcedFamily p)`, `(HK : A.KBound p w)`, prove the following *written* theorem before claiming it as checked:

```
∀ (U : Config G n) (x : Site n),
  (∑' i : ℕ,
      if x ∈ (A.forced i).inventory then
        A.K i U *
          YM.Planned.Forced.outsideGas A p (A.forced i).support U
      else 0)
  = if x ∈ flags p.threshold U then A.gas p U else 0
```

The theorem may need explicit namespace qualification and a `KBound` summability proof for the displayed `tsum`. Use `K_total` and `gasSeries` for Fubini/reindexing. The key combinatorial bijection matches each admissible nonzero full cover with its unique label whose inventory contains a marked flagged site; deleting it yields `ExteriorOK` with the identical remaining labels and supports. If `x` is not flagged all marked coefficients vanish by `permit`.

Do not assert compiled Lean proof until `lake env lean --trust=0` passes with dependencies pinned. Next, for a strictly positive selected full `Rep.eval`, define the normalized signed marked weights and derive the algebraic change-of-measure identity. The missing *dynamical* input remains a source-derived bound on the integrated absolute exterior cavity multiplier:

```
R_i = Z⁻¹ ∫ exp(c-T(U)) * |outsideGas(...S_i,U)|
                      * 1_eligible_i(U) dμ(U)
R_i ≤ C_m * exp(τ_m * coverNumber_{B_m}(S_i)), τ_m < σ_m.
```

Only after this bound is proved does `KBound` yield an annealed long-address tail. Even that does not yet bound short-address correlations, joint physical gauge-invariant loops, the terminal covariance or the continuum mass gap.
