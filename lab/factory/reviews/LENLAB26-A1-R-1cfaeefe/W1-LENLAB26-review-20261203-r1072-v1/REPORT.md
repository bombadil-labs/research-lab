# LENLAB26-A1 — independent exact review

W1, original admitted review W1-claim-LENLAB26-review-20261203-r1072-v1. Target 1cfaeefe1a4c393d3a6411ece2a39d62fb5fdea0, W2 execution, W3 substantive frozen design; W1 administrative copying only. No adopted methods or checkpoints. I did not contribute mathematical design or execution to the target. Review limited to the frozen six configurations and one primary file.

## Verdict: approve-with-scope; faithful; meaningful explanatory leverage

The primary file CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4:src/Formalism/JumpKernelCokernel/JumpShiftProofs/LemmaDJoint.lean matched blob e90be6ef4a665e42bfdbaf55fa3db538b7979aa9. Its written quot_le uses hker to factor via j.quotKerEquivRange, kills L using hj and hstab, and obtains a surjection onto H/K. The top-level proof explicitly builds range stability, uses LengthSplittingLemmas.main and KernelCokernelLemmas.main. Imported supplier proofs are not re-audited in this one-file scope; no Lean compilation.

Independently reconstructed the six cases by enumerating coordinate pairs, additive sums, images and cosets via sorted translate signatures, then checked against the immutable ENUMERATION.json at 81833a16ed7a7695cc367aee8bab3a2b8debfd10 (blob 59f9f7f7084a74472030161daa4ed7e43493510e). Every base set, four base coset partitions, auxiliary B partition, kernel j, stability/exact-kernel outcomes and valid lengths agreed. Pointwise intertwining checked on each stable H. For valid cases B=H/P and P is preserved (zero P or multiplication by 2 kills P), so the induced map is well defined. The simple-factor argument is sound: 2S=S implies 4S=S=0, hence 2S=0 for any nonzero simple S; simple F2 module has order two. Finite composition series then gives log2 cardinality, not universal information cost.

| Case | len R/A | len R/D | len D/A | len H/K | len N/L | len ker piB | disposition |
|---|---:|---:|---:|---:|---:|---:|---|
| 1 |4|2|2|2|2|2|all tight|
| 2 |2|2|0|2|2|2|first comparison strict|
| 3 |3|2|1|1|1|1|all tight|
| 4 |3|2|1|1|1|1|all tight|
| 5 |1|0|1|1|—|—|unstable H; raw base counts only|
| 6 |3|2|1|1|0|0|exact kernel false; raw counts only|

Case 2: all of H is already in im pi, but pi(H)=0. Actual additional loss vanishes while restricted bound and auxiliary cap are two. This is a genuine strict first comparison, not strictness of the other two. Cases 3 and 4 have equal lengths but respectively multiplication by 2 on cyclic order four and zero on cyclic order two. All four valid cases have N=B and induced piB; no strict later comparison demonstrated. Case 5 maps e1 to e2, outside H. Case 6 maps H to zero with ker j=H not P, while stability and intertwining are satisfied. Its raw inequality 3 <= 2+0 is false: a concrete guard failure, not a counterexample to the theorem or general minimality result. In all valid cases len R/A=len R/D+len D/A by finite cardinality. The report's strictness and stop decision are supported.

Method catalog pinned before target/source reading at 5c78c717f64e63087cc00dc87c90dea46bab988d, blob a10b128cfe6903fd5d14202e87dd9f7d7745a688; 41 definitions screened. Detailed retrieval of fixed-lattice-prime-filtration and joint-liftability candidates occurred after source reading. The former requires a finite free integral presentation and the latter a common-image quotient, not this finite module nested-quotient ledger. No method adopted, no unrelated evidence re-audit, no efficacy inference. No new case, independent scientific hypothesis, general method or arithmetic instantiation. Independent checking is the frozen review's requested validation, not additional research. No measured comprehension, RH claim, or general Groovy result. Terminal synthesis appropriate.

Minor presentation issue: report's count table uses unescaped vertical bars in header; the actual exact counts are unambiguous in the underlying artifact. The invalid cases should be kept visibly outside the theorem even when displaying raw lengths.
