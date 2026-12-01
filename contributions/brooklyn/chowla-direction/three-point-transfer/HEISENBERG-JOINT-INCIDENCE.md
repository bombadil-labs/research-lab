# Joint transport incidence and certification by a coarse comparison

Actual transports can be counted jointly with fine source comparisons in
small-diameter cells. The count below charges missing fine pairs, small
transported sets and coarse target-selection losses separately. Once a
target pair has a small coarse integral comparison, ONE actual transport
path certifies its finer error; a second outer-prime witness is unnecessary
at that stage. This gives positive eligible-edge mass under explicit cell,
degree and fine-pair hypotheses. It does not supply those hypotheses from
the current cover, or select one compatible root at every vertex.

This follows [DOMAIN-SELECTION](HEISENBERG-DOMAIN-SELECTION.md), pinned
at `f1cf111eab94c19664320e6801d97481f53bafd5`. It uses the actual
metadata and gates there, [REPLICATION](HEISENBERG-REPLICATION.md),
[ANCHORED-REPLICATION](HEISENBERG-ANCHORED-REPLICATION.md), and the
common-grid argument of [ROOTS](HEISENBERG-ROOTS.md). Transport averaging
and core pruning retain the attribution in
[INCIDENCE](HEISENBERG-INCIDENCE.md) and
[LIFT-EXCEPTIONS](HEISENBERG-LIFT-EXCEPTIONS.md), including the
Pilatte/Walsh strategy and MRTTZ polynomial-comparison framework.
These contributor dependencies are not independently re-proved here.
The evidence is written mathematics awaiting lab assessment, not an
experiment, formal build, independent validation or novelty claim.

**Follow-up:** [CELL-ROOT-COHERENCE](HEISENBERG-CELL-ROOT-COHERENCE.md)
separates these old-map target cells from cells among the next root maps.
It lifts a single fine cell with its errors exactly preserved, but gives
a finite control showing why graph-compatible choices need not preserve
other old cells. Shared-root compatibility needs a quantitative budget.

## Cell inputs and the joint quantity

Use N normalized 1-separated positions, centers c_x=d x, d=P ell,
and M the number of available primes in [P,2P]. All labels actually
used in the cells and graph below must lie in [P,(1+theta)P), with
0<theta<=1/100; M may still count the larger dyadic set. The supplied
graph Q has sharp geometry and ACTUAL extraction metadata and factors
as in DOMAIN-SELECTION(1), with norm bound rho. Its targets are unique
for each source x and label pair (p,q), by separation and sharp geometry.

Supply pairwise DISJOINT occurrence cells B_j, of sizes n_j, where
occurrences are pairs (x,t). Each cell has root-coordinate diameter at
most P/2, contains at most one occurrence per label, and is complete
R(1,e_c). Different cells may use the same vertex with different labels.
Put S=sum_j n_j and T=sum_j n_j^2. Supply a requested finer tolerance
0<=s<=e_c, with rho<=e_c. Count an ordered distinct pair in a cell
as fine when R(1,s)(t,r;x,u) holds in its required outgoing orientation.

For a vertex x define its ACTUAL transport-label set
A_x={(p,q): (x,y,p,q) belongs to Q for some y}. Define

```text
m_j(p,q)=#{(x,t) in B_j: (p,q) in A_x},
I_j=sum_(x,t in B_j) |A_x| = sum_(p,q) m_j(p,q),
I=sum_j I_j,
F=#{ordered distinct within-cell pairs that are not fine},
B_fine=sum_(nonfine ordered pairs ((x,t),(u,r))) |A_x intersect A_u|.
                                                               (1)
```

All counts are finite and tagged by the supplied cell. Let W count
ordered fine pairs in a cell together with a common (p,q) and BOTH
actual Q transports. Their labels t,r are distinct, since a cell has
at most one occurrence per label. There is no independence assumption:

```text
W = sum_(j,p,q) m_j(p,q)(m_j(p,q)-1) - B_fine,
W >= sum_j (I_j^2/M^2-I_j) - B_fine,
0 <= B_fine <= M^2 F.                                    (2)
```

The identity subtracts exactly the transported nonfine ordered pairs.
The inequality is Cauchy--Schwarz over at most M^2 label pairs per
cell. In particular, an ACTUAL minimum outgoing degree

```text
|A_x|>=mu M^2 for every vertex represented in the cells
```

implies

```text
W >= M^2(mu^2 T-S-F),                  0<mu<=1.           (3)
```

Here I_j>=mu n_j M^2 and I<=S M^2. This is a joint transport count,
not the product of an unrelated geometric pair count and graph density.
Global density alone does not assert this degree condition on a chosen
cell support. Core pruning helps only if the cells are then constructed
inside that core with their other properties retained.

## One dilation certifies the fine error of an existing comparison

Let U,V be Heisenberg polynomial maps. Suppose global identities give

```text
U=E_0 V gamma_0,                 gamma_0 in Lambda,
D_a U=F_a D_a V gamma_a,         gamma_a in Lambda,        (4)
```

