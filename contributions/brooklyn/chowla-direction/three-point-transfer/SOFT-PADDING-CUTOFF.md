# A smooth padding cutoff with a paid correlation cost

The sharp padding-density cutoff can be replaced, from the start of the
tested-moment construction, by a reciprocal of a positive bandlimited
majorant. The replacement preserves the original K row bound and costs
O(2^J/K) in the normalized correlation. Its variation under changes in
log d has a quantitative one-site bound in the tilted product law.

This is a change of construction, not an approximation theorem for the
old tested moment. The original two-row weighted cross sum remains
uncontrolled. In particular, the one-site estimate below does not prove
the required four-factor cancellation or Chowla.

**Subsequent refinement:** [RELATIVE-PADDING-CUTOFF.md](RELATIVE-PADDING-CUTOFF.md)
uses a strictly positive kernel with bounded relative derivative. It pays
gate freezing in the actual two-row integer sum using a finite partition.
The arithmetic cancellation, normalization and cell-aggregation costs remain.

## Source and definitions

The parent is b96f259daece9372441f3479c78289628b923ca6. Retain the
fixed-count parameters and notation of
[TESTED-SECOND-MOMENT.md](TESTED-SECOND-MOMENT.md), with M=M_block,
S=S_pad, eta=exp(-J), K=exp(4J), B=L^.995. Fix J,W before L tends
to infinity. Source [B] is OpenAI's manuscript at
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf),
PDF SHA-256 ccb6f339a7505db7ab158dae4b739164ed8dda32be4012b0310198dd32f5c70a.
The inputs inspected here are (4.9)--(4.18), Lemma 4.5 and its proof,
Lemma 4.6's integer-comparison argument, and the row calculation of
Lemma 8.2. These deductions adopt those inputs, not an audit of the
entire source proof. No extra GRH input is used in this note.

At a site n let mu_n be the probability law on all squarefree Q-padding
divisors q with mass u(q)1_(q|n)/w(n). There is NO padding-degree
restriction in this law. Define

```text
rho_b(n,d)=mu_n{b eta <= log(qd) < (b+1)eta},
c_b=b eta+eta/2,
kappa(y)=(sin(y)/y)^2, kappa(0)=1,
R_b(n,d)=2 integral kappa(log(qd)-c_b) dmu_n(q),
psi_b(n,d)=K/(K+L R_b(n,d)).                           (1)
```

The actual matrix still restricts (d,q) to the original S_b, including
its padding-degree and sharp product-bin restrictions. Neither of those
restrictions is smoothed. Replace only the rho indicator in tau by psi:

```text
tau_soft,b(n,d)=Qcut(n) sigma_b(n) psi_b(n,d).          (2)
```

Keep the P-degree projection, prohibited-site sigma, input vector g,
midpoint twist, actual prefixes and all other definitions unchanged.
Use (2) at BOTH edge endpoints. R, and hence psi, is defined by the
same numerical rule in the residue model and on integers.

## The row bound is preserved pointwise

For eta<=1, kappa(y)>=1/2 on |y|<=eta/2. Consequently

```text
0<=rho_b<=R_b<=2,  0<psi_b<=1,
L rho_b psi_b <= L R_b K/(K+L R_b) <= K.              (3)
```

The source row proof needs precisely this weighted inequality: after
cancellation of endpoint square-root weights, its padding sum is at
most w(n)rho_b(n,d), multiplied by L psi_b(n,d)/w(n).
The other endpoint gate is bounded by one. Thus the supported bound
from [SHARED-LABEL-BOUNDS.md](SHARED-LABEL-BOUNDS.md) remains

```text
sum_(q,epsilon) |individual contribution z_soft,d,t(x)|
 <= 2K |g_t(x)| product_(p|d)|1_(p|x)-1/p|.            (4)
```

Endpoint multiplication preserves matrix symmetry. The centered label
factor is invariant across its edge, as in the original construction.
The source weighted Schur estimate therefore gives the same single-label
operator bound. The diagonal bound, near-label bound with C_near=8e,
and shared-scalar error follow with their existing constants and one S.
The tested-second-moment Cauchy--Schwarz and overlapping-block transfer
also apply to these new matrices. This does not assert the old sharp
and new soft tested moments are close, or transfer the old high-trace
proof to the new construction.

