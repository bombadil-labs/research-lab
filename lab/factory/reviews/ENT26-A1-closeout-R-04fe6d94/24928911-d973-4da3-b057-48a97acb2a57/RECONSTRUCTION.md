# ENT26 closeout: independent reconstruction, stage 1

V2; exact task ENT26-A1-closeout-R-04fe6d94; target 04fe6d941c28adad06436aebe7c2a425f8ad46e4; accepted admission r2325. Frozen design 6312840363b07bff17315468b08109b398686659, PACKET-ENT26-A1.md; program d6e3f30fd6072000104bad0c7ee445f0879885c7. Preserve original design, issue formulation, W1/W2 executed checkpoints and W3 exclusion. No detailed author result values or implementation read before reconstruction; canonical headline, source titles, result identity/contributor/source fields and supplied calibration claim were exposed. Not blind or fresh context.

## Executed checks

Local Python 3.13.5, NumPy 2.3.5; OPENBLAS_NUM_THREADS=1 python reconstruct.py > reconstruction.json. Independent script transcribed to 4eb601865460ecccccf7abe9acc149193a999a1d. It computes 204 joint-count digests, lag curves, class counts and size histograms, collision representatives and fit tables. Local script SHA256 reported 531d4df987f09d493200677994fd25c681d10935986a969dacf245c93ddde723; raw generated JSON SHA256 reported 30e1521115d1706fc5e48146c5d2807a58c9e5971248c4588b6ce34ef7f7405b. IMPORTANT provenance limitation: fetched script text visually agrees and length 4307 agrees, but returned Git blob 5904e1c416fdaf84692db866d2f085d67e5ec81e differs from local git hash-object 8ce3705a4930614926d36cc190b2522bd4261559; SHA256 computed on connector text a992712d2166c2e52ff01aaa275917b0c6f8e8790ebdac5e49e627a817f5ecdb also differs. Do not claim byte-identical replay. Treat this as an unresolved transfer verification discrepancy; rerun pinned code and reconcile before final verdict. No external paid computation.

All nine ordered phase-pair histograms agree between direct three-bit rotation and XOR edge sensor; full trace classes 8 versus 4; residual entropy 0 versus 1 bit. Complement 000/111 is a permanent edge collision. Pairwise laws alone do not identify full-history information. Sensors are not nested.

For the frozen nonlinear rule locally enumerated all 256 and 65,536 states at N=8 and N=16, both origins, b=2,4,8; verified permutation, nonlinearity/nontransport witness (input 3 changes Hamming weight), pointwise adjacent-count nesting, stationary marginals by permutation, zero-lag-factor equivalence, partition refinement and canonical partition equality. Integer counts prior to floating entropy calculations.

Primary train/heldout MAE N16 origin 0:
z | train | heldout
---|---:|---:
0 | .2368129144 | .2892048641
.25 | .2563177385 | .3468394165
.5 | .2560798320 | .3390613320
.75 | .2587280019 | .3538982770
1 | .2425160210 | .3080838069
1.25 | .2497791588 | .3506184087
1.5 | .2565788051 | .3490636851
1.75 | .2589271443 | .3593814298
2 | .2537860515 | .3549450589

Train selects z=0, heldout .289205 (threshold .10 and required .02 improvement over both z=0 and z=1). Primary shorter t=1..8 at frozen z gives .289333. No positive discriminator. At frozen z=0, heldout MAE N16o1 .2223082322 (z=1 .2677828085), N8o0 .2316497355 (z=1 .2646187624), N8o1 .1768115735 (z=1 .2341092901). All fail .10 and cannot improve on z=0 itself. Local alternative selections printed are diagnostics, not reselected hypothesis tests.

## History distinguishes alignment

| N, origin | final classes b=2/4/8 | U bits b=2/4/8 | first equality P_t=P_(t-1) |
|---|---|---|---|
| 16, 0 | 18463 / 15600 / 10345 | 2.666748046875 / 3.333984375 / 4.822416751716 | 8 |
| 16, 1 | 46413 / 20720 / 11173 | .742366736657 / 2.649916305374 / 4.706210247196 | 8 |
| 8, 0 | 135 / 120 / 51 | 1.34375 / 1.71875 / 3.054840234443 | 4 |
| 8, 1 | 213 / 136 / 51 | .394607617221 / 1.430264600328 / 3.054840234443 | 4 |

Fixed point follows from P_(t+1)=P_0 meet E^-1 P_t. Canonical first-index labels compared, not merely class counts or entropy. P_7=P_8 for N16, P_3=P_4 for N8. N16 b=2 origin 0 witness states 1,2; origin 1 states 1,32768. Shift changes sensor/gate alignment, not evidence of global scale-time symmetry.

## Counterevidence and changed belief

Precommitted clock-stretch fit fails on independently computed primary cell and short window. Shifted origin retains more history information; scalar lag fit does not certify recovery. Supports direction of canonical headline negative result, not yet its detailed arithmetic or reporting. No final scientific verdict.

## Scope and next test

Bounded reconstruction of frozen nonlinear model and calibration. Not a new science or larger sweep. Did not compare W1/W2 pinned stored counts, methods, closure stage conventions, transport/shuffled/identity/swap controls, b=1 diagnostic or scale-history contingencies. Do not treat unexecuted controls as passed. Next compare exact author result, source counts/fit definitions, closure conventions, omissions and review methods; reconcile executable transfer integrity discrepancy. No continuation beyond exact admitted closeout authorized.
