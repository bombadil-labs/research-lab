# The exact endpoint measure for a weighted simple cycle

Written contributor deduction, December 12, 2026; awaiting lab assessment.

Brooklyn Rose Ludlow's objective remains cancellation of
`lambda(n)lambda(n+1)lambda(n+2)`, the ordinary fixed-triple Chowla question.
[The edge-trim reduction](EDGE-TRIM-REDUCTION.md) leaves a signed simple
ten-cycle aggregate as a sufficient graph-consumer target. This note identifies
its untruncated endpoint base measure, keeping remaining weights and masks
inside an explicit reader.

Two selected divisors at one vertex give a quarter tilt, forced prime-support
union and exact shared-prime correction. A compatible fixed cycle has an
explicit joint Haar-origin law; its sites are not independent. These are
elementary consequences of the declared weights and product Haar measure.
No RH premise is needed for these identities, and no signed cancellation or
finite-origin signed transfer follows.

## 1. Source weights and two incident choices

The pinned OpenAI source, *The joint Dickman law for consecutive integers*,
is commit `3344da59991ed94f9ba711217b29c1d760badfa6`:

- [arithmetic.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/arithmetic.tex): `A0,K0`, fair-split identity and regular prime sets.
- [graph.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/graph.tex): coefficient candidates and weights (17)/(20).
- [moments.tex](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/The-joint-Dickman-law-for-consecutive-integers-September-24-2026/build/sections/moments.tex): “The measure obtained from a first representation,” including its one-half-edge tilt and retained regularity indicators.

For sufficiently large `B`, put `P0=B^1000`,
`P={primes p:P0<p<=exp(4B)}`, `R=B/log(P0)`.
Write `P(d)` for the prime support of a squarefree integer `d` supported
on `P`. The untruncated weights are

```text
A0(d)=(log P0) sqrt(R) 2^(-|P(d)|),
K0(S)=sqrt(R) 2^(-|S|),                 S subset P.
```

Actual source weights are `A=A0*1_regular`, `K=K0*1_regular`.
Regularity indicators remain explicit. If `U,V subset S` correspond
to divisors `d,e`, then exactly

```text
A0(d)K0(S\U)=B 2^(-|S|),
A0(d)A0(e)K0(S\U)K0(S\V)=B^2 4^(-|S|).                (1)
```

For fixed `S`, summing over `U,V` is therefore `B^2` times
expectation over two independent fair subset choices. All windows,
coprimality, regularity, auxiliary roots, flags and signs stay in the
summand. Ten edge factors `B^-1` leave `B^10` times the corresponding
twenty-choice expectation. This is a base measure, not the distribution
after those remaining factors reweight it.

## 2. One-vertex law and the shared-prime factor

First use the independent endpoint law, where each `p in P` belongs
to `S` independently with probability `1/p`. Fix `d,e`,
put `L=lcm(d,e)`, and define

```text
Z2=product_(p in P)(1-1/(2p)),
Z4=product_(p in P)(1-3/(4p)).
```

For every bounded reader `H(S)`,

```text
E[1_(P(L) subset S) A0(d)A0(e)
  K0(S\P(d))K0(S\P(e)) H(S)] = M2(d,e) E_(Q_L) H,

M2(d,e)=B^2 Z4 product_(p|L) 1/(4p-3).                 (2)
```

Under `Q_L`, primes dividing `L` are forced into `S`; all others
are independent with inclusion probability `1/(4p-3)`.
At an unforced prime the unnormalized absent/present masses are
`1-1/p` and `1/(4p)`; their sum is `1-3/(4p)`.
A forced prime has only mass `1/(4p)`. Multiplying proves (2).

The one-half-edge identity, including its coefficient weight, instead has

```text
M1(d)=B Z2 product_(p|d) 1/(2p-1),
unforced inclusion probability = 1/(2p-1).
```

It is the source's first-representation tilt. The exact ratio is

```text
M2(d,e)/(M1(d)M1(e))
 = (Z4/Z2^2)
   *product_(p in P(d) symmetric_difference P(e)) (2p-1)/(4p-3)
   *product_(p|gcd(d,e)) (2p-1)^2/(4p-3).               (3)
```

A unique selected prime has factor asymptotic to `1/2`; a shared prime
has factor asymptotic to `p`. No bound on a retained coefficient sum is
inferred. Within-edge coprimality of `a,b,c` does not impose coprimality
of divisors chosen at the same vertex by different edges. Replacing their
joint containment by independent probability `1/(de)` loses this correction.

## 3. Compatible coefficients and the joint Haar-origin law

Fix `r` distinct positions with pairwise differences of absolute value
less than `P0`; a simple ten-cycle has `r=10`. At vertex `v` its
two fixed squarefree endpoint divisors are `d_v,e_v`, supported on
`P`; put `L_v=lcm(d_v,e_v)`.

If a prime divides both `L_v,L_w` for distinct vertices, the endpoint
requirements are incompatible: it would divide the nonzero integer
`v-w` of absolute value below `P0`. The contribution is zero.
Otherwise the `L_v` are pairwise coprime. Put `D=product_v L_v`.

Let `u` be Haar-distributed on the profinite integers: independent
prime-adic coordinates, each with uniform compatible prime-power residues.
Set `S_v={p in P:p divides u+v}`. For every bounded finite-residue
reader `H`, including prime powers and background positions,

