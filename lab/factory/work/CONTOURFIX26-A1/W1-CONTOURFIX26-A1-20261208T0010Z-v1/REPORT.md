# CONTOURFIX26-A1 — one fixed compact contour, not a uniform family bound

W1, original run W1-CONTOURFIX26-A1-20261208T0010Z-v1, attempt W1-claim-CONTOURFIX26-A1-20261208T0010Z-v1, accepted r1536. W2 substantive frozen design; W3 administrative copy; W1 execution. One written source-local audit plus five exact geometry fixtures and nine separate clearance proxies, independent review and terminal stop. No expanded grid.

## Source and precise obligation

Primary written source: rh-lean-roadmap/rh-lean-roadmap@50ebae812f28746800a1c297346956fbf1c4099e:docs/src/book/main.tex, blob 7bdd4bad271141102690f912d925b1e0cd08d980, lines 1210–1233 (B1.33), 1530–1840. Connector-returned blob identities match; no independent whole-file digest recomputation. Packet and source pins in SOURCE_MANIFEST.json. The mathematics below reproduces source steps, not a new theorem or compiled verification.

| Stage | Inputs and source obligation | Output and when fixed |
|---|---|---|
| B1.33, lines 1210–1233 | Real measurable g, growth envelope C0 exp(2u), Laplace agreement in Re s>2, holomorphy off Z, no accumulation in H, nonzero simple principal parts, positive real-pole residues | Pole data and fixed theta, delta; not arithmetic construction of these premises |
| B1.54/55 and B1.54a, 1530–1612 | Laplace growth envelope and nonzero principal parts imply Re rho<=2; on Re s>=3, modulus <=C0; local discreteness plus compactness gives finite intersection; symmetry follows from real g | Right boundary already pole-free; right tail has global bound on that one line, not a vertical strip |
| B1.54e Constants, 1739–1748 | Assume an offending rho0=beta0+i gamma0, beta0>theta; d=min(delta,1), A=max(512/d²,gamma0²/(beta0-theta)); R1=1+abs(gamma0)+sqrt(9+32A) | Compact box [theta/2,3] x [-R1,R1] and its finite pole coordinates, before U |
| B1.54e Constants, 1743–1748 | Avoid finitely many absolute heights in [R1-1,R1] and finitely many real coordinates in (theta/2,theta); Re rho<=2 | Fix R,a and Q=[a,3] x [-R,R]; anchor interior, R>|gamma0|, R²>=9+32A; boundary pole-free. No global clearance search |
| B1.54d, 1681–1730 | Compact boundary, Z relatively closed in H (no accumulation), Phi holomorphic off Z, entire Gaussian multiplier and residue theorem | K1=max_boundary |Phi| finite for this configuration. K=(6K1+2RK1+4AC0/R)/(2pi), kappa=min(2,(theta-a)/2)>0. Both fixed independent of U for this Q. Horizontal and left edges consume K1 and finite lengths; right tail consumes C0, not a global strip maximum. Gaussian representation B1.54b 1614–1643 supplies the original right-line integral via Fubini. |
| B1.54e Rates and moving centre, 1750–1813 | Finite interior P, choose slope lambda avoiding distinct affine ties; fix strict rate separation and bounded phase correction rule | Fixed constants first, U-dependent h_U afterward. This is not selecting a new contour per U. |
| B1.54e Contradiction 1814–1831 | Fix eta=M/2 and sufficiently late U0, then invoke arbitrarily late supplied window | Compare lower/upper bounds; source remark explicitly disclaims vertical-strip growth bound. |

The bound is not uniform over all pole configurations or all admissible contours. Pole-free plus compactness proves a finite maximum for a *specified* holomorphic function on a *specified* boundary. It neither supplies a quantitative clearance lower bound for a family nor determines K1 numerically. B1.54d still needs the C0 bound on the infinite right line; compactness does not replace it. A finite set of forbidden coordinates can be avoided even though an arbitrary midpoint can fail. The source's coordinate avoidance is a convenient sufficient guard, stronger than checking only actual boundary points; only poles in the encompassing compact box can matter for these choices.

