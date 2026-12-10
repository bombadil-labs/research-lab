# Polynomial density cost and local-parity extraction

Written contributor deductions, December 10, 2026; awaiting lab assessment.

The six prime-cylinder approximants in
[PRIME-CYLINDER-MASKS.md](PRIME-CYLINDER-MASKS.md) have a **polynomial total
coefficient mass when each term is charged its actual arithmetic density**.
For the disjoint-root covariance the bound is

    W_B << B^(6 abar-2) (5/2)^(4m) R^(45/2) << B^Gamma,
    Gamma = 6 abar + 41/2 + (2+4 tau) log(5/2).             (1)

The unaveraged row costs another T<=B^.32. This is a different norm from
the unweighted Fourier cost exp(O(B log B)); it does not improve that
Fourier bound. We also remove the selected primes' Liouville parity with
any prescribed inverse-power total error, without increasing the
density-weighted coefficient mass. Four cofactor signs remain. No estimate
for their cancellation, adaptive cuts, or higher-order Chowla is proved.

## Fixed inputs and the retained arithmetic family

Use all definitions and parameter order of the preceding note:

    P0=B^1000, P={p:P0<p<=exp(4B)}, R=B/log P0,
    m=floor((1/2+tau)log R), D=O_A(log B),
    K(S)=R^(1/2) 2^(-|S|) 1_(S regular),
    P_D(S)=sum_(T subset S, |T|<=D) c_T,
    c_T=sum_(U subset T) (-1)^(|T|-|U|) K(U).

The fixed exponent abar is greater than (1-log 2)/2+tau log 2.
All six scalar coefficient weights A are at most B^abar. The degree D
is chosen by the preceding proved replacement theorem for the requested
error; this note does not repeat or assume a new mask approximation.

Fix h and a compatible ordered candidate pair

    a=b+hc, a'=b'+hc', d=lcm(ab,a'b'), u=u0+d z.

The coefficients are positive, squarefree, P0-rough, regular, and less
than exp(4B). Their prime supports have size at most m. The source
coprimalities and 0<h<=T<P0 remain in force. The six integer quotients are

    u/b, (u+h)/a, (cu-b)/(ab),
    u/b', (u+h)/a', (c'u-b')/(a'b').                       (2)

Their integrality follows from the endpoint congruences. All source
coefficient supports, endpoint gates and smooth weights are retained.
Only the six quotient-K factors have been polynomialized.

