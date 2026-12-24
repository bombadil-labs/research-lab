# The information cost of enlarging a prime band

**Question.** Can bounded-independence residue comparisons move a
dilation/entropy argument to polynomial-size primes, where existing local
uniformity estimates have a more useful interval-length range?

**Result.** A direct replacement of the full conditional residue law cannot
do this. The discarded relative-entropy term is at least
`log M_B - log X`, where `M_B` is the product of the band primes. For a
polynomial-size prime band this is of order the prime size. The calculation
below identifies an exact missing cost, not a lower bound for a Liouville
correlation or an impossibility theorem for other dilation arguments.

## Exact finite calculation

Let `N` have any probability law supported on `{1,...,floor(X)}`, with
`X>=2`. Let `B` be a finite set of distinct primes, put

    M_B = product_{p in B} p,
    Y_B = (N mod p)_{p in B},

and let `U_B` be the product of the uniform residue laws. All entropies use
natural logarithms. Write `H` for Shannon entropy and `D` for relative
entropy. Let `W=W(N)` be any deterministic finite word and `Z=Z(N)` any
previously exposed data, including residues at earlier primes.

Compare the actual joint law `P_act` with the reference

    Q = Law(W,Z) tensor U_B.

Every residue vector has `U_B`-mass `1/M_B`. Expanding the finite definition
of relative entropy therefore gives

    D(P_act || Q) = log M_B - H(Y_B | W,Z)
              >= log M_B - H(N)
              >= log M_B - log X.                       (1)

The lower bound can be negative for small bands; then it adds nothing to
nonnegativity. The exact chain-rule form is

    D(P_act || Q) = I(W;Y_B | Z)
                + E_Z D(Law(Y_B | Z) || U_B).            (2)

In particular, a small conditional mutual information is insufficient:
the second term in (2) has the same lower bound `log M_B-log X`.

When `M_B>X`, the residue vector determines `N`: two possible integers with
the same vector differ by a multiple of `M_B`, but their difference has
magnitude less than `M_B`. Consequently

    H(Y_B)=H(N),      I(W;Y_B)=H(W).                     (3)

If `Z` already determines `N`, then `I(W;Y_B|Z)=0`, while the second term
of (2) is exactly `log M_B`. The zero conditional information expresses
absence of remaining randomness; it does not certify independent residues.

There is also a concrete event witnessing the discrepancy. Let `S_B` be
the image of the support of `N` in the residue space. Then

    Pr(Y_B in S_B)=1,      U_B(S_B)<=floor(X)/M_B.        (4)

For example, with uniform `N in {1,...,10}` and `B={3,5}`, the ten residue
vectors are distinct: `U_B(S_B)=2/3` and
`D(Law(Y_B)||U_B)=log(3/2)`. Taking `Z=N` makes the two terms in (2)
equal to zero and `log 15`. These are exact finite checks of the definitions,
not numerical evidence for Chowla.

## Consequences at polynomial prime size

Take `B={p:P<p<=2P}` with `P=X^rho`, fixed `rho>0`. The prime number
theorem gives

    log M_B = (1+o(1))P,       #B = (1+o(1))P/log P.

The lower bound in (1) is `(1+o(1))P`. Even an otherwise valid independent-coordinate
Hoeffding bound at a fixed deviation, with exponent of order `#B`, does
not yield a saving through this full-law entropy comparison: its exponent
is smaller than this cost by a factor of order `log P`.

To see the budget explicitly, for any event E, putting `a=P_act(E)` and
`q=Q(E)` with `0<q<1`, the binary log-sum inequality gives

    a*log(1/q) <= D(P_act||Q)+log 2.                     (5)

Indeed binary relative entropy is at least `a*log(1/q)-log 2`.
This does not say that every event has a large discrepancy, or that every
reference tail is too weak. It says that replacing the cost in (5) by the
first term of (2) alone is invalid.

Low-order marginal accuracy is compatible with this obstruction. For an
integer origin uniform on T consecutive integers, the residue law at a
subset of primes with product d has total-variation distance at most d/T
from uniform. This follows by counting each residue either floor(T/d) or
ceil(T/d) times. Thus any fixed k with `(2P)^k=o(T)` permits accurate
k-coordinate marginals, even though (1) still prevents a small full-law
divergence. Conditioning on W or previous residues need not preserve those
marginal estimates. We assert this marginal bound for the stated uniform
interval law, not as an unproved conditional bound for a harmonic origin.

## Relation to the candidate sources

[Pouly, hexagon:2611.01199v1, Proposition 6.1 proof, pp.17-19](https://hexagonmath.org/pdf/2611.01199v1)
uses logarithmic averages, very short local U4 norms, and prime bands bounded
by powers of log X. Its residue comparison includes `exp(O(P))*X^(-eta)`.
We inspected this step, not the complete model construction or cited entropy
lemmas. Equations (1)-(4) explain why merely increasing P and retaining only
the mutual-information term cannot repair that comparison. They do not
contradict the source in its stated range.

The [pinned ordinary two-point manuscript, Lemma 3.1](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026)
instead compares specified bounded-depth circuit events using corrected
low-order marginals. That is not a relative-entropy or arbitrary conditional-law
theorem. Its prime-size/interval-size hypothesis also excludes direct use at
`P=X^rho` on an interval of length comparable to X. No failure of that lemma
is asserted, and no complexity certificate for our adaptive event is supplied.

## What remains useful to try

A replacement must control the actual signed test without demanding a uniform
full residue vector. Possible inputs include a proved restricted-test comparison
that survives the required exposure, or a genuinely weaker information cost
with a corresponding concentration theorem. Neither is established here.
For finite collections of deterministic data from N, the global bound
`sum I(W_m;Y_m|Y_<m)<=H(N)` does not remove the second term of (2).
It follows by bounding each term by `H(Y_m|Y_<m)` and applying
the entropy chain rule, so it remains true even when the conditional laws
have become point masses.

Any successful replacement still has to address ordinary rather than harmonic
averaging and the actual growing, weighted, gated four-form family in
[Qmu](QUARTIC-MOBIUS-REDUCTION.md). Qmu, Qsmooth, LIT and Chowla remain unproved.

## Provenance and requested check

This is a classical finite-entropy calculation applied to a proposed transfer;
no novelty is claimed for entropy identities, CRT or the prime number theorem.
Source authors retain attribution for their separate arguments.

External source session: `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`.
Root proposed the band-enlargement test and derived the support and entropy
calculation. Preparation agent `/root/moving_prime_band` independently checked
the conditional-law decomposition, source step and bounded-independence scope.
Preparation agent `/root/coefficient_family_audit` checked the finite entropy,
CRT and concentration-budget argument. Both read the completed note and README;
their preparation QA passed. These are contribution-preparation roles, not
independent lab reviewers.

Requested lab check: verify (1)-(5), the distinction between full-law entropy
and restricted-test comparison, and the scope of the polynomial-band conclusion.
This is a written negative transfer result; no compiled formal proof, new
Liouville cancellation estimate or independent lab assessment is claimed.
