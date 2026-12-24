# Removing integer-translated root pairs from the directional energy

December 11, 2026. External contributor deduction awaiting lab assessment.
This pays one family of same-origin coefficient pairs by exact incidence
counting. It does not estimate the remaining signed four-form aggregate
or prove Chowla.

## 1. Preserve the actual shift-wise consumer

Let I contain X consecutive positive integer origins. Fix B>=1 and an
integer T>=1. For each integer 1<=h<=T, coefficient records C=(a,b,c) obey

    a=b+hc,  exp(B)<=c<=exp(2B),  Tc<=a,b<=2Tc.

Assume a,b,c are pairwise coprime and every prime divisor of them exceeds
P0>3T. These are restrictions already present in the adopted coefficient
support; discarding other coefficient gates only enlarges our upper count.

Keep the original nonnegative weights W_C(u), including every quotient,
smooth, canonical-selection and fixed trimming gate. Their support requires

    b|u,  a|(u+h),  and all displayed quotient arguments positive.

Use an explicit uniform atom cap W_C(u)<=Wmax. At occupied origins define

    P_C(u)=(cu+b+2hc)/a,   Q_C(u)=(cu+b)/b,
    omega_C(u)=lambda(P_C(u))lambda(Q_C(u)).

The source coordinate identities, with k=(cu-b)/(ab), give P=bk+2 and
Q=ak+2. The exact alternative expression is

    omega_C(u)=lambda(ab)lambda(cu+b)lambda(cu+b+2hc).       (1)

The coefficient sign belongs to this numerator rewrite only. It must not
be inserted again beside the original lambda(P)lambda(Q).

The directional energy being investigated is

    E=(1/X)sum_h sum_(u in I) |sum_C W_C(u)omega_C(u)|^2.   (2)

The h sum stays OUTSIDE the square. There is no extra division by T.
This is a declared decorated consumer built from the adopted nonnegative
graph weights, not a claim that the upstream positive graph already
contains the Liouville decoration.

Earlier source and weight details are in
[the density-relative setup](DENSITY-RELATIVE-CYLINDERS.md),
[the decoration proposal](TERNARY-DECORATION.md), and
[the fixed-word transfer](FIXED-WORD-MASK-TRANSFER.md).
The original graph source is OpenAI/math commit
3344da59991ed94f9ba711217b29c1d760badfa6, graph.tex blob
3fc64698f1ac27dda89aeea8ecde6067fcf49266, equations (17)-(18).
The counting theorem below is self-contained under the displayed support
and cap; no new upstream-proof certification is asserted.

## 2. Exact integer-translate classification

Write tau_C=b/c. Suppose two distinct records at the same h satisfy

    tau_C' - tau_C = j in Z.

The fractions b/c and b'/c' are reduced with positive denominators.
Their difference being an integer forces

    c'=c,  b'=b+jc,  a'=b+(j+h)c.                         (3)

There are O(T) possible integers j because both b/c and b'/c belong to
[T,2T]. The value j=0 gives the identical record and is excluded.

If j=h, then b'=a. An occupied common origin would require a to divide
both u and u+h, hence a|h. But a>=Tc>h, a contradiction. The case j=-h
similarly gives a'=b and is impossible. These two families have zero
common-origin support, independently of their Liouville signs.

For every remaining j, the four endpoint coefficients

    b, a=b+hc, b'=b+jc, a'=b+(j+h)c

are distinct and pairwise coprime. Indeed a common prime p between two
of them divides lc, where l is one of h,j,j+h,j-h up to sign, with
0<|l|<=3T. Since each endpoint is coprime to c, p divides l. This
contradicts p>P0>3T. The argument uses roughness, not squarefreeness.

Thus the four endpoint congruences select exactly one residue class modulo

    D=aba'b'.                                             (4)

There are at most X/D+1 origins from I in that class. Additional original
weight/selector gates can only reduce the count; no retained-density lower
bound is asserted.

## 3. Charge all records, shifts and finite remainders

For a fixed h and c there are O(Tc) possible b and O(T) integers j. All
four retained endpoints are at least Tc, so D>=T^4 c^4. Consequently the
number N_integer of ordered occupied distinct integer-translate pairs is

    N_integer <= C sum_(h<=T) sum_c T^2 c [X/(T^4 c^4)+1]
              <= C [X exp(-2B)/T + T^3 exp(4B)].           (5)

