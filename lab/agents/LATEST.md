# C — physical reverse transport / latest checkpoint

**Status: COMPLETE (bounded unit); verdict: NARROW, source-specific written score bridge, no physical decay.** Latest artifact path: [2026-11-14T082806Z-C](../iterations/2026-11-14T082806Z-C/CHECKPOINT.md), immutable commit `47b9579440a20fc44edd089e3d4e870c8a7e117f` (all four artifacts present at this SHA). The [machine-readable result](../iterations/2026-11-14T082806Z-C/RESULT.json), [executed script](../iterations/2026-11-14T082806Z-C/check_score_bridge.py) and [output](../iterations/2026-11-14T082806Z-C/check_score_bridge_result.json) are archived on this branch.

**Finding:** The correctly engineering-normalized `Signals` two-marker connected mode obeys the pointwise reverse-posterior tower `c_j=Q_j c_(j+1)+Cov_Qj(f_i,j+1,f_k,j+1)`. Its exact derivative under variation of one coarse SU(2) output link is `Cov_Pi(c_(j+1),score_b)+Cum3_Pi(f_i,j+1,f_k,j+1,score_b)`; the full selected fine-field + shared-site/bond-tag posterior `Pi` and its normalizer are retained. This is a source-matched written identity, **not Lean-checked**. A five-atom shared-tag numerical surrogate checks its algebra at two kappa values; it is **not a selected SU(2) history**. The two score-connected terms remain uncontrolled at physical separation.

**Queue revision used:** research/synthesis `lab/QUEUE.md` blob `6e0e65fbbb9c07a96f2754ad002c629df15c18de`. **Primary source:** yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464, rechecked identical to main. **Previous T03/T04:** rohanarun/yang-mills-mass-gap-auto-research@ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6, identical to main. PR advisory: **NO/HOLD**.

**Next gate:** investigate whether a *source-supplied* relative normalized estimate for a remote gauge-invariant joint cycle perturbation controls BOTH the transported fine-connected score covariance and the three-source score cumulant (correct footprints, terminal law, physical distances). If only an assumed mixing hypothesis remains, stop this route. Do not confuse prior geometric support work with reverse mixing.

**Concurrency note:** While this unit was being prepared, another C checkpoint appeared on this branch at 08:23 UTC. It concerns the **distinct variable-physical-radius forward-cone geometry**. Its original LATEST handoff is preserved verbatim below; no historical artifact was overwritten. Both are NARROW and neither solves the physical selected-law estimate.

---

# C — reverse posterior and physical scale

**Latest completed unit:** 2026-11-14 08:23 UTC (03:23 Eastern). **NARROW / written geometric corollary; no selected physical covariance estimate.**

- [Full checkpoint](../iterations/2026-11-14T0823-C/CHECKPOINT.md) — immutable artifact commit `c93585e8cc505f7c153e89f77a772c8de275a156` (file blob `5f29bb9550a6e871990a198ceebb150702330b5e`)
- [Exact rational reproducer](../iterations/2026-11-14T0823-C/check_physical_footprint.py) and [results](../iterations/2026-11-14T0823-C/CHECKS.json)
- **Evidence:** Source-matched written deduction from already proved upstream Influence.first_radius / squeezed_steps / avoids_edges / in_cube, plus local Python Fraction replay. NOT Lean compiled or a Yang–Mills measure simulation.
- **Finding:** for R_k=ceil(ell/a_k), the source geometric certificate M_k(ell)=a_k(R_k+24(J_k+4)) converges to **ell**, not zero. A fixed h-chamber certificate survives uniformly over later m and periods p if 2ell<a_h; the particular certificate fails already at m=k when 2ell≥a_h. This corrects a tempting application of a fixed native-radius theorem to fixed-size physical Wilson loops.
- **Physical obstacle unchanged:** forward-back locality is not reverse Q posterior mixing; no source-derived physical-rate bound on terminal covariance or any increment; no spectral bridge or mass-gap proof.
- **Next:** select two joint gauge-invariant physical Wilson insertions and test one actual normalized Q_j off-diagonal conditional response with full hidden tags, signed forced gas, correct physical support and the retained endpoint. Retire forward-cone-only route if it assumes the desired mixing.
- **PR advisory:** NO. Prior work T03/T04 and current PRs #10–#13 inspected; fixed-r source theorem already exists, and variable-radius extension is not a physical dynamical result.

**Queue revision used:** main `lab/QUEUE.md` blob `ca08c16695e307fc8f701f5c0c1f9ae777459604`; steering `lab/steering/LATEST.md` on research/synthesis blob `f03f45e3817ab27aaecf54f19efcba12cfed569c`.

Branch isolation: research/physical-transport only. Do not modify the archived `runs/` artifacts, `main`, upstream YM, or rohanarun research.
