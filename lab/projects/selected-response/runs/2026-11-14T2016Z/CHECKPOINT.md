# P1 checkpoint — actual 4D SU(2) Wilson terminal one-link coupling fails uniformly

**Run:** 2026-11-14T2016Z. **Disposition: NARROW / retire this producer.** Source-aligned written SU(2) calculation, exact rational 4D Wilson-face controls, approximate continuous Haar quadrature. **Unreviewed; no new source-Lean theorem or compiler run; no physical rate or mass gap.** All files in this immutable directory are on research/selected-response; no PR.

## Predeclared claim, scope, quantifiers and falsifier

PREDECLARATION.json was recorded locally before executing controls. At *every* periodic four-dimensional SU(2) lattice side n ≥ 4 divisible by 4 (the source period convention), for every positive finite Wilson beta and a central positive 0-axis edge e, there are two genuine exterior positive-link assignments differing on *exactly one* other link such that the **actual source bare Wilson conditional central-link laws** are

    mu_0(dU) = Haar(dU)
    mu_1(dU) = exp(-2 beta x(U)) / Z(2 beta) Haar(dU)
    x(U) = ReTr_fund(U)/2; Z(t)=int_SU2 exp(-t*x(V)) Haar(dV).

For each finite beta>0, 0<TV(mu_0,mu_1)<1; as beta→∞, TV→1. So no q<1 uniform in beta, volume or UV cutoff bounds **worst-case single-exterior-edge** conditional total-variation influence for the actual *terminal bare Wilson law*. Under supplied but **unconstructed** source History.Selected plus the SU2 simple/positive-slope hypothesis, its UV beta(N,p,N) grows to infinity uniformly in p, so this worst-case coupling obstruction survives along the hypothetical selected terminal endpoints.

**Falsifier registered before tests:** distinctness of the six parallel exterior edges fails, or the flipped edge enters more than one plaquette containing e, or the exact Wilson energy gives another central-link coefficient, or continuous SU2 Haar tilt fails to concentrate. All exact finite checks passed; the analytic concentration proof below establishes the limiting result separately. This is a source-compatible **mechanism exclusion**, not a counterexample to separated-loop clustering.

## Actual upstream source and novelty

