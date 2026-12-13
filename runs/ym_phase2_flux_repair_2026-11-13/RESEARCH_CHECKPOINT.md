# Phase II / T03-B: source-compressed cavities and boundary-compatible repairs

**Research date:** 13 November 2026, America/New_York.  
**Mode:** one continued run in this conversation, read-only default GitHub connector. No new automation, repository mutation, PR, issue, or comment.  
**Primary goal:** a normalized physical-separation estimate for gauge-invariant correlations of the actual selected SU(2) theory, with cutoff/volume/scale control and the terminal/spectral bridges retained.  
**Outcome:** an existing upstream compression theorem was located; the raw labelwise tail was shown sensitive to artificial cancellations; a protected-cavity invariance lemma and an exact gauge-invariant single-link repair certificate were derived; a robust boundary-holonomy obstruction was established for that repair. **No spatial clustering estimate, contraction theorem, or mass gap is obtained.**

## 0. Orientation, handoff, and scope

The immediately preceding cavity run replaced a per-address exterior multiplier by an activity-weighted tail. The later synthesis had unintentionally promoted the old per-address multiplier again. We read both complete artifacts and preserve the later correction, rather than repeating the rejected task.

- Previous cavity checkpoint: `ym_phase2_cavity_selected_2026-11-13/RESEARCH_CHECKPOINT.md`, especially sections 4–5.
- Prior synthesis: `ym_phase_ii_synthesis/SYNTHESIS.md`, especially sections 3D and 6.
- Source pins, current open PRs, and the relevant original definitions were checked afresh.

The bounded questions in this run were:

1. Does the proposed labelwise absolute marked tail change when the represented probability law does not?
2. Does upstream already supply a way to retain cancellation before taking absolute values?
3. Which exterior conditions permit a local change to repair the actual source flags while preserving the exterior exact-cover gas?
4. Does existing source/research work give the required probability or connected-spatial estimate for those conditions?

All substantive work concerned Yang–Mills source definitions or their direct mathematical consequences. No Groovy/CA investigation was performed. No model/effort selector was exposed or changed.

## 1. Pins, source inputs, and current PR state

The default GitHub connector's latest-commit responses returned:

- Upstream: `3456e5e75cf8d4cd558955a5c7638fba2d68f464`.
- Research main: `ff784a0ae4a886580dfb8e0c7aa4e9dac6ce94f6`.
- Open research PRs: #10, #11, #12, #13. No remote write was made.
- PR #10 head: `6d77c16f53659d842503ce44147d00dd3f159f4e`.

Pinned source declarations inspected in this run:

| File | Blob SHA | Role |
|---|---|---|
| `YM/RG/Activities.lean` | `68d9b34b5ad48022c1717158da1978f67fffb7c8` | `ForcedFamily.reads`, eligibility, disjoint exact covers, `KBound` |
| `YM/Next/WARD_BIN/Gas.lean` | `5664b687f1743ed11fd2ed51a21011aa4fa550b2` | Existing shape compression: `fold`, `series`, `bucket`, `vacuum`, `value` |
| `YM/RG/Masks.lean` | `67be3989459e1cba1f9840ab4187c817b6738a4a` | `flags`, `touched`, `Healthy`, `UsesFinal`, `inspected`, threshold in (0,1] |
| `YM/RG/History.lean` | `33365810cb4e12dac569e2e3b8d5436268614c0f` | Full `Rep.eval`, conditional `Selected` identities |
| `YM/RG/Block.lean` | `b5b53828c5fb3fe94e1a69a4b0a24625371290ad` | Product output noise after conditioning on the entire fine field and shared tags |
| `YM/Gauge/MatrixGroup.lean` | `9db6c958d7502f354bb0562cec862ac6b7fd2364` | `price`, normalized chord, `chord_price`, conjugation/inversion invariance and triangle inequality |
| `YM/Planned/ATOM_FORCED_ESTIMATE/Outside.lean` | `aa355a76fb6e2ad1022858fc6a8e9d641b216c3e` | Exact exterior covers, `outsideTerm`, `outsideGas` |

Upstream URL prefix: `https://github.com/yang-mills-group/OpenAI-YM-20261028/blob/3456e5e75cf8d4cd558955a5c7638fba2d68f464/`.

Research comparisons:

