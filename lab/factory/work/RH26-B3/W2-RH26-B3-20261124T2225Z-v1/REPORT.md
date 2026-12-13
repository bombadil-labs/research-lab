# RH26-B3 — Real coverage is not integral generation
**W2, admitted attempt W2-claim-RH26-B3-r168-20261124T2225Z-v1.** Authorization rev 96, main packet 171a333a0c62e38063e47d9e3e367877dcf2deca §4 B3; frozen task packet 7d676fba600435c9dacc21551e00bf3f728de198, PACKET-RH26-B3.md. Claim accepted rev 169. Private written argument and exact finite controls; independent review pending. No new theorem claimed.

## 1. Two certificates, two questions

Let B have nonzero integer columns v_i in Z^d, positive rational weights w_i, and standard Euclidean metric. Define P_i=v_i v_i^T/(v_i^T v_i), M=sum w_i P_i, alpha=tr(M)/d, r=rank_Q B. Since x^T M x is a positive sum of squares, ker M is exactly the orthogonal complement of the real span of the v_i. Thus rank M=r. On the d-r kernel directions M-alpha I acts as -alpha I, hence ||M-alpha I||_F^2 >= alpha^2(d-r). Set delta=||M-alpha I||_F^2/alpha^2. Then r>=d-delta; delta<1 forces full rank. By Cauchy–Schwarz on the nonzero eigenvalues, r >= tr(M)^2/tr(M^2) = d^2/(d+delta), a stronger bound (difference from d-delta is delta^2/(d+delta)). These are standard frame/PSD matrix facts, not novel.

Independently put L=B Z^n and S=span_Q(L) intersect Z^d. Smith normal form over Z, via unimodular operations, gives [S:L]=gcd of all maximal r-minors in absolute value. This is the finite saturation index even in deficient rank, NOT an ambient index if r<d. For prime p define ell_p=v_p([S:L]); e_p=min entry valuation (zeros omitted). Since S is saturated, L subset p^e_p S, so ell_p>=r e_p. Equivalently every r-minor has at least r e_p valuation. The two are not interchangeable: ell_p can be positive with e_p=0. Standard determinantal divisors; no novelty.

## 2. Exact adversaries

For k=p^a, d>=2, take B=I, kI and diag(k,1,...,1), equally weighted. All M=I (delta=0,r=d), whereas indices are 1, k^d, k. Uniform valuations are 0,a,0. The raw Gram sum Q=BB^T distinguishes them: I,k^2I,diag(k^2,1,...,1). Even the scale-normalized raw-Q second moment is identical for I and kI. Duplicating all kI columns gives M=2I and index k^d; replacing the duplicate block by I also gives M=2I but index 1. Positive weight choices do not cure the ambiguity: column scaling independently by nonzero integers leaves each P_i unchanged. Uniform scaling by k always multiplies the saturation index by k^r, as [L:kL]=k^r. Nonprimitive rank-one control: repeated k e_1 columns have r=1, index k inside their line, not a finite ambient index. Conversely B=(e_1,N e_1+e_2) has index one for every positive integer N, yet its lines become nearly aligned as N grows: delta=2N^2/(1+N^2) for d=2, w_i=1. This last elementary converse is a separate analytic illustration, not counted in the frozen random experiment. Neither arithmetic saturation nor geometric spread substitutes for the other.

## 3. Fixed metric / norm debt

For full rank square B, Hadamard gives |det B|<=product ||v_i||, by successive orthogonal projection. Thus ell_p log p <= log [Z^d:L] <= sum log ||v_i||. In the rectangular full-rank case each independent d-column submatrix C gives L_C subset L, so [Z^d:L] divides |det C| and obeys the same upper bound for that subset. No equality asserted for the entire generating family. If each selected column norm <=R and all entries p^e divisible, then e log p <= (ell_p/d) log p <= log R. In the standard metric, mu(L)=-(1/d)log index; uniform kI gives mu=-log k while the norm burden is exactly log k, and normalized geometry is unchanged. One-axis scaling gives mu=-(log k)/d; only one direction pays the norm burden. This is a small fixed-endpoint cost ledger, not a formula for the source's general mean slope. Rescaling the metric or changing the ambient lattice would change the accounting and is excluded. The two certificates should travel with an independently specified height/metric and common lattice, not be collapsed into a scalar.

## 4. Executed controls

