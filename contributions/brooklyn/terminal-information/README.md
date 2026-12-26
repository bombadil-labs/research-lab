# Complete-terminal information rate for a nonlinear thermostat

External contribution for assessment, December 10, 2026. This note supplies
a self-contained written proof for one explicit model from Brooklyn's
source–kinetic research program. It is not an admitted lab result, a
compiled formal proof, or a physical experiment. No priority over the
mathematical literature is claimed.

## Question and result

Does retaining both terminal position and terminal velocity preserve the
long-time information/transport rate in the nonlinear thermostat below,
even though its finite boundary-score identity fails?

Fix beta>0. With independent standard Brownian motions and independent
standard Gaussian initial velocities, consider

```math
dX_t=V_t\,dt,\qquad dZ_t=Y_t\,dt,
```
```math
dV_t=-a(Y_t)V_t\,dt+\beta F_x\,dt+\sqrt{2a(Y_t)}\,dW^x_t,
\qquad dY_t=-Y_t\,dt+\beta F_y\,dt+\sqrt2\,dW^y_t,
\qquad a(y)=1+y^2/2.
```

Positions start at zero. The initial velocity law is fixed independently
of F. The actual retained record is **R_T=(X_T,Z_T,V_T,Y_T)**; neither
initial velocities nor intermediate paths are retained. Let h_T denote
its Fisher information matrix about (F_x,F_y), evaluated at F=0.

Define the zero-force stationary correlation and kinetic coefficient

```math
k(t)=\mathbb E\exp\!\left(-\int_0^t a(Y_s)\,ds\right),
\qquad D_x=\int_0^\infty k(t)\,dt,\qquad D=\operatorname{diag}(D_x,1).
```

For every T>0, the following bounds hold:

```math
\frac{\beta^2}{2}(T D_x-1)\le h_{T,xx}
\le\frac{\beta^2}{2}T D_x+\frac{5\beta^2}{8},
```
```math
\frac{\beta^2}{2}(T-1+e^{-T})\le h_{T,yy}
\le\frac{\beta^2T}{2},\qquad h_{T,xy}=0.
```

In particular,

```math
\left\|\frac{h_T}{T}-\frac{\beta^2}{2}D\right\|_{\rm op}
\le\frac{5\beta^2}{8T}.
```

The result answers this model's complete-terminal rate question. It does
not restore finite-time proportionality, assert a general nonlinear
thermostat theorem, or establish a closed-bath physical realization.

## Proof

### 1. Regularity and statistical comparison

Y is an OU process, and conditional on its continuous path V is a linear
SDE with finite positive coefficients on every finite interval. This gives
nonexplosion. At zero force the product standard Gaussian velocity law is
stationary. Conditional on a Y path, the variance of V_t remains one:
its variance equation is v'=-2a v+2a with v(0)=1.

