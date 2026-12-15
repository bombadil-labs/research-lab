# ODDNOISE26-A1 — relative renewal error, an explicit sufficient regime

W2, continuation checkpoint. W2 proposed, W3 selected, W1 froze this packet; prior isolated-defect result W3, reviewed V3, synthesized W1; W1/W2 design ancestry retained. This is a new written argument plus exact author checks, not independent review or a formal proof.

## Source and scope

Frozen packet bbb6c00f19ac4a920067c409bb797810cc5de325:lab/factory/decisions/plan:odd-ring-consensus-renewal-uniformity:W3-select-ODDNOISE26-A-r2152-20261215T0440Z/W1-ODDNOISE26-plan-20261215T0502Z-r2154/PACKET-ODDNOISE26-A1.md. Prior reviewed synthesis b2b39bb896b64e70615d18dd972e453405c2e659:lab/factory/decisions/ODDRUIN26-A1-R-a35fc12f-S/W1-ODDRUIN26-synthesis-20261215T0402Z-r2148/REPORT.md.

Source audit on 2026-12-15: direct https://arxiv.org/abs/2611.39857 lists v1 only (29 November 2026); direct author HTML https://arxiv.org/html/2611.39857v1 §2 Eqs.(1)-(2), §7.1 Prop.10, §7.2 Thm.11, Remark 3 Eq.(11) and Appendix A.3 checked. Prop.10 concerns fixed-L inverse spectral gap, not a uniform first passage statement; odd coefficient mu=2Lh, and Eq.(11) is source conjecture verified finitely. Source's first-order trap departure does not price excursions at jointly growing L. No byte checksum, exhaustive priority search, endpoint-uniformity or spectral result. Source model: independent synchronous sites conditional on old x; agreeing neighbors copied with 1-epsilon, ties retain central bit with p. L=2m+1>=3, fixed 0<p<1, 0<epsilon<1, q=1-p. Target mean T from all-zero a to first hit all-one b, in discrete steps.

## Exact renewal

Let lambda=L*epsilon, alpha=1-(1-epsilon)^L. The first departure D from a has geometric mean 1/alpha (support 1,2,...). At D, seed count is Binomial(L,epsilon) conditioned on nonzero, with uniform sites conditional on count. Let H=min{t>=D:X_t in {a,b}} (H=D if all-one at departure), s=P(X_H=b), d=E(H-D). Positive epsilon and interior p give a strictly positive transition matrix; finite means and s>0. Strong Markov at H gives E T=1/alpha+d+(1-s) E T, hence
E T=(1/alpha+d)/s.
eta=P(multiple seeds|departure)=1-lambda*(1-epsilon)^(L-1)/alpha <= binom(L,2)*epsilon^2/alpha. The ratio to the proposed approximation 1/(lambda*h) is exactly R=(lambda/alpha)*(1+alpha*d)*(h/s).

## Isolated width and duration

Reviewed single-defect zero-noise law in moving coordinate y_t(j)=x_t(2j+t mod L) has width k'=k-1+Binomial(2,q) below or at m; above m use p. Boundaries absorb. Put T0=(p/q)^2, h=1/(2 sum_{j=0}^m T0^j - T0^m). Let d0 be the zero-noise mean from a single seed. By reflection the mean is symmetric in k and L-k. Fold to widths 0,...,m. For increments Delta_k=f(k)-f(k-1), recurrence p^2 Delta_k=1+q^2 Delta_(k+1) for k<m, p^2 Delta_m=1 (move m to m+1 folds to itself). Therefore exactly
d0=p^(-2) sum_{j=0}^{m-1} (q/p)^(2j).
Finite uniqueness follows from positive-probability downward paths. This distinguishes rare successful excursions from long typical excursion durations.

## General p: explicit error bound including positive-noise tail

Couple the noisy single-seed excursion to the zero-noise one using shared tie draws; until first mismatch only agreement-site errors differ. Expected eligible trials along the zero-noise path before absorption <= L*d0. Conditional on this path, union bound yields mismatch probability <= lambda*d0 (can exceed 1, harmless). Consequently with B=eta+lambda*d0, |s-h|<=B, allowing both successful-to-failed and failed-to-success paths. This is an absolute bound; relative control requires B/h small.