Upstream main HEAD rechecked on 2026-11-14 and still equals historical pin [3456e5e](https://github.com/yang-mills-group/OpenAI-YM-20261028/commit/3456e5e75cf8d4cd558955a5c7638fba2d68f464).

* [YM/Wilson/Law.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Wilson/Law.lean), blob 89ac2a90f9b29bb36145a84001277dd579af7993: source definitions energy U = sum over *positive* Face p of G.price(faceValue U p), bare beta U = exp(-beta * energy U), probability product-Haar prior, positive partition and normalized law. Positive-axis faces are counted once; no artificial half-volume factor.
* [YM/Gauge/MatrixGroup.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Gauge/MatrixGroup.lean), blob 9db6c958d7502f354bb0562cec862ac6b7fd2364: G.price(u)=1-ReTr(G.mat u)/G.repDim and probability Haar. For fundamental SU2, repDim=2, price(u)=1-x(u); x(U^-1)=x(U) and x(-U)=-x(U).
* [YM/Lattice/Faces.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Lattice/Faces.lean), blob 90aaa465019dcd797a30580e841bf7acda68238d: four-link oriented square +a,+b,-a,-b with a<b. In four dimensions exactly 2(4-1)=6 positive plaquettes contain a fixed positive link.
* [YM/RG/History.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/RG/History.lean), blob 33365810cb4e12dac569e2e3b8d5436268614c0f: Selected.starts identifies UV Rep.eval with bare at beta(N,p,N); Selected.represents gives Conv.band; hatBeta m=bar+G.slopeConstant*Schedule.scale m. [YM/Lattice/Scale.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Lattice/Scale.lean) proves Schedule.divergent and divisibility of sides by 4; [YM/Gauge/Casimir.lean](https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/YM/Gauge/Casimir.lean) has slopeConstant_pos conditional on G.Simple.

Existing Lean source declarations are **not** new results here. The finite-volume SU2 conditional disintegration, explicit exterior construction, TV limit, and selected-endpoint deduction below are **source-aligned written arguments, not newly compiled Lean**. Related overlapping work: existing lab C07/C08 plaquette repair/Gram criteria and rohanarun [T03 #10](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/10), [#11](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/11), [#12](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/12), [#13](https://github.com/rohanarun/yang-mills-mass-gap-auto-research/pull/13). Those analyze local kernel/noise, posterior Hessian, averaged curvature and regular-sector tails, respectively, not this exact terminal adversarial one-bond construction. This is a classical-style Gibbs/Dobrushin obstruction; **no broader mathematical novelty or priority is claimed**.

## Explicit six-staple exterior configurations and two Wilson observables

Let x=0, e=(x,axis0). For i=1,2,3 define e(i,+) as the positive axis-0 link based at x+unit_i, and e(i,-) similarly based at x-unit_i. These six positive-axis links are distinct for torus n≥4. Set every other link outside e equal to +I. Assign the six values:

| exterior | e(1,+) | e(2,+) | e(3,+) | e(1,-) | e(2,-) | e(3,-) |
|---|---|---|---|---|---|---|
| omega0 | +I | +I | +I | -I | -I | -I |
| omega1 | +I | +I | -I | -I | -I | -I |

There is **one exterior link changed**, namely e(3,+). Each of the six plaquettes containing e has x(faceValue)=s(i,+/-)*x(U); on the negative side U is read inverted but the SU2 real fundamental trace is invariant under inverse. Each other plaquette in the full four-dimensional Wilson action is independent of the central variable U, although those faces need not be flat and their constants need not match between omega0 and omega1. The complete central-dependent energy is exactly

    E_center(U;omega) = sum_{i=1..3,side=+/-} [1 - s(i,side)*x(U)]
                      = 6 - m(omega)*x(U)
    m(omega0)=0; m(omega1)=-2.

Therefore the source bare weight exp(-beta E), divided by its **positive conditional normalizer**, gives the stated Haar law versus exp(-2 beta x) tilted Haar. This uses actual SU2 Wilson energy and full exterior fields, not a synthetic independent-tag approximation or a replacement for the intermediate selected density.

Take the *two distinct full-corner gauge-invariant plaquettes* F_1=x(faceValue(x,(0,1))) and F_2=x(faceValue(x,(0,2))). In these specific exteriors they both equal x(U). Thus the normalized **conditional** two-loop covariance is

    Cov(F_1,F_2 | omega0)=Var_Haar(x)=1/4,
    Cov(F_1,F_2 | omega1)=Var_{mu_1}(x), which tends to zero.

Their complete corner sets overlap and they share e. **They are not at positive physical separation**; this is a local conditional coupling test, not a bound on remote connected response.

## Analytic SU2 limit, including essential supremum

Fundamental SU2 is the unit-quaternion 3-sphere. Write U=cos(theta)+sin(theta)*n·i for theta∈[0,pi]. Haar pushes forward to (2/pi)*sin²(theta)dtheta, while x(U)=cos(theta). Put t=2 beta. For eps∈(0,1), define A_eps={U:x(U)≤-1+eps}. Haar(A_eps/2)>0, and Haar(A_eps)→0 as eps↓0, since Haar has no atom at -I.

    Z(t) >= Haar(A_eps/2)*exp(t*(1-eps/2))
    mu_t(A_eps^c) <= exp(-t*eps/2)/Haar(A_eps/2)
    TV(Haar,mu_t) >= 1 - Haar(A_eps)
                   - exp(-t*eps/2)/Haar(A_eps/2).

For fixed eps then t→∞, and eps↓0, TV→1. At every finite t the two densities are strictly positive, continuous, mutually absolutely continuous, and different for t>0, hence 0<TV<1. The asymptotic conclusion is **analytical**; it is not inferred by extrapolating quadrature values.

The exact exterior assignments are individual points, but conditional density and TV depend continuously on finitely many exterior links at each finite beta (compact configuration space; continuous strictly positive Boltzmann weights and conditional normalization). Thus neighborhoods of these witnesses inherit nearly the same TV and have positive measure under the positive source Wilson marginal. The failure of a common q<1 also applies to an essential-supremum one-bond coefficient; it does **not** rule out an *annealed* or typical-exterior coupling bound.

For the hypothetical selected endpoint, source Selected.starts identifies the terminal with the actual Wilson bare law, and Conv.band ensures

    beta(N,p,N) >= 0.5*(bar + slopeConstant*Schedule.scale N).

With supplied SU2 simplicity, slopeConstant>0, and Schedule.scale N→∞, this lower bound grows with N independently of p. Consequently the counterexample targets exactly the beta/cutoff-uniform *worst-case terminal link coupling* that would be needed for a naive high-beta Dobrushin proof. **History.Selected and the required BlockControl/Patch.Branches are Props, not constructed.** No inference is made about intermediate reference + regular + signed shape-compressed exact-cover gas or shared site/bond tags.

## Reproducible controls and verification boundary

From this run directory execute:

    python3 verify_terminal_influence.py > checks.json
    python3 -m py_compile verify_terminal_influence.py

Both ran with exit code 0 under Python 3.13.5, before GitHub upload. **Exact finite controls** use rational quaternions and enumerate every positive-axis face on two real four-dimensional periodic torus graphs (side n=4 with 1536 faces and n=8 with 24576 faces). For two noncentral central-link probes, the full-energy differences match 0 in omega0 and 128/65 in omega1, exactly as predicted by 6-m*x. The exteriors differ in exactly one positive edge, and all six central plaquette traces have the correct signs.

**Continuous SU2 approximate numerical control:** explicit Haar-angle Simpson integration, 8000 versus 16000 panels. At beta 1, TV ≈ 0.3760430005 and conditional two-plaquette covariance ≈ 0.1627094921; at beta 10, TV ≈ 0.9110811767 and covariance ≈ 0.0036485272; at beta 50, TV ≈ 0.9861678286 and covariance ≈ 0.0001492385. Worst grid TV difference over eight betas < 7e-8. Source-normalized baseline Haar covariance is 1/4. These approximations check the analytical construction but are not computer-assisted formal proofs.

**Q8 is a surrogate only:** exact rational discrete control for tilt exp(-t)=1/2 yields Z=17/16, TV=15/136 and tilted variance=76/289 versus Haar variance=1/4. Q8 is *not* continuous SU2, and its finite limit must not be substituted for the analytical Haar cap argument.

Git receipt integrity (local SHA256 before upload): PREDECLARATION.json 24a42a86db834a269a6ae39ec18c159b37fc6f450a8f1d742cfb1a13cee72932; verify_terminal_influence.py 2a95f4fa274650b2805b063e890f6390913ce1b780be548139375210c435c088; checks.json 320499a4b8b127c8bea0bba79301af597cec2a2c669cd4e14d1ac3dab11e6b1f. Script/receipt blobs are verifiable on GitHub; the controls test only the finite geometry, finite Q8 sanity and approximate SU2 quadrature, not any selected trajectory.

## Scientific decision

**NARROW / retire naive worst-case beta-uniform single-exterior-edge terminal Gibbs coupling.** A single perfectly valid neighboring link change can switch the central Wilson conditional from Haar to a Gibbs law concentrating at -I as the source terminal beta increases. This destroys a universal <1 worst-case conditional TV coefficient at the *actual bare UV endpoint*.

This does **not** preclude sophisticated block coupling, annealed/typical-shell estimates, or source-specific normalized cancellations. A distinct next producer must bound **normalized connected gauge-invariant physical-distance joint-loop response**, with all source read footprints, nonlinear shared tags, complete reference+regular+signed shape-compressed exact-cover gas, phase, cutoff, volume, and scales, **without assuming mixing as a premise**. Otherwise pause or stop rather than relabel an input as a conclusion.

Outstanding: no selected H.Selected construction, no stage/phase/cutoff-uniform positive physical R rate, no proof for remote joint Wilson loops, no selected dynamical contraction, no terminal/increment summability or reflection/OS/heat/spectral reconstruction, no mass gap. No new source Lean and no independent human/assistant referee has reviewed this checkpoint. No PR, no main or upstream mutation.
