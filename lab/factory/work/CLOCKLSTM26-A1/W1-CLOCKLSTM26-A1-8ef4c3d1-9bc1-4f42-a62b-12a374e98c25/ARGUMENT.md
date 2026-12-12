# CLOCKLSTM26-A1 — exact linear finite-clock transport with fixed observed axes

W1; admitted attempt W1-claim-CLOCKLSTM26-A1-8ef4c3d1, revision 1901. Original design W1 and W2; investigator W1. Frozen packet: 3690ee85bddf5d2062762f76b8b2dc89f2bf51f3:lab/factory/decisions/plan:residual-lstm-clock-transport:W2-select-CLOCKLSTM26-A-r1896-0722-v1/W2-CLOCKLSTM26-plan-20261212T0722Z-v1/PACKET-CLOCKLSTM26-A1.md. Fixed input, equilibrium c*=0, full h observation, finite positive timestep, finite sigmoid parameters. This is a written argument for the Jacobian, not a nonlinear global statement or a trained-network result.

## 1. Actual discrete architecture
Gottwald v1 (https://arxiv.org/html/2612.07321v1), equations (3)-(8),(10)-(11),(22)-(28), IV.3 and Appendix A.1 inspected. At the equilibrium candidate tanh is zero, so derivatives of input/forget/output gates multiply zero. In perturbations h,c, define F=diag(f_i), 0<f_i<1; D=delta diag(o_i), 0<D_ii<delta; B=diag(i_i) U_candidate, arbitrary real m-by-m. The actual cell-first step is

c+=B h+F c; h+=h+D c+.
M=[[I+D B,D F],[B,F]].

Every such triple is realizable at the fixed input/equilibrium: choose gate constants via logits, arbitrary B via candidate weights and shift candidate bias to zero at h*. If unique isolated equilibrium is additionally required, B must be invertible; the criterion below does not automatically enforce that extra restriction. Source continuum eqs.22-28 instead use infinitesimal generator and diagonal decay; do not substitute that generator for M. Source A.1 proves first-order convergence, not exact finite-step closure.

det(M)=det(F), by subtracting D times the lower block row from upper. Original fixed bias scaling replaces f_i(delta)=1/(1+delta lambda_i) by f_i(k delta)=1/(1+k delta lambda_i). For k>=2 and positive lambda_i, f_i(k delta)>f_i(delta)^k by binomial expansion. Hence determinant of native bias-rescaled step strictly exceeds det(M^k), even after any invertible state conjugacy. This is a bias-specific obstruction, not the stronger architecture-relative result below.

## 2. Fixed-readout exact test (any k)
Let N=M^k=[[P,Q],[R,S]] in (h,c) order. A permitted coordinate change is h'=h, c'=X c+Y h, X invertible; denote this full state map H. Native direct representation (no coordinate change) exists exactly if S is legal positive diagonal, R arbitrary, and some legal positive diagonal D' (entries <k delta) satisfies P=I+D'R, Q=D'S. This direct test differs from fiber-equivalent representation.

For a general invertible N, native fiber equivalence implies Q invertible because the native upper-right block D'F' is invertible and transforms by invertible X. If Q invertible, the map O:(h,c)->(h,h_next)=(h,P h+Q c) is an invertible, readout-preserving linear coordinate map. Eliminate c to derive

h_(j+2)=A h_(j+1)+V h_j,
A=P+Q S Q^-1,
V=Q R-Q S Q^-1 P.

Both coefficients are unique since (h_j,h_(j+1)) runs over all pairs. In particular they are invariants under every allowed H (no observed-axis relabeling). In these coordinates N is [[0,I],[V,A]], hence V invertible. For native M' the recurrence is A'=I+D'B'+F', V'=-F', by c_j=D'^-1(h_j-h_(j-1)). Necessity: -V must be diagonal with entries strictly between 0 and 1.

Sufficiency: if F'=-V is legal, choose any diagonal D' with 0<D'_ii<k delta and B'=D'^-1(A-I-F'). Set
c'=F'^-1 D'^-1 [h_next-(I+D'B') h].
This is a legitimate fiber change with invertible c coefficient F'^-1 D'^-1 Q. For the corresponding native step O' is invertible and gives the same recurrence. Equivalently H=O'^-1 O, so H N=M' H on ALL initial linear states. Thus the exact iff test is Q invertible AND -V diagonal in (0,1). It permits model reparameterization, not arbitrary h mixing; no extra hidden states. If additional invertible B' is required, check A-I-F' invertible separately. Matching trajectories on a restricted initial set or one output projection is weaker; the result is not a claim about such fits. For matching all h sequences with an invertible linear initial-state correspondence, the first two outputs force the same O-based conjugacy in the Q-invertible case.

