# RH26-A1 — frozen first-wave research packet

Source: main@171a333a0c62e38063e47d9e3e367877dcf2deca:lab/factory/research-programs/RH26-ARITHMETIC-OF-THE-REMAINDER.md; explicit portfolio authorization at revision 96. No new scientific result is claimed by planning. Read the applicable source sections listed below, and report exact evidence scope, controls, independent review and prior-art status. Preserve the frozen test; label optional explorations separately.

### A1. A microscopic source-faithful model: invariant derivation and inert primes
Hypothesis/goal: one can explain the local arithmetic gain using a few dozen lines of exact algebra on the lemniscate curve, rather than an automorphic proof. Work on R=Z[x,y]/(y²=1-x⁴), with δx=y and δy=-2x³; the vector field preserves the relation. At (x,y)=(0,1), x(t)=sl(t), x''=-2x³, x(0)=0, x'(0)=1. Derivatives A_n satisfy A_(n+2)=-2 Σ_{i+j+k=n} multinomial(n;i,j,k) A_i A_j A_k, A_0=0,A_1=1.

1. Implement exact reduced polynomial arithmetic in R/pR (y exponent 0 or 1). For p=3,5,7,11,13,17,19,23,31, check δ^p(x), δ^p(y); explain why in characteristic p δ^p is again a derivation, and why checking generators suffices. Compare inert p≡3 mod4 to split p≡1 mod4; at p=2 exclude bad reduction. Do not infer a theorem from finitely many primes.
2. Compute A_n for n≤129 (extend to 257 only if cheap); restrict to n≡1 mod4 and nonzero coefficients. Report v_p(A_n), floor(n/p), floor(np/(p²−1)), v_p(n!), signed/absolute magnitudes and where lower bounds are strict; independently verify recurrence against repeated symbolic δ for small n. Treat v_p(0)=infinity, never as a large finite integer. Reconcile normalizations with S1 Le18 and Le20a(ii).
3. Explain the elementary implication δ^p(L)⊂pL ⇒ δ^(mp+r)(L)⊂p^m L for a δ-stable integral lattice L, and why this alone does NOT account for the extra odd-power contributions. Look for a source-level statement of the formal-group height mechanism. Label the stronger bound cited, reproduced, or proved separately.

Deliverable: a concise annotated notebook/script and a one-page explanation of what inertness supplies. Success = reproducible correct source-normalized instance plus clear distinction between first-order p-nilpotence and stronger height-two gain. Stop if source mismatch or only arithmetic transcription with no explanatory improvement; preserve the exact result as known example.


## Frozen execution constraints
Freeze: p={3,5,7,11,13,17,19,23,31}; derivatives n≤129, n≡1 mod4 and nonzero. Use exact sparse reduced (x^i y^j, j=0,1) monomials, modulo p for pth powers, integer recurrence for A_n. Cross-check δ^n x(0,1) at n≤17. Explicitly separate known Le18/Le20a results and finite reproduction. No new theorem from finite primes. Stop if implementation cannot reproduce exact controls or no bounded explanatory point survives.

Use exact artifact provenance, v4 checkpointing and one bounded research unit. No paid compute or archive rebuild. Independent exact-commit review required.