- `auto-research/negative-results/2026-11-11-T03-single-link-influence/README.md` at main pin (blob `eaab32fce115bb90381ea3e588c9d0b237ef5b1f`). This existing result obstructs a *bare-law Dobrushin TV criterion* for beta >= 1. It is not the local flag-repair feasibility result below, and neither is a no-go theorem for mixing.
- PR #10, `auto-research/general/2026-11-13-T03-blocked-curvature-transfer/README.md` at its head (blob `e72f7d72a947d2ce9d9f7a0c034ace58741a977a`). Its written one-step moment recurrence keeps the actual generated fine law, but its radius^10 amplification does not close a multiscale estimate.
- The prior terminal-covariance, joint-loop response, and regular-sector PR #13 remain separate obligations; no claimed completion here.

## 2. Do not estimate artificial label cancellations

### 2.1 Exact source compression already exists

Write a forced label's shape as s=(S,I), its complete compatibility support and its nonempty inventory. At a fixed field U define

    Kbar_s(U) = sum_{i: shape(i)=s} K_i(U).

Two labels of the same shape cannot occur together in a compatible cover: their supports coincide and are nonempty. Consequently the gas is a polynomial in these shape-summed coefficients. The source has already proved the countable version:

    WardBin.Gas.value:
      A.gas p U = fest (flags p.threshold U) (vacuum A U)

under `A.Valid`. Its `series` theorem supplies the summability bridge; `bucket` sums the original payload values, so the original eligibility and extra-test predicates are not discarded. This is an **existing upstream Lean declaration**, inspected but not recompiled in this run. It must not be claimed as our discovery of a new theorem.

The support here is the compatibility support, not the enlarged read footprint. Changing that convention would change the gas.

### 2.2 What this corrects in our previous tail

The previous quantity

    T_x(Q) = E_nu sum_{i: x in I_i, q_i>=Q} |K_i O_i / G|

ignores added zero coefficients, but does not ignore nonzero coefficients that cancel. Add two same-shape labels h and -h. They cannot be selected together, and their contributions to every complete cover cancel. The full G, hence a representation with the same other factors, is unchanged. Their separate absolute marked contributions need not vanish.

For a literal source family, inserting such labels must still respect the fixed activity budget and symmetry-label transport. One needs suitable slack or an explicit compatible re-encoding; this run does **not** assert arbitrary amplification within every fixed selected history's budget. The cancellation identity itself is algebraic and is precisely handled by the source compression theorem.

The exact finite control has three binary flag sites, local weights s, and same-shape opposite bridge coefficients +/-h. With compensating comparison reference weight s^(-number of flags), all choices of h have exactly the same independent uniform binary law. The raw long-label marked tail is h/(4s^3); the shape-compressed counterpart is zero. Examples:

| s | h | raw tail | compressed tail | endpoint covariance |
|---|---|---:|---:|---:|
| 1/1000 | 1/1,000,000 | 250 | 0 | 0 |
| 1/1,000,000 | 1/100,000,000 | 2,500,000,000 | 0 | 0 |

These are **synthetic exact-cover controls**, not selected Yang–Mills histories. The compensating action is not verified against `PathActions.Bounds` and the displayed dyadic weight is a synthetic budget, not a source connected-cover computation.

Conclusion: representation-dependent sufficient bounds are not inherently useless, but one should first exploit the source's exact compression. Even a compressed shape-tail is not an invariant of every possible representation, nor does it bound short-range collective correlations. We do not start an open-ended program of optimizing another norm.

## 3. Positive source lemma: a correctly protected exterior cavity is unchanged

Fix a finite torus of side at least four. For a set J of links to be varied, define its affected flag hull

    X(J) = union of touched(p) over plaquettes whose word uses a link in J.

Suppose U and V agree outside J. Every other plaquette has exactly the same holonomy. Therefore

    flags(t,U) outside X(J) = flags(t,V) outside X(J).

Let X contain X(J) and all endpoints of J. For any forced label with support S_i disjoint from X, U and V agree on that support and have the same flags on it. `ForcedFamily.reads : UsesFinal ...` then implies K_i(U)=K_i(V). Each exterior cover avoiding X has unchanged coefficients, unchanged compatibility, and unchanged required inventory F\X. Termwise equality in the exterior series gives the written lemma

    outsideGas(A,p,X,U) = outsideGas(A,p,X,V).                 (PC)

No positivity of individual activities or independence is required. For one link in four dimensions there are six affected plaquettes and 14 vertices in X({e}). The finite checks independently verify these footprints on four periodic side lengths and every edge direction.

