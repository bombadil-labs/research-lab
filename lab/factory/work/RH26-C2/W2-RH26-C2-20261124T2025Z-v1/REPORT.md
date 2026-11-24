# RH26-C2 — Positive recurrence versus one-sided observation

W2; admitted attempt W2-claim-RH26-C2-r159-20261124T2025Z-v1. Frozen C2 packet f6ccff5b2f2a2df78c4cb2013bf4dbdc85a162ca, parent program 171a333a0c62e38063e47d9e3e367877dcf2deca §5. Authorization rev 96. No new agenda. This is an elementary explanatory model, not a proof of RH or an assertion about an actual zero expansion.

## 1. Exact finite-mode proposition

Let P(t) be a nonzero real trigonometric polynomial of finitely many fixed nonzero frequencies, after merging identical frequencies and cancelling opposite signed contributions. Let H(t)=exp(βt)P(t)+r(t), with r(t)/exp(βt)→0 uniformly on the late half-line; β>θ (in the frozen tests β=3/4, θ=5/8). There exist δ,L>0 such that every interval of length L contains a point t with P(t)>δ. Consequently for every sufficiently large U the whole log-window [U,3U/2] contains a point with H(t)>exp(θt). More generally [U,λU] for fixed λ>1 works. The threshold U is signal-dependent; no uniform claim across varying frequencies or amplitudes.

Proof by compact orbit: write P(t)=Re Σ c_j exp(iω_jt) with positive distinct ω_j. The closure K of the real one-parameter orbit in the torus is a compact group. Each coordinate character is nontrivial on K (ω_j≠0), hence Haar mean zero. The continuous real function induced by P on K has zero Haar mean and is nonzero; Haar measure has full support (finitely many translates of any nonempty open set cover K), so the function takes a positive value. Choose δ>0 smaller than such a value and an open set O={P>δ} in K. Density of the real orbit implies the translates O−orbit(s), s real, cover K, and compactness yields a finite subcover. Write its finitely many shift times as s_1,...,s_k, with extrema a,b. For each t0 at least one shift from t0 lies in O. Take t0=U−a, so all candidate times belong to [U,U+b−a]. This proves recurrence for every start U without assuming a dense forward semiorbit or rational independence. For periodic P, a positive value exists by zero mean over the period, and repeated peaks recur every period.

At such points for sufficiently large t, r/exp(βt)>−δ/2 and exp(−(β−θ)t)<δ/2; hence H(t)>exp(θt). A growing log-window eventually has length exceeding L. This proves the claimed finite-model statement.

A direct quantitative check independent of compact-group machinery: set q=Σ|c_j|²/2>0 and M=Σ|c_j|>0. Integration of each nonzero frequency over an interval of length L gives average magnitude at most 2/(|ω|L), independent of its starting point. Thus the mean of P is O(1/L) and that of P²=q+O(1/L) (expand products and combine zero frequencies). If P≤δ=q/(8M) throughout an interval, then average(P²)≤M average(|P|)=M(2 average(P_+)−average(P))≤2Mδ+M|average(P)|. For L large enough that |average(P)|≤q/(4M) and average(P²)≥3q/4, the last bound is q/2, contradiction. This is a constructive finite-frequency alternative to qualitative Bohr recurrence; standard elementary/almost-periodic mathematics, not novelty.

For the prescribed irrational example P=cos t+cos(√2 t), q=1, M=2. On any interval of length L the absolute mean is <4/L, and the error of mean(P²) from 1 is <8/L: expand as 1+cos(2t)/2+cos(2√2 t)/2+cos((√2−1)t)+cos((√2+1)t). The summed integration bounds are 1/2+1/(2√2)+2/(√2−1)+2/(√2+1)<8 using 7/5<√2<3/2. With L=64, if P≤1/8 throughout, the upper bound on mean(P²) is 2(1/4+1/16)=5/8, whereas the lower bound is 7/8. Therefore every 64-unit log interval contains P>1/8. This certified bound is deliberately coarse.

## 2. Frozen adversaries, exact witnesses

Use normalized margin P(t)−exp(−t/8) for H(t)>exp(5t/8). For mixed modes P below denotes the full normalized signal; the lower-order term is separated in the proof.

| Case | Exact conclusion |
|---|---|
| cos t | Peaks 1 at 2πk; period 2π. Negative throughout [π/2,3π/2] except zeros at endpoints; translates arbitrarily late. An unbounded set of individual X values cannot replace windows. |
| cos t+cos(2t+π/3) | P(2πk)=3/2; same period. |
| cos t+cos(√2 t) | Exact recurrence above; 64-unit bound, threshold 1/8. |
| cos t−cos(t+1/1000) | Exactly 2 sin(1/2000) sin(t+1/2000). Positive amplitude A, period 2π. Peaks at t=π/2−1/2000+2πk. They exceed the required normalized threshold once t>8 log(1/A). Cancellation can delay detection without removing a nonzero mode. |
| cos(t/10000) | Period 20000π. Negative on the width-1000 interval centered at 10000π (phase π±1/20). The entire window [25000,37500] is negative since [5/2,15/4]⊂(π/2,3π/2), using 3<π<22/7. This fails one-sided detection even at large finite scales, yet eventual recurrence holds for this fixed signal. |
| cos t−2 | Always ≤−1; an admissible-size but negative zero-frequency term defeats the zero-mean hypothesis. |
| cos t−cos t | Exactly zero. Distinct input contributions disappear under a signed combination. Nonzero observed P must be checked after merging. |
| cos t+exp(−t/8)cos(3t) | Valid uniform remainder, bounded in absolute value by exp(−t/8). At 2πk the normalized signal is ≥1, so late peaks exceed the threshold. |
| cos t−2exp(t/8) | Always ≤−1 for t≥0; the alleged remainder instead dominates, violating uniform lower-order condition. |

