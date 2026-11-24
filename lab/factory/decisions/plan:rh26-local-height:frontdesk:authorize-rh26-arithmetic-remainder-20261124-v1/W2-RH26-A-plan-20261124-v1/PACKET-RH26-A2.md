# RH26-A2 — frozen first-wave research packet

Source: main@171a333a0c62e38063e47d9e3e367877dcf2deca:lab/factory/research-programs/RH26-ARITHMETIC-OF-THE-REMAINDER.md; explicit portfolio authorization at revision 96. No new scientific result is claimed by planning. Read the applicable source sections listed below, and report exact evidence scope, controls, independent review and prior-art status. Preserve the frozen test; label optional explorations separately.

### A2. Cyclotomic ruler: finite differences have hidden multiplicity
Use D=T-I on Z^N with cyclic T. For p=2,3,5 and N in {2,3,4,5,6,8,9,10,12,16,25} (cap matrix sizes), compute exact powers D^m for m≤min(24,2N); compute min entry v_p, valuations of nonzero Smith invariant factors over Z (or exact minors for tiny N), rank over Q and F_p, kernel sizes mod p^r for r=1..4 from Smith invariants. Compare N=p, p^k, and gcd(N,p)=1. Test T^a-I for gcd(a,N)=1 and non-generator a. Independent derivation: D^p=-pDU(D) on N=p, and p-adic valuations of primitive p-power roots of unity. For N=2 verify exact identity above. Compare D^p with coarse-scale difference T^p-I, using binomial identity. No brute enumeration of all large rings or floating determinant tests.

Falsifier: if support plateaus but p-adic length grows at rates fully determined by cyclotomic valuations, call this known structure, not an unexplained Wet Math discovery. Success = explicit filtration/rank separation, theorem or counterexample with precise scope, and a direct pedagogical comparison to S1 local gain explaining the mismatch in exponents. Compare ordinary finite differences, normalized differences and changes of generator; avoid cherry-picking.


## Frozen execution constraints
Freeze: p=2,3,5; N in {2,3,4,5,6,8,9,10,12,16,25}; m=1..min(24,2N). Matrix D=T-I. Use integer Smith invariants where supported; min-entry valuation and ranks on all cases, full exact Smith subset N≤12 plus representative 16,25 if cheap; no fabricated SNF. For each nonzero invariant d, kernel mod p^r contributes p^min(v_p(d),r); each zero invariant contributes p^r. Cross-check tiny matrices by direct enumeration. Explain primitive N=p case using D^p=-p D U(D); keep valuation of entry vs invariant factor vs support separate. Stop if no useful distinction from known cyclic module theory.

Use exact artifact provenance, v4 checkpointing and one bounded research unit. No paid compute or archive rebuild. Independent exact-commit review required.