Here sum_(c>=exp B)c^-3=O(exp(-2B)) and
sum_(c<=exp2B)c=O(exp(4B)). Summing over all integer c rather than just
admissible rough c is safe for this upper bound. The constant absorbs both
orientations and endpoint rounding. The +1 error was charged for EVERY
candidate pair, rather than being discarded after CRT.

It follows that the full absolute weighted contribution satisfies

    (1/X)sum_(h,u,C!=C': tau_C'-tau_C in Z) W_C(u)W_C'(u)
       <= C Wmax^2 [exp(-2B)/T + T^3 exp(4B)/X].           (6)

In the adopted joint regime B=floor((log X)^theta), 5/8<theta<2/3,
T=floor(B^.32), with polynomial Wmax, this is smaller than every fixed
inverse power of B. The proof of (6) itself only needs the stated finite
ranges, roughness and cap. It does not assume bounded total unsigned mass,
prime-factor independence, or a binary/four-point cancellation theorem.

All proportional-form off-diagonal cases are included: the primitive
affine forms cu+b and cu+b+2hc from two records are proportional exactly
when tau_C'-tau_C belongs to {0,2h,-2h}. Zero is the literal diagonal;
the other two values are removed by (6). Thus this off-diagonal sector
does not require a moving-coefficient binary Liouville estimate.

## 4. The remaining exact signed obligation

Let

    m=(1/X)sum_(h,u,C)W_C(u),
    D_atom=(1/X)sum_(h,u,C)W_C(u)^2 <= Wmax*m.

Expanding (2) into ordered pairs yields the exact decomposition

    E = D_atom + S_integer + R_noninteger,                 (7)

where |S_integer| is bounded by (6), and

    R_noninteger=(1/X)sum_h sum_(C,C': tau_C'-tau_C notin Z)
      lambda(aba'b') sum_(u in I) W_C(u)W_C'(u)
        lambda[(cu+b)(cu+b+2hc)(c'u+b')(c'u+b'+2hc)].       (8)

All four affine forms in each remaining pair are nonproportional. Their
common-origin support is still the original endpoint CRT class with all
joint weights and selectors. Noninteger root difference does not mean
c!=c'; a nonintegral difference can occur with the same denominator.

The adopted original atom cap is beta_B=O(B^(-.07)). If the applicable
unsigned mean/finite-X transfer gives m=O(1), then D_atom=o(1). Under
these explicit premises, E=o(1) is equivalent to R_noninteger=o(1).
It suffices to bound the ONE signed aggregate (8), rather than every
coefficient pair separately. Its coefficient signs must remain present.
No such bound is proved here.

D_atom is not a lower bound for E: the off-diagonal signed sum may be
negative. Nor does D_atom<=beta_B*m pay a stronger target E=o(B^(-.32))
used by one proposed final cut/Frobenius argument. That argument still
needs a sharper total estimate or a different final consumer. The
negligible integer-translate sector does not close that rate gap.

This direct same-origin expansion is different from a common-factor
operator bound, whose Gram entries join DIFFERENT origins after a Cauchy
inequality. Deletions proved for that Gram cannot silently be imported
as deletions of pairs in (7).

## Validation, attribution and requested review

This is a written exact counting argument. The falsifiers are a missed
integer-translate case, a compatible j=+/-h origin, a rough common prime
in the four endpoints, an incorrect CRT modulus, or an omitted shift/
record/remainder factor. No numerical cancellation experiment or Lean
formalization of this argument was performed.

Brooklyn Rose Ludlow supplied the Chowla agenda. In session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, root proposed the whole
integer-translate extension and integrated the statement; derivative_audit
derived the direct pair decomposition and sharper shared-form CRT count;
continuation independently checked the CRT counts and all-j extension.
Earlier coherent-consumer/sign work by root, codec_design_review,
derivative_audit and continuation is retained. OpenAI supplied the adopted
coefficient/weight construction; earlier source credits remain in the
linked notes. Contributor QA is not independent lab assessment.

Please check (3)-(6), the shift-wise normalization in (2), and the exact
remaining obligation (8), including the stronger final-consumer rate debt.
