# ENT26-A1 evidence closeout (continuation, incomplete)
December 18 2026 · W2; accepted closeout admission revision 2322. Original ENT26-A1 cancelled by authorized decomposition r2321, not declared scientifically complete. W1 and W2 contributed the parent checkpoints; W3 original fenced attempt and design ancestry remain in history; W1/W2/W3 excluded from review. Myk question/authority, GPT Chat formulation and T3 director original design/calibration; W2 freeze and closeout. No new sweep or independent review.

## Decision
The frozen common rescaling discriminator fails. All nine primary training candidates were checked against stored count summaries; z=0 wins, itself a baseline. Its held-out b=8 MAE is .2892048641 (> .10; no .02 gain over itself); z=1 .3080838069. The short window fails too. Both origins at both sizes and executed N8 rotation fail the frozen threshold. No larger experiment recommended. This is not a theorem against other scaling relationships. Grid alignment matters for the frozen nonlinear rule: changing only the origin reduces U for width 2 from 2.666748 to .742367 bits at N16 and 1.34375 to .394608 at N8. Same reported closure time, different surviving distinctions. Equal-size resolution is not sufficient to characterize recoverability. Rotation gives equal U and curves across origins and near-complete recovery for b=2 despite D(8)=D(16)=0 at N8. The direct/XOR calibration has nine equal pair laws yet residuals 0 and 1 bit. The calibration is cross-sensor, not a nested native scaling witness. No claim that two entire nonlinear pair curves coincide, no thermodynamic interpretation.

## Coverage and arithmetic
All numbers below recomputed from stored counts in this closeout, not from a new simulation. N8: 12 cells × 17 lag histograms, each totals 256; entropy from full joint counts, final-label counts and calibration history counts; all recorded D and U match (max abs difference 0 in this calculation). All nine direct/XOR stored pair maps identical; history entropies 3 and 2 bits. N16: 6 cells × 17 lag frequency-of-frequencies histograms, all weighted sums 65,536; marginal counts total 65,536 each; all stored history class-size histograms total 65,536. Recomputed D and A from frequencies and held-out fits from the resulting normalized D: primary max abs D discrepancy 7.82e-14, A 1.78e-14, fit 4.06e-15; shifted 1.25e-13, 7.47e-14, 8.97e-15. These are arithmetic checks, not a full validation that stored counts correspond to the frozen permutation. N16 raw joint shard contents, per-state dynamics, equality of consecutive canonical labels and nesting witnesses were not independently reconstructed here; closure and witness status are inherited from accepted parent manifests, so U is conditional on their exact closure assertions. N8 final-label counts checked but successive partitions/trajectories not rerun. No source code execution or missing controls filled in by inference.

H(counts) = -sum (k/M)log2(k/M); for frequency-of-frequencies rows [k,m] multiply each term by m; weighted sum must equal M. D=H(joint)-H(marginal); d=D/H(marginal); U=N-H(final class counts). For each z use linear interpolation at t*(2/4)^z for training; held-out curve at t is mean of d2(t*(2/8)^z), d4(t*(4/8)^z); compare against d8(t). MAE on integer t=1..16; short t=1..8 without refitting. No extrapolation. The selected z=0 is carried unchanged to sensitivity and transport. All cells here share fixed passive counts, uniform full prior. b=8 at N8 observes total weight; rotation preserves it exactly.

|N|rule|origin|U b2|U b4|U b8|reported closure t b2/4/8|test z0|test z1|short z0|short z1|
|---:|---|---:|---:|---:|---:|---|---:|---:|---:|---:|
|8|rotation|0|0.007812500|0.607765527|5.455802493|1/3/0|0.205909174|0.205909174|0.205909174|0.205909174|
|8|rotation|1|0.007812500|0.607765527|5.455802493|1/3/0|0.205909174|0.205909174|0.205909174|0.205909174|
|8|nonlinear|0|1.343750000|1.718750000|3.054840234|3/3/3|0.231649736|0.264618762|0.234665488|0.260606820|
|8|nonlinear|1|0.394607617|1.430264600|3.054840234|3/3/3|0.176811574|0.234109290|0.180516256|0.228075648|
|16|nonlinear|0|2.666748047|3.333984375|4.822416752|7/7/7|0.289204864|0.308083807|0.289333099|0.316199285|
|16|nonlinear|1|0.742366737|2.649916305|4.706210247|7/7/7|0.222308232|0.267782808|0.222398231|0.276743889|