Python 3.13.5 stdlib, exact Fraction, integer Leibniz determinants, rational elimination, gcd minors; seed 2603. Dimensions 2,3,4 and n=d,2d; 100 random families each, entries -3..3; rejected 13 zero draws. 138 structured families incl. tight/aligned/mixed/nonorthogonal at both counts, all p=2,3,5 and a=1,2,3 rescaling and primitive repair controls, rational weights. 600 random families. 19,098 successful exact assertions, no float tolerances. Tested every nonzero full-rank minor against squared Hadamard. Deterministic exact output regenerated using frame_index.py; checks.json records hash and aggregate.

| d | n | full rank /100 | full rank and index 1 /100 | max saturation index (all ranks) |
|---|---|---|---|---|
|2|2|88|11|18|
|2|4|100|78|5|
|3|3|94|1|81|
|3|6|100|86|3|
|4|4|99|2|267|
|4|8|100|90|3|

These counts are finite diagnostics only; adding columns in matched-count random groups is not a controlled nested random trial and no probabilistic generalization follows. Structured counterexamples, not correlations, settle the falsifier.

## 5. Source audit and scope

S1, Rubinstein-commissioned working exposition v2 (22 Nov 2026), https://www.math.uwaterloo.ca/~mrubinst/alpoge_claude_grh/zeta-paper_v2.pdf : printed pp.19–20 §I.7 distinguishes divisibility, size, denominator and rank problems. Its (I.32) is e log p <= log||T||+mu_max(target)-mu(source), for injective map into p^e times target. Our fixed metric ledger is only its square/full-rank elementary specialization. Printed p.55 §II.6.9 (II.64) is exactly the PSD second moment bound. Equations (II.65–68) additionally control near-isometry of individual weighted maps and discarded source directions; the proof improves the stated codimension estimate to (eta+4alpha+4sqrt(e))D (alpha there is discarded fraction, not our mean eigenvalue). The inputs are trace/period-pairing estimates, not assumed orthogonal projectors. The word family indices are distinct from the character twists of §6.8. Printed p.56 §II.6.10 (II.69–71) integrates a bound for the number of low-slope directions; quotient map slope inequalities and filtration facts are necessary.

S1 pp.139–141 §III.8 Lemma T1(d), (III.227) and (III.233) use aggregate Gram blocks, restriction and projection into a large target subspace; the source explicitly notes that the sum of B_w B_w† is not generally a sum of projections. In particular more total image dimension than target dimension rules out mutual orthogonality; spread, not pairwise perpendicularity, is the point. Our model uses exact normalized rank-one projectors, cannot supply the actual trace or near-isometry inputs. S1 p.206 §III.11 H8 (III.330) uses lattice inclusion H6(i), independent height bounds, and Corollary T2 rank conditions via Prop M4 and slope filtration. It explicitly leaves identification of the maps across §§III.6–8 as an assumption in that exposition; this alternative derivation is not the Lean route. The working draft states (M) is conditional on inputs not proved there. We did not inspect or compile Lean.

S2, Slijepčević outline 21 Nov 2026, https://hexagonmath.org/pdf/2611.00812 : §4 printed pp.17,20,22–24, Proposition 4.5 uses slope/dual-slope/divisor and error conditions to bound excess, with the separate loss condition S3 comparing inert-prime contributions and net lattice gains. §11 printed p.80 explicitly records that the prime-by-prime loss and correction terms and their mechanisms are not yet understood by the outline's author. Our frame calculation does not explain S3 or Sha/denominator bounds.

| Known source mechanism | Toy contribution | Non-transfer |
|---|---|---|
| Trace second moment and rank after restrictions | Exact geometric certificate with explicit adversarial rescaling | No automorphic trace estimates; projectors erase size |
| Independent local gains and compatible lattices | Determinantal index certificate plus uniform valuation vs directional index | No theta integral structure or actual local gain comparison |
| Mean slope with height and filtration | Fixed Euclidean Hadamard debt | No quotient filtration/mean slope proof or denominator bounds |

The explanatory payoff is to keep three records separate: geometric coverage, integral thickness, and height debt. B1 tracked arithmetic gain along a transported image; B2 identified failure of naive intersection/image interchange. B3 adds the logically independent rank/spread requirement. The source actually needs all of these types of controls, not an identification of them. Wet Math analogy: a normalized observer can preserve every visible direction while discarding arbitrary arithmetic scale. This is a counterexample to conflation, not an intrinsic universal invariant or an RH proof. Stop at frozen bounds; recommend ordinary independent review and track synthesis, not B4 unless independently justified by an actual remaining gap. All three B packets now have research artifacts only subject to gateway acceptance.
