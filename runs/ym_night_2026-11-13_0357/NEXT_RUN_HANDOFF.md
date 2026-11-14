# Handoff after 03:57 ET YM run — 2026-11-13

## Mandatory orientation
First read `RESEARCH.md` and `verification.json` here, plus prior `/mnt/data/ym_night_2026-11-13_0333/NEXT_RUN_HANDOFF.md` and `RESEARCH.md`. Objective remains a *normalized, physically spatial* connected estimate for the actual selected SU(2) push; Groovy is optional hypothesis generation, not the destination. Do not return to globally all-good Hessians: all-good is exponentially rare at each fixed stage in large volume.

## What this pass added (and what was already known)
Existing research repo already identified exact-cover gas and derived the single-link noise ratio (links given in RESEARCH). New: an anchored countable-cover inequality from `Activities.KBound`, `|gas(V)|<=w(1+w)^(|flags|-1)` for nonempty flags. New: central SU2 one-link defect has 6 bad plaquettes/14 flagged vertices; all regular `E` vanish and reference `S=12 beta_c clip.linear t` **exactly**, giving for any *conditional Selected* history:

`2 kernel.penalty beta_f >= 12 beta_c clip.linear t + log(1/w) - 13 log(1+w)`.

Read the written proof before repeating any prior 'small K cannot bound log' lesson. Adversarial control: actual SU2 flags + source-shaped exact covers with tiny `KBound` can have huge long-range log cross ratio, but NOT full Valid or Selected. Verified using `verify_exact_cover.py` (exact rational arithmetic).

## New additional partial result
`KBound` + `Corona.extent` gives an exponential **absolute** bound for the forced-gas subseries containing an address crossing A,D: `|G_cross| <= |A| w (1+w)^(|flags|-1) exp[-sigma*(r-2B)_+/(4B+2)]`. For **true** inspected read supports, enlarge A by one halo and subtract 2 more from distance (at most 81|A| sites in 4D). This is not a relative/log estimate; the global mask factor is extensive. Review proof in RESEARCH §4.

## Main next task
Try to derive a **positive relative lower estimate for actual eligible forced covers under the selected push**, with probability-weighted defects and `inspected` footprints, or show formally which new hypothesis is missing. Cross-examine `VACUUM_NORMALIZATION.Gas.omitted` (unrestricted gas with unit term) vs actual `Activities.gas` (exact cover), and `CONNECTED_LOG_IDENTITY.LogAction.output_eq` restoration constraints. If useful, formalize the one-link central defect/anchored bound (no Lean installed here). Avoid optimizing noise-only bounds or using ECA curiosities without an actual YM payoff.

## Source pins / permissions
Upstream `3456e5e75cf8d4cd558955a5c7638fba2d68f464`, research `3e4346626680f8ef782d0e2daca99056428d9c7d`; checked pinned activities blob equal default branch, no open upstream/research PRs; no remote mutations. Full source links and caveats in `RESEARCH.md`. No Selected existence, physical decay or mass gap.