Write kappa=b'c-bc' and D0=2hcc'. The disjoint-root sector is
kappa not in {0,D0,-D0}. Its exact four-sign product, including the
constant coefficient sign, is

    lambda(aba'b') lambda(cu+b) lambda(cu+b+2hc)
                     lambda(c'u+b') lambda(c'u+b'+2hc'). (3)

In particular, the minus signs in the quotient masks (2) are not the
plus signs in (3). The diagonal cannot satisfy a vanishing discrepancy
premise. Shared-root terms have their separate treatment in
[TERNARY-DECORATION.md](TERNARY-DECORATION.md).

## Exact local factors for the coefficient mass

The specific K gives the sharper Boolean coefficient estimate

    |c_T| <= R^(1/2) sum_(U subset T) 2^(-|U|)
          = R^(1/2) (3/2)^|T|.                           (4)

For six subsets T_1,...,T_6, charge the product coefficient its conditional
probability that every selected divisibility holds on the endpoint class.
Dropping degree restrictions only enlarges this nonnegative sum. By (4),
the conditional total is at most

    R^3 E_z product_(p in P) product_(i=1..6)
                     [1+(3/2) 1_(p|q_i(z))].             (5)

The prime coordinates of Haar z are independent. The six quotients at
ONE prime are not independent. Their joint local geometry is essential.
Put beta=5/2 and let E be the union of the six coefficient-prime supports.

For p outside E, changing from z to u is invertible modulo p. The roots
of the six divisibilities in (2) are 0,-h,b/c,b'/c', with multiplicities
2,2,1,1. The last two roots coincide exactly when p divides kappa.
Neither can equal 0 or -h, since a,b,a',b' are units modulo p. Thus the
local factor in (5) is exactly

    1+[2(beta^2-1)+2(beta-1)]/p = 1+27/(2p), p ∤ kappa;
    1+3(beta^2-1)/p             = 1+63/(4p), p | kappa.  (6)

Here kappa!=0. Its absolute value is at most exp(O(B)), so

    sum_(p>P0, p|kappa) 1/p << B/(P0 log P0) = o(1).      (7)

Consequently these collisions change the product by a bounded factor,
uniformly over the actual records. This argument would fail at kappa=0.

At coefficient primes, the following exhaustive cases suffice:

* If p|d, compatibility allows only the a/a' endpoint type or only the
  b/b' type. Opposite types would imply p|h, impossible because p>h.
  If p divides just one endpoint coefficient, its own triple has two
  nonconstant divisibility tests with distinct roots and one absent test;
  the other triple has one forced-present test and two absent tests.
  The local factor is beta[1+2(beta-1)/p].
* If p divides both coefficients of the same endpoint type, there are
  four nonconstant tests, arranged in two distinct-root pairs, and two
  absent tests. Merging roots between the pairs only increases the
  factor, so it is at most 1+2(beta^2-1)/p.
* If p∤d but p divides c or c', the corresponding root quotient in (2)
  is forced absent. The remaining tests contribute at most 1+12/p.

For example, when p divides b alone, q1 and q3 obey a q3=c q1-1 modulo p,
so their roots are distinct; q2 is absent. On the primed side u=0 modulo p
makes q1' present and q2',q3' absent. Squarefreeness of d ensures that
the two nonconstant slopes remain units after dividing by b. The other
endpoint cases follow in the same way.

There is at most one forced-present test per exceptional prime. Its
occurrence is exactly on the symmetric difference of the prime supports
of ab and a'b'. Let nu be that difference's size; then nu<=4m.
Also |E|<=6m and sum_(p in E)1/p<=6m/P0. Combining these facts with
(6)-(7) and the Mertens prime-product estimate bounds (5) by

    C beta^nu R^3 R^(27/2)
      <= C (5/2)^(4m) R^(33/2).                          (8)

All constants may depend on the fixed source parameters, not on records,
D or X. There is no independence assumption about complete Liouville signs.

## Exact cylinder densities, including repeated prime powers

At each prime selected by a tuple (T_1,...,T_6), its imposed divisibilities
on z are either inconsistent, forced, or determine one residue modulo p.
Discard inconsistent tuples. Let Q_T be the product of primes imposing
a nonconstant residue. CRT gives one class z=r_T modulo Q_T, so the
original origin class and its density are

    u=u0+d r_T+d Q_T v,       rho_T=1/(d Q_T).             (9)

Q_T is squarefree, but it need not be coprime to d. The density is NOT
1/lcm(d,Q_T): a prime already in d can impose a further p-adic condition
on u through a quotient. For example, an endpoint condition p|u together
with a selected test p|(u/p) imposes p^2|u.

There are at most 6D selected primes, hence

    Q_T <= exp(24BD) = exp(O_A(B log B)).                 (10)

The density in (9) is the conditional density 1/Q_T multiplied by 1/d.
It must be paid separately for each original candidate record; no fiber
multiplicity or change of ambient normalization has been suppressed.

## Total mass and the precise remaining signed estimate

Let W_B sum the absolute expanded cylinder coefficients over the original
ordered disjoint candidate pairs and h, multiplied by their densities
rho_T, the six scalar A weights, and the sup norms of the original smooth
weights. Retain the original normalization 1/(T B^2).

The preceding note proved, without quotient gates,

    (1/T) sum_h sum_compatible_pairs 1/d << R^6.

Multiplying this by the six scalar bounds B^(6 abar), (8), and B^-2
proves the first bound in (1). Since R<=B and
m<=(1/2+tau)log R, it also proves the exponent Gamma in (1).
The unaveraged row adds T<=B^.32 exactly as before.

For clarity, a sufficient signed input can now be stated without a hidden
density loss. Normalize each record's ACTUAL smooth origin weight w to
have sup norm at most one, placing its fixed bound in W_B. Let Delta_B(X)
be the maximum, over its compatible cylinders in the disjoint sector, of

    | (rho_T X)^(-1) sum_(u in the actual interval and cylinder)
             w(u) product_(j=1..4) lambda(L_j(u)) |,     (11)

where L_j are the four positive numerator forms in (3). This is a test
only with the original smooth weights, not arbitrary adaptive labels.
The coefficient sign lambda(aba'b') and the Boolean coefficient signs
remain in the exact expansion before taking the triangle inequality.
The polynomialized covariance is bounded in absolute value by

    W_B Delta_B(X).                                      (12)

Thus B^Gamma limsup_X Delta_B(X) -> 0 would suffice for its h-averaged
disjoint covariance, in addition to the already paid mask error. The row
criterion has Gamma+.32. B is fixed during each inner X limit.

This uniform maximum is sufficient, not necessary. Keeping the actual
signed sum over records and cylinders could require less cancellation.
An unsigned finite-prime comparison supplies rho_T, not (11). No bound
of the required kind for (11) has been established here.

## Remove selected local parities at a paid relative error

Let Sigma be the union of the selected sets T_i, so |Sigma|<=6D. This is
only the selected prime set, not the entire prime band P. On a cylinder
write u=U+H v with H=d Q_T. Factor each numerator as

    L_j(U+Hv)=g_j(A_j v+B_j), g_j>0, gcd(A_j,B_j)=1.

The determinants of the four primitive affine forms remain nonzero,
because the original sector is disjoint. For a selected prime p, a
primitive form is either always a unit modulo p or has exactly one root
modulo every p^J. For an origin interval of length X, containing
N_X=X/H+O(1) values of v (a fixed multiple of X only changes constants),

    relative frequency of some v_p(A_j v+B_j)>=J
      <= 4 sum_(p in Sigma) p^(-J) + O(|Sigma|/N_X).      (13)

After taking X to infinity at fixed B, the original X-normalized bad
mass is at most rho_T times 4|Sigma|P0^(-J). Arbitrary bounded multipliers,
including the actual smooth weight, do not increase this absolute error.

Refine v modulo product_(p in Sigma) p^J. Off the bad classes, all selected
prime valuations are less than J and constant on each refined class.
Define the completely multiplicative function lambda_Sigma by setting
its prime values to +1 on Sigma and to -1 elsewhere. The exact sign
product on a good refined class is then

    epsilon_r product_(j=1..4) lambda_Sigma(A_j v+B_j),   (14)

where epsilon_r includes the constant local parities and all lambda(g_j).
Refinement keeps the modulus at exp(O_(A,J)(B log B)). More importantly,
the densities of the subprogressions sum to rho_T, and |epsilon_r|=1.
It therefore does not increase the density-weighted coefficient mass.
Summed over the full expansion, (13) costs at most

    C W_B D P0^(-J) << B^Gamma log B B^(-1000J).          (15)

For any requested A>0, a fixed integer J with 1000J>Gamma+A+1 makes
this O(B^-A). For the row version add .32 in that choice. This removes
the selected local parities with a paid TOTAL error, not just a
recordwise error with an uncharged number of records.

The pinned ordinary two-point manuscript's Lemma 12.1 bounds the change
in squared pretentious distance under these prime modifications by
2 sum_(p in Sigma)1/p <= 12D/P0. Thus finite-prime modification does not
destroy its nonpretentiousness hypothesis. But equation (12.4), Theorem
1.2 and Proposition 18.4 still concern TWO factors. Formula (14) has
four nonproportional forms; local extraction does not merge their roots.
Even without the smooth weights, that theorem supplies no four-factor
bound. The remaining obstacle is the signed cofactor average, not a
missing cylinder density or an uncharged local-parity tail.

## Sources, scope and continuation

All source statements are pinned at OpenAI commit
[3344da59991ed94f9ba711217b29c1d760badfa6](https://github.com/openai/math/tree/3344da59991ed94f9ba711217b29c1d760badfa6).
The joint-Dickman arithmetic/graph definitions and their blob identifiers
are recorded in the preceding mask note. The additional source read is
[*Ordinary two-point correlations of multiplicative functions*, Section
12.1–12.2 and Proposition 18.4](https://github.com/openai/math/blob/3344da59991ed94f9ba711217b29c1d760badfa6/preprints/Ordinary-two-point-correlations-of-multiplicative-functions-September-24-2026/final.pdf).
Its finite-prime stability inequality is used at its stated scope; the
binary theorem is not being promoted to a four-form theorem.

The density accounting and parity extraction are now paid. The next
arithmetic task should retain the signed aggregate over original
coefficient records, including lambda(aba'b'), rather than demand a new
uniform four-form theorem for every cylinder. The exact joint pushforward
preserves that aggregate but its varying four-form coefficient sign also
requires an estimate. No independent-residue law for complete signs,
automatic binary-to-quartic implication, or higher-order cancellation is
claimed. This is a written deduction, not numerical evidence or a
compiled formal proof.

Brooklyn Rose Ludlow supplied the research direction. OpenAI supplied the
source weight architecture and the cited binary statements. Root proposed
the density-weighted approach, total-cost criterion and assembled proof;
`recent_methods` derived and checked the sharper local factors and mass;
`binary_transfer_audit` derived the valuation refinement and checked its
source scope. These are preparation contributors in source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, not independent lab reviewers.
