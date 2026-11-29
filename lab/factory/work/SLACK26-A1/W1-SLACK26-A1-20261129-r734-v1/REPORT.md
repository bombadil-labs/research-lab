# SLACK26-A1 — the strict real-bound consumer

W1, admitted at revision 735, attempt W1-claim-SLACK26-A1-r734-20261129-v1. W2 designed the mathematical audit and selected SLACK26-A; W3 only copied the frozen packet administratively. W2 and W1 are excluded from review. Exact packet at 6c192aefb6882b49a9e07c7b44c6dec06e8f8eed. This is one source-only documentary audit, not a Lean build, calculation, derivation, experiment or optimization.

## Scope and actual declarations

AndrewVSutherland/schoenfeld-rh-lean@0e52d7b1a83fb548f6395546828a923a2e3d9627, SchoenfeldRH/Large.lean blob fb5502efe3cdef00f323dd59d612209faf0fe793; README.md blob 9b67faa49ad77a836eb0f1c397b93c2cb747c94f. Target schoenfeld_large_of_contracts; exactly three supporting declarations audited: Large.nat_bound, Large.sqrt_ne, Large.key. All other helper/imported calls remain opaque. README step 3 explicitly names the square-root-offset parameter choices and room for real x; it does not expose the asymmetric allowance or guards and margin ledger below. No novelty or independent formal verification claimed.

## Four contracts, one consumer

For abstract real-valued W, hU and hL bound opposite errors for natural n>=2 and real lambda>2. hU bounds psi(n)-n by n/(lambda-1)+sqrt(n)*lambda*W(lambda-1/2)+3; hL bounds n-psi(n) by n/(lambda+1)+(sqrt(n)+1)*lambda*W(lambda+1/2)+3 and additionally requires every lambda != 2*k for natural k. hZ supplies B*W(B)<=log(B/pi)^2/(2*pi)+1/2 for B>=50; hW supplies W(B)>=0 for every real B. No RH argument appears among these four abstract hypotheses. This does not prove their simultaneous availability unconditionally. BRACKET26 terminal synthesis (55a248a087815b5b02b2d2c2e564d390e0135e14) records the two RH-conditional arithmetic suppliers and their asymmetry; CHEB26 terminal synthesis (241487c1c22b959bfff7d9e75842d7b4ded5e94b) records the weighted-zero supplier with B>=50. These are reference-only, not adopted methods.

## Parameter alignment and threshold

nat_bound sets y=sqrt(n), Z=log(y/pi)^2/(2*pi)+1/2. From n>=30000 the existing proof obtains y>=173.2, y>0, y^2=n, Z>=0 and n>=2. Both lambda_U=y+1/2 and lambda_L=y-1/2 exceed 2; their respective W arguments become the same y. hZ y is licensed by y>=173.2 implying the source supplier threshold y>=50. hW y and Z>=0 license the order comparisons in the envelope; in particular the lower branch uses hW y to replace the smaller coefficient. The sqrt_ne lemma supplies exactly the lower-branch guard for lambda_L: its existing source proof assumes the forbidden equality, squares using the natural-square identity, converts to the natural equation 4*n=4*(4*k^2+2*k)+1, and uses omega. This is source transcription, not a fresh proof; the upper branch has no such guard.

The source's two denominator comparisons are n/(y-1/2)<=y+1 and n/(y+1/2)<=y. The upper W term is bounded by (y+1)Z using the hZ comparison and Z>=0; the lower W term by the same expression using hW and hZ. nat_bound returns y>=173.2, psi(n)-n<=y+(y+1)Z+4 and n-psi(n)<=y+(y+1)Z+3. The one-unit difference is essential to the documented floor allowance; the proof does not use a symmetric absolute-value bound with +4 on both sides before flooring.

## Strict slack is a separate contract

Large.key for y>=173.2 establishes the strict inequality y+(y+1)Z+4 < y*log(y)^2/(2*pi). Its existing proof introduces t=y/pi, L=log t, p=log pi; invokes (unexpanded) log_pi_gt, exp_four_lt and log_le_two_sqrt_div_e; obtains L>=4 and L^2<=0.18*y, and p*(2*L+p)>=10.35. The exact source rewrites the positive gap as (y*p*(2*L+p)-3*pi*y-L^2-9*pi)/(2*pi), uses positive denominator and finishes with nlinarith using the source pi bounds. No independent recalculation or numerical slack magnitude is supplied. The source's strict comparison, not an assumed asymptotic margin, is what the consumer needs.

## Floor-to-real and documentary removal controls

For real x>=30000, the target takes n=natural floor x, obtains n>=30000, n<=x<n+1 and psi(x)=psi(n) via an imported equality. For psi(x)-x, replacing x by n only raises the upper envelope. For x-psi(x), the floor displacement costs less than one: the +3 lower-error envelope has room to reach the common +4 envelope. The source proves f(n)=y*log(y)^2/(2*pi) for f(t)=sqrt(t)*log(t)^2/(8*pi), and f(n)<=f(x) using positivity/nonnegativity and monotonicity of sqrt/log. It then rewrites abs_lt and discharges both strict directions by linarith. No use of the small-x certificate is needed or authorized here.

- Without sqrt_ne/noncollision the specific hL application to y-1/2 is no longer licensed; no claim that all alternative parameters fail.
- Without meeting B>=50 the particular hZ y call is not licensed; the abstract contract does not supply a bound below threshold.
- Without key's strict margin the upper branch's non-strict common envelope plus non-strict f monotonicity does not license the requested strict inequality; lower-branch floor displacement alone cannot fix the upper branch. No countermodel or new calculation.
- Without the documented +3/+4 asymmetry the existing floor proof would need a different quantified margin; we do not assert mathematical necessity of these constants.

## Disposition

Meaningful source-local explanatory clarification beyond README: parameter alignment makes two independently oriented constraints share a scalar supplier; an exact branch-specific domain guard, supplier threshold, strict comparison and a discretization allowance are distinct obligations. A bound at integer inputs is not automatically a strict bound at every real input. No new theorem, improved constants, universal balance law, unconditional RH or independent compilation. The source README reports comparator acceptance, not a verification performed by W1. Stop after exact independent review and terminal synthesis. No further calculations or source traversal. No new method extraction; catalog cutset and minimax methods were considered but not adopted (countermodels and finite optimization outside frozen scope). All costs unmeasured.
