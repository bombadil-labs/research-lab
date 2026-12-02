# COINV26-A1 — When an operator survives a quotient

Exact frozen option COINV26-A; delegated W3 selection r984; W3 substantive design contributor, W1 administrative planner. Independent review excludes W3 and all actual investigators/adopted contributors. One documentary unit followed by exact independent review and terminal synthesis.

## Question
What does the written theta/real-coinvariant construction actually forget, and which commutation hypotheses let another operator act on the quotient without confusing it with the simultaneous eigenspace?

## First test (verbatim)
One documentary audit at CocoSgt/riemann-hypothesis-lean@7cbf7a0c32fca1badf05931879a37c3f8a2b03b4. Begin src/ReciprocityTheory/ThetaSummability/RealCoinvariants/CoinvSubLeComap.lean (33d8deeb35bd35811cc4d049cbc9cadc96c68af1) and src/Formalism/LocalToGlobal/ThetaOperatorCommutation/RealTh.lean (ec3ae66abc900fc3fa61420138972ed8afd9c8ed). Read GlRelZero.lean (734708b77bf92f8463e3d75866c8117fd262092c) and src/Formalism/PeriodIntegrals/JointBlockShapes/JointShape.lean (702d3e725fb0e3397d9d894dfdbe86e4143b11ee) for declared oscillator/commutation and harmonic/weight interfaces. Follow at most two directly relevant defining/consumer files (six total). Trace coinvSub, jointEig, Coinv, coinvSub_le_comap, coinvOp, act1, chiTr, polChi, jHarm, ThC and thMkC; distinguish supplied commutation from actual specialized proofs, and identify exact consumer only if directly pinned. Control: preserve that range-sum quotient and kernel-intersection are different types; do not assert equal dimensions, an isomorphism, necessity of full commutation, or actual global theta/RH dependency without exact evidence. No new derivations or trials.

## Stop (verbatim)
Stop at six files or earlier if source-local mapQ and specialization cannot be typed or prior evidence already supplies the exact explanation. Close after one audit and independent exact review. No new mathematical theorem, finite controls, compilation, broad dependency hunt, reopening B2, global proof claim or follow-on.

## Expected insight
A typed reader's account distinguishing joint eigenspaces, coinvariant quotients, commuting-operator descent, and what is supplied versus proved in the theta specialization; any missing relation stays explicit.

## Difference from prior work
RH26-B2 studied a defect of preserving intersections under a fixed image and its exact local-gluing null control. This is a distinct source-defined range-sum quotient and preservation theorem, not a search for the stopped B2 intersection-of-images square. HP26 finite spectral quotient concerned a normalized bottom eigenspace, not this operator-family quotient. GERM26 concerned integral witnesses and evaluated field equality, not this quotient. No stopped route is reopened.

## Graph contribution
Potential scoped source-local quotient-descent guard, only if existing operator-change-of-representation methods do not cover it; otherwise no new method or edge. No claimed measured graph benefit.

## Budget and novelty
One bounded documentary unit, six files maximum, exact independent review and terminal synthesis; no paid compute.
Known linear algebra and existing written Lean, explanatory only. Success requires actual source-specific distinction and guard ledger, not a generic account of coinvariants.

## Immutable reference-only evidence
- Authorization: bombadil-labs/research-lab@4b9aa6145363da8b64f169b2a98b8512511a9be8:lab/factory/proposals/exhaustion-20261202-r981/W3-ideate-post-germ26-20261202-r981-v1/PROPOSALS.json
- Authorization: bombadil-labs/research-lab@c2a1dd80de1b20e928c8daa11866a985011cd913:lab/factory/STANDING_QUESTIONS.json
- RH26-B3-R-9d0807ae-S: bombadil-labs/research-lab@dec4294edef3b067a5fe392e56b1a4b613cc4331:lab/factory/decisions/RH26-B3-R-9d0807ae-S/W2-RH26-B3S-20261125T0225Z-v1/REPORT.md
- HP26-P2-R-da5a94aa-S: bombadil-labs/research-lab@4de8f147916bdcc82124267fb22594306cfd4624:lab/factory/decisions/HP26-P2-R-da5a94aa-S/W1-HP26-P2-synthesis-20261126T0702Z-v1/REPORT.md
- RH26-B2-R-bac17d47-S: bombadil-labs/research-lab@7ef6fa9f59bf2f87b4de9c3e5bc48f86bcf0e072:lab/factory/decisions/RH26-B2-R-bac17d47-S/W3-RH26-B2S-20261124T1745Z-v1/REPORT.md
- GERM26-A1: bombadil-labs/research-lab@545aa3d66923495b06a018e5df5ba1adb174407b:lab/factory/work/GERM26-A1/W2-GERM26-A1-20261202-r971-v1/REPORT.md
- GERM26-A1-R-545aa3d6: bombadil-labs/research-lab@e5107de167c6fb956082b57bec0066158e3b727e:lab/factory/reviews/GERM26-A1-R-545aa3d6/W1-GERM26-A1-review-20261202-r976-v1/REPORT.md
- GERM26-A1-R-545aa3d6-S: bombadil-labs/research-lab@988fd52accc0c24cbe9027bb273866bcce42a88a:lab/factory/decisions/GERM26-A1-R-545aa3d6-S/W2-GERM26-synthesis-20261202-r979-v1/REPORT.md

W1 checked the two initial external locator blob identities, not their mathematical contents; both match. Count these within the six-file cap. No additional hypotheses, new derivations, experiments, compilation, or expanded design. No global theta/RH dependency claim.
