# The remaining horizontal tolerance and depth certificate

The mixed local lemmas separate fine ORIGINAL horizontal errors from larger
intermediate and corrected-central budgets. That removes the need for a small
full Heisenberg norm at those local steps. It does not make the original
horizontal tolerance free to propagate through the existing cover and
replication schedule. The affine calculation below still gives a sufficient
backward tolerance of exp(-O(L^2)). A four-coefficient horizontal refinement
has its own explicit density certificate, and the specified combination with
the LAYERS depth prescription has no feasible parameters.

This stops THAT combination of sufficient certificates. It is not a bound
on actual graph density, a lower bound on actual error growth, or an
impossibility theorem for Heisenberg lifting or Chowla.

This is written contributor mathematics, not an experiment, compiled formal
proof, independent lab assessment or novelty claim. The ordered identities
and domain calculations are those of [REPLICATION](HEISENBERG-REPLICATION.md),
[COVERING](HEISENBERG-COVERING.md), and
[ANCHORED-REPLICATION](HEISENBERG-ANCHORED-REPLICATION.md), retaining their
MRTTZ/Pilatte/Walsh provenance. The local reconstruction inputs are
[MIXED-CLOSURE](HEISENBERG-MIXED-CLOSURE.md) and
[MIXED-FAMILY-LIFT](HEISENBERG-MIXED-FAMILY-LIFT.md).

## Refine four horizontal coefficients, not the full smooth factor

Retain all supplied-correlation, exceptional-grid, prime-selection and
coarse-cover hypotheses of [EXTRACTION](HEISENBERG-EXTRACTION.md). In its
notation theta=eta/100, N>=nu Y, and at least theta NM/32 good pairs survive
on at most 4Y/theta grids. Fix its coarse packing bound K0>=1 and
seven-coefficient interpolation bound B>=1 BEFORE choosing a fine tolerance.
They depend on the fixed source data, not on that tolerance.

At a grid z, write U_i(v)=log epsilon_i(z+hv), v=(w-z)/h. The two horizontal
coordinates are affine, the central coordinate quadratic, and every real
coefficient has magnitude at most B. Fix 0<epsilon<=1 and partition ONLY
the four horizontal coefficients into cells of side delta=epsilon/7.
Keep the same coarse representative class. An integer upper bound for the
number of refined classes is

```text
K_h=ceil[K0(2+14B/epsilon)^4].                              (1)
```

For two maps in the same class the actual ordered relation is unchanged:
u_i=(epsilon_i epsilon_j^(-1))u_j(gamma_j^(-1)gamma_i).
Let Delta=U_i-U_j. Its horizontal coefficients have magnitude at most
delta; its central coefficients need only be bounded by 2B. Exactly,

```text
log(epsilon_i epsilon_j^(-1))=Delta-[Delta,U_j]/2.
```

The horizontal part is Delta_horizontal. On -1<=v<=2, its value and
first derivative are bounded by 3delta and delta, respectively, hence
by epsilon. Its second derivative is zero. The bracket is central and
each coefficient has magnitude at most 4Bdelta. Thus each central
coefficient of the displayed logarithm is bounded by 2B+2Bdelta.
The quadratic value/first/second derivative bounds 7,5,2 times the
coefficient bound give a central C2 norm at most
14B(1+delta)<=16B. The central budget is coarse but independent of epsilon.
No orbit is conjugated, and no right factor is approximated.

The actual counting proof of EXTRACTION(8)--(11) now uses K_h instead of
its seven-dimensional refinement count. For this CHOSEN upper bound on
classes, define the lower density certificate

```text
delta_cert=nu theta^3/(8192K_h),
|Q|>=delta_cert N M^2,       delta_cert<=epsilon^4.         (2)
```

The graph claim requires the same sufficiently large scales and
M>=1/delta_cert to remove diagonal pairs. The last inequality follows
from K_h>=(14B/epsilon)^4 and nu,theta<=1. It upper-bounds this particular
LOWER CERTIFICATE, not the density of Q. Fewer occupied classes or other
information may give much better actual density. All constants and epsilon
are fixed before taking the ambient scale limit; no uniform shrinking-
epsilon extraction theorem is used. Central, rational-split and subsequent
mixed-gauge hypotheses are not supplied merely by this horizontal refinement.

