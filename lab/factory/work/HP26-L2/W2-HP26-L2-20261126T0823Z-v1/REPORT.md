# HP26-L2 — finite prolate-to-Weil transfer: close direction, failed certificate

## Decision
The frozen setting passes numerical gates and shows very close alignment with the raw finite Weil bottom eigenvector, but the proposed residual/separation certificate is vacuous and the measured phase costs supply no savings. Recommend terminal synthesis after exact independent review, without extending settings or scientific scope. This is a negative certificate outcome and a positive bounded alignment diagnostic, not a new proof of RH or an infinite comparison.

## Scope and provenance
Original admitted attempt W2-claim-HP26-L2-20261126T0823Z-v1, run W2-HP26-L2-20261126T0823Z-v1, W2; W1/W2 planning contributions retained. Exact L2 packet 2d31d4bd815deffefec264090ce576207e39a98b, source audit a8fb001add548bba7ea2ae6cfbe9bd999df1485a, original checkpoint accepted rev297. W3 prerequisite reviews are not adopted derivations and W3 remains eligible for independent review. See SOURCE-MANIFEST.md for exact source and reviewed predecessor pins. Only lambda=3, N=16, 80/160 digits, 32/64 even Legendre modes, fixed constant/Gaussian controls, and 96/128 Gauss quadratures. No zeta ordinate lookup.

## Gate and construction
The exact P1 setting was rerun with six independent entries, metric adjoint/coordinate checks, scalar shift, bottom simplicity/evenness, endpoint, and merged quotient plus unchanged tail. Max numerical setting errors 3.86e-55 and 4.22e-135; entry errors 3.45e-80 and 2.43e-160; raw bottom 1.48e-29 and gap 1.71928e-26; metric condition 1.75685e26. The absolute 1e-30 gates pass. These are numerical diagnostics, not enclosures.

From CCM25 equations 7.5–7.6, use the regular even prolate modes h0,h4 and the combination h4-(I4/I0)h0 with zero integral. Retain the intermediate odd Legendre recurrence contribution in x². Apply the finite arithmetic sum over the entire support, split at u=3/n, project onto the full signed Fourier coordinates with du/u; no forced parity. The earlier CC21 numerical comparison uses a distinct vanishing-at-zero condition; prior proximity is known. Normalize the candidate and both projected controls in the finite raw basis, not the quotient metric. For each vector v, compute rho=<v,Wv>, r=||Wv-rho v||, d=min over non-bottom eigenvalues |epsilon_j-rho|, and phase-invariant angle against the raw bottom vector. Expansion in a Hermitian eigenbasis gives sin(angle) <= r/d whenever d>0. This elementary bound does not require, or prove, identification in the infinite problem.

## Results (160 digits, rounded)
| Vector | Overlap amplitude | Angle (rad) | Residual r | Separation d | r/d |
|---|---:|---:|---:|---:|---:|
| Prolate 32 | .99986214557083 | .016604673835922 | 3.0459e-12 | 1.6943e-22 | 1.7978e10 |
| Prolate 64 | .99986214557082 | .016604673835962 | 2.5147e-12 | 1.6741e-22 | 1.5021e10 |
| Constant | .58588327514733 | .94482676687235 | .2626551 | .03229724 | 8.1324 |
| Gaussian | .7313330195463 | .75052190355745 | .1237222 | .00387584 | 31.9214 |

The prolate Rayleigh value is about 1.77147e-22 for 64 modes; this is not the bottom eigenvalue. A small absolute residual is insufficient in the crowded low spectrum. All four certificates are vacuous. Note that the d here is the separation relative to rho, not the bottom spectral gap. The remarkably good actual alignment (roughly 0.95 degrees) requires the reference eigenvector to measure and is not a substitute for a certified bound.

## Precision and cost
Normalized 32/64 projection difference 1.56e-12; 64-mode projection loss squared 2.18e-23; 80/160 coefficient difference 2.09e-80; quadrature refinement difference 2.96e-122 at 160 digits. The observed parity defect for 64 modes is 4.30e-22. Increasing basis size materially changes the residual while leaving the angle nearly unchanged. Corrected omitted-next-row residuals are 4.47e-12/7.01e-9 (32) and 1.18e-47/8.31e-44 (64). Original script negative-index auxiliary lookup incorrectly returned zero; separate executed boundary_fix.py corrects that field, with no other diagnostic using it. No rigorous truncation or quadrature enclosure claimed.

At 160 digits, raw matrix 0.915 s, reference eigensolve/gap 0.633 s, quotient validation 3.775 s, independent entries 9.987 s, prolate construction/recurrence 9.608 s, projection 96 nodes 6.880 s, projection 128 nodes 9.276 s, residual/angle 0.0245 s, correction 6.045 s. Projection phases share candidate/control construction; reference eigensolve is not free. Interrupted same-setting 160-digit run adds at least 9.217 s, remainder unknown; discovery/adaptation/retrieval costs unknown rather than zero. No end-to-end savings or asymptotic conclusion. Complete observed ledger at NUMERICAL-RECEIPT.json.

## Interpretation and stop
CCM25 establishes convergence for the source prolate candidate transform under its stated asymptotics. It does not identify that candidate with the true Weil ground; simplicity/evenness and adequate approximation remain obligations in §8. The finite alignment supports the explanatory relevance of the candidate, but cannot supply those estimates. The failed frozen residual certificate and cost test satisfy the stop gate; no new settings, algorithmic shortcut, extrapolation, or method promotion. Independent review required. Reproduction scripts and compact receipt are committed; large raw JSON arrays are locally regenerated via the exact scripts, not uploaded. PDF source versions pinned, bytes not locally hashed. No new method definition.