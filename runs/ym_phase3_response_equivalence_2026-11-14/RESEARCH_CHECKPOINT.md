# Phase III / T03-B — Boundary response equivalence must preserve joint questions

**Ledger date:** 2026-11-14. **Execution:** one research run in the present conversation. **Access:** default GitHub connector, GET/read actions only. **No remote mutation, no automation, no change of model/effort settings.**

**Primary result:** a written exact classification of boundary equivalence for the six incident plaquette-trace responses of a single link in the actual bare SU(2) Wilson law; a realizable boundary pair with identical individual plaquette distributions but opposite-sign conditional correlations; and the exact corresponding response formula for the actual blocked law, retaining its hidden posterior. **No physical-distance decay estimate or mass-gap theorem.**

## 0. Orientation reset and stopping rule

The missing primary obligation is normalized gauge-invariant connected-correlation decay for the actual selected SU(2) hierarchy, uniform in the required cutoff/volume parameters and with a positive physical rate through the scale and spectral bridges. This leg does not assume that geometric locality, repairability, or noise damping supplies that estimate.

The latest complete `ym_phase2_flux_repair_2026-11-13/RESEARCH_CHECKPOINT.md` and `ym_phase2_loop_response_2026-11-13/CHECKPOINT.md` were reopened. They already established a written six-staple repair criterion, the need for joint loop information, and the failure of several labelwise/cavity shortcuts. We do not repeat these as new results.

The Turtle Beam/dependent-designation discussion suggested the **question**, not a premise: identify descriptions by the physical questions they answer, then check whether that equivalence survives asking joint questions. Bounded tests:

1. Does equality of the repair statistic, or even every single incident-plaquette marginal, force equality of their connected response?
2. What finite boundary statistic actually characterizes the whole incident-trace law at the source's exact Wilson endpoint?
3. What additional information does that response require after the actual nonlinear RG push?
4. Can the missing information be expressed as a quantitative compression error without claiming it already decays?

Nearly all work concerned source definitions, exact SU(2) analysis, and finite verification. No CA research. **Stop after the response-adequacy test and source dictionary; do not turn this into another long series of local-noise or repair optimizations.**

## 1. Source pins, scope, and literature comparison

The upstream latest-commit endpoint returned `3456e5e75cf8d4cd558955a5c7638fba2d68f464`. Research open-PR retrieval returned #10–#13, with main base `ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6`. This was a read-only recheck, not an edit of any workstream.

| Freshly read source | Blob SHA | Use |
|---|---|---|
| `YM/Wilson/Law.lean` | `89ac2a90f9b29bb36145a84001277dd579af7993` | Once-per-positive-face Wilson energy, product probability Haar, normalized actual law |
| `YM/Gauge/MatrixGroup.lean` | `9db6c958d7502f354bb0562cec862ac6b7fd2364` | price = 1 − normalized real trace; chord² = 2 price |
| `YM/RG/History.lean` | `33365810cb4e12dac569e2e3b8d5436268614c0f` | `Selected.starts` makes the finest represented density exactly bare; coarse levels retain full `Rep.eval` |
| `YM/RG/Block.lean` | `b5b53828c5fb3fe94e1a69a4b0a24625371290ad` | Joint fine-field/site/bond-tag law; conditional product output noise |
| `YM/Extra/MULTISOURCE_TRAJECTORIES/Signals.lean` | `b74a5ab3dca8d4d3d81fad80bff1e3c3c04f4bf2` | Products of insertion fields, separate multi-marker transport, normalized ratios and connected cumulants |

Source URL prefix: https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/

Research comparison: `auto-research/general/2026-11-11-T03-peter-weyl-noise-spectrum/README.md` already gives the noise spectrum and overlap covariance. The single-link-influence record already uses the six-staple/18-link geometry. A scoped search for `staple` located that earlier work; it does not establish global novelty. PRs #10–#13 address curvature propagation, posterior Hessians, averaged curvature, and regular-sector tails; this work does not replace those estimates.

