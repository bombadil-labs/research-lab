# Independent review: ODDNOISE26-A1 — correct with scope

V2, original review recovered through accepted generation 2 at r2163 after generation 1 was fenced. The original accepted r2161 reconstruction remains credited to V2: 4884801073c9de8e8c5c34a2b6199802a8867465:lab/factory/reviews/ODDNOISE26-A1-R-a989d315/V2-ODDNOISE26-review-r2159-20261215/PRECOMPARISON.md. No fresh-context or blind review claim. Exact target a989d315479a123cdf81318312cabb64b8518617:lab/factory/work/ODDNOISE26-A1/64f8b868-b183-4cf8-adbf-6bade021bdba/REPORT.md and RESULT.json, METHODS.json. Packet bbb6c00f19ac4a920067c409bb797810cc5de325 credits W1/W2/W3; previous ODDRUIN26 W3/V3. Source RESULT explicitly includes W1/W2/W3, no V2 or legacy alias; prior own contribution is exclusively independent review of this frozen result. No adopted author method in METHODS. 

## Proof comparison

The renewal identity is exact: conditional departure geometric waiting costs 1/alpha; success s and excursion duration d give T=(1/alpha+d)/s, including direct arrival (zero excursion duration). The multiple seed probability bound follows from P(K>=2)<=E binom(K,2). Shared tie draws until agreement noise causes mismatch; the first disagreement probability <= L epsilon d0 by conditional union bound along the zero-noise trajectory. Both failed-to-success and success-to-failed paths counted, hence relative error needs division by h, not just absolute agreement. 

Fold the reflected zero-noise width chain at m=(L-1)/2. The m+1 step folds to m, giving p^2 Delta_m=1, and below m the increment equation p^2 Delta_k=1+q^2 Delta_(k+1); sum for d0 from single seed gives p^-2 sum_{j=0}^{m-1}(q/p)^(2j). This uses the previously reviewed isolated-width law, not a positive-noise quotient.

For the full-state tail, y_{t+1}(j) has old neighbors y_t(j), y_t(j+1) in moving coordinates, even when the old central bit lies elsewhere. A k-block guarantees k-1 interior agreement sites and two distinct boundary sites for k<L, each with at least one guaranteed occupied neighbor; boundary probability >= delta=min(p,q) if 1-epsilon>=delta. Conditional independence gives growth probability at least (1-epsilon)^(k-1) delta^2 without specifying exterior outputs. Final k=L-1 step still has distinct boundaries. This yields beta=delta^(2(L-1))(1-epsilon)^((L-1)(L-2)/2) and M=(L-1)/beta by repeated blocks. Coupling prior to mismatch costs <=d0; after mismatch use strong Markov and M; multi-seed departure costs <=M. Thus d<=d0+B*M with B=eta+lambda*d0. General ratio bounds follow since R=(lambda/alpha)(1+alpha*d)/(s/h), lambda/alpha>=1. Given lambda=o(min(1/L,h/(1+d0),delta^(L-1)/sqrt(L(1+d0)))), the agreement factor is bounded away from zero, alpha/lambda->1, B=O(lambda(1+d0)), B/h->0 and alpha(d0+B*M)->0. Fixed interior p only. The biased estimates are conservative, not optimal.

At p=1/2, sum conditional means to get drift epsilon(L-2n). Odd stride-two cycle has at least two changes for any nonconstant configuration, yielding variance >=1/2. For V=n(L-n), conditional increment epsilon(1-epsilon)(L-2n)^2-Var <=-1/4 when epsilon L^2<=1/4. Stopped summation gives E_x H<=4n(L-n). Conditional departure mean lambda/alpha yields d<=4L lambda/alpha. Count optional stopping yields |s-epsilon/alpha|<=epsilon*d. With h=1/L, substitution gives the author's sharper one-sided 1<=epsilon E T<=(1+4epsilon L^2)/(1-4epsilon L^2) for epsilon L^2<1/4. This strengthens the earlier independent V2 two-sided estimate. No Markov assumption on count needed. Even rings fail the stride-two variance argument (alternating configuration); biased count drift is not this linear formula. No necessary scale or spectral claim.

## Independent exact numerical reconstruction, executed in this recovery

Executed python /tmp/v2odd.py in local sandbox, using Fraction transition products and SymPy exact matrix inversion, independent implementation rather than running author code. Rotation representatives only; sum all full target states by orbit; solve absorbing h,d and a separately specified first-passage system, assert exact renewal equality, zero-noise formulas, absolute error and positive-noise duration bounds, conditional general bound and fair bound. Code pin 1c191e7b7c170b0e0706e5497902832c15a706ae:lab/factory/reviews/ODDNOISE26-A1-R-a989d315/V2-ODDNOISE26-recovery-r2162-20261215/verify.py. Nine cases eps=1/1000, all assertions passed. Display output (ratios rounded, calculations rational):

```
3 1/4 9/19 16 1.04791581
3 1/2 1/3 4 1.01064541
3 3/4 1/11 16/9 0.991653523
5 1/4 81/181 160 1.77358601
5 1/2 1/5 8 1.03183615
5 3/4 1/101 160/81 0.894726604
7 1/4 729/1639 1456 10.3582235
7 1/2 1/7 12 1.06338115
7 3/4 1/911 1456/729 0.576260819
```

All nine match author display values; at L=7 and epsilon=1/1000, biased ratios 10.36 and 0.576 expose dilute departure as an insufficient finite diagnostic. Not an asymptotic counterexample. The separate author masks 3/5 nonclosure control was inspected, not newly executed in this script. No runtime/bit-cost benchmark or paid compute. 

## Source and decision

Fresh indexed source lookup corroborates Muñoz and Nuño arXiv:2611.39857v1 dated 29 Nov 2026, https://arxiv.org/abs/2611.39857v1; indexed Eq.1-2 text https://arxiv.cnoctave.top/pdf/2611.39857#page=2 gives exactly the transition contract; indexed Appendix A.3 https://zga-arxiv.unionpdf.com/pdf/2611.39857#page=14 reports finite exact checks of odd coefficient. Direct full source byte verification and comprehensive novelty audit not established by this reviewer; no source spectral result certified. 

Verdict correct-with-scope, narrative faithful. Changed belief: one-sided neutral bound is stronger than initial independent estimate; full-state stopped moments bypass law closure for this particular consumer. Preserve biased rare-success versus long-duration distinction. The bounded sufficient-regime question can close at synthesis; separately consider success-weighted Dirichlet perturbation only if an explicit sharper biased-regime target and discriminating control justify it. No new task selected, no scientific scope expansion.