**Limits.** This is only an exterior-cavity identity. It does not factor the full gas into a local term times this cavity: selected addresses that cross X can have larger supports and different exclusions. An original address's support need not contain X(J), since `inventory_sup` alone supplies no repair buffer. One may not silently enlarge that support without paying geometry, eligibility, and budget costs. The full reference action also remains in the normalized conditional law.

**Status:** written consequence of the exact source definitions, not Lean-compiled. It supplies one genuine part of a repair comparison, not the missing normalized comparison itself.

## 4. Actual SU(2) geometry: fixed loop flux can forbid repair

Here SU(2) is in its fundamental representation, identified with unit quaternions. For g=(g0,g_vec), the source normalization is

    price(g)=1-g0,
    chord(g)^2=2(1-g0).

### 4.1 Two adjacent plaquettes

Consider a 2-by-1 rectangle. Denote the six fixed boundary links by a,b,c,d,e,f (the two upper horizontal links use their positive orientation), and the shared internal link by u. The plaquette holonomies are

    L(u)=a u e^{-1} f^{-1},
    R(u)=b c d^{-1} u^{-1},

and the boundary holonomy is

    H=a b c d^{-1} e^{-1} f^{-1}
      =(a R(u) a^{-1}) L(u).                                (RECT)

This identity is valid for noncommuting matrices, not just center elements.

If H=-I, then aR a^{-1}=-L^{-1}. Source chord invariance and the fundamental trace give

    chord(L)^2 + chord(R)^2 = 4.                            (CENTRE)

Thus one of the two plaquettes has chord at least sqrt(2). Because the source has 0<t<=1 and flags at strict chord>t, **every** value of the shared link leaves both shared vertices flagged. This is a genuine configuration-space obstruction for the actual SU(2) field, not a fabricated activity coefficient model.

It excludes a repair claim that varies only this link while holding this boundary fixed. It does not exclude changing more boundary links, using a larger block, or proving physical mixing without repairing these flags.

### 4.2 Sharp boundary criterion and an open failure set

Let theta=acos(Re(H)) in [0,pi] and theta_t=acos(1-t^2/2)=2 asin(t/2). The bi-invariant SU(2) angular triangle inequality and a principal square root give

    inf_u max(chord(L(u)),chord(R(u))) = 2 sin(theta/4).       (OPT)

For the lower bound, theta<=theta_L+theta_R. For attainment choose L=H^(1/2) and aR a^{-1}=H^(1/2); any desired L is attainable by u=a^{-1}L f e. At H=-I any unit imaginary quaternion supplies a square root.

Both plaquettes can be good iff theta<=2theta_t. Therefore the gauge-invariant open exterior event

    B_{e,t} = { Re(H) < 1-2t^2+t^4/2 }                      (BAD)

forbids this repair. In particular Re(H)<-1/2 suffices for **every** source threshold t<=1. This is not a measure-zero objection.

### 4.3 Positive probability under the actual selected output law

Fix a selected history, m<N, volume p, and a coarse rectangle with distinct links. Set

    kappa = kernel.penalty * beta(N,p,m+1)>0,
    Z_noise = int exp[-kappa price(g)] dH(g),
    q_kappa = exp(-2kappa)/Z_noise >= exp(-2kappa).

From `Block.noise`, conditional on the complete hidden fine field and shared tags, output links have independent translated noise laws. After conditioning on other output links and integrating the hidden posterior, each one-link conditional remains a mixture of those laws, hence has Haar density at least q_kappa. No hidden independence is assumed.

Condition on all output links except any one boundary link. Its occurrence in H is a Haar-preserving translate (possibly composed with inversion); the hostile event has fixed Haar volume. In continuous SU(2), the class-angle density is (2/pi)sin^2(theta). Consequently

    nu(B_{e,t}) >= q_kappa H{theta>2theta_t}
                >= q_kappa (1/3 - sqrt(3)/(4pi)) >0.         (PROB)

The final parenthesis is approximately 0.1955011094778853. Under the selected coupling band this is at least

    exp[-4 kernel.penalty * hatBeta(m+1)]
       * (1/3 - sqrt(3)/(4pi)).

This is independent of cutoff N and volume p at a fixed stage. It can be extremely weak and is not uniform toward arbitrarily fine stages. It proves that a uniformly successful **one-link** flag repair over all exteriors cannot hold, even for the actual selected output law. It does not prove absence of any form of spatial mixing.