The one-link SU(2) integration belongs to established heat-bath/multihit machinery; no novelty is claimed for the group integral, Bessel identity, or conditional expectation calculus. Relevant historical reference: Parisi, Petronzio, Rapuano, *A measurement of the string tension near the continuum limit*, Phys. Lett. B 128 (1983) 418–420, DOI 10.1016/0370-2693(83)90930-9. Its bibliographic record and abstract were checked, not its full text. The positive Bessel series used in the verifier is NIST DLMF 10.25.2: https://dlmf.nist.gov/10.25.E2 .

## 2. Exact bare-law boundary response

### Quantifiers and source normalization

Fix fundamental SU(2), a four-dimensional periodic torus of side n >= 3, inverse coupling beta >= 0, and one positive-axis link e. Condition on every link except e using the canonical positive continuous conditional of `Wilson.law`.

Cyclically rotate or invert the six incident plaquette words so that e is first with positive orientation. Write each normalized trace as

    X_a(u,eta) = Re(u q_a(eta)^(-1)) = u dot q_a,   a=1,...,6,

where u and q_a are unit quaternions. Each q_a is the inverse of a three-link return staple. The six staples use 18 distinct exterior links on n >= 3, so arbitrary six target quaternions can be realized by assigning one private link per staple and keeping its other links at identity. The accompanying code explicitly realizes this in the actual 4D torus geometry.

All other Wilson plaquettes contribute a factor independent of u. Consequently

    gamma_beta(du | eta) = exp(beta H dot u) dHaar(u) / Z(beta h),
    H = sum_a q_a,    h = |H|,
    Z(r) = int_(S^3) exp(r u_0) dHaar(u) = 2 I_1(r)/r,
    Z(0)=1.

This is a statement about the **actual bare Wilson conditional**, not a fabricated global hidden law. It applies at the finest endpoint of any selected history via `Selected.starts`. It is NOT a substitution of bare Wilson conditionals at an interacting generated coarse level.

### Complete joint response classifier

Define the 6-by-6 Gram matrix

    C_ab = q_a dot q_b = (1/2) Re Tr(q_a q_b^(-1)).

Each entry is a gauge-invariant closed staple-pair loop trace. For arbitrary real source vector t in R^6, the complete joint moment-generating function is

    M_eta(t) := E_gamma exp(sum_a t_a X_a)
             = Z(sqrt((beta 1+t)^T C (beta 1+t)))
               / Z(beta sqrt(1^T C 1)).                    (MG)

**Proof.** Combine the source and Wilson exponents to get u dot sum_a(beta+t_a)q_a. Rotational invariance of Haar S^3 reduces the integral to Z of the Euclidean norm. Squaring that norm gives the displayed quadratic form. All observables are bounded, so every real source integral exists.

**Classification theorem (written, not Lean-checked).** At a fixed beta >= 0, two exteriors give the same joint conditional law of the labelled vector (X_1,...,X_6) **if and only if** their Gram matrices C are equal.

Sufficiency is (MG). For necessity when beta>0, evaluate equal generating functions at t=-beta 1. Their numerators equal 1, which determines the common denominator and h, since Z is strictly increasing on [0,infinity). Equality for all other t then gives equality of all quadratic forms because beta 1+t ranges over R^6 and Z is injective on nonnegative radii. Thus C=C'. At beta=0 the denominators already equal 1 and the same quadratic-form argument applies. Strict monotonicity follows directly from symmetry: Z'(r)=E[u_0 sinh(r u_0)]>0 for r>0. Bounded-support moment generating functions determine their probability laws.

This is an **observable-class-specific predictive quotient**, not a claim that C determines the complete boundary gauge orbit or the probability of that exterior. It retains no more boundary detail than this joint incident-trace question requires.

### First and second responses

