# Exact obstructions for a four-prime tiling family

**A genuine high-threshold gap:** [an explicit balanced partition](HIGH-THRESHOLD-HOLES.md)
at `(d1,d2,d3)=(10865,1505,77785)` omits all four difference shells
`(3,2,4,d)`, `d=1,2,3,4`. All four families have exactly equal color blocks;
the argument includes every within-family and cross-family pair. These are
actual missing premises of the central certificate, so its existing spatial
zero proof cannot simply be extended to this case. This supplies no
positive-definite weak complement and does not settle the remaining threshold
case. Run `python tiling_high_threshold_holes.py` for exact count and residue
checks; the written proof handles the unenumerated set and all pair types.

**Low-threshold region:** [a new 175-shell certificate](LOW-THRESHOLD-REGION.md)
forces order-N Fourier vanishing for every equal partition at the fixed
primes when `1928 <= d1 <= 68919` and `1 <= d3 <= 3697`, with any
admissible d2. This closes the previously uncovered `(10865,1505,47)`.
Its four missing central-certificate shells can genuinely be absent;
the new certificate succeeds using other forced differences. All source
bounds and equal-block divisibilities remain required. No T1 assumption
is needed, and general weak tiling remains open. Run
`python tiling_boundary_check.py` using only the standard library.

**Expanded coverage:** [the symbolic region proof](COVERAGE-REGIONS.md)
extends the alternate, central and thin results at `(41,43,47,53)` using
their unchanged exact certificates. Boundary edge counts give larger
threshold ranges; a zero-color projection argument removes the old thin
component-divisibility restriction and covers the new admissible example
`(21,19,7593)`. Every equal partition in the stated admissible regions has
order-N Fourier vanishing for normalized nonnegative positive-definite
weak complements, without T1. The note gives exact remaining coverage
strips. No new LP or threshold grid was used; general weak tiling remains open.

**Thin thresholds:** [a two-branch exact obstruction](THIN-THRESHOLDS.md)
now excludes every equal partition at `(21,1,62369)` and primes
`(41,43,47,53)`. A fourth-coordinate neighborhood argument supplies an
exhaustive support disjunction; 125 unconditional spatial zeros and two
rational dual certificates force every order-N Fourier value to vanish.
No (T1) assumption is needed. Run `python tiling_thin_family_check.py`.
The earlier [single-trigger support constraint](SUPPORT-DISJUNCTION.md)
remains valid; the new proof excludes the entire specified family.
General positive-definite weak tiling remains open.

**Central thresholds:** [a 123-shell central-threshold obstruction](CENTRAL-THRESHOLDS.md)
excludes every equal partition throughout the admissible region
`2209 <= d1 <= 68919`, `1681 <= d2 <= 67240`, `1849 <= d3 <= 77658`
at the fixed primes `(41,43,47,53)`, including `(51906,34443,40185)`.
All source bounds and equal-block divisibility conditions remain required.
The proof uses 87 positive-exponent and 36 cross-family spatial zeros;
the earlier large-valuation clique is unnecessary. An exact rational dual
forces every order-N Fourier value to zero without a T1 assumption.
Run `python tiling_central_check.py`; only the standard library is needed.

**Alternate thresholds:** [a smaller 75-shell obstruction](ALTERNATE-THRESHOLDS.md)
also excludes every equal partition at the alternate thresholds `(1,2021,705)`
and throughout a stated wider threshold region at the fixed primes.
The four absent shells genuinely remain absent; a different exact rational
dual forces the order-N Fourier value to zero. Verify with
`python tiling_alternate_check.py`, using only the standard library.

**Canonical family:** [the symbolic parameter obstruction](PARAMETER-FAMILY.md)
excludes every equal partition for every prime quadruple in the source's
canonical threshold recipe. Uniform geometry and a three-coordinate
polynomial certificate force the order-N Fourier value to zero.
[Different admissible thresholds](PARAMETER-GEOMETRY.md) can escape the
required difference-shell pattern; no positive-definite complement or
general weak-tiling theorem follows from that escape.

The earlier [fixed-parameter family obstruction](FAMILY-OBSTRUCTION.md),
including its balanced alternative, remains available. Verify the new
universal polynomial certificate with `python tiling_parameter_check.py`;
no solver or third-party package is required.