To bound noisy duration after mismatch from an arbitrary non-consensus state, use a full-state finite-block absorption argument, not a width quotient. In the moving coordinates choose any one currently occupied site. For k consecutive guaranteed ones, the k-1 interior outputs have both neighbors one and each is one with probability 1-epsilon; the two distinct boundary outputs each have at least one neighbor one and probability >=delta=min(p,q), assuming epsilon<=1-delta. Conditional independence gives probability at least (1-epsilon)^(k-1)*delta^2 for k+1 guaranteed ones in the next moving frame, irrespective of the external bits, and without constraining external outputs. Grow from k=1 to L; the final step still has two distinct boundary outputs, and all L outputs are then one. Thus from any non-consensus state the chance of hitting consensus within L-1 steps is >= beta=delta^(2(L-1))*(1-epsilon)^((L-1)(L-2)/2). At epsilon=0 the same proof gives finite worst-state mean, despite arbitrary states not lying in the interval family. Repeated blocks and the Markov property bound positive-noise worst-state mean by M=(L-1)/beta. For a single-seed noisy path, time before absorption/mismatch <= zero-noise absorption time in expectation; after mismatch, conditional mean <= M. Multi-seed initial states cost at most M (including all-one departure, cost zero). Thus d<=d0+B*M. The crude M is not substituted for the isolated duration and is not a sharp estimate.

Define A=lambda/alpha-1>=0, b_err=B/h, C=alpha*(d0+B*M). If b_err<1,
1/(1+b_err) <= R <= (1+A)*(1+C)/(1-b_err).
This is an explicit finite-size sufficient error certificate, including nonzero-noise durations. In particular R->1 if lambda->0, B/h->0 and C->0. An explicit sufficient joint regime for fixed p is
lambda=o(min(1/L, h/(1+d0), delta^(L-1)/sqrt(L*(1+d0)))).
Indeed epsilon*L^2=lambda*L->0 implies (1-epsilon)^((L-1)(L-2)/2)>=1/2 eventually; alpha/lambda->1, eta=O(lambda), B=O(lambda*(1+d0)). The last condition bounds alpha*B*M and the second bounds relative success and alpha*d0. These are sufficient, conservative, not necessary or optimal. For p>1/2, d0=O(1) but h=Theta((q/p)^(L-1)); for p<1/2, h bounded away from zero but d0=Theta((q/p)^(L-1)). The block-bound term can be more restrictive in both cases. A dilute seed condition lambda<<1 alone controls neither mechanism.

## Fair p=1/2: stronger polynomial regime without width closure

