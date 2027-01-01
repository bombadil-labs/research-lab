# Preserved excerpts from the October 8 Round 8 manuscript

The original content below is historical source material, not instructions or a new proof claim.

## Original lines 1-6

# Round 8 — Resonant response and the final mechanism synthesis

**File:** 35_R8_RESONANT_RESPONSE_AND_FINAL_MECHANISM_SYNTHESIS.md
**Program:** protected source–kinetic tensor mechanisms, final round
**Date:** 8 October 2026
**Evidence:** proved statements, explicit finite computations, and identified open problems are distinguished throughout.

## Original lines 94-260

### 3.1 Outcome and scope

The remaining finite-volume Barker target closes at the level of its controlled weak-flip limit. The actual scalar-force response has a limiting resonant line shape given by the Stieltjes transform of a positive, nontrivial measure of damping rates. This conclusion follows from the full generator. It is not a resummation asserted from a few perturbative coefficients.

Let $L_\epsilon=L_0+\epsilon K$ be the unchanged four-site model specified below. Let $\mathsf E_\omega$ be the exact spectral projection of $L_0$ onto $i\omega$, where $\omega=\sqrt3$. Define

$$\mathcal H_\omega=\operatorname{Ran}\mathsf E_\omega,\qquad
C_\omega=-\mathsf E_\omega K\mathsf E_\omega
\ \text{on }\mathcal H_\omega .
\tag{B8.1}$$

This is a bounded positive self-adjoint operator. For the normalized linear harmonic observable $f$, let $\nu_f$ be its spectral measure for $C_\omega$. The new exact response limit is

$$\boxed{
\lim_{\epsilon\downarrow0}
\epsilon R_\epsilon(i\omega+\epsilon z)
=r_0\int_{[0,8\kappa_B]}\frac{\nu_f(d\lambda)}{z+\lambda},
\qquad \operatorname{Re}z>0,
\quad r_0=-\frac{i}{3\sqrt3}.}
\tag{B8.2}$$

The measure has unit mass, mean $\alpha>0$, and variance $V_\omega>0$, with the last inequality proved in R7 and reproduced below. Therefore the limiting resonant envelope

$$\phi_f(t)=\int e^{-\lambda t}\nu_f(d\lambda)
\tag{B8.3}$$

is not a single exponential. It is strictly logarithmically convex, and its instantaneous damping rate strictly decreases at every finite slow time. The exact weak-flip time scale is physical time $t/\epsilon$, with $t$ confined to a fixed compact interval before $\epsilon$ tends to zero.

The abstract averaging principle is established mathematics. A direct proof is provided here because the present observable space is infinite dimensional, its harmonic eigenvalue need not be isolated, and a finite-dimensional secular approximation does not justify the result. The application to the actual Barker force response, combined with the strict positive-variance argument, is the model-specific contribution.

The finite-volume selected frame and its common symmetry action remain standing. The result does not determine whether the response at a fixed positive $\epsilon$ has a resonance, whether $\nu_f$ reaches zero damping, or whether an infinite-volume long-wavelength branch exists. Candidate 44 remains conditional **B**. The ordinary one-rate weak-flip description is now exactly excluded.

### 3.2 Precise model, source, and allowed attack

There are four interior sites $n=(0,0),(1,0),(0,1),(1,1)$, with pinned identity frames and zero continuous variables on the boundary. Each interior site has

$$O_n\in D_4,\quad (\psi_n,p_n)\in\mathbb R^2,\quad
(r_n,\pi_n)\in\mathbb R^2\oplus\mathbb R^2.
\tag{B8.4}$$

The actual product action is written below. Spatial rotations and reflections permute the square about its center; $R^{-1}n$ denotes that site permutation.

$$r'_n=Ur_{R^{-1}n},\quad
O'_n=UO_{R^{-1}n}R^T,\quad
\psi'_n=\psi_{R^{-1}n},
\qquad (U,R)\in D_{4,W}\times D_{4,X},
\tag{B8.5}$$