**Earlier construction:** [a balanced repartitioning](REPARTITIONED-CANDIDATE.md)
escapes this particular full-difference-coverage obstruction. A clique
argument forces 207 shells for all partitions, while a new exact coloring
leaves two other shells empty. A separate 39-shell complement search still
has an exact zero bound. The family certificate above now supplies the
stronger exclusion; the construction and its checks remain available.

## Original fixed-candidate certificate

The original calculation below excludes a specified four-prime set tile as a source of a
normalized nonnegative positive-definite weak complement satisfying (T1)
and violating (T2). It gives an exact finite certificate and a short
Fourier argument. By itself, that calculation does not exclude every
partition in the source construction. Neither it nor the later family
result solves the general weak-tiling question or proves the ordinary
Coven–Meyerowitz conjecture.

The mathematical input is the construction of Kiss, Łaba, Marshall and
Somlai, [arXiv:2507.11672v2, Theorem 10.1](https://arxiv.org/html/2507.11672v2#S10).
Our deterministic equal lexicographic partitions and translation are
specified in [CONSTRUCTION.md](CONSTRUCTION.md). Set

    (p1,p2,p3,p4) = (41,43,47,53), N = 4,391,633,
    M = N^4 = 371,966,783,560,766,159,715,942,721,
    |A| = N^3 = 84,698,968,142,548,833,137.

The construction includes a direct unique-tiling certificate A+B=Z_M.
No enumeration of A or Z_M is used. A is encoded by 565 disjoint cyclic
boxes. Exact Ramanujan traces give all 625 Fourier order classes:
439 zero classes and 186 nonzero classes.

## Target and prior art

Use unnormalized convolution and Fourier transform on Z_M. The target is
f>=0, f(0)=1, fhat>=0 and 1_A*f=1, with (T1) but not (T2).
[Kiss–Marshall–Matolcsi–Somlai, arXiv:2611.13593v1, Section 7](https://arxiv.org/html/2611.13593v1#S7)
leaves this positive-definite set-complement question open; its explicit
nonnegative weak complements are not positive definite.
[Kiss–Londner–Matolcsi–Somlai, arXiv:2411.03854v3](https://arxiv.org/html/2411.03854v3)
already uses unit averaging, Fourier order classes and linear programming.
Those methods are prior art, not inventions of this packet.

For this A, the required (T1) signature of f is {p1,p2,p3,p4}.
Every nonempty proper squarefree order dividing N is a nonzero Fourier
order of A. Thus convolution forces fhat to vanish there. Only order N
can violate (T2); A vanishes at that order. The proof below forces fhat
to vanish at N too, without requiring (T1).

## The obstruction

First average f over multiplication by units modulo M, obtaining fbar.
This preserves nonnegativity, normalization and positive definiteness.
It also preserves 1_A*fbar=1: the integer mask A has whole cyclotomic
order classes of zeros, so each Fourier value forced to zero remains zero
under this averaging. Denote the constant Fourier value of fbar at order
q by F_q. Its mass is F_1=M/|A|=N.

At a point a in A, the equation

    1 = (1_A*fbar)(a) = fbar(0) + sum_(a' in A, a' != a) fbar(a-a')

forces every summand after fbar(0)=1 to vanish. Therefore fbar vanishes
on each gcd shell containing a nonzero difference from A-A.

Write a shell as beta=(beta1,...,beta4), where gcd(x,M)=product p_i^beta_i
and 0<=beta_i<=4. The origin is beta=(4,4,4,4). Let

    T(q) = sum_(characters of exact order q) |Ahat(character)|^2.

The unit-averaged number of representations x=a-a' at this shell is

    h_beta = (1/M) sum_(q|M) T(q) c_q(d)/phi(q),
    d = product p_i^beta_i.

This follows by Fourier inversion of the autocorrelation of 1_A and
unit averaging. If q=product p_i^alpha_i, each local factor of
c_q(d)/phi(q) is 1 for alpha_i<=beta_i, -1/(p_i-1) for
alpha_i=beta_i+1, and 0 otherwise. Every computation is rational and exact.

The supplied certificate checks h_beta>0 on all **255** nonorigin shells
with beta_i>=1 for every i. Consequently fbar vanishes on every nonzero
element of H=N Z_M, and

    sum_(x in H) fbar(x) = 1.

Character orthogonality for this subgroup gives

    sum_(x in H) fbar(x) = (1/N) sum_(q|N) phi(q) F_q
                        = (1/N) [N + phi(N) F_N].

The second equality uses the fourteen proper nonempty squarefree orders,
where Ahat is nonzero and hence F_q=0. It follows that F_N=0. Finally,
each original Fourier value fhat at order N is nonnegative, and their
average F_N is zero. They therefore all vanish. This proves the claimed
fixed-candidate exclusion for arbitrary positive-definite complements,
not merely those initially invariant under units.

More generally, the same elementary obstruction applies when these
squarefree Fourier constraints and this difference-shell coverage hold.
We have verified the coverage only for the specified instance. A future
candidate must escape at least one of these conditions; another numerical
optimization of this unchanged instance cannot produce a witness.

## Reproduce and inspect

From this directory, with ordinary Python (without `-O`), run:

```text
python tiling_obstruction_check.py
```

This standard-library checker verifies the frozen signature's SHA256,
schema, total mass, Parseval identity, all required shell inequalities,
and the equivalent expanded indicator identity on all 625 shells. It
also checks 75 prime-local formulas, a directly enumerated small set,
and rejection of three deliberately corrupted inputs. The saved result
is [tiling-obstruction-result.json](tiling-obstruction-result.json).
The obstruction calculation took about 0.10 seconds on the preparation
host; this is a local measurement, not an asymptotic performance claim.

The upstream signature can be regenerated with `tiling_symbolic_trace.py`.
It includes 24,300 interval controls, 83 lexicographic-slice controls,
240 local Ramanujan controls, 25 small two-prime traces, disjointness and
Parseval checks. Its frozen run took 4.67 seconds with CPython 3.14.2.
The receipt records the source hash and 13,158,562 nonzero tensor terms.
For regeneration, copy this directory to scratch first: generated receipts
contain runtime metadata, so compare `signature`, `boxes`, `families`,
`controls`, `cost`, `primes`, `N`, `M`, `volume`, `parseval_verified` and
`zero_count` rather than byte identity. Preserve
the supplied frozen receipt, whose exact bytes the obstruction checker pins.

`tiling_symbolic_qa.py` additionally needs NumPy; it was run with Python
3.11.15 and NumPy 1.26.4. It checks wrapped small-box traces, lexicographic
boundaries, 1,104 rank memberships across all 184 equal blocks, and a
separate residue-histogram witness before importing the implementation.
Its saved receipt is included. Actual-packet regeneration in a scratch
directory also passed with Python 3.11.15 and NumPy 2.4.6, with identical
deterministic trace fields. A separate direct common-denominator inversion
passed for all 625 difference-shell averages, without importing the checker
or using its tensor contraction. The minimum of the 255 required positive
averages is exactly 170179971911600171/46.
No Lean proof or independent lab review is claimed.

## A qualification of an auxiliary source assertion

For these permitted equal lexicographic partitions, the complete signature
has 27 nonzero full-support orders with exactly one exponent equal to one.
For example, alpha=(2,2,2,1) gives

    q = 363,895,102,013,
    T(q) = 54,079,251,675,955,988,561,157,886 > 0.

The independent histogram calculation in `tiling_symbolic_qa.py` gives
the same value. This qualifies the stronger informal zero assertion in
the source's Section 10.2 for arbitrary equal partitions. The main
Theorem 10.1 and the tiling construction remain intact. We use the actual
certified signature throughout, not that extra assertion.

## Method selection and attribution

OpenAI's [November 24 LP release](https://github.com/openai/math/blob/main/preprints/Strongly-polynomial-linear-programming-November-24-2026/README.md)
motivated looking for explicit rational primal/dual certificates. We did
not implement its algorithm or audit its complete proof. A conventional
SciPy/HiGHS experiment proposed a zero optimum; separate exact rational
primal/dual verification agreed. That local numerical investigation is
not needed for this packet's simpler structural certificate.

Brooklyn supplied the research agenda. The cited authors retain credit
for their construction and earlier methods. Root specified the symbolic
trace approach and difference-support argument; preparation contributor
`codec_engine` implemented the trace and obstruction checks;
`codec_design_review` recovered the exact source instance and supplied
separate derivations and implementation checks. These contributors belong
to source session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a` and are not
independent lab reviewers. This is an external contribution for review,
not an admitted or lab-assessed research result.