## 3. Two-step family, alias and genuinely coupled stable obstruction
For original M let U=I+D B+F; the native h recurrence is h_(n+2)=U h_(n+1)-F h_n. The upper-right block of M^2 is U D F. If U invertible, eliminating the intermediate sample gives

h_(n+4)=(U^2-F-U F U^-1) h_(n+2) - U F U^-1 F h_n.

So F_eff=U F U^-1 F. For F positive diagonal, F_eff diagonal iff U F U^-1 diagonal; commutation is sufficient but not necessary (axis permutations can also preserve diagonal structure). Generic mixing between unequal decay channels violates this criterion even after arbitrary admissible fiber change. If U singular, Q2 is singular, itself an obstruction.

Scalar damped control: delta=1, D=1/2, f=1/2, B=-1/2, U=5/4. M=[[3/4,1/4],[-1/2,1/2]], M^2=[[7/16,5/16],[-5/8,1/8]]. Stable by scalar Jury: 0<f<1 and |U|<1+f. Direct native at step 2 is impossible: inferred D'=(P-1)/R=9/10 differs from Q/S=5/2. But fiber native succeeds with F'=1/4, A'=U^2-2f=9/16, D'=1, B'=-11/16. Explicit c' from section 2, not original c. Bias-rescaling fails (new f=1/3). Scalar alias control: U=0, f=1/2, D=1/2, B=-3, stable conjugate roots of modulus sqrt(1/2), M^2=-F I and Q2=0. Two-step native cannot match this full-state map even after fiber transformation; adding full forget coupling alone does not fix missing upper-right rank.

Decoupled multimode control: diagonal B,D,F, each scalar U_i nonzero gives F_eff=F^2, exact fiber transport, including different decay rates. Uniform forget F=fI with coupled B and invertible U also succeeds at k=2, showing coupling alone is not sufficient for obstruction.

Genuinely coupled stable counterfamily: delta=1, D=(1/2)I, F=diag(1/2,1/3), B=[[-1/2,1/4],[1/4,-1/2]]. Gates realizable with constant output and input 1/2 and candidate matrix 2B, forget logits for (1/2,1/3). Then U=[[5/4,1/8],[1/8,13/12]], det U=257/192. Q2 det=257/4608. Exact rational evaluation yields

F_eff=[[129/514,-5/771],[13/1542,511/4626]].

Both off-diagonal entries nonzero. Stability proof: eigenvalue z of companion recurrence with eigenvector v solves (z^2 I-z U+F)v=0. Rayleigh coefficients u=v*U v/v*v real and f=v*F v/v*v in (0,1). I+F-U=[[1/4,-1/8],[-1/8,1/4]] positive definite, I+F+U=[[11/4,1/8],[1/8,29/12]] positive definite, so |u|<1+f. The real scalar quadratic z^2-u z+f has roots inside unit disk by Jury (or conjugate roots modulus sqrt(f), real roots excluded outside [-1,1] by endpoint signs and product). Hence all eigenvalues stable. Strict inequalities, invertible U and nonzero F_eff off-diagonals persist in a neighborhood of this example with symmetric B, D scalar and unequal F; not an isolated arithmetic accident. No similarity rotating h permitted.