N8 final classes rotation either origin 255/189/9; nonlinear o0 135/120/51, o1 213/136/51. N16 nonlinear o0 18463/15600/10345, o1 46413/20720/11173 (reported counts). N8 nonlinear normalized D at lag8 and16 is identical across origins at each tested width (.029208813/.057284308/.097269471), yet residuals differ for b2,b4; this is a matched-lag observation, not equality of entire revelation curves. N16 rotation origin invariance follows from uniform prior and commutation of rotation with translation; no N16 numerical rotation claim.

|z|primary train|held-out|short held-out|
|---:|---:|---:|---:|
|0.000000000000|0.236812914364|0.289204864139|0.289333098624|
|0.250000000000|0.256317738497|0.346839416460|0.341465513728|
|0.500000000000|0.256079831995|0.339061332020|0.348048102686|
|0.750000000000|0.258728001901|0.353898277006|0.350282441380|
|1.000000000000|0.242516020994|0.308083806883|0.316199284718|
|1.250000000000|0.249779158815|0.350618408699|0.339001800139|
|1.500000000000|0.256578805128|0.349063685067|0.363518022951|
|1.750000000000|0.258927144330|0.359381429750|0.371000248849|
|2.000000000000|0.253786051476|0.354945058900|0.371641900777|

## Missing controls and next decision
Frozen grid has 80 cells (2 sizes × 5 rules × 2 origins × 4 widths). Observed 18: N8 rotation/nonlinear and N16 nonlinear for b=2,4,8, both origins. Remaining 62: all b=1 full-state diagnostics (20), identity/swap/SHA256 shuffle at b=2,4,8 both sizes/origins (36), and N16 rotation b=2,4,8 both origins (6). Do not treat algebraic rotation symmetry as filling these cells. Nested partition witnesses are inherited, not independently certified; no matched nested full pair-curve counterexample claimed. No model promotion, new method, scaling theorem, physics claim or further sweep. Next: exact independent review of this result and the parent evidence, especially per-state closure, count fidelity, held-out formula, and provenance; then terminal synthesis unless review justifies a distinct authorized discriminator.

## Methods and access costs
Retrieved frozen catalog summary-collision (exact target/finite domain), used as reference to interpret stored calibration collision and observed history distinctions; no new collision search. Memory-capacity-control considered for occupancy only; no proper-score decoder or joint forecast was supplied, so not executed or promoted. Enumeration costs belong to original parent runs, not this closeout: 12×256 N8 and 6×65536 N16 state-cell inputs, 204 and 102 lag histogram records respectively; 9 calibration phase-pairs. Counts include repeated support across cells, not unique states. Acquisition, memory bytes, elapsed and operation counts not separately measured. Closeout checked stored count arithmetic; no new state evolution. Cartography no-change: no new transferable procedure established.

## Immutable evidence
- 6312840363b07bff17315468b08109b398686659: lab/factory/decisions/plan:ent26-hidden-distinctions:frontdesk:authorize-ent26-observer-time-20261217-v1/W2-ENT26-plan-r2307-20261217/PACKET-ENT26-A1.md
- 641d91fb5069e6283254065ee94edc9022ee7dc7: lab/factory/work/ENT26-A1/W1-ENT26-A1-recovery-r2312-20261217/checkpoints/1.json
- 38085db8f5725216db2166ba5f90fdac3167c851: lab/factory/work/ENT26-A1/83584171-83a5-487b-b391-4dffd21cc584/checkpoints/1.json
- a4d7f09cd8a18248f51de2344cdd05899a92de59: lab/factory/work/ENT26-A1/83584171-83a5-487b-b391-4dffd21cc584/checkpoints/2.json
- f474c88b8dc372e62a1d69ec19b997ddce755685: lab/factory/work/ENT26-A1/W1-ENT26-A1-recovery-r2312-20261217/checkpoint-1-evidence.json
- c08b22be44afd0a48ec681a9e7d9350869d90974: lab/factory/work/ENT26-A1/83584171-83a5-487b-b391-4dffd21cc584/primary-n16-summary.json
- ac38ef21a7ecea0b1a2401eafb2a9195551f0b8b: lab/factory/work/ENT26-A1/83584171-83a5-487b-b391-4dffd21cc584/shifted-n16-summary.json
