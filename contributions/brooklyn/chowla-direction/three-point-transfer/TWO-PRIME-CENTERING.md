# Two-supply Liouville centering in the original group law

For each fixed number J of supplies, the groups with exactly two omitted
supplies have vanishing absolute centering and vanishing contribution
to the original RMS square. This uses Dirichlet GRH and the adopted
source inputs, including the [two-supply U3 deduction](TWO-PRIME-DESCENT.md)
at 8566347ba495ac4d69a17c3bafba3ab2e6fe51ea. The coupled origin cutoff,
harmonic weights and group masses are unchanged. This is a written
contributor deduction awaiting lab assessment. A subsequent
[fixed-subset extension](FIXED-SUBSET-CENTERING.md) now covers every
fixed omitted subset and the full fixed-J RMS. The uniform midpoint
moment M remains open; this note retains its pair-only proof and scope.

## Exact claim and observable

Fix A0>=1000, J>=2 and W in the
[fixed-count regime](PARAMETERS.md#fixed-count-order-of-limits). Put
X0=exp(L^A0), B=L^.995 and eta=exp(-J). For one fixed omitted pair
S={i,j}, retain the original unsplit groups g=(S,b,q,d') and define

```text
t_g=q d',  Y_g=T_b/t_g,  a_g=u(q)/t_g,
Z_g={eligible products of primes from supplies i,j in the bin},
m_g=sum_(z in Z_g) 1/z,
R_g=(1/(Y_g m_g)) sum_(1<=v<=Y_g) sum_(z in Z_g)
       lambda(v)lambda(v+z)lambda(v+2z)/z.              (1)
```

Empty groups are omitted. For real Y_g the integer sum uses denominator
Y_g, as in the original definition. In particular |R_g|<=1. We prove

```text
(1/S0) sum_(g with omitted set S) a_g m_g |R_g|^2 -> 0,
(1/S0) sum_(g with omitted set S) a_g m_g |R_g|   -> 0.  (2)
```

The second assertion also bounds the absolute value of the corresponding
signed centering sum. Summing over the finitely many pairs proves the
same assertions with omitted-set size two in place of S. This is the
R_g in [CENTERING.md](CENTERING.md#preserve-the-exact-bin-masses), not a
new pointwise-in-v observable or a different RMS definition.

## Retained full bins and their actual scales

Fix tau>0. Apply the [shape cut](TWO-PRIME-MODEL.md#shape-cut-with-a-controlled-mass-cost)
to FULL real source bins, discarding those where the log-density rho
has infimum less than tau/B. On retained bins, write the exact integer
interval as [a,a+h), choose a prime p with 5h<p<10h, and set

```text
nu_g(k)=p 1_(a+k in Z_g)/(m_g(a+k)),
sigma_g,w(k)=1_[0,h)(k) Omega_g(k)b_w(a+k),
Omega_g(k)=p rho(a+k)/(m0_g(a+k)),
m0_g=sum_(n in [a,a+h)) rho(n)b_w(n)/n.                 (3)
```

The field functions are zero outside the displayed supported coordinates;
Omega itself admits the controlled extension proved in the model note.
The small cutoff w>=5 is auxiliary, fixed before L. With
Q=product_(ell prime<=w) ell, b_w=4*1_(n=1 mod5)Lambda_w(n) is
nonnegative, Q-periodic and has period sum Q. Both nu and sigma have
field mean one.

Uniformly on retained bins, h is comparable to eta*a and

```text
log h comparable to B, with constants depending on J,W,
X0 exp(-eta) z < Y_g <= X0 z   for z in Z_g,
log Y_g=L^A0+O_{J,W}(B).                               (4)
```

Thus the short Liouville interval has length h while its averaging
origin is Y_g, much larger than h. We do not replace that origin by
the block scale exp(103L) or average it independently of g.

The established U3 deduction gives

```text
limsup_(L->infinity) sup_retained ||nu_g-sigma_g,w||_U3(F_p)
 <= C_{J,W,tau} w^(-1/32),                              (5)
```

with constant independent of w. Starting thresholds may depend on w.

## Localize the original average and replace only its weight

For each v define on F_p

```text
f0_v(m)=1_[1,h](m) lambda(v+m),
f1_v(t)=1_[1,3h](t) lambda(v+a+t),
f2_v(t)=1_[1,5h](t) lambda(v+2a+t).
```

Averaging translations m=1,...,h in the original v-prefix gives

```text
R_g=(p/h)(1/Y_g) sum_(v<=Y_g)
      E_(m,k in F_p) f0_v(m)f1_v(m+k)f2_v(m+2k)nu_g(k)
      + O((h+1)/Y_g).                                 (6)
```

The translation bound uses nu's positive total mass one. Supported
terms do not wrap because p>5h. The error is O_{J}(X0^(-1)) by (4).
This is exactly the localization used for singleton groups, with the
actual two-prime weight in place of the singleton weight.

For any e on F_p, three applications of Cauchy--Schwarz give
|E_(m,k) f0(m)f1(m+k)f2(m+2k)e(k)|<=||e||_U3 when the three f's
are 1-bounded. For example use k=b+c+d and m=-c-2d: each f omits
one variable. Boundedness of e is not required. Consequently replacing
nu by sigma_w in (6) costs at most 10||nu-sigma_w||_U3.
This replacement alone does not cancel the model term.

## Cancel the structured model

The shape proof gives an extension of Omega with size and total first
difference O_{J,W,tau}(1), and total second difference O_{J,W,tau}(1/h).
Its constants are independent of w once the periodic mass estimate
holds. Density derivative kinks are included in these variation bounds.

Let 0<epsilon<1/4. Taper only the model, using a nonnegative cutoff
which is one outside endpoint strips of width epsilon*h and zero
outside [0,h). Its slopes are O(1/(epsilon*h)). Positivity and the
period sum Q bound the removed field L1 mass by
C_{J,W,tau}(epsilon+Q/h). This remains a correlation bound in (6),
up to its bounded p/h factor; it is not an L1-to-U3 inference.

Write the exact periodic expansion

```text
b_w(n)=sum_(r mod Q) c_r e(rn/Q),
sum_r |c_r|=5*2^(pi(w)-1).                             (7)
```

This follows by CRT: the factor at five is five times one residue
indicator, and each other prime's normalized nonzero-residue indicator
has Fourier coefficient sum two.

The tapered Omega has size and total first difference O_{J,W,tau}(1),
and total second difference O_{J,W,tau}(1/(epsilon*h)). For any REAL
frequency alpha, summation by parts bounds its modulated field Fourier
coefficient at frequency xi by

```text
C_{J,W,tau} min{1,(1+r)^(-1),epsilon^(-1)(1+r)^(-2)},
r=distance of xi-p*alpha modulo p to zero.             (8)
```

Summing these bounds gives Fourier coefficient sum at most
C_{J,W,tau}(1+log(1/epsilon)), uniformly in alpha,p,h. Combining with
(7), the tapered model has Fourier coefficient sum at most
C_{J,W,tau} 2^(pi(w))(1+log(1/epsilon)). There is no log p loss;
the residue frequencies r/Q were not treated as field characters.

For one field Fourier mode of the model, expanding f1 and f2 and
using Parseval and Cauchy--Schwarz bounds the four-factor average
by sup_xi |hat(f0_v)(xi)|. Multiplication by two permutes F_p, so
the two remaining Fourier factors have product sum at most one.
After multiplying by p/h and averaging v, this is bounded by

```text
F(Y,h)=(1/(Yh)) sum_(v<=Y) sup_(alpha in R/Z)
              |sum_(m=1)^h lambda(v+m)e(alpha m)|.      (9)
```

Only the first Liouville factor needs Fourier cancellation. The offsets
a and 2a in the other two factors do not change their 1-boundedness.
The supremum is inside the origin average, as required.

## Source range and limits

Under Dirichlet GRH, [Pilatte, arXiv:2604.26564v1, Corollary A.7](https://arxiv.org/html/2604.26564v1#A1)
supplies the needed inside-supremum Fourier bound on dyadic origins.
For (4), discard v<=Y/(log L)^2 at normalized cost O((log L)^(-2)).
On each remaining dyadic block at scale y,

```text
psi=log h/loglog y comparable to B/log L,
log psi comparable to log L,  psi<=(log y)^(1/2).        (10)
```

The corollary applies uniformly with c=1/2. Its proof chooses its
extraction parameter proportional to 1/sqrt(log psi); the lower
extraction-scale and upper interval-scale requirements are uniformly
separated in (10). No assumption about bounded phase coefficients is
needed. Summing block lengths, whose total is O(Y), gives

```text
F(Y,h) <<_{A0,J,W} (log L)^(-1/2)+(log L)^(-2)
                    +(1+loglog L)/Y.                  (11)
```

The final term pays integer endpoint shifts between (9) and the source
interval convention. The source statement and relevant parameter uses
were checked, not its full transitive proof or a formalization.

Equations (5)--(11) give the finite estimate

```text
|R_g| <= 10||nu_g-sigma_g,w||_U3
  + C_{J,W,tau}[epsilon+Q/h
       +2^(pi(w))(1+log(1/epsilon))F(Y_g,h)]
  + O((h+1)/Y_g).                                      (12)
```

Choose epsilon=1/w. Keep w fixed while L tends to infinity, so the
Fourier factor in (12) is constant, Q/h tends to zero and (11) tends
to zero. Therefore

```text
limsup_(L->infinity) sup_retained |R_g|
 <= C_{J,W,tau}[w^(-1/32)+w^(-1)].                      (13)
```

Neither the actual R_g nor the shape-retained set depends on w.
Letting w tend to infinity proves uniform retained-bin cancellation
for every fixed tau>0. No unproved rate uniform in growing w is used.

## Aggregate with the original masses

For each fixed omitted pair S, the exact mass identity and shape estimate
are

```text
sum_(g with omitted set S) a_g m_g=S0,
(1/S0)sum_(discarded g with set S) a_g m_g
 <= C_{J,W} tau+o_L(1).                                (14)
```

Let s_tau(L)=sup_retained |R_g|, which tends to zero by (13). Since
|R_g|<=1 everywhere, the pair RMS-square numerator divided by S0 is
at most s_tau(L)^2+C_{J,W}tau+o_L(1). First take L to infinity, then
tau to zero. This proves the first line of (2). Cauchy--Schwarz against
the probability weights a_g m_g/S0 proves the second line.

Thus the size-two contribution to the FULL probability-law RMS square
also vanishes, since its denominator is (2^J-1)S0 and J is fixed.
No additional factor for the number of bins occurs. The singleton
result and (2) cover all omitted sets only when J<=2; the Chowla
transfer needs control for every fixed J, followed by an outer J limit.

The next useful extension is to arbitrary fixed omitted subsets: check
the product-density shape bounds and whether grouping their factors
still supplies the bounded Type II coefficients and exact residue
model required by the descent. That extension is not proved here.
The midpoint moment M, with one constant independent of J and W,
remains a separate requirement even if all centering subsets are handled.

Prepared on 2026-12-02 in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`. /root synthesized the
finite estimate and limit argument; /root/binary_transfer_audit checked
the original observable, mass identity and RMS aggregation;
/root/derivative_check checked tapering, modulation and normalization;
/root/derivative_audit checked the primary Fourier source and uniform
prefix conversion. These are preparation contributors, not independent
lab reviewers. Pilatte and the cited earlier source authors retain
their attribution; the linked proofs retain transitive contributor lineage.
No experiment, compiled formal proof, lab admission or independent
scientific assessment is claimed.
