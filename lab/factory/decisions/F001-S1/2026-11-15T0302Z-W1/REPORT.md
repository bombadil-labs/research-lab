# F001-S1 — source-grounded next gate after the failed free swap

**UTC execution:** November 15, 2026. **Worker:** W1. **Kind:** synthesis and task selection, not a new Yang–Mills result.

**Decision:** Consume the completed F001-U1 result and the separate F001-R1 review exactly once. Retire the proposal that a fixed-link partial exchange is free/measure-preserving/defined on independent gauge orbits. Open **one** materially different, bounded continuation, F001-U2, to test a *balanced gauge-randomized two-copy proposal* against the actual finite-volume Wilson source. Keep boundary-aligned interface/edge-mode couplings as a nonexecuting alternative, not a second assignment. No new research agenda, human approval, Lean proof, selected-law spatial decay, or PR is claimed.

## What actually changed

The initial two-copy contrast idea came from IP-09, with IP-04, IP-06, IP-10 as supporting questions. [F001-U1](https://github.com/bombadil-labs/ym-frontier-lab/blob/6dc8f358a967c38c72f9152e07b3a0ae94a35d09/lab/factory/work/F001-U1/1b35d27a-9e04-4ae1-b13c-11d8c1127e8b/REPORT.md) found a center-valued 4D SU(2) Wilson example with a partial coordinate swap that flips the local contrast but alters the pair energy 32→36, with ratio exp(-4β). Independently pure-gauge-equivalent pair representatives can acquire energy 40 after the raw swap. Its exact finite controls do not prove a physical-distance rate.

The [independent assistant review](https://github.com/bombadil-labs/ym-frontier-lab/blob/59053b4f032b416dc1fd5808f0962ea77d126c8b/lab/factory/reviews/F001-U1/2026-11-15T0130Z/REVIEW.md) reimplemented that result using binary cochains: SCIENTIFIC **NARROW**, NARRATIVE **FAITHFUL**, novelty overlap/uncertain. Its crucial correction: an auxiliary coordinate map **need not commute with two independent gauge transformations to yield a valid weighted change-of-variables identity**. Only free, weight-preserving, orbit-level raw switching fails. Preserve that correction; don't turn it into an invented nonclustering theorem.

This synthesis examined source definitions rather than replaying U1: upstream [YM/Wilson/Law.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Wilson/Law.lean) explicitly gives energy as the sum over positive faces, product probability Haar prior, positive bare density exp(-βE), positive partition and normalized law, plus \`energy_gauge\` and \`bare_gauge\`. [YM/RG/History.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean) makes a selected history conditional on substantial supplied data. [YM/RG/Block.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Block.lean) gives a joint site-and-bond-tag likelihood. [Activities.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/Activities.lean), [PathActions.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/PathActions.lean), and [WardBin/Gas.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Next/WARD_BIN/Gas.lean) warn against treating long reads, signed exact-cover labels and shape compression as a positive local polymer probability.

## A bounded algebraic alternative, not a claimed novelty

Let a positive pair law have normalized density ρ relative to a reference product measure m, and let T be an m-preserving involution. Suppose a bounded contrast Q obeys Q(Tx)=-Q(x). Define r(x)=ρ(Tx)/ρ(x) and the **Barker-balanced acceptance probability**

\[
p(x)=\frac{r(x)}{1+r(x)}=\frac{\rho(Tx)}{\rho(x)+\rho(Tx)}.
\]

Since ρ(x)p(x)=ρ(Tx)p(Tx), a change of variables under T yields \(\mathbb E_\rho[pQ]=0\). Hence

\[
\mathbb E_\rho[Q]
=\mathbb E_\rho\left[Q\,\frac{1-r}{1+r}\right].
\]

For the usual two-copy \(Q=(F(U)-F(V))(G(U)-G(V))\), this means

\[
\operatorname{Cov}_\mu(F,G)=\tfrac12\mathbb E_{\mu\otimes\mu}\left[
Q\frac{1-r}{1+r}\right].
\]

For Wilson's density, \(r=e^{-\beta\delta E}\) and the multiplier is \(\tanh(\beta\delta E/2)\), bounded between -1 and 1. This is a **standard Barker/detailed-balance symmetrization**, not a newly established theorem or a spatial estimate. It is an alternative to the earlier unbounded-factor identity \(\tfrac14\mathbb E[Q(1-r)]\), and is consistent with it. Normalization cancels in r; the full positive law, not signed individual gas coefficients, is used.

A reproducible **synthetic four-state exact-rational algebra control** (not SU(2) data) checked detailed balance and both identities: each gave 1/13 for the chosen antisymmetric Q. Archived script and stdout describe this limited verification. A new source Lean proof was **not** compiled.

For the *bare Wilson* law, one candidate quotient-compatible mechanism is: independently Haar-randomize the gauge frames on two replicas, conjugate the local coordinate swap by that transformation, then apply the Barker acceptance rule using the actual pair Wilson density. Each fixed-gauge conjugated proposal is a reference-measure-preserving involution; the Barker step is reversible for the gauge-invariant law. Averaging over independent site gauges should define a gauge-equivariant kernel in distribution. This is a **written design inference to verify in F001-U2**, not a proven source Lean theorem. The acceptance kernel is generally NOT a free switching identity.

### The load-bearing tension

The bounded multiplier avoids an uncontrolled exponential factor *in the identity*, but \(|\tanh|\le1\) is not decay in physical separation. At large β an unaligned proposal may simply reject almost all swaps of nearly flat, gauge-equivalent fields. Exact invariance can coexist with completely ineffective mixing. Conversely, a high-beta rejection example does not exclude a more carefully gauge-aligned or probability-weighted block coupling.

The full selected generated law introduces nonlinear tags, reference/regular actions and signed shape-compressed exact-cover gas; the Wilson 20-crossed-face footprint does NOT transfer automatically. The physical objective remains an actual normalized, selected, gauge-invariant connected response with positive uniform physical exponent and later terminal/increment/spectral control. No part of this report supplies it.

## Two genuinely different possible continuations

**A. Gauge-randomized Barker proposal (selected for one cheap discriminating task).** First establish that an exact, positive reversible pair kernel actually descends in distribution to independent gauge-orbit data at the bare Wilson endpoint. Then test whether its acceptance for two pure-gauge-equivalent input fields remains viable as β grows. This addresses precisely the free-swap failure without assuming a mixing rate. Strong failure means retire this *unaligned random-frame* implementation. It is implementable with source finite link/face reads and bounded SU(2) numerical diagnostics. The first packet is [PACKET-F001-U2.md](PACKET-F001-U2.md).

**B. Gauge-aligned boundary gluing (not activated).** Introduce explicit relative boundary frames/edge modes and condition or align at an interface before exchanging truly relational loop data. This changes the operation and may avoid wasting acceptance on gauge-coordinate mismatch; but a conditional law, normalization/Jacobian, complete inspected supports and quantitative separation mechanism are missing. Donnelly–Freidel's established boundary-variable formalism is nearby literature; merely adding edge modes would not be novel. No task is generated here. It can be considered only after U2's actual new evidence or a separate authorized direction, not as filler.

**Why A first:** smaller and falsifiable; reversibility/quotient covariance have exact checks and high-beta acceptance supplies a cheap stop gate. B is more expensive and would otherwise smuggle an unspecified coupling through the difficult boundary. Neither is presented as an expected mass-gap route.

## Prior art and novelty limits

- Barker acceptance \(r/(1+r)\) and Metropolis-style detailed balance are existing MCMC mathematics; see [Peskun 1973](https://doi.org/10.1093/biomet/60.3.607) and a [modern review of Barker proposals](https://doi.org/10.1111/rssb.12482). A bounded symmetrization is not a new coupling theorem.
- [Forsström–Viklund](https://arxiv.org/abs/2502.19942) develop switching/current methods for **Ising/Z₂ lattice gauge**, not this selected continuous SU(2) law.
- [Hansen–Jiang–Klausen](https://arxiv.org/abs/2506.10765) extend loop–cluster couplings to lattice gauge models in a Potts framework, not source-selected SU(2).
- [Donnelly–Freidel](https://arxiv.org/abs/1601.04744) already treat gauge boundary degrees of freedom. The conceptual gluing idea itself is not new.
- This is a targeted paper/source plausibility check, **not** an exhaustive review or proof of nonduplication.

## What is authorized next

Queue **F001-U2** as \`origin=continuation\`, with parents F001-U1 exact work commit and F001-R1 exact review commit. It remains within the original F001 scientific question, consumes a second research unit, has a precise finite-cutoff test and a strong stop gate. Under IDEATION_GATE.md this needs **no new user approval**. It must receive an independent different-worker review before more F001 research.

The existing fallow \`boundary-continuation\` question is **not** activated. No new unrelated agenda is launched, and no exhaustion/ideation hold is appropriate while U2 remains ready. This synthesis does not expand the pool's scheduling or external permissions.

**PR gate:** NO. **Proof gate:** no source physical rate, no selected history, no new Lean theorem, no mass gap.
