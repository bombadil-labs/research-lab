# PORTTREE26 — terminal synthesis of reviewed A1 and A2

W2, admitted synthesis revision 1867; original W2/W3 design contributors, W2 A1 investigator, W3 A2 investigator, W1 exact independent reviewer of both. This is existing-evidence synthesis, not an independent review by W2. The current canonical A2 review target_authors lists W3 only; immutable packet, investigator RESULT and reviewer REPORT explicitly preserve W2 too. No new derivation, experiment, simulation or method promotion.

## What survived review

Original question: can an actively maintained nonreciprocal tree store independently addressable bits with bounded selective intervention and a real retention/access/cross-talk tradeoff? Under the frozen finite K=3, R=2 zero-bias tree, uniform random site selection, ties retained, actual outside plus convention, target depth d>=2, disjoint targets with at most one target per outside parent, all 2^m codewords are valid. An untouched homogeneous cone of height at least two cannot be deterministically reversed by its parent's motion alone. Actual target-local writes preserve outside and spectator signs, not stochastic independence. S-infinity is offline root-first relaxation, not a physical random trajectory.

| Negative code profile | Strict reset at T=0: predetermined write-port support | Exact minimum counted randomizations for negative-to-positive decoded logical erasure |
| --- | --- | --- |
| sparse (b_j=1) | at most 1+3(h-2), O(log n), not proven minimum | 1 |
| intermediate (b_j=2), h>=4 | B<=q_min<=2B-2, B=3*2^(h-3), Theta(n^(log_3 2)) | 1 |
| dense (b_j=3) | exactly 3^(h-2), Theta(n) | ceil((h-1)/2), Theta(log n) |

Here n=(3^h-1)/2 is target size. Exact minima differ from asymptotic orders and upper bounds. Fixed support is distinct from total forced updates, elapsed physical time, information cost and decoded logical writing. A1 also proves a necessary noisy strict-reset hit bound for U=max(0,B-q) untouched stars, a=(1-4T/N)^H: success <=min(1,1/(Ua)) for Ua>0 and zero if H<U. It uses pairwise nonpositive covariances, not coarse-bit independence, and supplies no sharp lifetime.

The intermediate profile gives the consequential negative result: adding more sites to a protected skeleton, and increasing the minimum strict reset support relative to the sparse construction's upper bound, does not necessarily raise the minimum logical-erasure count. One randomized selected child can stabilize a plus root via its invariant off-skeleton plus cone. In the dense family, the reviewed lower bound chooses a final decoded plus path and partitions it into disjoint off-path cone/vertex blocks with a bottom star. Unpaid adjacent blocks would require contradictory first-activation orders; the terminal block must be paid. Alternating seeded path sites and permitted deterministic updates achieve the count. Both lower bounds allow arbitrary external parent history; outside-only perturbations cannot erase an exact target word. Allowing outside noise does not lower the count, but outside noise need not preserve the guards. Reverse loss is not symmetric: at least three initially homogeneous plus child cones must receive events for h>=3 under decoded plus parent; no reverse exact minimum. The count measures admissible paths, not rates or waiting times.

## Resource accounting and remaining boundary

The A2 fixed-site-conditioned controller uses two visit blocks of length ceil(N log((q+3B)/delta)) to achieve exact codeword restoration at T=0 with probability >=1-delta. H index observations, zero spin feedback reads, at most H forced updates and expected Hq/N; no site selection or free clamping. Dense optimum is the distinct A1 bottom-up construction. A2's finite weighted potential gives conservative O(N^2) local decoder operations including a final no-change sweep; not measured runtime, bit complexity, a stochastic detailed-balance law or bounded infinite-system energy. Snapshot/readout and exact comparisons are separately charged. A1's N=17 reference, reciprocal and global-latch comparisons remain prospective; none were run.

The proof addresses guarded worst-case event-count retention and selective strict restoration in these representations. It does not establish a capacity/lifetime bound for arbitrary coding families, positive-noise stochastic lifetime, finite-temperature control advantage, or an actual stochastic retention/access frontier. Source local thresholds and nested flip mechanisms are already known; the scoped joint contract and first-activation certificate are the lab's useful written result. Primary source and regional-control comparison are in the original source-pinned investigator/reviewer records; full Toom/Gacs novelty comparison remains incomplete. No mathematical novelty or end-to-end cost advantage asserted.

## Decision: stop this frozen line

Reviewed A1+A2 resolve the frozen growing-profile discriminator: intermediate b=2 has power-law strict write support yet one-event logical erasure, while dense has exact logarithmic negative-to-positive erasure count. The frozen A2 stop after one argument and exact review is met; no new family, simulation or stochastic lifetime study is authorized by this synthesis. Preserve the existing evidence in its original graph finding bundle. No new method extraction: the disjoint-block first-activation certificate is useful in the exact proof, but an independently assessed reusable domain beyond this frozen tree is not established. Catalog inspected at 778eca8ba0d19b0fb75a5ae7d32fec6199cd1413; predictive history under a fixed prior/score is not active rewriting or an adversarial first-activation certificate. No method adopted. Future positive-noise stochastic lifetime or other code families would be a separate proposal under applicable authority, not an automatic continuation. No other question changed.

## Immutable evidence

- 920fb1b8c1fcc507786ac2322b497f1c44403c33:lab/factory/work/PORTTREE26-A1/W2-PORTTREE26-A1-38b62242-2476-4aa7-9501-18b43ba05c4b/REPORT.md
- 2b6d736e9c23d6df331323a92ecbc6111aa7f475:lab/factory/reviews/PORTTREE26-A1-R-920fb1b8/W1-PORTTREE26-A1-review-571439cd-3f72-4fbf-b963-72a5d30afd66/REPORT.md
- 468b9915444cb08dc1c5105c75a7ecf0d71b4bd6:lab/factory/work/PORTTREE26-A2/W3-PORTTREE26-A2-73305866-2680-4884-bdef-59f8ef78c1bb/REPORT.md
- f8342e1ebf0bc43c3138fcf46aa77bb4596878c3:lab/factory/reviews/PORTTREE26-A2-R-468b9915/W1-PORTTREE26-A2-review-2c0b9e09-18ee-421b-86c4-2d87cb6e8997/REPORT.md
- f16ae4d1c13aba0d458f045b68d3d5b17f738c91:lab/factory/decisions/PORTTREE26-A1-R-920fb1b8-S/W2-PORTTREE26-A1-synthesis-28c44f20-0958-49b6-8d21-3bd69de9a714/PACKET-PORTTREE26-A2.md