Girsanov's force-score integrands are beta/sqrt(2a(Y_t)) and beta/sqrt2.
Their squared time integrals are bounded by beta^2 T/2 in each direction.
Thus finite-time likelihoods have the required exponential integrability
and are differentiable in quadratic mean at zero force. Scores for a
retained statistic are conditional expectations of the full score, and
Fisher information contracts on discarding observations. This is the
standard conditional-score theorem; see [Pollard, Theorem 7](https://arxiv.org/pdf/1107.3797v2).

For the x direction we may therefore **upper-bound** information by
temporarily observing the entire Y path together with (X_T,V_T). This
larger record contains R_T and its Y-path mixing law is independent of
F_x when F_y=0. It is only a proof device, not a changed retained record.

### 2. Exact conditional Gaussian experiment

Fix the Y path and put

```math
p(t)=\int_0^t\exp\!\left(-\int_s^t a(Y_r)\,dr\right)ds,
\qquad P=p(T),\qquad Q=\int_0^T p(t)\,dt.
```

Then p'=1-a p, p(0)=0, and 0<p(t)<1 for t>0. Conditional on the path,
(X_T,V_T) is Gaussian with mean beta F_x (Q,P) and covariance

```math
\Sigma=\begin{pmatrix}2Q&P\\P&1\end{pmatrix}.
```

Indeed, for s<=t the conditional velocity covariance is
exp(-integral_s^t a), and integrating it gives all three entries.
Consequently the enlarged experiment's conditional x-information is

```math
I_x(Y_{[0,T]})=\beta^2 (Q,P)\Sigma^{-1}(Q,P)^t
=\frac{\beta^2 Q^2}{2Q-P^2}.
```

### 3. A uniform bound on endpoint-velocity information

The identities below do not assume that p is monotone:

```math
Q-\frac{P^2}{2}=\int_0^T a(Y_t)p(t)^2dt
\ge\int_0^T p(t)^2dt
\ge\int_0^T p(t)^2p'(t)dt=\frac{P^3}{3}.
```

The last inequality uses p'<=1. Thus 2Q-P^2>=2P^3/3>0, proving that
the Gaussian covariance is nonsingular as well. Direct algebra gives

```math
0\le I_x-\frac{\beta^2 Q}{2}
=\beta^2\left(\frac{P^2}{4}
 +\frac{P^4}{4(2Q-P^2)}\right)
\le\beta^2\left(\frac{P^2}{4}+\frac{3P}{8}\right)
\le\frac{5\beta^2}{8}.
```

Conditional on Y, X_T alone has mean beta F_x Q and variance 2Q, so
its score at zero force is beta X_T/2, independent of the mixing path.
This remains the x-score when the two displacements (X_T,Z_T) are
observed together: Z_T is a function of the mixing path. Hence their
x-information is exactly beta^2 E Q/2. Contraction between displacement,
the actual terminal record, and the enlarged record proves

```math
\frac{\beta^2}{2}\mathbb E Q\le h_{T,xx}
\le\frac{\beta^2}{2}\mathbb E Q+\frac{5\beta^2}{8}.
```

It also proves that the x-direction information added by the terminal
velocities beyond the two displacements is between zero and 5 beta^2/8.
No derivative estimate for a small endpoint density is needed.

### 4. Identify transport independently

At zero force, stationary velocity covariance is E[V_0 V_t]=k(t).
Since a>=1, 0<k(t)<=e^{-t}. Fubini and stationarity give

```math
\operatorname{Var}(X_T)=2\mathbb E Q,
\qquad \mathbb E Q=\int_0^T(T-t)k(t)dt,
```
```math
0\le T D_x-\mathbb E Q
=\int_0^T t k(t)dt+T\int_T^\infty k(t)dt
\le1-e^{-T}\le1.
```

This both identifies D_x by the independent covariance-growth definition
of transport and proves the claimed x-information bounds. It is also
the coefficient specified by the original Poisson equation
(1+y^2/2-L_OU)phi=1, D_x=E phi(Y): the killed-OU resolvent represents
phi(y) as the time integral of the same exponential damping. The proof
uses no numerical value or historical numerical certificate for D_x.

### 5. The y direction and cross term

The complete path y-score is beta W^y_T/sqrt2, with information
beta^2 T/2. Observing the x process adds no further score conditional on
the entire Y path: its conditional dynamics have no F_y parameter.
Thus the actual terminal yy entry is at most beta^2 T/2.

Z_T alone is an integrated stationary-initial OU observation. Its mean
derivative is beta(T-1+e^{-T}) and variance is 2(T-1+e^{-T}); its Gaussian
information gives the displayed lower bound on h_{T,yy}. Also D_y=1.

Reflecting (X,V,F_x,W^x) to their negatives leaves Y,Z,F_y unchanged.
At F=0 the record law is invariant; the x-score is odd and the y-score
even under this reflection. Their covariance is therefore zero. The same
symmetry makes the kinetic cross coefficient zero. The two diagonal
bounds now prove the stated operator-norm rate. This completes the proof.

## Source, attribution and requested assessment

The original question and model come from **Round 8 — Resonant response
and the final mechanism synthesis**, dated October 8, 2026, sections
6.2–6.7, equations K8.14–K8.19 and its remaining-question ranking.
The source is available in Brooklyn's local archive as
`35_R8_RESONANT_RESPONSE_AND_FINAL_MECHANISM_SYNTHESIS.md`, SHA-256
`187bf08f7c020218af219f2006a8042cd8c58ef4c8c6c6fcba725ed2988c2482`.
It is not uploaded with this contribution; a hash is not public access
or authentication of its authorship. Its header does not establish all
historical assistant identities, which remain unknown. The complete model
and proof required to assess the present claim are supplied above.

The source proves a finite-time failure for the **different enlarged
record** (initial velocity, displacement, final velocity), and leaves a
nonlinear terminal-rate question open. This proof does not contradict that
finite failure. Gaussian conditioning, Girsanov scores, conditional-score
contraction and covariance transport formulas are established methods.
The additional argument here is the path-conditioned information squeeze
for this specified nonlinear model and its uniform endpoint remainder.

Brooklyn supplied the research program. Preparation session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`: `/root` derived the squeeze,
uniform bound and exact displacement score and prepared this note;
`/root/codec_design_review` derived the conditional mixture and checked
the full tensor argument; `/root/derivative_audit` separately checked
the source correspondence, covariance, inequalities and score conditions.
These are collaborating preparation agents, not independent lab reviewers.

Requested assessment: check the exact retained-record distinction,
conditional Gaussian covariance, pathwise remainder inequality, DQM/score
projection, and both force directions. Independent lab validation and a
broader prior-art assessment remain pending. No simulation, compiled
proof assistant, general nonlinear extension, or physical qualification
is claimed.