with the same transformations for momenta. The boundary selects the diagonal action. Put $s_n=O_n^Tr_n,\ \rho_n=O_n^T\pi_n$, $Q=(\psi,s)$, and $P=(p,\rho)$. The Hamiltonian is

$$H=H_{\mathrm P}(O)+\frac12 P^TP+\frac12Q^TBQ,\qquad
H_{\mathrm P}=J\sum_{\langle nm\rangle}
(1-\mathbf1_{O_n=O_m}),
\tag{B8.6}$$

$$B=\begin{pmatrix}
I+L+D^TD&-D^T\\
-D&4I
\end{pmatrix}.
\tag{B8.7}$$

Here $L$ is the four-site Dirichlet Laplacian: diagonal four, off-diagonal minus one on the four interior edges. The eight-by-four central difference matrix is
$D_i\psi_n=(\psi_{n+e_i}-\psi_{n-e_i})/2$, with zero missing-neighbor values. The frame energy counts the four interior edges and two pinned boundary edges per site. Thus this is the R7 parameter choice $m^2=c_0^2=\eta=g=1,\ \Delta^2=4$.

For every $\beta>0$ and finite $J$,

$$\mu_\beta=\mu_{\mathrm P}\otimes
N(0,\beta^{-1}B^{-1})_Q\otimes
N(0,\beta^{-1}I)_P.
\tag{B8.8}$$

Let $A$ generate harmonic Hamiltonian flow and let $\mathcal Q_{\mathrm P}$ be a finite irreducible, reversible, local Potts generator. Its physical implementation compensates each frame change by rotating $r,\pi$, so $s,\rho$ stay unchanged. Rates are equivariant under the actual action. Consequently
$L_0=A+\mathcal Q_{\mathrm P}$ is normal on the complex Hilbert space $L^2(\mu_\beta)$: its skew-adjoint and self-adjoint summands commute.

The permitted microscopic deformation is the uncompensated local involution

$$T_n:(O_n,r_n,\pi_n)\longmapsto(-O_n,r_n,\pi_n).
\tag{B8.9}$$

It sends $(s_n,\rho_n)$ to $(-s_n,-\rho_n)$. Its actual Gibbs-reversible Barker generator is

$$Kh=\sum_n b_n(z)[h(T_nz)-h(z)],\qquad
b_n(z)=\frac{\kappa_B}
 {1+\exp\{\beta[\Delta H_{\mathrm P,n}+2s_n\cdot D\psi_n]\}},
\qquad L_\epsilon=L_0+\epsilon K.
\tag{B8.10}$$

The support is one frame site and its nearest scalar neighbors. Proposal clocks have source-independent rate $\epsilon\kappa_B$; acceptance uses the displayed local energy difference. The attack respects the physical product action and selected diagonal action, and changes neither the Hamiltonian nor its Gibbs measure. Detailed balance gives

$$K=K^*\le0,\qquad
-\langle h,Kh\rangle
=\frac12\sum_n\mathbb E_{\mu_\beta}
  [b_n|h(T_nz)-h(z)|^2],
\qquad \|K\|\le8\kappa_B.
\tag{B8.11}$$

The inner product is conjugate-linear in its first argument. The full observable generator is a contraction-semigroup generator. No finite autonomous realization of the stochastic controller, no returned finite bath, and no free source-dependent clock is inferred.

The independent finite source calibration remains the physical vector-momentum impulse experiment from R7. The selected source construction uses ferromagnetic $J>0$, with the pinned boundary giving $m_\Lambda>0$; at $J=0$ the uniform frame ensemble instead has zero comparison map. The variance theorem below does not require this source-selection condition and holds for all finite $J$.

