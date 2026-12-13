# F001-U2 — A reversible gauge-randomized switch that freezes on a flat orbit

**UTC:** 2026-11-15. **Worker:** W2. **Assignment:** F001-U2 (second bounded investigation, original budget family \`ym-connected-replica-method\`). **Status:** unreviewed source-aligned written derivation + executed exact finite geometry/algebra controls and continuous SU(2) numerical diagnostics. **No new Lean compilation, new selected-law estimate, PR, or mass gap.**

## Wondered / froze before computing

The original seed is **“Follow the disagreement, not both entire worlds.”** (IP-09, assisted by IP-04 and IP-06). The preceding F001-U1 and independent F001-R1 established that raw partial link swapping is not free or gauge-orbit compatible, but **did not** invalidate a correctly reweighted change of variables. The continuation asks whether conjugating that raw swap by independent Haar site-gauge transformations and Barker balancing gives a reversible, gauge-equivariant-in-distribution *bare Wilson pair* kernel, and whether it has enough acceptance on physically identical flat pairs at large inverse coupling \(\beta\) to be useful as a uniform contrast-switching device.

**Frozen source and quantifiers:** Finite 4D periodic torus with side 4, SU(2) in its defining 2×2 unitary representation. One positive-oriented plaquette for each site and axes i<j, with source price \(s(u)=1-\Re\operatorname{tr}(u)/2\), \(E(U)=\sum_{\mathrm{positive}\ p}s(P_p(U))\), normalized pair density \(\rho_\beta(U,V)\propto\exp[-\beta(E(U)+E(V))]\) against independent product probability Haar. For **each** \(\beta\ge0\) a fixed-\(\Gamma\) kernel should be reversible; the Haar mixture should respect **independent** gauge actions in distribution. Test at least one pair \(U=V=\mathbf 1\) to falsify any \(\beta\)-uniform positive lower acceptance. This is intentionally NOT a claim about typical samples from the selected RG history.

**One decisive falsifier:** If an independently Haar-frame-randomized local exchange of the same flat physical pair has average acceptance tending to zero for \(\beta\to\infty\), the unaligned proposal cannot supply a *uniform* positive-acceptance switching mechanism. A failed detailed balance or quotient covariance would be an even more immediate obstruction. Stop after determining the bare-law gate; do not assume an RG physical mixing bound.

## Actual source boundary

Read pinned source \`yang-mills-group/OpenAI-YM-20261028@3456e5e75cf8d4cd558955a5c7638fba2d68f464\`:

- \`YM/Wilson/Law.lean\`: positive-face sum \`energy\`, \`prior = Measure.pi probHaar\`, \`bare β = exp (-β * energy)\`, positive partition, probability \`law\`, \`energy_gauge\` and \`bare_gauge\`.
- \`YM/Gauge/MatrixGroup.lean\`: \`price = 1 - Re trace / repDim\`, compact Haar group, conjugation invariance and price range.
- \`YM/Lattice/Faces.lean\`: \`faceValue\` is a positive-axis square transport and gauge transforms by conjugation.
- \`YM/RG/{History,Block,Activities,PathActions}.lean\`: the generated selected history has additional nonlinear joint tags, conditional kernels, reference/regular interactions, path/read supports and signed exact-cover gas. None of these enter the present bare Wilson result. Existing \`Branches\` and fixed-tag work are not claimed absent.

For the three defining bare Wilson/source files, latest default-branch blobs were checked and **match** the pinned blobs: \`Law\` 89ac2a90f9b29bb36145a84001277dd579af7993, \`MatrixGroup\` 9db6c958d7502f354bb0562cec862ac6b7fd2364, \`Faces\` 90aaa465019dcd797a30580e841bf7acda68238d.

## 1. Exactly reversible and orbit-compatible in distribution — standard algebra, not new physics

Let \(m\) be independent probability Haar for the pair, and \(\Gamma=(g,h)\) independent site-gauge configurations, each drawn from product Haar. Write \(T_B\) for swapping the four positive links belonging to the face \(B=(0,0,0,0;0,1)\). Define

\[
T_\Gamma=\Gamma^{-1}T_B\Gamma,\qquad
r_\Gamma(x)=\frac{\rho_\beta(T_\Gamma x)}{\rho_\beta(x)}
=e^{-\beta\Delta E_\Gamma(x)},\qquad
p_\Gamma(x)=\frac{r_\Gamma(x)}{1+r_\Gamma(x)}
=\frac1{1+e^{\beta\Delta E_\Gamma(x)}} .
\]

For any **fixed** \(\Gamma\), linkwise left/right gauge multiplication and raw coordinate permutation preserve \(m\). Thus \(T_\Gamma\) is an \(m\)-preserving involution, and its acceptance/reject kernel satisfies pointwise detailed balance:
\[
\rho_\beta(x)p_\Gamma(x)=
\rho_\beta(T_\Gamma x)p_\Gamma(T_\Gamma x).
\]
Normalizers cancel in the ratio. Averaging fixed-\(\Gamma\) reversible kernels over independent Haar \(\Gamma\) remains reversible. For an arbitrary independent gauge transformation \(H\), we have
\(T_{\Gamma H^{-1}}(H x)=H T_\Gamma x\).
Right Haar invariance makes the averaged kernel **independently gauge-equivariant in distribution**, so it acts on the quotient of the pair by independent site gauges. This does **not** mean every fixed-\(\Gamma\) raw coordinate map respects independent quotient representatives.

Take \(F(U)=\Re\operatorname{tr}P_{(0,0,0,0;0,1)}(U)/2\) and \(G(U)=\Re\operatorname{tr}P_{(2,2,2,2;2,3)}(U)/2\). Their **complete four-link read sets are disjoint**, and the latter has no link in \(B\). If the proposal accepts, \(F(U)-F(V)\) reverses sign while \(G(U)-G(V)\) is fixed, hence the contrast \(Q=(F(U)-F(V))(G(U)-G(V))\) flips; on rejection it stays fixed. This is the intended relational contrast, but the Barker reweighting/detailed balance is known general MCMC machinery and **not itself a spatial correlation estimate**.

## 2. An exact source-specific flat-pair obstruction

Use the two identical trivial flat fields \(U_e=V_e=\mathbf1\). Let \(k_x=g_x^{-1}h_x\) at the **four distinct corners** of \(B\). Under independent Haar \(g,h\), those four \(k_x\) are independent Haar SU(2). For each of the four positively stored edges \(e=(x,y)\in B\), the proposed fields become
\[
U'_e=k_x k_y^{-1},\qquad V'_e=k_x^{-1}k_y,
\]
while all other edges remain \(\mathbf1\). The entire internal \(B\) plaquette has trivial holonomy because the relative-frame factors telescope. Each boundary edge occurs in **five other** positive faces; all 20 crossed faces contain exactly one modified edge. Thus the complete positive-face pair energy, **not an assumed shell action or signed-gas coefficient**, has the exact jump
\[
\boxed{\Delta E_\Gamma(\mathbf1,\mathbf1)
 =10\sum_{(x,y)\in C_4}\bigl(1-\langle q_x,q_y\rangle_{\mathbb R^4}\bigr)}
\]
where \(q_x\in S^3\) are the unit quaternions for \(k_x\). It follows that \(\Delta E\ge0\), \(\Delta E=0\) only if all four \(q_x\) coincide (a product-Haar null event), and \(\mathbb E\Delta E=40,\ \operatorname{Var}\Delta E=100\). By dominated convergence \(\mathbb E_\Gamma p_\Gamma(\mathbf1,\mathbf1)\to0\) as \(\beta\to+\infty\).

There is also a **quantitative analytic upper bound** requiring no Monte Carlo. Since \(p_\Gamma\le e^{-\beta\Delta E}\) and all edge terms are nonnegative, retain only the three edges of a spanning tree of \(C_4\). Their relative SU(2) increments are independent Haar by successive group translation. The Haar scalar \(a=q_0\) has density \((2/\pi)\sqrt{1-a^2}\,da\) on \([-1,1]\). Define
\[
K(t)=\int_{\mathrm{SU}(2)} e^{-t(1-q_0)}\,dq
=\frac{2e^{-t}I_1(t)}{t}\quad(t>0).
\]
Consequently, for every \(\beta>0\),
\[
\boxed{\mathbb E_\Gamma\,p_\Gamma(\mathbf1,\mathbf1)
\ \le\ K(10\beta)^3
\ =O(\beta^{-9/2}) .}
\]
This exact flat-pair bound is the **nontrivial source-specific negative gate** beyond universal Barker detailed balance. It excludes a *uniform* positive Barker acceptance over all input pairs for this unaligned random-frame operation at high \(\beta\). It does not by itself rule out useful law-average acceptance, other alignment/coupling strategies, or physical clustering. This is a **written mathematical derivation**, not a newly compiled Lean theorem or independently reviewed publication.

## 3. Executed reproducibility controls

Run from the archived directory with Python 3, numpy, scipy:
\`\`\`sh
python3 check_barker_su2.py
python3 importance_barker_su2.py
\`\`\`
The first script enumerates **256 sites, 1024 positive links and 1536 positive plaquettes** on the four-torus; precisely **20** faces cross \(B\). Twelve numerical controls passed at floating tolerance: complete positive-face Wilson energy versus four-corner exact formula, internal plaquette, source gauge invariance, involution, forward/reverse Barker balance, gauge equivariance under coupled frame changes, F flip/G fixed with disjoint reads, and a center witness with \(\Delta E=40\). The maximum recorded discrepancy among these checks is roughly \(1.1\times10^{-13}\). Random nonflat input was included for kernel/contrast checks; no physical selected-law configuration was sampled.

The first (direct Haar) Monte Carlo used **200,000** independent four-corner gauge-frame samples, fixed seed 20261115, and gave mean energy jump **39.98547**, SD **9.99197** (exact moments 40 and 10). Ordinary sampling badly misses extremely rare near-aligned frames at larger \(\beta\); its high-\(\beta\) acceptance sample means in \`checks.json\` must **not** be interpreted as reliable population estimates.

To resolve the rare-event failure, the second, separately executed script applied **exact Haar importance reweighting**: fix one \(k_x=\mathbf1\) by global invariance; sample three remaining SU(2) quaternions in exponential coordinates \(v\in\mathbb R^3,\ |v|<\pi\), using truncated Gaussian proposals with the correct normalized Haar Jacobian \((2\pi^2)^{-1}(\sin|v|/|v|)^2\). Fixed seed 2026111502, **150,000 samples at each beta**. The following are importance-weighted estimates with one Monte Carlo standard error, alongside **analytically valid** upper bounds:

| β | Mean Barker acceptance ± MC SE | Rigorous 3-tree upper bound |
|---:|---:|---:|
| 0 | 0.5 exactly | 1 |
| 0.5 | 4.23819e-5 ± 2.44e-7 | 2.82157e-4 |
| 1 | 1.89858e-6 ± 1.22e-8 | 1.42650e-5 |
| 2 | 8.47664e-8 ± 5.72e-10 | 6.70065e-7 |
| 4 | 3.75915e-9 ± 2.64e-11 | 3.04916e-8 |
| 8 | 1.65369e-10 ± 1.16e-12 | 1.36700e-9 |
| 16 | 7.41271e-12 ± 5.46e-14 | 6.08439e-11 |

The uncertainty is sampling uncertainty **conditional on the exact implemented importance weights**, not a formal verified error budget. This simulated one chosen flat pair under **random gauge frames**, not typical equilibrium Wilson samples or the selected RG history. The analytic inequality, not the simulation, proves the high-\(\beta\) absence of a uniform positive acceptance lower bound.

## 4. Narrative fidelity, translation loss, and the stop decision

**Original narrative:** follow the surviving disagreement, not two entire field histories. **Formal translation:** construct a gauge-equivariant-in-distribution Markov exchange and ask how often it switches the physically relevant contrast. **Preserved:** invariance of the chosen two loop reads, the intended local contrast sign flip, and the distinction between a physical orbit and a raw coordinate representation. **Lost:** the raw independent Haar frames do not *align* replicas at the interface; random relabeling creates artificial local energy even when the physical fields are the same. The acceptance probability sees that artificial interface misalignment. Bare Wilson probabilities cannot replace source-selected conditional normalizers, full tag/path halos, reference/regular terms or signed compressed gas. This particular negative result does not exhaust the original relational intuition.

**Tried:** an exactly valid balanced kernel and full source-positive-face test, followed by rare-event-corrected SU(2) sampling. **Learned:** detailed balance and gauge covariance can hold perfectly even when acceptance on an identical flat orbit tends to zero. **Decision:** **retire the unaligned Haar-randomized Barker partial-link proposal as a route requiring uniform positive contrast-switch acceptance.** Do NOT retire every reweighted replica identity or gauge-*aligned* interface mechanism. There is no authorization to launch F001-U3 without independent review and synthesis, and the fallow \`boundary-continuation\` question remains inactive.

## 5. Prior art and evidence grade

Barker balancing and Peskun's comparison are known MCMC mathematics: [Peskun 1973](https://doi.org/10.1093/biomet/60.3.607). Gauge-compatible/invertible SU(2) lattice sampling proposals are an active literature, e.g. [Nam 2026](https://arxiv.org/abs/2605.27064); its 2D flow proposal is not the present four-dimensional partial replica frame-randomized move. Related switching/cluster couplings for [Ising/Z₂ gauge](https://arxiv.org/abs/2502.19942) and [Potts-type gauge](https://arxiv.org/abs/2506.10765) do not establish this SU(2) bound or the intended selected-law physical rate. This limited cross-check **does not certify originality**.

**Evidence grade:** (a) existing pinned Lean law definitions READ (not replayed); (b) exact source-aligned WRITTEN pair-kernel/flat-obstruction deduction, unformalized; (c) **executed** full positive-face quaternion checks and 200k direct Haar samples; (d) **executed** independent 150k-per-β importance samples with exact Jacobian; (e) targeted non-exhaustive primary prior-art check. No independent review yet. No source-selected physical rate, cutoff/volume/scale uniformity, conditional signed-gas control, spectral reconstruction, or mass gap.

**Next gate:** Different worker independently reproduce the 4-corner energy identity, Bessel three-tree upper bound and importance sampler (in particular quaternion coordinate/Haar normalization and rare-event estimator), then a synthesis decision: pause this implementation or pursue an actually distinct within-scope source-compatible mechanism. Do not mistake a negative flat-pair uniform bound for a no-go theorem for all Yang–Mills coupling methods.