## Affine horizontal bookkeeping through the recorded identities

Use original horizontal C1 norms at scale ell on [c_x/s,c_x/s+ell], with
the infinity norm. Write e for a uniform bound and C>=1 for positional
geometry |r c_x-s c_y|<=CP^2 ell. Horizontal coordinates are affine;
their projections add under multiplication and change sign under inversion.
There is no horizontal BCH term.

The following is a HORIZONTAL budget audit, conditional on separately
supplying the central, rational and root-coherence hypotheses of the mixed
reconstructions. It does not prove a mixed parallelogram, cover, regularity
or region theorem merely by projecting an older proof. We grant those
other interfaces when testing the remaining horizontal gate.

The actual domains in REPLICATION give these sufficient bounds:

| Operation | Original horizontal output budget |
| --- | --- |
| Reversal at geometry C | (1+C)e |
| Two-path closure at geometry C | (C+4)e <=5Ce |
| General parallelogram at geometry C | 18Ce |

For reversal the new anchor is at distance at most C old lengths. For
two paths the two pulled affine factors have budgets 2e and (C+2)e:
their normalized ranges are [0,2] and [-C,C+2], with derivative-scale
ratios at most two. For the parallelogram all three ranges lie in
[-4C,4C+2], each affine C1 cost at most (4C+2)e<=6Ce.
Horizontal integer rigidity is paid if twice the relevant path-output
bound is strictly below one, on the required common prime grid. In
particular 10Ce<1 and 36Ce<1 are sufficient for these respective tests;
the central precision tests remain separate.

For COVERING's three merges at geometries C,2C,4C this gives

```text
e_1<=5Ce,       e_2<=50C^2e,       e_3<=1000C^3e.          (3)
```

The cover itself has geometry 4C and budget e_2; the regular union has
geometry 8C and budget e_3. Moving its pairs to the common parent interval
costs at most 1+8C in horizontal C1, so

```text
omega_h<=(1+8C)e_3<=9000C^4e.
```

The fine-horizontal part of mixed family eligibility is paid by
3omega_h<1. A convenient sufficient bound is e<=1/(100000C^4).
It also pays the earlier horizontal merge tests. This is not a certificate
for the separate central budgets or a new proof of root coherence.

For replication, the parallelogram budget 18Ce is reversed at geometry
6C, giving at most 126C^2e. Completing the target by two paths at 6C
gives at most 3780C^3e, with geometry 12C. Applying this to the actual
4C cover and its budget 50C^2e yields

```text
e_next=A C^5 e,       A=3780*4^3*50=12096000,             (4)
```

as a conservative assigned budget, with output geometry 48C.
Transport edges have their original bound, no larger than the increasing
assigned budgets. The corresponding horizontal two-path eligibility is
paid by 2e_next<1; the preceding parallelogram test is then also paid.

For comparison with the scalar schedule, set Lambda=12288 and
C_j=16Lambda^j. This promotion dominates the geometry 48C_j.
If one retains the scalar REGION's promotion to 64C before replication,
instead of the actual Heisenberg cover's 4C, replace A by A*4096.
That only worsens this certificate and leaves the quadratic exponent
below unchanged. A scalar geometry promotion is not a mixed-region theorem.

## The explicit backward tolerance

Consider L+1 assigned propagation steps, j=0,...,L, with the terminal
parameter C_(L+1). Equation (4) gives exactly for the assigned budgets

```text
e_k=e_0 A^k 16^(5k) Lambda^((5/2)k(k-1)).
```

Impose the convenient terminal certificate
e_(L+1)<=1/[100000C_(L+1)^4]. Equivalently,

```text
e_0 <= E_h(L)
 =10^(-5) A^(-L-1)16^(-5L-9)
          Lambda^(-(5/2)L^2-(13/2)L-4).                  (5)
```

Since both geometries and assigned budgets increase, this pays the
horizontal cover tests at all earlier levels and 2e_(j+1)<1 at every
replication. We have not claimed that the actual errors must grow by (4).
This is the sufficient schedule obtained by repeatedly using the displayed
upper bounds. In particular, for every integer L>=1,
E_h(L)<=Lambda^(-L).