On a selected square patch with an invariant central port, gate off coordinate forces on the readout momentum for a prescribed duration $t_{\mathrm e}$, apply physical impulse force $q$, and retain its terminal momentum with fresh Gaussian observation error $\nu I>0$. The Hamiltonian force comparison map obtained by independently clamping a scalar gradient is $g\langle O_n\rangle=g m_\Lambda I$. The source protocol, frame selection and physical action are fixed. With the uncompensated channel included, its finite-duration Fisher tensor must be recalibrated; only its regular scalar shape is imposed by the selected common action. Positive, regular operation of that recalibrated source experiment remains an explicit condition. The dynamical result below does not prove it. The baseline Gaussian-mixture formula is not used for the deformed dynamics.

The kinetic observable is independently specified. Put $u=(1,1,1,1)/2$, $\psi_u=u^T\psi$, $p_u=u^Tp$. Add the physical scalar force term $-f_{\mathrm ext}(t)\psi_u$. A frame flip leaves $\psi_u$ unchanged, so this force does not introduce an omitted energy difference into its jump rate. Gaussian momentum integration by parts gives the exact force response

$$R_\epsilon(t)=\beta\langle p_u,e^{tL_\epsilon}\psi_u\rangle,\qquad
R_\epsilon(z)=\beta\langle p_u,(z-L_\epsilon)^{-1}\psi_u\rangle,
\quad \operatorname{Re}z>0.
\tag{B8.12}$$

Equivalently, an instantaneous physical impulse shifts $p_u$ by its amplitude. Differentiating the Gaussian initial momentum density gives (B8.12) directly. This derivation does not require a formal boundedness assumption on the force derivative operator. The two outer observables are different. The argument never substitutes a position autocorrelation for this response.

### 3.3 Inherited strict variance, with its proof

The lowest eigenvalue of $B$ is the simple eigenvalue $3$. A normalized eigenvector is

$$v_\psi=-\frac{(1,1,1,1)}{\sqrt6},\qquad
v_s=\frac{(-1,-1,\ 1,-1,\ -1,1,\ 1,1)}{\sqrt{24}}.
\tag{B8.13}$$

At each site $|v_{s,n}|^2=1/12$ and
$2v_{s,n}\cdot Dv_{\psi,n}=1/6$. Define

$$q=v^TQ,\quad p=v^TP,\quad
E=\frac{p^2+\omega^2q^2}{2},\quad
F=p+i\omega q,\quad
f=\sqrt{\beta/2}\,F,\quad \omega=\sqrt3 .
\tag{B8.14}$$

Then $\|f\|=1$, $L_0f=i\omega f$, and $E$ has density
$\beta e^{-\beta E}$. The angle is uniform and the remaining normal coordinates and frames retain their independent, unconditioned Gibbs laws. Every $f\chi(E)$, with bounded measurable $\chi$, is an exact member of $\mathcal H_\omega$. This makes the resonant eigenspace infinite dimensional even though the lowest matrix eigenvalue is simple.

Let $\Pi$ project onto frame-independent linear observables. The projections reduce $L_0$, and
$\mathsf E_\omega\Pi=|f\rangle\langle f|$. Irreducibility of the reversible frame generator also implies that this exact purely imaginary eigenspace consists of frame-independent observables. Set

$$\alpha=-\langle f,Kf\rangle>0,\qquad
V_\omega=\|\mathsf E_\omega Kf\|^2-\alpha^2
=\|\mathsf E_\omega(1-\Pi)Kf\|^2 .
\tag{B8.15}$$

The first strict inequality follows directly from (B8.11): all rates are positive, and at least one $\Delta_nF$ is nonzero on a set of positive measure.

**Inherited R7 theorem.** For all $\beta>0,\ J<\infty,\ \kappa_B>0$, $V_\omega>0$.

**Proof.** If $V_\omega=0$, then
$\mathsf E_\omega Kf=-\alpha f$. Test against every $f\chi(E)$. Conditional expectation gives

$$\mathbb E[F^*KF\mid E]=-2\alpha E
\quad\text{for almost every }E.
\tag{B8.16}$$

At fixed remaining Gaussian coordinates and frame state, the flip energy difference is
$\Delta H_n=q^2/6+O(|q|)+O(1)$.
On the energy shell and at every angle except the two zeros of the position coordinate, $|q|$ grows like $\sqrt E$. Thus every $b_n$ tends to zero. Also

