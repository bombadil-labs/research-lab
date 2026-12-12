# A thin-threshold obstruction using a support disjunction

Written proof and exact rational certificates, December 11, 2026.

Fix primes `(41,43,47,53)` and thresholds `(d1,d2,d3)=(21,1,62369)`.
For every equal partition in the source fiber construction, every
normalized nonnegative positive-definite weak complement has all Fourier
values of order `N=41*43*47*53` equal to zero. No (T1) hypothesis is needed
for this vanishing. Consequently these thresholds cannot supply the
proposed positive-definite (T1)/not-(T2) complement. This is not a theorem
about arbitrary thresholds, primes, or general positive-definite weak tiling.

The source construction is due to Kiss--Laba--Marshall--Somlai,
[arXiv:2507.11672v2](https://arxiv.org/pdf/2507.11672v2), Theorem 10.1,
equations (10.2)--(10.5). See [CONSTRUCTION.md](CONSTRUCTION.md) for its
array isomorphism and tiling argument. The present proof permits arbitrary
equal colorings; no lexicographic or independent coloring is assumed.

## 1. Exact construction and necessary Fourier constraints

Put h_i=p_i^3, N=4391633 and M=N^4. Work in
G=product_i Z/(p_i^4). The source identifies this with Z/M by mapping
coordinate e_i to M/p_i^4, a unit in its own prime-power coordinate.
Thus coordinate valuations are the usual gcd-shell valuations.
Write transverse coordinates as x_i=p_i*y_i, 0<=y_i<h_i. The transversals
Q_i (own coordinate y_i=0) are the following half-open boxes:

| Family | y1 | y2 | y3 | y4 |
|---|---|---|---|---|
| Q1 | [0,1) | [62369,79507) | [0,21) | [0,148877) |
| Q2 | [0,1) | [0,1) | [21,103823) | [0,148877) |
| Q3 | [1,68921) | [0,62369) | [0,1) | [0,148877) |
| Q4 low | [0,1) | [0,62369) | [0,21) | [0,1) |
| Q4 high | [1,68921) | [62369,79507) | [21,103823) | [0,1) |

Their full sizes are 53580534546,15453730354,639943538527960,
122605833259669, respectively, divisible by 41,43,47,53. Partition each
Q_i into p_i equal blocks of colors j=1,...,p_i. For a point x of color j,
include its whole fiber `x+(j+p_i*t)e_i`, 0<=t<h_i. Let A be their union,
up to any common translation. Color p_i is the zero-residue color; its
fiber contains all multiples of p_i. All other colors give unit own
coordinates. Full zero-color quotas are z_i=|Q_i|/p_i. The original
fiber tiling proof gives |A|=N^3 and A+B=G for B=product_i{0,...,p_i-1}.

For alpha,beta in {0,1,2,3,4}^4 define o=(4,4,4,4) and

    R(alpha,beta)=product_i rho_(p_i)(alpha_i,beta_i),
    rho_p(a,b)=1 if a<=b; -1/(p-1) if a=b+1; 0 otherwise.

For f>=0, f(0)=1, fhat>=0 and 1_A*f=1, average f under multiplication
by units modulo M. This preserves convolution: the integer mask of A
has complete cyclotomic order classes of zeros. For the averaged function
let x_beta be its TOTAL mass on shell beta, and set F=R*x. Then

    x>=0, sum_beta x_beta=N, x_o=1, F>=0,
    F_alpha=0 for alpha in {0,1}^4, 0<sum_i alpha_i<4.     (1)

For the last equalities, equal color blocks make each source family
uniform on its coordinate axis modulo N. Before a common translation,
family i contributes h_i*|Q_i| at an order not using coordinate i, and
zero at an order using i. Thus the value at a proper squarefree order
is the positive sum of h_i*|Q_i| over unused coordinates. A common
translation multiplies this by a unit phase, so it remains nonzero.

Evaluating convolution at a in A gives
`1=fbar(0)+sum_(a'!=a) fbar(a-a')`; nonnegativity forces every displayed
nonzero difference to vanish. Thus an occupied nonorigin shell has
x_beta=0. We will prove F_1111=0. Positive definiteness then forces
every ORIGINAL Fourier value of order N to be zero, since they are
nonnegative and their unit average is zero.

## 2. Sixty-three positive-exponent shells

Let D={1,2,3,4}. The set

    Zpos={(4,b,c,d): b,c,d in D} minus{o}               (2)

is occupied for every equal coloring. Use Q2, whose own color count is43.
If c<4, take44 y3 values `21+j*47^(c-1)`, j=0,...,43. They fit because
`21+43*47^2=95008<103823`. If d<4, likewise take44 y4 values
`j*53^(d-1)`, whose maximum is120787<148877. Index the active coordinates
diagonally by j and hold inactive coordinates fixed. Distinct index
differences are1,...,43, units modulo47 and53. Two of the44 points have
the same color. Their coordinate2 fibers can be chosen to have any
positive valuation b, including equality when b=4. Their first
coordinates agree. This realizes(4,b,c,d).

If c=d=4, use two points in a single coordinate2 fiber to realize each
b<4. The remaining b=4 case is the excluded origin. This proves all63
shells without any color-location assumption.

## 3. Eight one-zero shells from equal component sizes

The additional occupied shells are

    Zone={(4,0,1,d),(4,1,0,d): d in D}.               (3)

For (4,0,1,d), form a graph on Q2 connecting points with y3 difference
not divisible by47 and y4 difference of valuation d-1, or equality
when d=4. Every y3 residue class occurs. Its y3 graph is complete
47-partite, and its fourth-coordinate graph has 53^(d-1) components,
each complete53-partite when d<4; for d=4 each y4 is fixed. Products
are connected: each nontrivial factor has at least three nonempty parts,
so any two vertices have a common neighbor, coordinatewise. The product
graph consequently has exactly53^(d-1) equal components of size

    103802*53^(4-d).

If all its edges joined equal colors, every component would be
monochromatic. An equal43-color partition would then require the number
of components to be divisible by43. But53^(d-1) is not. Some edge joins
different colors, making coordinate2 a unit difference and giving(4,0,1,d).

For (4,1,0,d), fix y1 in Q3 and instead connect y2 differences not
divisible by43 with the same fourth-coordinate rule. The y2 interval
[0,62369) meets every residue, and the same connectivity proof applies.
Over all68920 y1 values there are

    68920*53^(d-1) components, each of size62369*53^(4-d).

Their count is not divisible by47:68920=18 mod47 and53=6 mod47.
Equal47-color blocks cannot all be unions of these equal components.
A different-color edge gives the desired shell. This uses the full
equal-block quota, and permits arbitrary dependent coloring.

## 4. Fifty-four cross-family shells with exact margins

The following set Zcross is occupied. All table indices range in D
unless a smaller set is specified. The Q4-high box suffices in each
pair involving Q4, but its FULL family's zero quota is always charged.

| Pair | Shells | Count | Minimum exact margin |
|---|---|---:|---:|
| A1,A2 | (0,0,b,d), b in {1,2} | 8 | 106856512604116 |
| A1,A3 | (0,b,0,d), b in {1,2,3} | 12 | 118561676240313600 |
| A1,A4 | (0,b,c,0), c in {1,2} | 8 | 7444643817542479379 |
| A2,A3 | (b,0,0,d), b in {1,2} | 8 | 130577768121342800 |
| A2,A4 | (a,0,c,0), a in {1,2} | 8 | 79846600466054099 |
| A3,A4 | (a,b,0,0), b in {1,2,3}, excluding 1300,2300 | 10 | 589471917566784523846 |

Here is the complete arithmetic criterion behind the table. For family
i<j, choose its displayed component boxes L subset Q_i and R subset Q_j.
The shared axes are k,l. On each shared coordinate s connect transverse
values with valuation beta_s-1 in their difference when beta_s<4, and
literal equality when beta_s=4. Let E_s and d_s^L,d_s^R be the exact
edge count and maximum degrees of this one-coordinate graph. Write
a=length(L_j), b=length(R_i) for the private transverse multiplicities.
The full graph has

    E=a*b*E_k*E_l,
    Delta_L=b*d_k^L*d_l^L, Delta_R=a*d_k^R*d_l^R.

Its zero-color blocks delete at most z_i*Delta_L+z_j*Delta_R edges.
The table gives the minimum, over its entire listed shell set, of

    margin=E-z_i*Delta_L-z_j*Delta_R.                  (4)

Every margin is strictly positive. A surviving edge has nonzero colors
in BOTH families, so its two private coordinates have unit differences.
The shared coordinate graph gives exactly the other two exponents.
This argument allows arbitrary coordinate-dependent zero-color sets;
replacing the full Q4 quota by its high-box volume/53 would not be valid.

For complete reproducibility without large-set enumeration, if I=[u,v),
put n_I(r;m)=floor((v-1-r)/m)-floor((u-1-r)/m). For beta<4 and
m=p^(beta-1), the one-coordinate edge count is

    sum_(r mod m) n_L(r;m)n_R(r;m)
       -sum_(s mod pm) n_L(s;pm)n_R(s;pm).              (5)

A left vertex of fine residue s has degree
`n_R(s mod m;m)-n_R(s;pm)`; maximize only over s with n_L(s;pm)>0.
The right maximum is symmetric. For beta=4, the edge count is the
intersection length and both maxima are1 if the intersection is nonempty,
otherwise0. Equations(4)--(5) and the box table yield every displayed
integer margin. The certificate includes all 54 witnesses individually;
its checker recounts every edge count and degree from these formulas.

The disjoint union Z=Zpos union Zone union Zcross has 125 occupied
nonorigin shells. Only these 125 unconditional zeros are needed below.

## 5. The exhaustive 300t support disjunction

Let p=53 and project the nonzero-color Q2 points onto their fourth
coordinates S subset Z/(p^3). Since its total nonzero mass is42/43 of
|Q2| and at most103802 points have any fixed fourth coordinate,

    |S| >= (42/43)*p^3 > p^2.                         (6)

Choose a residue class C modulo p with more than p points of S, and
within it a class J modulo p^2 with at least two points of S. There
is a point of S outside C and a point of S in C minus J. Fix q4 in
S intersect J. Thus S meets every exact distance shell about q4:
valuation0,1,2 in Z/(p^3), and equality.

For t=1,2,3 let N_t(S) contain z4 whose difference from some s in S
has valuation t-1; let N_4(S)=S. Every N_t(S) meets every distance
shell about q4. To check this directly, for finite trigger distance
s=t-1 and target distance e<s choose w in S at distance e from q4,
then z at distance s from w; the ultrametric gives distance e from q4.
For e=s use w=q4. For e>s, including equality with q4, choose w in S
at distance s from q4; every z at distance e from q4 is distance s
from w. The equality trigger is S itself. Here equality has infinite
valuation for this distance argument.

Suppose shell(3,0,0,t) is absent. For each ell=1,...,40 and every
allowed y2, a Q3 point at y1=41^2*ell and y4 in N_t(S) MUST have zero
color. Otherwise it pairs with a nonzero-color Q2 point witnessing
membership in N_t(S). The coordinate1 difference has valuation3;
coordinates2 and3 are units from the two nonzero private colors; the
fourth exponent is t, contradicting absence.

Choose a nonzero-color Q2 point q with fourth coordinate q4. For any
b,d in D, choose z4 in N_t(S) with v_53(z4-q4)=d-1 if d<4,
or z4=q4 if d=4. Take a Q3 point with y1=41^2, arbitrary allowed y2,
and fourth coordinate z4.
Its zero-color coordinate3 fiber contains all multiples of47. Choose
the actual coordinate3 to equal47*q3+47^b modulo47^4 when b<4, or to
equal47*q3 when b=4. The pair realizes(3,0,b,d).

Consequently, for EVERY t in D,

    (3,0,0,t) absent => all(3,0,b,d), b,d in D, present. (7)

For t>1 only the N_t(S) portions of Q3 layers were forced zero; entire
layers need not be zero. The argument never assumes they are.

Using the radial nonnegativity reduction from Section 1, (7) implies
the following exhaustive alternatives for complement support:

    trigger-zero:     x_(3,0,0,t)=0 for all t in D;
    consequence-zero: x_(3,0,b,d)=0 for all b,d in D.  (8)

Indeed if any trigger mass is positive, its shell is absent and all 16
consequence masses must vanish. The branches may overlap. Neither
consequence set is asserted unconditionally. The earlier003t disjunction
is compatible with this proof but is not needed for the exclusion.

## 6. Two exact rational Fourier certificates

The accompanying [sparse certificate](tiling-thin-family-certificate.json)
contains one identity for each branch in(8). Let Q be the 14 proper
nonempty squarefree orders in(1), and let target=(1,1,1,1). Each identity
specifies nonnegative rational Fourier multipliers lambda_alpha, signed
rationals z_alpha for alpha in Q, and mass/origin multipliers z_m,z_o.
Define the residual coefficient for each of the 625 spatial columns by

    s_beta=z_m+z_o*1_(beta=o)+sum_(alpha in Q) z_alpha R(alpha,beta)
             -R(target,beta)-sum_alpha lambda_alpha R(alpha,beta). (9)

The certificate satisfies EXACTLY

    N*z_m+z_o=0,
    lambda_alpha>=0,
    s_beta>=0 outside Z and that branch's conditional-zero set.     (10)

No constraint requiring a strictly positive prime-power value is used.
The target coefficient in(9) is1, and all other common-margin target
coefficients are zero. The identities directly bound the order-N value.

| Branch | Conditional zeros | Positive Fourier multipliers | Proper equality multipliers | Columns checked |
|---|---:|---:|---:|---:|
| trigger-zero | 4 | 40 | 8 | 625 |
| consequence-zero | 16 | 39 | 9 | 625 |

Multiply(9) by x_beta and sum. Equations(1),(10) and the spatial zeros give

    0=F_target+sum_alpha lambda_alpha F_alpha+sum_beta s_beta*x_beta.

Every term on the right is nonnegative: negative residual coefficients
are confined to forced-zero columns. Hence F_target=0 in both branches.
Since(8) is exhaustive, the conclusion holds for every allowed equal
partition. Section 1 then gives vanishing of every original Fourier value
at order N, without assuming(T1).

The [standard-library checker](tiling_thin_family_check.py) reads exact
rational strings, reconstructs every R entry and residual, and checks
both 625-column identities. It also recounts all 54 static cross witnesses,
checks the clique/component size arithmetic, verifies the baseline below,
and rejects deliberately corrupted certificates. Verification uses no LP
solver, numerical tolerance or reconstruction software. The written
geometric and support arguments supply the arbitrary-coloring premises;
the checker alone is not a formal proof of those arguments.

## 7. Feasible baseline, attribution and scope

Both necessary branches contain the same baseline shell masses

    x_beta=product_i (p_i-1 if beta_i=0;
                      1 if beta_i=4;
                      0 otherwise).                  (11)

They sum to N and have origin mass1. Each local Fourier factor is p_i
when alpha_i=0, zero when alpha_i=1, and1 when alpha_i>=2. Thus F>=0,
the proper equalities and target zero hold, and all branch zeros are
satisfied. This is not an infeasibility argument excluding complements
altogether. In fact(11) is the unit average of the genuine normalized
positive-definite weak complement

    f=(1_B*1_(-B))/N.

Its normalization, Fourier nonnegativity and convolution follow from
|B|=N and A+B=G. The source box indicator itself need not be positive
definite; the autocorrelation is the stated complement.

The result excludes the desired order-N nonvanishing, not positive-definite
weak complements themselves. It concerns this threshold triple and the
given primes, with all equal partitions. Genuine absent shells in some
such partitions and positive points of weaker linear relaxations are
consistent with the theorem; the support disjunction supplies information
that individual unconditional zeros missed.

Brooklyn Rose Ludlow supplied the research agenda; the cited source authors
retain credit for the construction and established Fourier reduction.
Contributor-declared session `codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`:
`/root` directed the minimal-constraint proof, checked geometry and exact
dual columns, and supplied the compact neighborhood argument;
`/root/continuation` derived and wrote the arbitrary-color geometry,
all-trigger support implication and this proof;
`/root/codec_design_review` performed branch discovery, exact rational
reconstruction and the independent arithmetic checker;
`/root/derivative_audit` independently checked the support and geometric
arguments and certificate arithmetic. These are contributor preparation
checks, not independent lab assessment, maintainer acceptance, a novelty
claim, or proof-assistant certification.

To reproduce the exact arithmetic, run `python tiling_thin_family_check.py`
from this directory with ordinary Python and assertions enabled. The
checker reads the adjacent certificate and prints its verification receipt;
no solver or third-party package is required.