## The chosen extraction and depth prescription cannot be combined

Test an OPTIMISTIC interface: grant seeds with e_0=epsilon, no conversion
loss, and density floor delta=delta_cert from (2). Grant all other local
and finite-prime conditions. This is more generous than the actual
initial-family domain conversions; their availability is not asserted.

The geometry-only depth requirement of [LAYERS](QUADRATIC-LAYERS.md)(2),
with chi=1/100 and E_pos>=1, is

```text
L-1>=9600 E_pos/delta.                                   (6)
```

For this specified prescription, (2), (5), and (6) imply

```text
L-1 >=9600 E_pos/delta_cert
    >=9600 epsilon^(-4)
    >=9600 Lambda^(4L) > L-1,                            (7)
```

which is impossible for every integer L>=1. The contradiction occurs
before any prime-count or physical-precision choice. Using the tower's
smaller density floor, a seed conversion loss, or the 64C promotion cannot
repair these particular certificates. At each candidate fixed L the fine
tolerance was fixed first, so (7) uses no uniform extraction limit in epsilon.

Without (2), depth (6) alone would give no contradiction: at a supplied
density independent of epsilon one could fix L and then fix a sufficiently
small tolerance. The four-dimensional count is therefore an essential
new input to THIS certificate test; the old seven-dimensional full-norm
refinement exponent was not imported. Nor may delta_cert be replaced by
an unsupported upper bound on the actual graph density.

## Why designated-root retention does not yet remove the gate

The sharp-transport domain table in ANCHORED-REPLICATION has a better
affine outgoing-star bound. If its source star has budget s and the two
transport errors have budget rho, it gives

```text
(21/10)s+(C+43/10)rho <=3s+6C rho.                        (8)
```

The first two affine factors cost 21/10, while the displaced last one
costs C+11/5. Non-anchor pairs still need coarse complete comparisons.
A mixed family root can retain the supplied star literally after those
other comparisons are eligible. COVERING, however, promises size domination,
not preservation of that fine incoming star on a replacement cover K.
Terminal first-anchor retention likewise preserves a constituent comparison
only after the complete-union eligibility has been paid. Neither statement
removes (3)--(5).

The original central controls in ANCHORED-REPLICATION are not horizontal
counterexamples by projection. Horizontal versions can be checked directly.
For its first control, replace target constants (0,0,+/-rho) by
(+/-rho,0,0). An exact source star and rho transports still require
horizontal target-star error at least 2rho, by reduction modulo Z of the
first coordinate. For its displaced two-member control, replace its
quadratic central map by
g_b(w)=(-rho(w/p-c_a/q)/ell,0,0). The transport horizontal C1 norm is rho,
but the designated target residual at the same integer anchor is
rho C P^2/(qr), between rho C/4 and rho C. If rho C<=1/4, integer right
factors cannot reduce it. These are local controls with the source note's
positions and domains, not dense Liouville counterexamples. They prohibit
an unchanged-star reset and a geometry-independent transport bound under
the bare anchored hypotheses.

This completes the bounded tolerance test. Another anchored-cover attempt
needs additional input that defeats these controls and an actual retention
claim whose incidence/density cost does not recreate (7). Coarse pair
comparability alone is insufficient. The previously checked domain and
joint-incidence gaps are not reopened merely by renaming the star budget.
No new anchored-cover theorem or unchanged-star propagation is asserted here.

The mixed local closure, family, and sharp edge-lift results remain valid.
This note rejects one proposed global assembly of their sufficient bounds.
It does not rule out better actual density, tighter error estimates, a
different schedule, or another global method. No general variable-error
tower, nilsequence/U3 estimate, quantitative RMS, full M or Chowla follows.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root/derivative_audit`
derived the affine schedule and prepared this note; `/root/derivative_check`
derived the four-coefficient refinement and its density certificate;
`/root` proposed the coupled test against the actual LAYERS requirement.
These are preparation contributors, not independent lab reviewers. Earlier
notes retain original and transitive attribution. Requested assessment:
(1)--(8), especially the distinction between a chosen lower certificate
and actual density, and the separately unpaid mixed interfaces. No canonical
lab state, admission or scientific assessment is changed.