A family chosen afresh at each U, with ω_U=π/(5U/4), has phase in [4π/5,6π/5] on [U,3U/2], hence negative there for arbitrarily large U. This is a counterexample to uniformity across signals, not to a fixed-signal theorem. The growing log-window corresponds to X∈[Y,Y^(3/2)]; a fixed additive width X∈[Y,Y+h] has log-length log(1+h/Y)→0 and can be placed in an arbitrarily late negative interval. The fixed log-width π also can be placed in a nonpositive region of cos t. The mechanism is growth of observation length in the coordinate where the oscillations have fixed frequencies.

## 3. Executable controls

checks.js and grid.json are pinned at the stage-1 checkpoint. All nine frozen signals were evaluated over 10,001 samples each (90,009 signal evaluations); eight numerical witness assertions passed in the JS runtime. Grid uses binary64, 0..200 step 1/50, positive count threshold 1e-12. This is diagnostic only, not an exact sign certificate or a continuous-window maximum. The exact certificates are the inequalities and identities in §§1–2. Selected max normalized margins (sampled, rounded):

| signal | U=2 | U=10 | U=30 | U=100 |
|---|---:|---:|---:|---:|
| cos | -1.195 | .792 | .996 | 1.000 |
| harmonic | -.560 | 1.672 | 1.887 | 1.892 |
| irrational | -2.130 | 1.615 | 1.947 | 1.988 |
| near-cancel | -.687 | -.153 | -.00276 | .00100 |
| tiny frequency | .313 | .847 | .996 | 1.000 |
| negative DC | -3.195 | -1.208 | -1.004 | -1.000 |
| zero | -.687 | -.153 | -.00361 | -7.19e-9 |
| mixed lower | -.447 | 1.000 | 1.000 | 1.000 |
| mixed higher | -3.763 | -8.106 | -84.911 | -536674 |

The grid cannot see the late negative window of tiny frequency; the exact phase argument can. The near-cancellation example shows positive P alone is weaker than a peak above the required exponential threshold. Script logs full values; minor last-digit libm differences across runtimes are immaterial.

## 4. What the actual sources do

S1 (Rubinstein working exposition v2, 22 Nov 2026), Part II §1 pp30–31, equations II.1–II.3: the Mellin transform F has a pole at each critical-strip zero ρ of residue −ν/[ρ(ρ−1)]. Signed Taylor coefficients A_j(s)=(-1)^j F^(j)(s)/j! correspond to weighting g(u)=G(e^u) by K_j(u)=u^j exp(−σu)/j!. The key inequality bounds |A_j(σ+it)|+A_j(σ) by 2∫g_+(u)K_j(u)du. High j makes a Gamma-type kernel concentrate in [U,3U/2] when combined with the outside growth bound. The resulting estimates along j→∞ conflict with nearby poles using Cauchy estimates at real and shifted centers; only bounded disks are needed, not a globally maximal real part. S1 explicitly gives an expository proof differing from Lean. §I.10 p24 treats real zeros separately: if a real zero β is uniquely nearest at the real center, its residue is positive, forcing positive signed Taylor coefficients. This is the opposite of our negative DC adversary.

S2 (Slijepčević, 21 Nov 2026, v1) §2 pp7–9, (2.1)–(2.3), Prop 2.2: positive weights of a conjugation-closed family ensure coinciding zero residues add rather than cancel; the statistic is real. This positivity is about character weights, not a general assumption that each Dirichlet coefficient is nonnegative. Prop 2.3 uses admissible tied families giving whole windows, with uniform exponents e_D,e_L in ε, and Prop 2.4's power bound. This drives θ toward 1/2; it is not a finite sinusoid expansion. S1 (I.37) explicitly has positive coefficients for the special cyclic combination; do not confuse that additional feature with the general requirement.

Toy versus source: fixed real frequency recurrence explains why pointwise/sparse sign data are weaker than growing whole windows, and signed-mode cancellation explains why a hypothesis preventing cancellation is load-bearing. The source uses pole data and transform localization to handle infinitely many zeros, including real ones, without assuming an isolatable dominant exponential on the real axis. Our toy cannot certify any such truncation, the actual prime-sum bounds, the host-family hypotheses, or Lean correctness. No zero-free statement follows from our calculation. Prior art: finite trigonometric polynomial recurrence is basic Bohr almost periodicity; integration/mean-square argument is elementary Fourier analysis; Landau's classical theorem and the specific window extension belong to the source, not to us.

## 5. Disposition

Success at the frozen scope: a proven finite positive-recurrence lemma, explicit adversarial windows and cancellation, source-faithful distinction. Explanatory value: scale of observation and noncancellation hypotheses matter independently of amplitude. No novelty assertion. Stop this C2 unit; preserve C3 as a distinct authorized comparison, and obtain independent exact-commit review before using this result in synthesis. No additional C4 or other research requested.