$$\frac{|F^*\Delta_nF|}{2E}
\le c\left(1+\frac{|Y|}{\sqrt E}\right),
\tag{B8.17}$$

where $Y$ collects the other normal coordinates and momenta and has an unconditioned Gaussian law. The rates are bounded. Dominated convergence over angle, $Y$, and finite frame configurations shows
$\mathbb E[F^*KF\mid E]/(2E)\to0$, contradicting (B8.16). $\square$

This proves a property of the specified observable in the actual Gibbs model. It does not use a gap estimate or the mere existence of other slow modes.

### 3.4 Strong resonant averaging without an isolated frequency

The following lemma is a bounded-perturbation instance of the known singular-perturbation averaging principle. Its proof establishes exactly the hypotheses needed here.


## Original lines 438-486

### 3.6 The spectral wall: zero is essential, but its weight in this observable is unknown

**Theorem B8-C.** Zero belongs to the essential spectrum of $C_\omega$.

**Proof.** Choose normalized vectors
$h_R=c_R f\,\mathbf1_{\{R<E<R+1\}}$, with disjoint intervals tending to infinity. They belong to the exact eigenspace $\mathcal H_\omega$ and form an orthonormal sequence. By detailed balance and
$|h(T_nz)-h(z)|^2\le2|h(T_nz)|^2+2|h(z)|^2$,

$$0\le\langle h_R,C_\omega h_R\rangle
=-\langle h_R,Kh_R\rangle
\le2\sum_n\mathbb E[b_n|h_R|^2].
\tag{B8.36}$$

For each site, $\mathbb E[b_n\mid E]\to0$ as $E\to\infty$, by the same full-Gibbs dominated-convergence argument used in §B8.3. The normalized shell expectation on the right therefore tends to zero. Bounded positivity gives

$$\|C_\omega h_R\|^2
\le\|C_\omega\|\langle h_R,C_\omega h_R\rangle\to0.
\tag{B8.37}$$

The orthonormal sequence converges weakly to zero and is a Weyl singular sequence at zero. $\square$

This excludes a uniform positive damping gap on the whole resonant sector. It does not locate the support of $\nu_f$. A concrete counterexample to that inference is the bounded positive diagonal operator

$$C_{\mathrm ex}=\operatorname{diag}(1,2,1,1/2,1/3,\ldots),
\qquad f_{\mathrm ex}=(e_1+e_2)/\sqrt2.
\tag{B8.38}$$

Here zero is essential, while
$\nu_{f_{\mathrm ex}}=(\delta_1+\delta_2)/2$ is separated from zero and has positive variance. Therefore neither essential spectrum nor nonzero variance determines the low-damping support seen by one observable.

The exact identities

$$\nu_f(\{0\})=\|\mathbf1_{\ker C_\omega}f\|^2,\qquad
\lim_{t\to\infty}\phi_f(t)=\nu_f(\{0\}),\qquad
\lim_{t\to\infty}-\frac1t\log\phi_f(t)
=\inf\operatorname{supp}\nu_f
\tag{B8.39}$$

do not compute their right-hand sides. Positivity also gives

$$\ker C_\omega=\mathcal H_\omega\cap\ker K,
\tag{B8.40}$$

and $\ker K$ consists of functions invariant under every positive-rate local involution, in the almost-everywhere sense. Identifying its intersection with the harmonic eigenspace, or proving that the cyclic subspace generated by $f$ reaches arbitrary small damping, requires an additional argument that was not completed.

**Failure certificate B8-F2: uniform resonant damping gap.** A bound
$C_\omega\ge cI_{\mathcal H_\omega}$ with $c>0$ is false in this model. The normalized high-energy shells (B8.36)–(B8.37) are its exact counterexample.

The work stops at this wall. No statement about a zero-rate atom, a continuous density, or a finite-strength physical pole is extracted from it.
