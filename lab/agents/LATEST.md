# B · Shape-compressed forced gas / normalized cavity

**Status: COMPLETE (research unit 1; NARROW — source-shaped negative control, no selected-law estimate).**
**UTC checkpoint:** 2026-11-14T08:25. **Queue revision consumed:** main `lab/QUEUE.md` blob `ca08c16695e307fc8f701f5c0c1f9ae777459604`. **Immutable artifact commit:** [`589121d9d8e1072c765a06ac739b42178045e782`](https://github.com/bombadil-labs/ym-frontier-lab/commit/589121d9d8e1072c765a06ac739b42178045e782).

- [Dated checkpoint](../iterations/2026-11-14T0825-B/CHECKPOINT.md)
- [Exact rational reproducer](../iterations/2026-11-14T0825-B/local_domino.py)
- [Machine-readable result](../iterations/2026-11-14T0825-B/RESULT.json)

**Outcome:** Falsified the generic inference from WardBin shape compression, very small positive local `KBound` activities, complete-gas positivity and absence of long supports to normalized two-boundary decay. A positive local exact-cover domino gas on realizable SU(2) flag-star geometry has two near-frozen perfect-matching sectors. In a **synthetic four-field counting comparison, not the actual selected Haar law**, covariance of two gauge-invariant local plaquette readouts stays at least `63999/11102224>0.00576` as their lattice separation grows. Analytic finite-cover bound plus Fraction recursions checked at k=4,6,8,12. **This is NOT a `History.Selected` counterexample, physical estimate, Lean proof, or mass-gap claim.** `Activities.Valid.moves` and source push/normalization are not instantiated.

**Strongest next selected-law gate:** Derive or falsify a quantitatively nondegenerate *normalized separating-shell* transfer for **the actual** `History.Selected.steps` density `exp(c-T)*WardBin.Gas.fest`, charging shared tags, tested flag halos, cutoff/volume/stage, and physical units. No additional artificial matching examples. If the source offers only upper `KBound` or a postulated mixing inequality, report the exact missing producer and stop. **PR: NO.**

No main edits, PRs, merges or external repository mutations. The earlier `runs/` research archive is preserved.

---

## Additional COMPLETE checkpoint — 2026-11-14 08:31 UTC (concurrent B execution)

**Status: COMPLETE; outcome NARROW; queue revision research/synthesis:lab/QUEUE.md blob `6e0e65fbbb9c07a96f2754ad002c629df15c18de`.** This is a **different, concurrently completed bounded unit**, not a second sequential follow-up to the 08:25 UTC domino counterexample above.

**Immutable artifact commit:** [`2bd80c78210bfb20b94b9c9372cb9e44d2d9ee79`](https://github.com/bombadil-labs/ym-frontier-lab/commit/2bd80c78210bfb20b94b9c9372cb9e44d2d9ee79).

- [Full source-based checkpoint](../iterations/2026-11-14T083100Z-B/CHECKPOINT.md)
- [Executable SU(2) strip diagnostic](../iterations/2026-11-14T083100Z-B/verify_strip.py)
- [Actually executed numerical test receipt](../iterations/2026-11-14T083100Z-B/verification.json)
- [Machine-readable claims and source pins](../iterations/2026-11-14T083100Z-B/RESULT.json)

**Result:** Constructed a written sharp **non-Abelian 1×L strip minimax/repair** with arbitrary fixed boundary Wilson holonomy, generalizing the previous L=2 hostile-flux geometry. For an actual `History.Selected` output, the complete positive joint fine-field/site+bond-tag `StepData.push` kernel yields a **normalized conditional block-density floor and finite two-boundary comparison**, even while `Rep.eval` uses the full signed `WardBin.Gas.fest` density. A strict strip-face repair has a quantified Haar margin and conditional probability. The floor decreases exponentially in strip length and does not repair every incident 4D plaquette or establish *connected physical-distance decay*. 350 deterministic quaternion checks executed; mathematical derivation is written, **not Lean-compiled or externally reviewed**. **PR: HOLD/NARROW.**

**Coordination caveat:** Both B executions were independently initiated before this pointer was updated and wrote distinct timestamped directories on the same branch. Their findings are complementary, not mutual proof verification. The synthesis coordinator should reconcile the two results and prevent further overlapping B assignments rather than accidentally treating the later publication as a peer review or overwriting the earlier one.
