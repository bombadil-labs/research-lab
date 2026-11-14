# Research contract and stopping rules

**Main obligation.** Obtain a source-derived normalized, gauge-invariant, physical-separation covariance estimate for the selected SU(2) RG history, uniform in the required cutoffs, volumes, selected phase and scales, sufficient to control the complete physical terminal covariance and every fluctuation increment and then bridge to a positive spectral rate. No such estimate has been proved in this archive.

**Source first.** Read `YM/RG/{Block,Patch,History,Activities,PathActions}.lean`, joint loop-orbit response, `Rep.eval`, `Signals.Insertions`, `EveryPhase.Decay`, and current PRs. Never infer missing proof producers from interface comments (prior PR #6 correction).

**Current bottlenecks.** The signed exact-cover forced gas needs *relative normalized* response control; forward dependence cones do not imply mixing of the reverse posterior; individual plaquette characters can miss joint-loop response; localized action coefficients are not connected physical correlations.

**Five explicit questions per research run:**
1. Which exact physical YM estimate is missing, with complete quantifiers?
2. Does the source actually state the needed assumptions? Where?
3. What finite/symbolic control would falsify the claimed implication?
4. Are constants truly independent of cutoff and volume at the stated stage, and does the rate survive physical scaling?
5. What will we archive if the route fails?

**Stop conditions.** Retire noise-only constant optimization, arbitrary ECA curiosity sweeps, universal one-link flag repair, per-label cavity estimates sensitive to artificial cancellations, and fresh abstract theorems duplicating existing Lean work. If stuck, reconsider representations and joint relational observables, then return to a falsifiable YM estimate.

**Claims discipline.** Prior algebraic identities, source-matched written deductions, existing Lean upstream statements, toy falsifiers and speculation are NOT interchangeable. All claims must declare evidence type, source pin, physical implications *and limitations*. Reproducibility scripts verify only their actual finite assertions, never the complete selected history.

**Remote workflow.** Never push, create PR, comment or mutate upstream without a specific request and verified target. Protect `main`; use topic branches and independent checks; review relevant existing PRs #10–#13 for overlap.