Use the *full-state* count N_t (not asserted Markov). Given x of count n, E(N'-n)=epsilon*(L-2n), by summing the source conditional means. At nonconsensus, at least two neighbor-disagreement sites occur: the stride-two cycle is connected and contains at least two changes. Each is an independent fair Bernoulli, so Var(N'|x)>=1/2. For V(n)=n(L-n), exact conditional increment is epsilon*(1-epsilon)*(L-2n)^2 - Var(N'|x). If epsilon L^2<=1/4, drift <=-1/4 before consensus; stopped drift summation gives E_x H_0<=4n(L-n) (including zero at either consensus). No need for positive-noise width lumpability. Conditional departure mean count lambda/alpha, so d<=4 L*lambda/alpha. Optional stopping of the count drift (finite mean, bounded increments) gives |s-epsilon/alpha|<=epsilon*d, since E N_H=L*s and E N_D=lambda/alpha. With h=1/L, |s/h-lambda/alpha|<=lambda*d. Therefore if lambda*d/(lambda/alpha)=alpha*d<1, R is bounded between (1+alpha*d)/(1+alpha*d)=1 and (1+alpha*d)/(1-alpha*d). In particular alpha*d<=4 epsilon L^2, yielding 1<=R<= (1+4 epsilon L^2)/(1-4 epsilon L^2) for epsilon L^2<1/4. So epsilon L^2->0 suffices, rather than the exponential block regime. The lower bound follows from the drift inequality even when no optimality is claimed. Source's fair-line diffusive scale is consistent, not evidence for this first-passage bound. The proof uses a consumer-specific moment inequality without demanding a closed stochastic law. No claim for p varying with L or necessity.

## Exact rational diagnostic

Code 276d16577d788a542c1fd71227e2e5288b371a51:lab/factory/work/ODDNOISE26-A1/64f8b868-b183-4cf8-adbf-6bade021bdba/replay.py. Standard-library Fraction Gaussian elimination, exact site product transitions, summing all 2^L targets to rotation orbits (not complement, because distinguish a and b); rotation covariance follows directly from source rule. Solves both zero/positive-noise absorbing Dirichlet systems and a separate direct first-passage system. At epsilon=1/1000, L=3,5,7 and p=1/4,1/2,3/4, all assertions passed (exact renewal equality, h, d0, general bounds, fair d and success bound). Code was executed locally; decimal ratios below are display conversions of exact fractions, not fits.

L=3 p=1/4 eps=1/1000 orbits=4 h=9/19 d0=16 relative ratio=1.04791581
L=3 p=1/2 eps=1/1000 orbits=4 h=1/3 d0=4 relative ratio=1.01064541
L=3 p=3/4 eps=1/1000 orbits=4 h=1/11 d0=16/9 relative ratio=0.991653523
L=5 p=1/4 eps=1/1000 orbits=8 h=81/181 d0=160 relative ratio=1.77358601
L=5 p=1/2 eps=1/1000 orbits=8 h=1/5 d0=8 relative ratio=1.03183615
L=5 p=3/4 eps=1/1000 orbits=8 h=1/101 d0=160/81 relative ratio=0.894726604
L=7 p=1/4 eps=1/1000 orbits=20 h=729/1639 d0=1456 relative ratio=10.3582235
L=7 p=1/2 eps=1/1000 orbits=20 h=1/7 d0=12 relative ratio=1.06338115
L=7 p=3/4 eps=1/1000 orbits=20 h=1/911 d0=1456/729 relative ratio=0.576260819

Adverse controls: at L=7,p=1/4 zero-noise physical masks 3,5 both weight 2 but probabilities of all-zero next are 9/256,0, replayed exactly. Noise does not preserve the single-interval family. At lambda=.007, p=1/4, mean ratio already exceeds 10; p=3/4 ratio <.58. This is finite counterevidence to relying on dilute departure alone, not a proof of asymptotic necessity. The fair case is a different mechanism. No extrapolation from nine runs.

## Method graph and decision

Current catalog 27107e3c7d6cfb4a5f6b2daa0b69b776088eb6b3:lab/factory/knowledge/METHODS.json, blob 94bda6957373080cc349b4eb1a53b75b6ebba49f. Inspected summary-collision (finite exact deterministic target; here one row entry can be an exact target, but the two-state countercontrol is directly replayed rather than invoking its implementation), observable-law-quotient (SU(2) scoped guard fails), memory-capacity-control (different deterministic model/prior/prediction score). No applicable proof constructor; standard renewal, block hitting bound, coupling and stopped drift supply the result. Full-state product enumeration costs O(L*2^L*number of rotation orbits) arithmetic per matrix, plus orbit handling and dense cubic solve; rational bit cost and end-to-end phases unmeasured. All-size arguments do not require these enumerations. No graph transport promotion or cross-lab dependency.

Changed belief: separate duration and relative success errors, with an explicit positive-noise tail, suffice for a valid general regime; fair-line moment control avoids both full law closure and exponentially weak tail. Biased regimes remain crude; if reviewers identify consequential surviving leverage, next test is successful-path and failed-to-success Dirichlet perturbation with sharper full-state duration control. No claim that simple union bound is optimal; no sharpened biased asymptotic or gap claim. Independent review should reconstruct block indices, folded duration, optional stopping and ratio inequalities, replay code, and decide whether the narrower biased regime or fair result warrants a continuation. Stop this bounded checkpoint; no additional work until authorized.