Put d=C1, h=sqrt(1^T C1), r=beta h, A(r)=I_2(r)/I_1(r), and w(r)=A(r)/r with w(0)=1/4. For h>0,

    E X_a = A(r) d_a/h,
    Cov(X_a,X_b) = w(r) C_ab
       + [A'(r)-w(r)] d_a d_b/h^2,                         (COV)
    A'(r) = 1-3 A(r)/r-A(r)^2.

At h=0 the law of u is Haar and Cov(X_a,X_b)=C_ab/4, with zero means. The beta=0 formula also uses this continuous Haar limit.

These follow either from (MG) or from the mean and covariance of a rotationally symmetric S^3 exponential tilt. In particular the entire one-coordinate generating function depends only on h² and d_a, while two-coordinate sources retain C_ab.

## 3. Realizable boundaries: all separate laws agree, correlations can have opposite signs

Take rational c,s>0, c²+s²=1. For alpha in (-1,1), set

    v1 = (1,0,0),
    v2 = (alpha, sqrt(1-alpha²),0),
    v3 = (0,0,1),
    q = ((c,+s v1),(c,-s v1),
         (c,+s v2),(c,-s v2),
         (c,+s v3),(c,-s v3)).                              (FAM)

Use alpha=+3/5, 0, -3/5 for the three rational fixtures A,B,C. All six targets are distinct and span R^4. They can be realized on any source torus of side >=3 as above.

For every fixture,

    H=(6c,0,0,0),  h=6c,   (C1)_a=6c².

Therefore the conditional law of the **variable link itself**, in this common coordinate frame, is the same across these exteriors: its density is exp(6 beta c u_0)/Z(6 beta c). Furthermore every individual X_a has the same full distribution in every fixture: X_a=c u_0+s v_a dot u_im, and the tilt is rotationally invariant in the three imaginary coordinates. This is equality of every bounded single-plaquette function, not merely equality of a mean. In particular all individual SU(2) characters agree in law.

The repair statistic from the preceding run also agrees exactly:

    dist(0,conv{q_1,...,q_6})=c.

All convex combinations have scalar coordinate c, while each opposite pair averages to (c,0,0,0). At c=4/5 and threshold t=1 there is a strict repair margin (e.g. epsilon=1/4); c=12/13 permits epsilon=1/2. These are permitted illustrative thresholds, not claimed to be the numerical threshold of a particular selected stage. At any prescribed positive threshold one can choose c sufficiently close to 1 to retain a strict margin.

Nevertheless for the specified first and third plaquettes,

    Cov_alpha(X1,X3) = c² A'(6 beta c)
                      + s² alpha w(6 beta c).              (REL)

Thus

    Cov_(+3/5) - Cov_(-3/5) = (6/5)s² w(6 beta c)>0          (GAP)

for every finite beta>=0. This difference is geometric relational information absent from all six marginal laws and from the repair statistic.

### Certified numerical illustration (not a prediction of a selected stage)

At beta=2, c=4/5, s=3/5, the exact positive-series enclosures give:

| Quantity | A: alpha=+3/5 | C: alpha=-3/5 |
|---|---:|---:|
| Every individual plaquette distribution | same | same |
| Each plaquette mean | 0.6786517005112126 | 0.6786517005112126 |
| Each plaquette variance | 0.04158074272689927 | 0.04158074272689927 |
| Repair statistic rho | 0.8 | 0.8 |
| Cov(X1,X3) | +0.02885602334231403 | -0.009318134811441683 |
| Corr(X1,X3) | +0.6939756591612442 | -0.22409736335502323 |

The sign certificates use rational lower/upper bounds on w, not rounded floating-point comparisons. The entries displayed as decimals are midpoint renderings of those formulas. These are **conditional, nearby, shared-link correlations**, NOT a nondecaying covariance between physically separated regions.

### Meaning and limitations

This is a more source-grounded closure test than inserting a long-range interaction by hand: the joint effect occurs in the actual local Wilson law. But the exteriors are prescribed canonical conditionals; the exact equalities describe special boundary families. No claim is made that they are typical, that a bad summary has a positive uniform annealed error, or that physical clustering fails. Approximate summaries remain possible if their omitted joint response can be quantitatively controlled under the actual exterior law.

The counterexample rules out a **uniform exact rule** identifying boundaries solely by repair feasibility or all separate incident-loop laws when the next task asks about products/cumulants.

## 4. A deliberate scope check: C is not the whole gauge orbit

The endpoint gauge action sends every q_a to l q_a r^(-1), an SO(4) rotation, so C is invariant. But C also ignores an improper O(4) reflection. For the A fixture with c=4/5, reflect all quaternions by conjugation q_a -> q_a^(-1). The Gram matrix and joint incident-trace conditional law are unchanged, yet the gauge-invariant exterior word

    Re(q1 q2^(-1) q3 q5^(-1))

changes from 112/625 to -1168/3125. Therefore no common endpoint gauge transformation relates these labelled boundary tuples. Equality for the chosen response algebra is genuinely **weaker** than complete gauge equivalence. Do not reuse C for arbitrary mixed boundary words.

This is the concrete mathematical content of task-relative descriptions: a sufficient statistic for one question need not be a universal inventory of physical information.

## 5. The actual generated law: the missing state is a posterior distribution, not just C

For one real selected blocking step j<N, let z=(U,tags) have its full normalized fine-field-plus-shared-tag law rho. `StepData.chosen` and `History.partition_eq` justify this normalization. The output kernel is

    product_e k_kappa(V_e | Q_e(z)),
    k_kappa(v | q)=exp(kappa v dot q)/Z(kappa),
    kappa=kernel.penalty * beta_fine>0.

Here Q_e is the source's actual nonlinear prediction. No fine-field or unconditional tag independence is assumed.

Fix all coarse links except e to eta. The **leave-one-output-link-unobserved posterior** is

    pi_eta^(-e)(dz) = rho(dz) product_(f!=e) k_kappa(eta_f | Q_f(z)) / p_(-e)(eta).

It is not the full posterior pi_V used in score/Hessian identities. Integration of the e-noise factor is 1, so it must NOT appear in this posterior. Positivity and boundedness at finite volume make the formulas well defined.

Build the six coarse q_a(eta) from the observed return staples and let

    D_a(z,eta)=q_a(eta) dot Q_e(z).

Let Lambda_eta be the pushforward of pi_eta^(-e) to the six-dimensional relational vector D. For this specified observable algebra the exact conditional generating function is

    M_eta(t)=int Z(sqrt(kappa²+2 kappa t dot D+t^T C t))
                    /Z(kappa) dLambda_eta(D).              (RG-MG)

**Proof:** condition on z, perform the single output-link integral exactly as before with tilt kappa Q_e + sum t_a q_a, then average over the correct posterior. Compactness and bounded sources justify the integration exchanges. The hidden law, generated interactions and branch masks remain entirely inside pi_eta^(-e).

Thus C together with Lambda_eta is a **sufficient** description for these responses after blocking. No minimality claim is made for this pair. In particular the Gram-only bare formula cannot simply be assigned to a generated coarse law.

The whole response is gauge invariant by the source's gauge-invariant marginal construction. The contractions D are the corresponding relational prediction-staple coordinates; no independent transformation or independence of individual hidden tag branches is assumed.

### The two-source term that must not be discarded

Set

    a=I_2(kappa)/I_1(kappa),  w=a/kappa,
    b=I_3(kappa)/I_1(kappa)=1-4w,
    m_a=E_pi D_a,   M_ab=E_pi[D_a D_b].

Then exactly,

    E[X_a|eta]=a m_a,
    Cov(X_a,X_b|eta)=w C_ab+b M_ab-a² m_a m_b.               (RG-COV)

The first two source-noise moments are E[u|Q]=aQ and E[uu^T|Q]=w I+b QQ^T. They are degree-one/two cases of the **already recorded** Peter–Weyl noise spectrum, not new eigenvalues.

A summary preserving only m can still lose M and hence connected response. The task is not to optimize a or b: it is to control how the **actual posterior projected moments/distribution** change with distant physical boundary data. Local predictor read footprints do not provide that estimate after normalization.

## 6. A quantitative acceptance test for a proposed boundary summary

This is an algebraic error bound, not a derived decay rate.

Let S=S(eta) be a proposed summary that includes C. All conditional expectations below use the actual selected exterior marginal. Put

    mbar_a=E[m_a|S],    Mbar_ab=E[M_ab|S].

Let k_eta=Cov(X_a,X_b|eta) and k_S=Cov(X_a,X_b|S). From (RG-COV) and the tower property,

    k_eta-k_S = b(M_ab-Mbar_ab)
                -a²(m_a m_b-mbar_a mbar_b).

Since |m_a|,|mbar_a|<=1,

    ||k_eta-k_S||_L1 <= b ||M_ab-Mbar_ab||_L1
       +a²[||m_a-mbar_a||_L1+||m_b-mbar_b||_L1].            (DEFECT)

The same bound holds in L2 by the same pointwise estimate and Minkowski. If C is not retained, include the additional term w||C_ab-E[C_ab|S]||.

This exposes the omitted two-source information quantitatively, without assigning ontological status to a label or silently replacing the source law. The needed errors are unproved and may contain the full difficult spatial dependence. Merely naming them is not physical progress.

## 7. Why this matters to the actual multisource target

`Signals.Insertions.source` contains products of insertion fields. `total` transports each marker subset separately; `ratios` normalizes by the full vacuum; `cumulant` then takes the connected polynomial. Knowing the response of each insertion separately does not determine the transported product. The endpoint counterexample is a concrete demonstration of that failure inside the source's observable class (smooth gauge-invariant plaquette traces and their products).

The conditional shared-link calculation is a local closure test, not the physical covariance itself. A physical mass-gap program still requires controlled separated observables under the actual normalized law, terminal retained covariance, summable scale increments, and the continuum/volume/spectral identification. Nothing here removes those obligations.

The next physical estimate must therefore either preserve the relevant **joint response algebra**, or bound its compression defect while obtaining an independent distance contraction. A summary defined to be the entire conditional law is tautologically adequate and not a dynamical theorem.

## 8. Executed verification and evidence limits

Run:

    python3 verify_response_equivalence.py
    python3 -m py_compile verify_response_equivalence.py

The standard-library-only verifier completed successfully. It uses exact Fractions for:

- 1,944 single-marginal polynomial coefficient equalities (degrees 0–8 and tilt powers 0–8, two rational cap parameters, six labelled plaquettes, comparison to two other geometries);
- 26 coefficientwise mixed-second-moment identities;
- 96 actual four-dimensional staple realizations (sides 3,4,5,7; all directions; all three geometries; both cap parameters);
- 2,304 exact plaquette trace/coordinate dictionary checks;
- 6 full small-torus Wilson-energy difference checks, confirming the cancellation of all nonincident action terms;
- 960 degree-two Haar/noise tensor coefficient checks;
- 36 endpoint gauge-isometry checks;
- 10 positive covariance-gap interval certificates from the continuous Bessel positive series, including the exact sign difference at beta=2 for c=4/5;
- an improper-reflection scope control and a coordinate quadrupole moment control.

The finite marginal tests do not prove equality at all orders; the rotational-symmetry and generating-function arguments above do. Continuous Haar identification, the full analytic classification and RG conditional formulas are written derivations. No Lean or Lake binary was available; no formal compilation is claimed. The quadrupole comparator is a smooth positive coordinate distribution on S^3, NOT a claimed actual selected posterior.

## 9. Novelty, decision, and handoff

**Established/standard ingredients:** the Wilson one-link exponential family, Haar/Bessel integration, probability/moment-generating calculus, Gram geometry, and the source's noise spectrum.

**Source-matched written contributions of this leg:** the explicit task-relative response classification; a realizable all-marginals-equal/opposite-connected-sign Wilson boundary witness; and the projected posterior response dictionary with an explicit omitted-two-source error bound. Novelty outside this program is **not established**. The philosophical material generated the adequacy question, not the proof.

**PR decision:** HOLD / NARROW. This is a coherent candidate negative-result note or compact classification lemma, not a physical-decay PR. Independent mathematical review and a scoped comparison with the existing research are still needed. Do not open another generic covariance-identity PR.

**Next bounded task:** Return to a physically separated pair of source-defined observable blocks. Any proposed annular/boundary state must retain the joint products needed by `Signals`, with its omitted response quantified as in (DEFECT). Then ask for a source-derived normalized estimate on the distance dependence of that response, not another single-link example, repair optimizer, noise coefficient, or purely assumed contraction. If no source hypothesis controls the posterior moment defect, name that missing hypothesis and terminate the route rather than proliferating equivalent norms.

No physical correlation-decay estimate, mass-gap theorem, remote repository change, or new scheduled task resulted from this run.
