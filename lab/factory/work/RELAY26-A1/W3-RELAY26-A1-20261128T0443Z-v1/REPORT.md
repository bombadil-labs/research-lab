# RELAY26-A1 — a source-specific bridge in the corrected-gain ledger

**Verdict:** bounded positive explanatory result; source-reading only, independent exact review required. No additional A unit recommended. The actual prime-sum transport and loss assembly have been located in readable Lean source. This does not establish a new result about RH, reverify a released archive, or resolve the entire lattice comparison.

## What is being compared?

Rubinstein v2 Lemma L6 and p114 distinguish a classical sum P of positive-part prime-power requests from the Lean ASK sum used in the loss estimates. The guide explicitly had not read the proof of askIsF or joint_discriminant_eventually. Here is the exact intermediate alignment that can be checked at the pinned mirror commit 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4. See SOURCE-EVIDENCE.md for all paths, blob hashes, source observations and limitations.

```text
Classical P (L6: same t,j, weights, arithmetic data, cutoff)
  │ askIs_of / askIsF (Reads, HEq, hcut; frame/label identification)
  ▼
LocalQuadraticParts.ASK L ────────────────┐
  ▲ ASK_at (pb_primes + pb_atD)          │
  │                                     │
ledger ASK(ldAt) − ledger Ga(ldAt)      │
  │ joint_discriminant_eventually       │
  │ Ga_at, unitU=|TT|mb, tie.d          │
  └───────────► P − Gtop ≤ c7|TT|mb ◄──┘
               I_u ≤ c7|TT|mb (separate IO_at)
                       │
                     stLoss7 → linkGLOBAL7_pk
```

The first two vertical equalities give a common target for the analytic request sum and the bookkeeping sum, not an asserted isomorphism of lattices. The two paths into the deficit estimate agree *under the explicit source hypotheses*. The comparison needs matched frames, top sets, lift indices, weights and prime support. In askIs_of the finite-set identification uses label-value injectivity, and hcut is transported through the InPhi/Psi identification. This is not rank preservation of a period map. In right₃ the parity restriction for inert primes follows from the Frobenius class and the positive part really vanishes beyond the cutoff because weights are at least one; merely choosing a convenient numerical cutoff would be invalid. The ramified d term differs from the inert odd-power sum; split primes do not supply the same gain. The 2 log p vs log d factors must remain attached.

## Why the negative correction matters

Ga_at groups place-weighted gain, **net of tau**, into the prime ledger; IO_at identifies the independently counted candidate-prime loss. joint_core derives the two estimates with unitU from eleven individual ledger hypotheses; its constant reduction is (2 log 4 C+13 sg)≤3C+13 for C≥0 and sg≤1. losses_of_small_share_weight then rewrites the quantities using the actual equalities above and changes unitU into |TT|mb, using exponent zero and the admitted size windows. Its common constant is 3|K|+13 (the guide identifies K=1+|C_G|+C_ord). This is not a relative error on the uncorrected gain, nor a generic lower bound on an arbitrary divisibility sum. stLoss7 is actually invoked in the inspected GLOBAL7 source; the final dependency membership is separately reported by the guide's seventh run, not independently replayed here.

## The still-untranslated link: lattices, not labels

In the guide's III.6 glued lattice setup, the local ring is o_w, with valuation v_w and ramification e_w. The source has Λdiv⊂Λsrc, and Λgl=IαΛdiv, where Iα is a fractional ideal with local exponent minus floor(e_w sgα). The normalized slope changes by +2∑λ_w floor(e_w sgα) − (2/rk)∑λ_w length(Λsrc_w/Λdiv_w). The sign and factor 2/rk are indispensable. Val controls the period pairing on generators of R_w; Lat bounds the off-level quotient length using rk*≥rk and e_w(τ+io), not merely rk, and gives no corresponding bound at the level prime. Lo therefore retains rank slack, actual level loss, and rounding. H6(ii) subtracts a separate Lo_w as well as Eerr from the corrected gain plus F0. H7 controls the gap between P and net gain and the IO term; it does not automatically identify the source lattices or discharge the Val/Lat comparison. The cohomological denominator and map compatibility are not independently traced here.

B1's transported-image index is a helpful countercontrol: determinant alone cannot tell us what index is induced on an actual transported lattice, especially at rank drop. B2's compatible localization is another: fixed map + compatible local lattices give a commuting square, whereas a same-prime quotient obstruction is a distinct operation. Neither is a literal identification with Λdiv or the period pairing; the map and hypotheses must be supplied. Prior exact review references are in SOURCE-EVIDENCE.md. No finite model or new experiment was run.

## Stop and evidence class

This fills one concrete explanatory omission in v2 with source declaration bodies (the Slijepčević outline likewise leaves comparison details unexpanded). It is not a whole-argument simplification or a novel theorem. The mirror's byte identity to the reported release remains unverified; no compilation or final dependency computation was performed. The direct local source calls and the guide's dependency report must be distinguished. Source-reading result, one review then synthesis, no further A investigation; RELAY26-B remains governed by its separate accepted follow-on gate.
