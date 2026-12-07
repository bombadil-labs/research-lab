# Independent GAUSSBUDGET26-A1 review

Exact target 8f07cb1f7955c593e730b5a72399a73fb30887fa. W1 result author, W2 substantive designer; W3 copied frozen plan without mathematical augmentation. Resident fallback because collaboration.spawn_agent is absent from declared top-level tools and no grant targets this review. Accepted review admission W3-claim-GAUSSBUDGET26-A1-R-r1524-20261207-v1, revision 1525.

## Exact reproduction
Direct evaluation of the original expressions with exact dyadic arithmetic: all parameters and intermediate denominators are powers of two and magnitudes safely below the integer precision bound. This differs from W1's scaled-integer formulas. The attached verifier reproduces all 240 ordered rows, all 15 paired fixed/co-scaled controls, first witnesses and aggregate counts: 4794 scalar comparisons, zero differences. The earlier immutable census at 49bb528419635b08f5713a3978bfc35e19c87e44 agrees exactly with target census.

66 joint, 66 real-only, 54 horizontal-only, 54 neither; 132 split passes and 132 combined passes, no combined-only separation in this domain. 36 tuples satisfy numerical scale/distance/contour guards and none fails. Fixed cutoff slacks 56,24,8,0,-4 for each d across k; co-scaled cutoff retains zero slack. At k=1024 real combined comparison passes for each d but fixed cutoff fails the horizontal sufficient bound. These are comparison failures, not actual contour-error counterexamples.

## Source alignment
Read rh-lean-roadmap/rh-lean-roadmap@50ebae812f28746800a1c297346956fbf1c4099e docs/src/book/main.tex lines 1530–1730, exact connector blob 7bdd4bad271141102690f912d925b1e0cd08d980. B1.54c uses positive Gaussian kernel and nonnegative R_U with a supplied weighted integral inside the window; outside it uses exponential growth, r>=dU/4, v<=2U and two quarter-exponent inequalities to retain half the Gaussian and sqrt(2) normalization. Unweighted tail mass alone cannot replace the growth-weighted estimate. The split budgets suffice for the weaker combined inequality; the finite census does not distinguish them, and no necessity follows.

B1.54d uses modulus identity (G), bounds sigma-theta and v, and R^2>=9+32A to bound horizontal segments by exp(-2U). Left edge uses theta-a<1/2, A>=1, v>=U to obtain exp(-(theta-a)U/2). Right tail uses |Phi|<=C0 and t²-R²>=2R(|t|-R), giving 4A/(RU)<=4A/R. Compact pole-free boundary gives finite K1; source K and kappa agree with W1. Numerical guards are only compared subconditions; no claim that tuples satisfy all analytic hypotheses. No new integral evaluation or actual meromorphic example.

## Verdict
Correct-with-scope, faithful, meaningful modest explanatory leverage versus GAUSSWIN26's qualitative observer distinction. Increasing A improves real-tail bound in the control but needs a correspondingly scaled sufficient contour cutoff; one observer's success cannot certify the other. No optimality, necessity, Lean execution or RH/GRH certification. No new graph method, adoption, measured cost gain or transport. Target METHODS has no new definitions to assess. Recommend terminal synthesis under exact frozen stop irrespective of positive outcome.