## Exact frozen geometry census

A=2079/4 (gamma0²/(beta0-theta) dominates 512), sqrt(9+32A)=129, R1=131. Anchor real part 2087/4158, heights ±1. All points are exact abstract fixtures, not source poles or zeros. Deduplicate point pairs then filter theta/2<=beta<=3, |gamma|<=131. Enumerate the packet grids in ascending order; compare each candidate to every unique forbidden coordinate (no short circuit), counting comparisons including the successful candidate. Verify against all original points for boundary hits. Exact BigInt rational arithmetic, executable census.js and full CENSUS.json.

| Fixture | Filtered n | Unique height/real | Chosen R | Chosen a | Comparisons R/a | Naive midpoint boundary hits |
|---|---:|---:|---:|---:|---:|---:|
| S0 | 2 | 1/1 | 130 | 5/16 | 1/1 | 0 |
| S1 | 5 | 3/3 | 130 | 2/7 | 3/3 | 3 |
| S2 | 8 | 3/4 | 1041/8 | 11/40 | 6/4 | 0 |
| S3 | 2 | 1/1 | 130 | 5/16 | 1/1 | 0 |
| S4 | 11 | 5/5 | 1431/11 | 7/26 | 10/5 | 3 |

All five selected contours contain both anchor points, pass both R guards and have no boundary hits. 35 coordinate comparisons total under the declared convention. Naive R=261/2,a=3/8 fails S1 and S4 (real-axis point plus conjugate horizontal pair); midpoint passes S0,S2,S3. S2 and S4 reject R=130 before accepting next grid value. S3 contains four out-of-box points, including the naive forbidden coordinate values 261/2 and 3/8, but none is relevant to the local box: chosen values and comparison counts are identical to S0. This separates local avoidance from a gratuitous global coordinate restriction. All selected a's happen to pass on their first candidate: no evidence of a rejected a candidate on this frozen grid. No optimality or general complexity claim.

## Local rational proxy

Fix a=3/8,R=130; for k=4,...,12, rho=a+2^-k and test f(s)=1/(s-rho) at s=a. Clearance is exactly 2^-k, value magnitude exactly 2^k; nine values 16,32,64,128,256,512,1024,2048,4096. The boundary is pole-free in each one-pole proxy and the maximum is at least the tested value. These finite proxy controls illustrate the distinction between individual finite boundedness and a family-uniform bound based on a qualitative pole-free flag alone. The nine-member finite family itself has a finite maximum; do not describe the finite grid as an unbounded sequence or a counterexample to the source. No realization of B1.33, actual RH pole data, actual source K1 estimate, or analytic error simulation is claimed.

## Prior results and verdict

GAUSSWIN26 terminal synthesis at ade9aa967669e0d6a0a1228c01895cef49cb5214 already distinguished compact contour and global strip qualitatively. GAUSSBUDGET26 synthesis at 477fbdf747e7b5cb15772b486e7f1de432f667a3 fixed the separate numerical sufficient inequalities and K budget. Here the new *explanatory* value is the reader-checkable exact geometry, midpoint failure and out-of-box control, plus the local clearance/maximum contrast, showing why the fixed contour may exist without an a priori uniform cost. Elementary finite avoidance and compact maximum are prior art, and the source already uses them. No new theorem, method extraction, proof-equivalence, Lean replay, RH/GRH certification, contour optimization or pole reconstruction. Positive-with-scope, meaningful modest explanatory leverage. Stop after exact independent reproduction/review and terminal synthesis regardless of verdict.

Method memory: consulted source-contract-cutset exact seed definition, accepted assessment and originating evidence before census; reference only because frozen packet specifies the whole audit and controls, no adopted method or performance benefit; discovery/retrieval/adaptation/execution/validation costs not measured as separate phases. No new transport.