## The deletion cost is paid without a bin-count loss

Use the source tilted law E_*H=E[w(n)H]/S. Conditional on n, choose
q1,q2 independently from mu_n and put Z=log(q1/q2). Source (4.11)--(4.13)
gives, with angular frequency t,

```text
phi(t)=E_* exp(it Z)
 = product_(r in Q)[1-8/(5(r+4))*(1-cos(t log r))],
0<=phi(t) <= C (1+L|t|)^(-6/5),  |t|<=2.             (5)
```

Constants here may depend on the fixed h=2,l=1, but not J,W,d or b.
The positive sinc-square majorant used in that proof also yields

```text
sup_a P_*(Z in [a,a+1]) <= C/L.                       (6)
```

Indeed use the pointwise majorant and Fourier identity

```text
1_[a,a+1](Z)<=C kappa(Z-a-1/2),
kappa(y)=(1/4) integral_[-2,2](2-|t|)exp(ity)dt.
```

Take absolute values inside the integral and use (5). Translation
only contributes a complex factor of modulus one.

If q1 lies in bin b, write a=log(q1 d)-c_b, so |a|<=1/2.
The elementary bound kappa(y+a)<=C/(1+y^2), uniform in such a,
and disjointness of the bins imply

```text
sum_b rho_b(n,d) R_b(n,d)
 <= C E[(1+Z^2)^(-1) | n].
E_* sum_b rho_b R_b <= C/L.                           (7)
```

For the last step, sum (6) over unit intervals against the summable
envelope (1+Z^2)^(-1). Restricting to the actual bins only decreases
these positive sums. This proof introduces neither 1/eta nor the number
of bins. Since 1-psi<=LR/K,

```text
E_* sum_b rho_b(n,d)(1-psi_b(n,d)) <= C/K.             (8)
```

To insert this into the correlation, follow source Lemma 4.6. Expand
the absolute centered product using a_d^+=product_(p|d)(1_(p|n)+1/p).
The P coordinates are independent of Q, with E a_d^+=2^J/d.
Summing padding in its bin supplies w(n)rho_b(n,d). Summing (8)
over d therefore costs at most C 2^J S V_*/K at one endpoint,
where V_*=sum_d 1/d. Translation by 2qd preserves the residue law
and the selected divisibilities; apply the identical bound at the other
endpoint. The elementary inequality 1-ab<=(1-a)+(1-b), for a,b in
[0,1], pays the two fractional gates.

For integer averages, first charge high Q degree separately. On each
exact Q-divisibility state of size at most 400 log L, R and psi are
fixed numerical values. Expand the fractional loss into these disjoint
state indicators with coefficients in [0,1]. There are
exp(O(L log L)) states. Their conjunctions, the selected divisibilities
and endpoint translations have the same bounded-depth representation
as the source proof. The total coefficient/state budget over numerical
(b,d,q) stays within its exp(O(L^4)) allowance. Source Lemma 3.1
therefore pays the aggregate comparison error, as in Lemma 4.6.
This applies to nonnegative deletion costs after removing Liouville;
it asserts no residue-model identity for a Liouville-weighted average.

The other three cuts have their original bounds, since psi<=1.
Consequently the full normalized correlation deletion bound remains

```text
(S V_*)^(-1) sum_b |C_b^(3)-C_soft,b^(3,circ)|
 <= C 2^J(K^(-1)+L^(-100)+exp(-2WJ))
    + exp(-L^.9),                                    (9)
```

for sufficiently large L at fixed J,W, under the original hypotheses
on sigma. Multiplication by the extra Liouville sign has modulus one
and does not change this estimate. This restarts the tested-moment
route with the soft matrices; it does not compare their cross terms
to the old sharp ones.

## A quantitative one-site shift estimate

