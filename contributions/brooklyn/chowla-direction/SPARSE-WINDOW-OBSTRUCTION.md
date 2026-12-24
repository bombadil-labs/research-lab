# A sparse-window obstruction to one binary-proof transfer

This contributor deduction excludes a specific proposed input to the
Chowla reduction. It does not disprove signed cancellation or Chowla.
The potential progressions in [LONG-FACTOR-FIBRES.md](LONG-FACTOR-FIBRES.md)
are long, but sparse in their ambient integer coordinate. On windows
shorter than their spacing, the absolute short-window Fourier norm has
no cancellation at all, even for the actual Liouville function.

## Exact identity

Let Y,R,ell be positive integers, R<=ell, b0 any integer, and alpha real.
Write e(t)=exp(2*pi*i*t) and define

    F_v(alpha)=sum_(1<=m<=R) lambda(v+m)
                   *1_(v+m=b0 mod ell)*e(alpha*m),  1<=v<=Y.

There is at most one nonzero summand in each F_v: the difference between
two indices in [1,R] is less than ell. Since |lambda(n)|=1,

    |F_v(alpha)|=sum_(1<=m<=R) 1_(v+m=b0 mod ell).

In particular this norm is independent of alpha and of every Liouville
sign. Interchanging the two finite sums gives the exact expression

    sum_(v=1)^Y |F_v(alpha)|
      =sum_(m=1)^R #{v in [1,Y]:v=b0-m mod ell}.

Each count differs from Y/ell by at most 1. Consequently

    |sum_(v=1)^Y |F_v(alpha)| - YR/ell| <= R.       (1)

The same assertion holds for any translated interval of Y consecutive
positive v. If ell divides Y, the error is exactly zero. More generally,
whenever Y/ell tends to infinity,

    sum_v |F_v(alpha)|/(YR/ell)=1+O(ell/Y),          (2)

uniformly in alpha and b0. This elementary identity holds for every
unimodular sequence, including Liouville; no random-sign model is used.

Thus a uniform bound o(YR/ell), or O(YR/(ell*L^c)) with fixed c>0 and
L tending to infinity, is FALSE in this range. This concerns that exact
absolute-window norm, not a signed correlation involving a second factor.

## Why this range occurs in the current reduction

Use the original variables from the long-fibre note:

    a=b+hc, u=bm=an-h, P=bk+2=rs, Q=ak+2=vw,
    aP-bQ=2hc, d=gcd(r,v), D_orig=ab*rv/d.

Here d divides 2h. The exact identities aP=cu+2a-b and bQ=cu+b imply

    z=(cu+b)/d, H=2hc/d,
    lambda(P)*lambda(Q)=lambda(ab)*lambda(z)*lambda(z+H).

Indeed z and z+H are integers, and multiplying their product by d^2
gives abPQ. On one selected-factor fibre,

    z=z0 mod ell, ell=c*D_orig/d=abc*rv/d^2.

For an origin interval of length X, the transformed interval has length
Y approximately cX/d, and Y/ell approximately X/D_orig. Rounding Y to
an integer changes these statements by at most one ambient integer.
The long-fibre result gives, at the stated joint scale,

    X/D_orig >= exp((2-o(1))*log(X)/sqrt(B)),
    log(ell) >= (2-o(1))*log(X)/sqrt(B),
    log(Y)=(1+o(1))*log(X),

where B=floor((log X)^theta), 5/8<theta<2/3. The second inequality uses
the selected-factor lower floor r,v>=exp((1+o(1))*log(X)/sqrt(B)) and
d<=2T; these are the preceding coverage/long-fibre premises.

The source binary proof uses auxiliary L=(log Y)^(1/A0), A0>=1000,
and windows R<=exp(2L). Hence log(ell) grows at least as
(log X)^(1-theta/2), whereas log(R)<=2(log Y)^.001.
For all sufficiently large X, R<ell and Y/ell tends to infinity.
Equation (2) therefore applies to its unweighted short-window input on
these potential progressions. The remaining masks are not asserted to
occupy a positive fraction of the progression.

## Relation to the inspected source and next obligation

In OpenAI's [ordinary two-point manuscript, September 24, 2026](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf),
Lemma 4.4, equations (4.6)-(4.7), the short-window input is

    sum_v |F_v(alpha)| << YR*L^(-0.8).

Its progression indicator is expanded in additive characters with total
absolute coefficient mass 1, not 1/ell. There is NO contradiction with
(1): the printed estimate has ambient normalization and is much larger
than YR/ell for our growing ell. The source theorem fixes the progression
parameters. This note audits a proposed growing-parameter transfer,
not the correctness of that fixed-parameter theorem.

Replacing the displayed input by the same bound divided by ell cannot
repair the transfer: (2) rules that out at these window lengths. Merely
improving frequency uniformity also cannot help, because |F_v| is already
independent of frequency here.

A viable continuation must use a different input: for example, retain
the signed joint product before taking this absolute value, or average
over windows containing many progression points and reprove the required
estimates with their full length, shift and weight costs. Reconstructing
the factor selectors before averaging is another distinct route, whose
remaining growing modulus and original weights must still be paid.
None of these alternatives is proved here. In particular the paired
common-origin consumer still contains linked Liouville factors and cannot
be replaced by two independent binary averages.

## Evidence and attribution

This is a written integer-counting proof and a scale comparison against
the previously stated long-fibre premises. The source PDF SHA256 is
ccb6f339a7505db7ab158dae4b739164ed8dda32be4012b0310198dd32f5c70a.
No formal-proof build, numerical cancellation evidence, complete source
proof audit or independent lab assessment is claimed.

Brooklyn Rose Ludlow supplied the research direction. OpenAI supplied the
source proof being inspected. Root derived (1)-(2); codec_design_review
derived the sharper binary progression reduction and checked the sparse
window argument. Preserve the earlier long-fibre contributor lineage.
Preparation session: codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a.