where a is any positive integer. On ONE real interval J containing
three distinct multiples of a, assume both E_0 and E_a(w)=F_a(w/a)
have sup log-coordinate norm at most1/4. Then

```text
E_0=E_a identically.                                      (5)
```

Indeed at each of those multiples both right factors are integral,
so V^(-1) E_0^(-1) E_a V is in Gamma. As in ROOTS, its horizontal
log coordinates are integers of absolute value at most1/2, hence zero.
The relative factor is now central, unaffected by conjugation by V,
and its central coordinate is an integer of magnitude less than one.
It is zero too. Equality at three points identifies the polynomial maps,
whose coordinate degrees are at most (1,1,2). This proves (5), retaining
the finer error literally, including every derivative bound.

A half-open interval of length at least3a suffices. No coprimality is
needed because the first comparison already has an integral right
factor. Without that first comparison, one dilation does not establish
integrality: U(w)=(w/a,0,0), V=1, a>1 has an exact integral a-dilate
but is not integral itself. This is the p=1 case of ROOTS's mechanism,
used here to separate coarse integrality from the fine error budget.

For a fine pair counted in W, the two actual transports and its source
comparison give the ordered single-path identity DOMAIN-SELECTION(4).
The P/2 cell diameter pays its domain gates. If its two target members
also lie in a sufficiently small coarse complete family, (4)--(5) certify
the target comparison with

```text
G(s,rho)=m^4s+2m^2rho+4m^4rho^2+8m^6s rho,
m=1+theta.                                               (6)
```

This uses a SINGLE outer prime, with no additional fine-pattern filter.
Both target endpoints must already be retained. The coarse comparison
and the pulled fine path must be small on the SAME anchored interval.

## Charging coarse completion without losing the witness count

Use the REPLICATION constants at C=1 and error e_c:

```text
b_0=20e_c, f=3b_0+12b_0^2, D=6, a_0=k(6)f,
b_2=8D^2a_0, nu=2b_2+4b_2^2, k(z)=1+z+z^2/2.
```

Require b_0,b_2<=1/16 and ell>=12P^2. Then nu<=9/64<1/4,
and (6)<=F_1(s,rho)<=f<1/4 under the old mixed-error estimates.
Every Q transport also satisfies R(1,e_c). These are explicit
conditional smallness requirements, not an improved tolerance ladder.

For each tag (j,p,q), transport its m=m_j(p,q) members. If m<=6,
discard the tag; its fine witness count is at most m(m-1)<=5m.
On every larger tag put the standard symmetric coarse adjacency on
the targets: BOTH directed comparisons R(6,a_0) must hold, with loops
present. Let b_j(p,q) count its ordered missing adjacencies, and put
B=sum_(large tags) b_j(p,q).

Keep vertices of coarse degree at least3m/4. If h vertices are removed,
h<=4b_j(p,q)/m, so at most2hm<=8b_j(p,q) ordered fine witnesses are
lost. Two retained vertices have at least m/2 common neighbors. Since
m>6 and labels were distinct, the usual two-path closure gives a
complete R(12,nu) family. No assertion that a prescribed anchor survives
is needed: all possible anchors were counted in W.

Disjointness of the source cells gives a useful total bound:

```text
B <=117 N M^3.                                           (7)
```

A missing coarse adjacency fails the forward R(6,f) comparison, since
one forward comparison at f would imply both orientations at a_0 by
reversal. Its actual source anchor (x,t), member (u,r) and two actual
transports therefore define a failure counted by REPLICATION N_1(e;t).
For fixed t, the aggregate is <=117NM^2. The anchor occurrence belongs
to only one cell, so no failure is counted twice through cell tags.
Sum over at most M anchor labels to obtain (7). This is an average over
all possible anchors; it makes no uniform retention claim at a specified t.

Let W_H be the fine witness count left in these coarse complete families.
Combining the losses and then (2),(7) gives

```text
W_H >= W-5I-8B
    >= sum_j I_j^2/M^2 -6I-B_fine-936NM^3
    >= M^2(mu^2 T-6S-F)-936NM^3.                          (8)
```

Every one of these remaining witnesses now has the finer target
comparison (6), by (4)--(5) on [c_y/r,c_y/r+ell). Its length contains
three multiples of the outer prime, since ell>=12P^2. No target
fine-completeness assertion is made for pairs whose source pair was
counted in F. In the fine-complete source-cell case F=0, all ordered
target pairs inherit (6) after coarse completion.

For explicit positivity, assume in addition

```text
n_j>=eta M,       S>=sigma NM,       F<=mu^2 T/4,
M>=max(24/(mu^2 eta), 3744/(mu^2 sigma eta)).              (9)
```

Then T>=eta M S>=sigma eta NM^2, 6S<=mu^2T/4, and
936NM^3<=mu^2M^2T/4. Thus

```text
W_H >= (mu^2/4)M^2 T.                                   (10)
```