Here all expectations remain in the tilted product model. Let
F_n(y)=integral kappa(y-log q)dmu_n(q). For delta=log(d/d'),
Plancherel, (5), and the Fourier support [-2,2] give

```text
E_* integral |F_n(y+delta)-F_n(y)|^2 dy
 <= C integral_0^2 min(1,t^2 delta^2)(1+Lt)^(-6/5)dt
 <= (C/L)*((1+|delta|)/L)^(1/5),  |delta|<=L.         (10)
```

For |delta|>=1, split at 1/L and 1/|delta|; both main pieces
are bounded by C L^(-6/5)|delta|^(1/5). For |delta|<1 the bound
C delta^2 L^(-6/5) suffices. The identity used here is
E_*|mu_hat_n(t)|^2=phi(t), so no sitewise smooth-density assumption
has been introduced.

If f has Fourier support [-2,2], the fundamental theorem of calculus
on disjoint cells centered at b eta+c and Cauchy--Schwarz give
sum_b |f(b eta+c)|^2 <= C eta^(-1)||f||_2^2, for eta<=1;
use ||f'||_2<=2||f||_2. Apply this to the translated difference in
(10), noting R_b(n,d)=2F_n(c_b-log d). Thus

```text
E_* sum_b |R_b(n,d)-R_b(n,d')|^2
 <= C/(eta L)*((1+|delta|)/L)^(1/5).                  (11)
```

The reciprocal in (1) is L/K-Lipschitz as a function of R>=0.
Cauchy--Schwarz on the joint site/bin measure, with source Lemma 4.5,
now yields

```text
E_* sum_b rho_b(n,d)|psi_b(n,d)-psi_b(n,d')|
 <= C/(K sqrt(eta))*((1+|log(d/d')|)/L)^(1/10).        (12)
```

For actual tuple labels, |log(d/d')|=O_(J,W)(B), which is <=L
eventually. At fixed J,W the right side is O_(J,W)(L^(-1/2000)).
R is bandlimited in log d; its reciprocal psi generally is NOT.
Equation (12) accounts for that nonlinearity via its Lipschitz constant.
It controls one-site padding-weighted variation, not two endpoints
conditioned on another edge or the full integer cross kernel.

## The remaining handoff must retain arithmetic mass

In the far, all-shared-divisible cross sector, fix the other edge and
expand only the differing labels of the first edge. If z is a nonempty
product of its omitted primes, write d=d0 z, k=q d0, x=k v and
r=epsilon k z. The two varying-edge Liouville factors become
lambda(v+epsilon z)lambda(v+2epsilon z). Its omission coefficient
(-1)^omega(z)/z combines with lambda(qd)=lambda(k)(-1)^omega(z),
leaving a harmonic 1/z and a fixed sign. The original bin restricts
kz, with the other edge's prime excluded in each differing column.

Aside from block coverage, the two varying-label psi gates retain the
joint (v,z) dependence. The other fixed-edge factors are functions of
v, and the varying endpoint's P/Q/sigma cuts are functions of
v+2epsilon z. However, replacing those functions by arbitrary bounded
ones loses their divisibility mass. For a group with k=q d0 and
Y=N_b/k, a clean per-group estimate o(Y m_z), m_z=sum_z 1/z, multiplied
by the outside coefficient M L^2 u(q)u(q')/N_b costs
o(M L^2 u(q)u(q')m_z/k). Naive summation need not retain the q'
divisibility, other-label mass or two 1/L row savings. A bare o(1)
from product uniformity is therefore insufficient at this interface.

There are three outstanding obligations before this can yield X2:

- Pay any gate replacement in the original two-row, endpoint-weighted
  integer aggregate. Equation (12) alone is not that bound.
- Preserve arithmetic mass when aggregating the proposed cancellation,
  within 2MS K^2(C sqrt(W))^(2J) with one C independent of J,W.
- Retain exact block coverage and fully lit terms. In the bulk, coverage
  is M-span{0,2r,2s}, not M; prefix-edge corrections also remain.
  The omitted-set-empty terms have not been shown negligible.

The next bounded check is the first obligation, coupled to the second:
can a weighted replacement bound use (12) without erasing the second
row's divisibility and normalization? Stop at the first unsupported
inequality. Do not infer tested-moment closeness from correlation loss.

Prepared on 2026-12-02 in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. /root proposed the
positive majorant with reciprocal gate and synthesized the argument;
/root/derivative_check checked its mixed-density cost and integer transfer;
/root/binary_transfer_audit derived the shift and sampling estimates
and a related compact-gate construction; /root/derivative_audit checked
the surviving interface and identified the aggregation and coverage gaps.
All are preparation contributors, not independent lab reviewers. OpenAI
retains attribution for the adopted padding and row inputs; the parent
notes preserve earlier lineage. This is a written source-relative
deduction, not a numerical experiment, compiled formal proof or independent
lab assessment.