For the canonical single-link conditional gamma_e, on B_{e,t} one has gamma_e(Healthy(t,{x,y})|eta)=0, where x,y are the shared endpoints. Selected positivity ensures the conditional normalization is well defined; the event is impossible geometrically, not because a density has a zero.

### 4.4 Wider fixed-boundary blocks

For a contractible rectangular surface with A plaquettes, the boundary is a product of conjugated plaquette holonomies. Source conjugation invariance and the chord triangle inequality imply chord(H_boundary)<=A t if every plaquette is good. A boundary -I thus requires A t>=2. The sharper angular argument requires A theta_t>=pi. These are necessary conditions only, not sufficient block constructions.

This explains why a fixed tiny repair patch cannot be assumed to work for arbitrary exterior loop flux as thresholds shrink. It says nothing adverse about a *physical* repair radius without also accounting for shrinking lattice spacing. This rectangular extension is written, not separately Lean-verified; the exact executed word checks concern the two-plaquette case.

## 5. Constructive result: an exact six-staple repair certificate

A four-dimensional link e is contained in six plaquettes. Cyclically rotate or invert each plaquette word so that e appears first with positive orientation. Removing e leaves a three-link return staple S_a, a=1,...,6. Set q_a=S_a^{-1}, represented as a unit vector in R^4. With u the variable link,

    Re(plaquette_a(u)) = u dot q_a,
    chord(plaquette_a(u))^2 = 2(1-u dot q_a).                (CAP)

On a nondegenerate periodic lattice these six staples use 18 distinct fixed edges. The code verifies the word orientation and trace dictionary in all four directions on four torus sizes.

Define

    rho_e(eta) = distance(0, convex hull{q_1,...,q_6}).

For the source range 0<t<=1, the **exact feasibility criterion** is

    exists u: all six incident plaquettes have chord<=t
       iff rho_e(eta) >= 1-t^2/2.                          (FEAS)

**Proof.** Let c=1-t^2/2>0. If a unit u satisfies u dot q_a>=c for every a, it does so for every convex combination. Applying it to the closest hull point r yields rho>=u dot r>=c. Conversely, the Euclidean projection property gives r dot q_a>=||r||^2. If rho>=c>0, u*=r/rho obeys u* dot q_a>=rho>=c. If rho=0, no positive c is feasible. No claim is made that the sphere max-min equals zero in every rho=0 case; that stronger assertion can fail.

### 5.1 This is gauge-invariant *joint loop* data

All q_a transform by the same endpoint action q_a -> k_x q_a k_y^{-1}, an orthogonal map of R^4. Thus rho is gauge invariant. Equivalently, with the 6-by-6 Gram matrix

    C_ab = q_a dot q_b = (1/2)Re Tr(q_a q_b^{-1}),
    rho^2 = min_{lambda_a>=0, sum lambda_a=1} lambda^T C lambda. (GRAM)

Each C_ab is a closed six-link staple-pair loop trace. This certificate therefore depends on joint local loop data, with an explicit finite read footprint, rather than raw gauge directions or separate arbitrary loop characters. It does not claim to reconstruct the entire joint gauge orbit; the Gram data suffice for this particular feasibility question.

The convex-hull characterization is elementary convex geometry, not claimed as a new general theorem. Its role here is an explicit application to the actual source's link and flag definitions.

### 5.2 Margin is essential for a probabilistic repair

Feasibility at equality can have zero Haar volume. Example: take target vectors (4/5,+/-3/5,0,0), repeated to make six staples, and t^2=2/5. Then rho=4/5=c_t and the feasible set is just u=1: the two inequalities force u0>=1. No positive repair probability follows from weak feasibility alone.

A quantitative statement uses a chord margin 0<epsilon<t. If

    rho_e >= 1-(t-epsilon)^2/2,

then all six plaquettes at u* have chord<=t-epsilon. Every u in the chord ball of radius epsilon about u* makes all six strictly good, by source chord invariance and the triangle inequality. Under the actual selected output law,

    gamma_e(all six incident plaquettes good | eta)
        >= q_kappa H{chord(g)<epsilon}.                    (REPAIR)

For example, rho_e>=1-t^2/8 permits epsilon=t/2. The Haar ball factor is positive. It is not claimed numerically strong enough for contraction.

**Important flag distinction:** Making the six plaquettes containing e good does not automatically unflag a site. A site has other incident plaquettes. For either endpoint, its other frozen incident plaquettes must already be good; for both endpoints this condition must hold at both. If that exterior condition holds, the repair unflags the endpoints. Otherwise it does not. The repair can change flags only within the 14-site affected hull from section 3, so a protected exterior gas remains unchanged, but the full density is not thereby factorized.

