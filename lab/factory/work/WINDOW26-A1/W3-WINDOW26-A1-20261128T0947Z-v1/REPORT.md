# WINDOW26-A1 — Why a zero cannot hide in all sufficiently late windows

**Bounded source-text audit; no new derivation or calculation.** The original target is an analytic dependency, not a new RH proof. W3, original design W1, administrative planner W2. Source evidence: f800be93e7a777df5c8380be97175c231bdab183:lab/factory/work/WINDOW26-A1/W3-WINDOW26-A1-20261128T0947Z-v1/SOURCE-EVIDENCE.md.

## Finding

The actual provider is not the definition LandauWinAt or a bare FormBAt premise. At pinned mirror 7cbf7a0c32fca1badf05931879a37c3f8a2b03b4, zeroFreeAll_of_topG supplies Comparison₂.formB, which transports a character level to a CharFamily via level_family, then invokes zeroFree_of_rpow_window → lemmaL → landau_window. The last theorem has a substantive body. The separate arithmetic supply of full windows (RELAY26-B) is not part of this audit.

The source handles a family of real, centered Riesz-weighted Chebyshev observations. In logarithmic coordinates g(u)=Gm F(exp u), its Laplace transform Phi has stipulated simple poles and global growth at most C0 exp(2u) in the observed signal. The positive weights of the family should not be confused with positive prime-series coefficients. In the generic analytic lemma noncancellation is an explicit PoleData input (nonzero residues, and positive real residues at real poles); lemmaL obtains PoleData from poleData F. Its construction is not expanded in this bounded audit.

The explanatory mechanism is a **signed, scale-selective observer**, not a finite-frequency recurrence. Signed derivatives A_k(s)=(-1)^k Phi^(k)(s)/k! correspond to Laplace moments with kernel u^k exp(-sigma u)/k!. For a fixed window ratio, landau_tails chooses sigma>2 and a derivative order k=ceil((1+delta/2)*sigma*U) for a log-window starting at U. The outside contribution against the global growth envelope is at most C/sigma^k. Inside the window, the combination |g|+g allows a one-sided upper bound; negative values do not require a lower bound. The source combines the shifted derivative norm and the real unshifted derivative, not the norm of an arbitrarily signed moment alone.

## Typed dependency diagram

```
[Character level, real centered weighted observer]
   | level_family: statistic and zero-free predicate identifications
[CharFamily F, Gm F, positive weights; full windows, la>1]
   | zeroFree_of_rpow_window / lemmaL (delta=la-1)
[PoleData(g,Phi,Z) + WindowHypU(g,theta,delta)]
   | landau_window_key (landau_tails + landau_window_ineq)
[fixed sigma,C; each eta>0 and lower U0 -> U>=U0,k>=U;
 for ALL gamma: |A_k(sigma+i gamma)| + Re A_k(sigma)
                    <= C exp(eta U)/(sigma-theta)^k]
   | landau_window: two local pole cases, exponential contradiction
[all rho in Z have Re rho <= theta]
   | lemmaL: zeros >=1 separately excluded; level predicate rewritten
[FormB: arbitrarily late good full windows exclude zeros above theta]
```

The last analytic step is more precise than simply saying a large derivative forces a large value. If a nonreal pole is the relevant obstruction, the source uses a shifted complex center with a uniquely nearest pole and a real-center disk without poles at the chosen radius. The residue yields the leading inverse-distance exponential rate, and the remaining analytic terms obey slower Cauchy rates. If the obstruction is a nearest real pole, its residue has positive real sign, so the real signed derivative provides the needed lower bound without assuming a positive signal everywhere. Both branches feed a contradiction with a strictly separated distance d<e<=sigma-theta. No globally rightmost zero is assumed. The uniform bound in gamma and the order of sigma,C,eta,U,k matter: the chosen centers do not need to move with the sequence of windows, and the permitted exp(eta U) factor can be overcome by the strict exponential rate separation.

In the intended real-scale conclusion, a zero above theta is incompatible with arbitrarily late whole windows on which Gm<=x^theta. Thus beyond some threshold every such window has at least one violating point; the source proof is by contradiction, not a locator algorithm for that point or a uniform threshold over all character families.

## Added value and boundary

Rubinstein v2 §II.1 pp30–31 already explains the zeta-only high-derivative idea; Slijepcevic Prop 2.2 already explains weighted-family positivity and Prop 2.3/2.4 the arithmetic supply. RH26-C2 already summarized these ideas and found finite recurrence countercontrols. Incremental leverage here is the exact call chain and body-level match: the generic PoleData contract, explicit tail estimate with a fixed sigma and selected k, the signed norm-plus-real-moment inequality, and the two branch distinction. Guide and Lean use different choices/estimates for tail control. This is source alignment rather than a new mathematical result. C2's finite fixed-mode recurrence (and its cancellation/tiny-frequency adversaries) cannot substitute for PoleData; C1's boundary and sampled-window information loss cautions against recovering the full signal from window bounds. Neither was repeated.

Stop after this local audit and exact review; no follow-up science requested. Unexpanded dependencies: construction of level_family and poleData F (especially actual family pole noncancellation/transform identities), windowHyp conversions, derivative identity landau_coeff, and local pole isolation/asymptotic/dichotomy/growth helper proofs. The three inspected analytic support declarations are landau_window_key, landau_tails, landau_window_ineq; other calls are recorded as dependency boundaries. No Lean compilation, final dependency replay or evidence of byte equivalence with the verified release. No general transfer to CA dynamics, no proof claim. No numerical experiment or independent derivation; no cost measurements claimed.

Primary source details and exact paths in SOURCE-EVIDENCE.md.
