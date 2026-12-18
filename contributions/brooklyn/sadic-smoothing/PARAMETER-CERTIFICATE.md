# Smaller explicit macro and schedule parameters

This is an exact scalar certificate for the replacement of one parameter
choice in a pinned, unrefereed S-adic spectral candidate. It is paired with
the written Gaussian-scale argument in [SMOOTHING-BOUND.md](SMOOTHING-BOUND.md).
The analytic deduction and the finite arithmetic checks support different
parts of the claim.

## Definitions and witness

Let x<y<z be the three real roots of t^3-5t^2+6t-1, with
x in (0.198062,0.198063), y in (1.554958,1.554959), z in (3,4).
All logarithms below are natural. Define
```text
alpha = -2 log(x)                 beta = 2 log(y)
gamma = 6 log(1-x) - 2 log(x)     phi = 2 log(y) - 6 log(y-1)
```
For the source's two elementary substitutions d,e, the macro words are
f=d^p e^q and g=d^r e^s. This notation refers to composition of rules, not
an expanded symbolic word. Choose
```text
p = 500179713286      q = 100000000308
r = 100000000008      s = 169192508609
k = 100000000000000000000000000000000 = 10^32
```
Their lengths in elementary rules are 600179713594 and 269192508617.
Set A=p*alpha-q*gamma, b=p*beta-q*phi,
F=s*phi-r*beta and c=s*gamma-r*alpha. Exact interval checks give:

| Quantity | Readable approximate value | Certified condition |
| --- | ---: | --- |
| A=Lambda_f | 1.4283556253518e12 | 10^11 < A < 10^13 |
| F=Lambda_g | 6.5887672391994e11 | 10^11 < F < 10^13 |
| b | 0.098674131527 | 0.05 < b < 0.1 |
| c | 0.057528149506 | 0.05 < c < 0.1 |
| A/b | 1.4475482107187e13 | A/b >= 8e12 |
| F/c | 1.1453118683431e13 | F/c >= 8e12 |

The readable decimals do not enter the certificate. Full outward rational
enclosures are in [expected.json](expected.json).

## Floors and slack

Use exactly the source's definitions:
```text
Q0 = A*F/(b*c)
ell = floor(k*(A - .001/Q0)/c)
L = ell/k
num = floor(k*(F*L - .001)/b)
Q = num/k
epsilon_x = A-c*L
epsilon_y = F*L-b*Q
```
Here .001 is the exact rational 1/1000. The floors are unambiguous:
```text
ell = 2482881228824233453107520212542467227066780970
num = 16578941457349158049189586936793249602732986372328214536785
```
Certified inequalities:
```text
L > 1, Q > 100
.99 < Q/Q0 < 1.01
.0009 < epsilon_x*Q < .0011
.0009 < epsilon_y < .0011
```
Q is approximately 1.6578941457349e26. The first slack product is approximately
.001000058410 and the second is within 1e-12 above .001. Neither is zero.

The original source uses macro lengths about 10^34 and k=10^200. These
replacement macro lengths are below 10^12 and k=10^32. This is a comparison
of explicit descriptions, not a practical simulation or complexity speedup:
even the first f^k segment has about 6e43 elementary rules.

## Dependent quantitative conditions

The source's Appendix A smoothing bound is replaced by the accompanying
K<250 argument, including its required log(5) shift of the entropy grid.
The two ratios above exceed the sufficient threshold 7,864,320,000,000.
They also imply A>8b and F>8c, used for disjoint selected blocks.

For the source schedule, with T_j=k*floor(Q^j) and the same prefix-copy
construction, the peak exponents have leading terms
```text
-log X_j = epsilon_x*Q/(Q-1) * k*Q^j + O(1+j^(3/2))
-log Y_j = epsilon_y/(Q-1)   * k*Q^j + O(1+j^(3/2)).
```
The fixed words and k only change the finite implicit constants. The checker
establishes the strict leading-coefficient margins
```text
2*epsilon_x*Q^2/(Q-1) < .004
2*epsilon_y*Q/(Q-1)   < .004.
```
For sufficiently large j these give 0<-log X_j,-log Y_j<t/2 throughout
the same frequency range .004*k*Q^(j-1)<=t<.004*k*Q^j.
It also checks
```text
b/10 > .005, c*L/10 > .005
A/2 > .005, F*L/2 > .005.
```
Together with t<.005*T_j eventually, the first line makes room for the
chosen blocks in the final tenth of both runs. The second makes the
cross-coordinate error exponentially small after multiplication by exp(t).

As in the source's schedule argument, the O(j^(3/2)) prefix-copy errors are
dominated by the positive geometric drift. Summability and eventual
exponential decay at cut zero therefore follow at the level of this scalar
schedule. No explicit onset index is claimed; the enormous finite constants
and low stages are not asserted to be numerically accessible.

## What is still conditional

The parameter-dependent estimates in the schedule and smoothing arguments
have been addressed. This does not independently validate the source's
algebraic-separation, address-law, recognizability, eigenvalue, coding-radius,
conditional-measure or global spectral arguments. The derivation uses their
stated hypotheses; those structural results need a separate exact-source
audit before promoting a complete spectral counterexample with these numbers.

In particular, no claim is made to settle the equal-run spectral question,
establish optimal or small practical parameters, prove Chowla, or connect
the infinite dynamical spectrum to an audible finite audio spectrum.

## Reproduction, controls and stopping condition

Run from the repository root:
```sh
python contributions/brooklyn/sadic-smoothing/verify.py
```
Only Python's standard library is used. The script imports the supplied
source's fixed-point interval implementation without calling its main routine.
The intervals have denominator 10^500; each arithmetic operation rounds
outwards. Root brackets, Vieta identities, the logarithm remainder and
logarithm controls are checked. No substitution words are expanded.

A bounded search inspects 309 f-candidates and 9 g-candidates beginning at
q=r=10^11. This is witness construction, not an optimality search. A second
validation path within the same script checks the chosen scalars and floors
without that search, then rejects p+1, s+1, ell+1 and num+1 corruptions.
This shares the same interval implementation and author; it is not an
independent implementation or independent review. Default execution compares
the whole computed object with committed expected.json. --write regenerates
that file and is reserved for an intentional author update.

The first local run stopped on an accidental Python integer-to-float
division in a margin comparison. Replacing that comparison by exact integer
cross-multiplication removed the issue; no floating result entered the
successful certificate.

Stop this parameter search here. The next useful assessment is the independent
analytic and scalar audit requested in README, especially the shifted Gaussian
scale and dependency conditions. Further tuning without that assessment would
not address the main uncertainty.
