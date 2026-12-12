# A symbolic obstruction for every canonical source parameter choice

For every prime quadruple in Kiss–Laba–Marshall–Somlai's Theorem10.1,
using its canonical thresholds and any equal partitions, every normalized
nonnegative positive-definite weak complement has zero Fourier values at
order N=p1*p2*p3*p4. Consequently none supplies the requested T1/not-T2
witness. This extends the earlier fixed-parameter certificate.

The [uniform geometric proof](PARAMETER-GEOMETRY.md) establishes the
required239 difference shells throughout that parameter range. The
projection and polynomial certificate below then force the target to zero.
The same geometric note constructs admissible different thresholds for
which four required shells are genuinely absent; that is a limit of this
obstruction, not a positive-definite complement or a counterexample to T2.
The general weak-tiling and Coven–Meyerowitz questions remain open here.

Source construction: Kiss, Laba, Marshall and Somlai,
[arXiv:2507.11672v2, Theorem10.1](https://arxiv.org/html/2507.11672v2#S10).
The primary statement, equations10.1–10.5 and array-coordinate conventions
were inspected. [CONSTRUCTION.md](CONSTRUCTION.md) specifies the original
fixed instance; [FAMILY-OBSTRUCTION.md](FAMILY-OBSTRUCTION.md) defines the
normalized Fourier problem and earlier geometric argument. Unit averaging
and Fourier/LP methods retain their prior-art attribution in the README.

## Result

The proposed125-shell projection is correct, including its59 required
zeros, mass, origin value and target scaling. Its target is identically
zero under the projected constraints for any real p,q,r>=3 satisfying

    F(p,q,r)=p^2(p-1)(q-1)[q(2r-1)-r^2]+q^2(r-1)>=0.       (1)

In particular this holds for odd primes q<r<2q, with no further
restriction on p beyond p>=3. Thus the obstruction is not special to
(41,43,47). Applying it to a set-construction family still requires
the corresponding geometric proof of the same forced-zero pattern;
the algebra does not supply those geometric hypotheses.

The exact static certificate is
`tiling-parameter-certificate.json`. It contains13 dual
numerator polynomials and all66 free-column slack polynomials over a
single positive denominator. Its identities and sign argument can be
verified without importing the numerical proposal or running an LP.
Reproduce the exact polynomial checks with `python tiling_parameter_check.py`
from this directory, without `-O`. Only the Python standard library is used.

## 1. Exact four-to-three projection

Let the four primes be p,q,r,t, N=pqrt. For shell exponents
beta in {0,1,2,3,4}^4 use the existing normalized nonnegative masses y,
with sum y=1 and y4444=1/N. The normalized Fourier values are

    g_alpha=sum_beta R(alpha,beta)y_beta>=0,
    R(alpha,beta)=product_i rho_(p_i)(alpha_i,beta_i),
    rho_p(a,b)=1 if a<=b; -1/(p-1) if a=b+1; 0 otherwise.

Every nonempty proper squarefree order alpha in {0,1}^4 has g_alpha=0.
Assume the same207 positive-exponent forced zeros and32 additional
two-zero-coordinate forced zeros as in the public family obstruction.

For beta=(b1,b2,b3), define

    z_beta=t sum_(d=1..4) y_(b1,b2,b3,d).                  (2)

Since

    1+(t-1)rho_t(1,d)=t 1_(d>=1),

the three-coordinate transform of z is EXACTLY

    G_alpha=g_(alpha,0)+(t-1)g_(alpha,1).                 (3)

Thus z>=0 and every G_alpha>=0. Its total mass is
G000=g0000+(t-1)g0001=1. Every nonempty proper squarefree three-order
alpha gives two nonempty proper squarefree four-orders in (3), so all
six such G_alpha vanish. For the target,

    G111=(t-1)g1111,                                      (4)

because g1110=0.

The207 constraints force y444d=0 for d=1,2,3. Hence

    z444=t y4444=1/(pqr).                                 (5)

Among the64 positive-exponent triples, all except origin444 and the
twelve holes

    H={(a,b,3): a=1,2,3; b=1,2,3,4}

are forced zero:51 shells. The32 additional four-coordinate zeros
project to exactly these eight triples:

    (0,0,b),(b,0,0), b=1,2,3; (0,b,0), b=1,2.

Together there are59 forced-zero shells and66 free shells. The fourth
prime has disappeared from the abstract projected constraints; it
remains relevant to source geometry and the factor in (4).

## 2. Polynomial form of the dual certificate

Put P=pqr and x_beta=P z_beta. Then x>=0, sum x=P, x444=1,
and write F_alpha=sum_beta R(alpha,beta)x_beta=P G_alpha.
The six proper squarefree values vanish and all125 F_alpha are
nonnegative. Use the common denominator

    D=p^2 r^2(p-1)^3(q-1)^2(r-1)^2>0.                    (6)

The static certificate stores integer-coefficient polynomials
Lambda_alpha for the eight Fourier indices

    001,014,104,212,301,312,401,410,

and five equality numerators Z_mass,Z_origin,Z010,Z100,Z101.
Every omitted equality or inequality coefficient is zero. It stores
S_beta for each of the66 free shells, satisfying the exact rational-
function column identities

    S_beta=Z_mass+Z_origin 1_(beta=444)
           +Z010 R(010,beta)+Z100 R(100,beta)+Z101 R(101,beta)
           -sum_alpha Lambda_alpha R(alpha,beta)
           -D R(111,beta).                               (7)

Although expressed using rational local rho values, every stored S_beta
is a polynomial. The affine right side also satisfies the polynomial
identity

    P Z_mass+Z_origin=0.                                 (8)

The certificate encoding for a polynomial is a list
`[[[i,j,k],c],...]`, meaning sum c*p^i*q^j*r^k with integer c.
Empty lists are the zero polynomial. Thus (6)-(8), all indices, and
all finite sign tests are unambiguous and reproducible.

For scale checks, six of the rational Fourier coefficients Lambda/D
have particularly short expressions:

    lambda014=r/[(p-1)(r-1)],
    lambda212=q/[p(p-1)(q-1)(r-1)],
    lambda301=p/[(p-1)^2(q-1)(r-1)],
    lambda312=(pq-p-q)/[(p-1)^2(q-1)(r-1)],
    lambda401=p/[(p-1)(q-1)(r-1)],
    lambda410=p/[(p-1)(r-1)].                             (9)

The remaining polynomials are supplied exactly in the static file,
rather than rounded decimal coefficients. The001 inequality is
redundant with a proper squarefree equality but keeping it makes the
existing sparse reconstruction directly reviewable; it is harmless.

## 3. Exact sign proof, not parameter sampling

Make the formal substitution p=3+u,q=3+v,r=3+w. For every one of
the eight Lambda numerators, all coefficients of the resulting
polynomial are nonnegative. The same is true for25 nonzero slack
numerators. Another29 slack polynomials vanish identically.

The remaining twelve slacks occur exactly at

    beta=(0,b,c), b=1,2,3,4; c=1,2,3.

Each is divisible EXACTLY by F from (1), and its quotient, after the
same substitution, has nonnegative coefficients. These are finite
integer polynomial facts, verified by expansion, exact division,
and coefficient sign checks. They prove, for ALL real p,q,r>=3 with
F>=0,

    Lambda_alpha>=0, S_beta>=0 on every free shell.       (10)

For canonical source primes q<r<2q, both are odd, so 2q-r is a
positive integer. Therefore

    q(2r-1)-r^2=r(2q-r)-q>=r-q>0,

and F>0. This is a written parameter-range proof. No list of prime
examples or floating-point sign check is being used to establish it.
The statement is not asserted for arbitrary real q<r<2q arbitrarily
close to r=2q; the integer gap, or the explicit condition F>=0, is
part of the scope.

Multiply (7) by x_beta and sum over free shells. Forced shells have
zero mass, the proper Fourier equalities vanish, and (8) gives

    D F111+sum_alpha Lambda_alpha F_alpha
                       +sum_free S_beta x_beta=0.       (11)

All terms are nonnegative. Thus F111=G111=0, and (4) gives g1111=0.
This vanishing needs no T1 or strict pure-prime-power margin. Its
application to the sole possible T2 violation uses the separate
source-construction signature argument already in the public packet.

## 4. Feasibility, reconstruction and independent-review boundary

The projected zero bound is attained for every p,q,r>1 by

    z_beta=product_i [(p_i-1)/p_i if beta_i=0,
                     1/p_i if beta_i=4],

on {0,4}^3, and zero elsewhere. Its mass is1 and origin is1/P.
Each local transform is1 at order exponent0, zero at exponent1,
and1/p_i at exponents2,3,4. Thus all Fourier values are nonnegative,
all required proper orders vanish, all59 spatial zeros hold, and
G111=0. The obstruction excludes a positive target, not feasibility.

Root ran one125-shell numerical solve at the already frozen
(41,43,47); derivative_audit reconstructed and checked its exact rational
certificate. This
note's symbolic reconstruction reuses ONLY its sparse support and
active-column pattern, solving13 variables over Q(p,q,r). All29
selected tight columns and the affine identity hold identically;
there are no leftover nonzero active-equation residuals. Every one
of the66 free-column identities and all signs are then checked
symbolically. No additional LP or parameter grid was run.

The local numerical proposal and rational-function reconstruction are
retained as discovery records. The supplied static certificate and checker
need neither those records nor a solver. Root implemented a separate
integer-polynomial-dictionary verifier; it checks all66 column identities,
the affine cancellation, the eight multiplier signs, all slack signs and
three deliberately corrupted certificates. The twelve exceptional slacks
are explicitly F*p*r*(r-1) for third exponent1 or2, and F*p*r^2 for
third exponent3. No polynomial factorization package is needed to check them.

The supplied certificate therefore establishes the obstruction whenever
the59 projected zeros hold. PARAMETER-GEOMETRY.md proves those premises
for every canonical source prime choice and every equal partition. It also
shows why arbitrary admissible thresholds cannot be included without a
new geometric argument. No formal proof-assistant build, literature-priority
claim or independent lab assessment is asserted.

## Attribution and requested review

Brooklyn Rose Ludlow supplied the research agenda. Kiss–Laba–Marshall–Somlai
retain source-construction credit. Preparation session
codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a: root supplied the projection,
uniform clique argument, one numerical support search, separate polynomial
verifier and integration; codec_design_review independently checked the
projection and derived the parameter-symbolic dual and sign proof;
continuation proved uniform edge coverage and the alternate-threshold
construction; derivative_audit reconstructed the fixed rational dual and
checked the geometry and assembled artifacts. These collaborators are
preparation contributors, not independent lab reviewers.

Please assess the four-to-three projection, common-denominator identities,
parameter sign range, uniform geometry and the stated scope limit. The
written proofs and finite integer-polynomial checks are distinct from any
future independent lab validation.