## 6. Return to the actual quantitative bottleneck

The new certificate gives a specific non-circular local statistic to test. Let

    u_m = sup_plaquette E_{nu_{m,N,p}} price(V_plaquette)

for the actual normalized generated law. For 0<s<=t, failure of the s-feasibility criterion implies that *every* choice of e, including its sampled actual value, has some incident plaquette with chord>s. Markov and the source normalization give

    nu{rho_e < 1-s^2/2} <= min(1,12 u_m/s^2).              (MOM)

In particular robust t/2 feasibility fails with probability at most min(1,48 u_m/t^2). This is a written probability inequality for the actual law, not an assumed independence assertion. It becomes informative only with an adequately small source-derived u_m. The additional frozen-plaquette tests needed to repair sites have their own costs.

PR #10 already provides a written one-step recurrence for this actual u_m:

    u_m <= min(2, 1-a_m^4+a_m^4 min(2,K_{R_m}u_{m+1})),
    a_m=I_2(kappa_m)/I_1(kappa_m), K_R grows like R^10.

We inspected that record at its pinned PR head. It explicitly reports that its full geometric/probability application is not formalized and that the bound does not close a multiscale contraction. Substituting it into (MOM) supplies no established useful uniform probability bound. We do not substitute the bare Wilson estimate at a generated stage.

Even a strong one-point feasibility probability would not control correlations of repair failures, bad corridors, or the retained physical fields. A successful next physical step must bound **connected gauge-invariant influence under the actual law**, not merely improve (REPAIR)'s noise constant or produce more one-link examples.

## 7. Decision and bounded continuation gates

**Retire as the main task:** universal per-address cavity multipliers; raw-label absolute tail optimization before source compression; a uniformly successful one-link flag repair independent of boundary loop flux; repeated noise-floor improvements.

**Preserve:** the existing WardBin shape compression; the written protected-cavity invariance lemma; the exact six-staple certificate and its strict-margin condition; the robust actual-output obstruction to the universal repair premise.

**Next physics gate:** Choose source-defined blocks/observables and a boundary-compatible resampling scheme that preserves a protected exterior cavity. Derive a *normalized connected* estimate for the resulting loop-dependent response (or connected incompatible-boundary events), uniform in volume/cutoff with explicit scale costs. Keep all boundary joint loop data, the reference action, and the full signed gas. Do not infer independent failures from local support or one-point moment bounds. If the only available statement is a conditional version of the desired mixing bound, record the missing hypothesis and stop that route.

**PR decision:** HOLD. These are useful source-level repair constraints and small written lemmas, not physical decay results. A scoped formalization of protected-cavity invariance or a precise six-staple lemma could be considered after checking overlap and proof integration. The existing WardBin theorem and elementary convex geometry are not novel contributions. No PR was opened, and no new automation was made.

## 8. Executed checks and limitations

Commands executed in this directory:

    python3 verify_flux_repair.py
    python3 verify_staple_certificate.py
    python3 -m py_compile verify_flux_repair.py verify_staple_certificate.py

All completed successfully. Outputs include exact Fraction calculations, not floating-point Monte Carlo:

- 120 noncommutative rectangle identities and 120 gauge-covariance cases;
- 120 exact repair optimizers and 960 rational lower-bound diagnostics;
- 530 good-pair boundary checks, 200 center-boundary squared-chord identities;
- 384 actual source-flag geometry checks on sides 4,5,7,9;
- 32 synthetic cancellation/compression states;
- 512 explicitly finite-Q8 noise-minorization controls (not continuous SU(2) Haar);
- 30 exact convex-hull projections, 90 threshold cases (44 feasible, 46 infeasible), 30 gauge-isometry checks;
- 16 actual link-stencil cases, 1,152 exact trace-coordinate identities, 236,232 inspected face stencils in the separate affected-hull enumeration;
- 48 signed finite exact-cover exterior-cavity invariance cases;
- a tangent-cap example proving why feasibility without a margin may have zero Haar probability.

The continuous Haar integral, probability inequalities, countable-series application, and general geometric proofs are written arguments. They have not been checked in Lean or independently reviewed. The container did not expose `lean` or `lake`; no formal replay was claimed. No selected RG history was numerically constructed. Finite controls cannot establish a uniform physical rate.