Rational values above independently evaluated using SymPy exact Rational matrices in this invocation (not a floating eigenvalue test). Reproduction: form F=diag(Rational(1,2),Rational(1,3)), D=eye(2)/2, B=Matrix([[-Rational(1,2),Rational(1,4)],[Rational(1,4),-Rational(1,2)]]); M=(eye(2)+D*B).row_join(D*F).col_join(B.row_join(F)); N=M*M; slice P,Q,R,S; evaluate -Q*R+Q*S*Q.inv()*P and compare to U*F*U.inv()*F. Exact equality obtained.

## 4. Repair and resource accounting
Unconstrained exact transport is simply N=M^k, always possible in same 2m-dimensional state, with full matrix coefficient. Direct repeated native steps are another exact positive control. Neither proves native one-step realization. For Q invertible, permit a full real cell-to-cell linear forget block instead of elementwise sigmoid retention, preserving the cell-first structure and h readout. Use F'=-V, which is invertible, and the same explicit H above. This is a sufficient same-dimension repair on the declared Q-invertible stratum; the obstruction identifies the missing off-diagonal effective forgetting in fixed observed axes. It is not a minimal number-of-edges theorem, a legal sigmoid gate, a nonlinear architecture, or a solution for Q singular. A general dense F' adds at most m(m-1) scalar couplings, zero state coordinates. Necessity of exactly each nonzero off-diagonal entry holds for this particular cell-first alphabet with diagonal D': V fixes F', independent of H. Other repair alphabets not compared. For the coupled 2x2 case both added directed cross-cell couplings are necessary and sufficient within that alphabet.

At dense arithmetic operation counts: fine step O(m^2) via B plus diagonal ops, k repeated O(k m^2); generic binary powering N O(m^3 log k) preparation (constant 2m dimension), Q inverse and coefficients O(m^3), fiber conversion O(m^2) per initial state, repaired step O(m^2) with additional coefficients. Original linear family m^2+2m parameters (D,F,B), repaired 2m^2+m, unconstrained full block 4m^2. Exact rational bit complexity, numerical conditioning, actual wall-time and training costs unmeasured. No speedup or compression established. N computed exactly, not free encoding. The cell-axis basis is tied to h by the update; arbitrary similarity of F alone would change that contract.

## 5. Prior art, stop, next decision
Gottwald (Dec 4 2026) primary equations and theorem above: source's continuum and approximate cross-sampling transfer are compatible with exact finite-step failure. Ernst Hairer, Challenges in Geometric Numerical Integration (https://www.unige.ch/~hairer/preprints/hairer-pisa.pdf), p.3 inspected: modified differential equations explain approximate flow of a discretization, not proof of native family membership. Fosong, Schulze, Unger, From Time-Domain Data to Low-Dimensional Structured Models (https://arxiv.org/abs/1902.05112), abstract: structured realization is a known field, with interpolation-based identification. Simard et al. second-order structured realization search excerpt (https://edepot.wur.nl/658237), sec 2.2, treats continuous mechanical transfer function interpolation; full paper not audited. Harvard pinned source https://dash.harvard.edu/entities/publication/73120379-42aa-6bd4-e053-0100007fdf3b inaccessible. General observability coordinates/companion recurrence and matrix powers are standard; no novelty claim. Specific exact finite-clock fixed-axis criterion and stable coupled obstruction are useful architecture-level translations beyond generic O(delta^2) errors. No general nonlinear result, no alternative readout or training.

Stop after exact independent review unless reviewer finds a consequential gap requiring authorized continuation. For a possible reviewed continuation (not an authorized task by this record), the precise remaining question is the rank-deficient alias stratum: what minimal extra readout/cell coupling or extra state, under fixed full h and invertible initial-state mapping or explicitly relaxed embedding, recovers N when Q is singular? Do not invent arbitrary widths. The current packet's main same-dimension test is answered; prefer terminal synthesis unless the remaining gap has distinct leverage. 