```text
W_end(u)=B^(2r) 4^(-sum_v |S_v|)
                        *product_v 1_(P(L_v) subset S_v),

E_Haar[W_end H]=Z_C E_(Q_C) H,
Z_C=B^(2r) product_(p|D) 1/(4p)
                  *product_(p in P,p not|D)(1-3r/(4p)). (4)
```

The complete law `Q_C` is as follows.

- For `p in P` not dividing `D`, each of the `r` distinct residues
  `u=-v mod p` has probability `1/(4p-3r)`. Each other residue has
  probability `4/(4p-3r)`; their aggregate is `1-r/(4p-3r)`.
- For `p dividing L_v`, force `u=-v mod p`.
- Conditional on the first residue, higher prime-adic digits retain their
  original Haar law. Primes outside `P` retain their Haar law.
  Different prime-adic coordinates remain independent.

For large `B`, `p>r`. At an unforced prime the `r` site hits are
mutually exclusive, each with original probability `1/p` and weight
`1/4`. Thus its normalizer is `1-r/p+r/(4p)=1-3r/(4p)`.
A forced prime has normalizer `1/(4p)`. This proves (4) without
assigning independence to different sites at a common prime.

The ratio of `Z_C` to `product_v M2(d_v,e_v)` is exactly the product
of the factors

```text
(1-3r/(4p))/(1-3/(4p))^r,          p not dividing D;
(1-3/(4p))^(-(r-1)),              p dividing D.         (5)
```

Their logarithms are `O_r(p^-2)` and `O_r(p^-1)`.
Source windows give `log D=O_r(B)`, so (5) is `1+O_r(B/P0)`.
This compares normalizers only, not conditional reader expectations or
finite-origin signed means.

## 4. Actual roots and finite-residue masks stay inside the reader

Fix a source cycle coefficient tuple. Orient each edge `i<j`,
`h=j-i`; its conditions include

```text
a=b+hc, exp(B)<=c<=exp(2B), Tc<=a,b<=2Tc,
T=floor(B^.32),
a,b,c pairwise coprime, rough, squarefree and regular.
```

For large `B` these coefficients are supported on `P`.
The selected endpoint divisor is `b` at `i`, `a` at `j`.
On `b|(u+i),a|(u+j)`, the quotient
`m_e=(c(u+i)-b)/(ab)` is integral: its numerator is zero modulo
`b`, and modulo `a` it equals `-ch-b=-a`.
Division by fixed `ab` on this event defines its prime-power residues;
values elsewhere may be arbitrary because the weight there is zero.

At frozen smooth position `s`, the original positive edge weight is

```text
B^-1 A(a)A(b)A(c) K((u+i)/b)K((u+j)/a)K(m_e)
 *rho0(log(c)/B)*Psi_s(a/(Tc),b/(Tc)).
```

On the no-site-square event in `P`, the endpoint quotient prime sets
are `S_i\P(b)` and `S_j\P(a)`. Include that event in `H`,
together with endpoint remainder regularity, every auxiliary `K(m_e)`,
the preceding endpoint gates, and any specified finite-residue retention/cap
factors. The original positive fixed-tuple Haar contribution restricted to
that event is exactly

```text
B^(-r) product_e[A(c_e) rho0(log(c_e)/B)
                      Psi_s(a_e/(Tc_e),b_e/(Tc_e))]
      * Z_C * E_(Q_C) H.                               (6)
```

Coefficient regularity belongs to the fixed tuple or is a zero-one constant.
No auxiliary root factor is replaced by an independent mean. Background
sites/global finite-residue masks are allowed because (4) specifies the
complete origin residue law. A retention rule without such a defined Haar
reader cannot silently be appended.

The source's one-half-edge regularity estimates do not imply negligible
loss under this forced quarter law. No positive lower bound on
`E_(Q_C) H` is supplied. A normalized retained coefficient law requires
reweighting by `H`, summing tuples and accounting for its possibly small
mass. The finite-origin cost of removing site squares also remains a separate
comparison/deletion result; the exact Haar identity asserts no such error.

## Scope, attribution and requested assessment

The actual Liouville specialization is

```text
omega_e=lambda(ab)
        lambda(c(u+i)+b)lambda(c(u+i)+b+2hc).
```

The twenty numerator signs in a ten-cycle are not provided as readers by
the existing finite-prime-power comparison. An artificial periodic encoding
of finite-interval signs would still require a new uniform ordinary-origin
comparison with its period and costs paid. Equation (4) handles bounded
finite-residue readers but supplies no such signed transfer. Positive root
comparison and smooth freezing do not settle this. The signed simple-cycle
aggregate remains open.

OpenAI supplied the original weights, fair splits, regularity and
one-half-edge change of measure. Brooklyn Rose Ludlow supplied the objective.
In source session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`,
`/root` requested the actual-weight calculation, corrected a normalization
transcription and checked Haar factors; `/root/derivative_audit` derived
the two-half-edge and compatible-origin laws; `/root/codec_design_review`
checked the factors and source/regularity boundaries; `/root/continuation`
checked exact formulas against source definitions and assembled this public
statement. Linked predecessors retain earlier contributor attribution.

These are declared preparation roles, not lab registration, independent lab
validation or human peer review. No novelty claim, experiment, source build
or formally compiled proof is asserted. We ask the lab to check the exact
normalizations, shared-prime correction, joint residue law and reader boundary
while preserving the unresolved signed arithmetic task.