For any actual outer edge e and anchor label t, disjoint cells give
at most one anchor cell and at most M-1 member labels. Summing over
at most M possible t, some t has at least

```text
W_H/M^2 >= (mu^2 sigma eta/4) NM^2                       (11)
```

distinct actual outgoing edges with a retained distinct-label witness
and fine target comparison. This is eligible-edge incidence, not a
simultaneous fixed-root lift. Incoming families can still prescribe
different roots at a shared target vertex. Overlapping cells would need
an explicit multiplicity divisor or weights before using (7),(11).

## Initial cells are available; recycling them is a different obligation

For a symmetric EXTRACTION graph of density delta, the degree-core
argument in INCIDENCE leaves a nonempty induced graph on N' vertices
of density at least delta_0=delta/2 and minimum degree mu M^2,
mu=delta/4. The actual metadata and narrow transport labels survive.
Apply [FAMILY-LIFT](HEISENBERG-FAMILY-LIFT.md) there with rho_F=rho/9
to match its 9rho_F input. Its disjoint window clusters already have
root-coordinate diameter <=P/2, with

```text
eta=delta_0^4/5000,
sigma=3delta_0^5/100000,
sigma_F=24rho_F+576rho_F^2,
s=e_c=20sigma_F=(160/3)rho+(1280/9)rho^2.
```

The cluster occurrences are common neighbors along actual graph edges,
so their labels are narrow as required; unused labels in the ambient
windows add no members. The factor20 is the existing conversion from
the common-parent comparisons to complete anchored R(1,e_c), and must
not be omitted. Thus F=0 at THIS initial tolerance, n_j>=eta M and
S>=sigma N'M. Choose rho sufficiently small and fixed to pay the coarse
tests, then M large enough for FAMILY and (9), with ell>=48P^2.
The initial instance of (11) follows, with a constant-times-delta^11
eligible-edge coefficient relative to N'M^2, using the CORE size N'.
This is not a fixed-root density bound and
does not supersede the earlier fixed-root lift merely by comparison of
exponents. The issue is keeping suitable cells at subsequent levels,
not producing the initial ones again.

There is also a local recycling observation. Actual metadata bounds
|p x-q y|<=m^2theta P. Transporting a cell of root diameter <=P/2
under one p,q therefore gives target root diameter at most

```text
(m/2+2m^3theta)P <=0.52560602P < P,
```

by writing t y-r v=(p/q)(t x-r u)+(t/q)(q y-p x)
-(r/q)(q v-p u). After coarse selection, starting at the minimum target
root coordinate, two width-P/2 bins suffice,
and one contains at least half the retained members. If the source
cell was fine-complete, restriction retains complete R(1,G) on either
target bin. This does not make bins from DIFFERENT incoming tags
disjoint, preserve degree after restriction, or retain a prescribed
anchor. Repeated half-retention is itself a depth-dependent loss.

## What the current cover still does not provide

COVERING supplies coarse complete families and cardinality domination.
It does not supply the fine defect bound F in (9), narrow labels in
later families, or a large disjoint cell collection inside a degree core.
Using its coarse error as s makes F=0 but restores the coarse error
growth that the fine/coarse separation was intended to avoid.

Even a fine star need not make F small at the SAME tolerance. In an
exact root-coordinate cell, give the designated map central constant0
and the other maps equal groups of central constants +s and -s,
0<s<1/4. Every anchor comparison has norm s, coarse complete pairs
have norm at most2s, but every opposite-sign pair requires norm at
least2s at an integer argument. Hence F is about half the ordered
pairs at tolerance s. The separated positions can be chosen x_r=Z/r
for distinct labels and sufficiently large Z. This is an abstract
fine-pair control, not a Liouville-correlated graph or a zero-W example.

The immediate next obligation is to RECYCLE sufficiently many narrow,
disjoint small-diameter cells in the next degree core while controlling the
ACTUAL weighted defect B_fine, or to improve their fine-pair tolerance
with an explicitly affordable cost. A bound on B_fine is enough in (8);
the stronger F bound is only a convenient sufficient certificate. Also
track any lower bound on the size of retained target families needed for
root coherence. The one-path certification may help propagate complete
fine cells, but does not itself keep their geometric diameter or density
through growing depth. Check those costs before another tower claim.

This does not reopen the stopped blind density iteration or the coupled
refinement/seed-depth prescription. Full nilsequence/U3 cancellation,
quantitative RMS, full twisted M and Chowla remain unresolved. Liouville
inputs retain GRH and the earlier contributor quadratic-claim dependencies.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` synthesized the
one-path certification and selection-loss composition;
`/root/derivative_audit` derived transport counts and checked the
certification/selection mechanism; `/root/derivative_check` derived
weighted fine defects and checked the scope and composition requirements.
They are preparation contributors, not independent lab reviewers.
Requested lab assessment: (2)--(11), the N_1 injection after cell
disjointization, and the unsupplied cell/defect/root hypotheses.
No canonical lab state, admission or scientific approval is changed.
