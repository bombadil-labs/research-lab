# A prescribed prime forces a unique central candidate on a large core

Under GRH and the recorded prime-scale hypotheses, a small edge cut leaves
a graph on which central completion, for fixed canonical horizontal roots,
has AT MOST ONE solution per component. Each component has a unit cycle
pivot giving that candidate at the SAME prescribed lifting prime. The
remaining constraints may reject the candidate; existence is not proved.
The loss is summable across the prescribed horizontal tower.

**Zero-error follow-up:** [ZERO-ERROR-TOWER](HEISENBERG-ZERO-ERROR-TOWER.md)
proves full completion for general polynomial input when every left error
is literally identity. One core works for arbitrary finite sequences from
a specified small prime set. No extension to positive errors is asserted.

This strengthens the candidate-selection interface: unlike
[ANCHOR-COVERAGE](HEISENBERG-ANCHOR-COVERAGE.md), it does not select a new
prime. It uses the exact central systems in
[CENTRAL-CHARACTERS](HEISENBERG-CENTRAL-CHARACTERS.md), pinned at
`842558cb84d5e97a9b9ef918e9e9fc28c4a8bf9b`. It does not retain that other
note's fine-cell-pair mass, short witnesses or weighted near-all guarantee.
Here loss means the number of original directed Q records.

The arithmetic input is Pilatte,
[arXiv:2604.26564v1, Lemma A.1](https://arxiv.org/html/2604.26564v1#A1.SS1),
with modulus equal to the prescribed prime. Its general-modulus form was
already used in [QUADRATIC-GLOBAL-PHASE](QUADRATIC-GLOBAL-PHASE.md).
We inspected the source statement and proof outline, not a full independent
proof audit. The following deductions are written contributor work awaiting
assessment, with no novelty, experiment or formal-build claim.

## Inputs and the modular expansion bound

Let A be 1-separated in[Y/10,10Y], N=|A|<=11Y, Y>=10. Use all M primes
in[P,2P], P>=1000, P^3<=Y. Assume GRH and P>=(logY)^C for a sufficiently
large fixed C, as required by Lemma A.1 at moduli t<=2P. Fix ANY odd prime
t in[P,2P]. The input Q is a directed labelled graph on distinct vertices,
with at most one record per(x,y,p,q), at least delta N M^2 records, and
|px-qy|<=P/10. Sharp geometry and separation imply at most one target
for each(x,p,q). Symmetry is not required.

For every subset S of A and arbitrary nonzero colors d_x modulo t,
Lemma A.1 bounds the number of geometrically eligible records satisfying
q d_x=p d_y modulo t by

```text
C_1 [ |S| P^(2-c)+|S|^2 M^2/(Y(t-1)) ],                 (1)
```

provided p,q!=t. The source's unit-interval occupancy parameter is bounded
by2 here; it is NOT the prime count M. Constants absorb this fixed factor.
The source permits multisets and modulus <=Y to a fixed power, uniformly
in the supplied colors. Its GRH assumption for nontrivial modulus must
not be weakened to the RH assumption sufficient for modulus1.

The analogous bound holds for q^2 d_x=p^2 d_y. Partition S into the two
nonzero square classes modulo t. In one class write d_x=r u_x^2 and
replace x by two copies colored u_x and -u_x. Each original squared
relation gives two linear-color relations between the copies. The
multiset has size2|S| and unit-interval occupancy at most4. Apply (1)
and sum over the classes. After enlarging one constant C_* for both
weights, both edge counts are at most

```text
C_* b_t |S| M^2,       b_t=P^(2-c)/M^2+1/(t-1).          (2)
```

All constants are uniform in t in[P,2P]. This is an estimate for exact
HOMOGENEOUS color relations, not for arbitrary inhomogeneous W,U offsets.

## A small cut eliminates both homogeneous kernels

Choose tau satisfying

```text
2 C_* b_t < tau,       tau+2/M < delta.                  (3)
```

First delete records with p=t or q=t, costing at most2NM. Then ITERATIVELY
delete any vertex whose CURRENT incident record count is below tau M^2.
Incident count includes incoming and outgoing original directed records;
do not symmetrize or duplicate them. Charge each deleted record to its
first deleted endpoint. This pruning costs less than tau N M^2 overall.
The surviving core Q_* therefore has

```text
|Q_*| >= |Q|-(tau+2/M) N M^2 >0,
current incident degree >=tau M^2 at every core vertex. (4)
```

Suppose d_x solves either homogeneous system
p d_y=q d_x or p^2 d_y=q^2 d_x modulo t on Q_*. Because p,q are units,
the nonzero support S is closed under all incident records. If S were
nonempty, summing incident degrees would give
2|Q_*[S]|>=tau |S|M^2, contradicting (2)--(3). Thus both kernels are zero.

The weight-two kernel modulo t^2 is also zero. Reduce a homogeneous
solution modulo t; it vanishes. Divide every now-t-divisible coordinate
by t and apply the same mod-t conclusion again. No bound on the actual
right-factor coefficients is used in this argument.

## Candidate construction at this same prime

Supply canonical horizontal roots B_x,E_x satisfying the actual horizontal
congruences on Q. On Q_*, keep their actual offsets

```text
U_e=r+2bqE_x-2pB_y(e+qE_x-pE_y)                         modt^2,
W_e=2g-r+2qE_x A-2C(b+qB_x)                             modt.
```

The two central systems are p^2R_y-q^2R_x=U_e modulo t^2 and
pJ_y-qJ_x=W_e modulo t, with J=2G-R. The difference of any two solutions
lies in the corresponding zero kernel. Hence a completion, if it exists,
is unique on each core component.

In fact each component has a fundamental cycle with dilation multiplier
v satisfying v^2!=1 modulo t. Otherwise a spanning tree could propagate
the nonzero root value1 to a nonzero homogeneous weight-two solution,
with every non-tree edge accepting it, contradicting the zero kernel.
Such a cycle supplies unit coefficients in BOTH central scalar systems:
1-v^2 and1-v, up to unit coordinate changes. Fix a spanning tree and a
tie-breaking rule, use the pivot to compute R and J at the root, and
propagate them on the tree. All other records must still be checked.

This gives a forced candidate at the prescribed t without fiber enumeration
or a separate prime-selection argument. It does not bound the pivot's
geometric length or coefficient height. Every component could still have
a rejected candidate. Density and a trivial homogeneous kernel do not
establish that an inhomogeneous system has a solution.

## A rational test that does admit repair

The tempting pure-central control g_x(w)=(0,0,k_x w/t), k_x in Z, cannot
produce a dense obstruction under these hypotheses. Suppose its actual
comparisons have integral right factors and left log-C2 norm <=rho<1
at scale ell, with rho/ell<1/t and rho/ell^2<1.

The horizontal error slopes are integers and have magnitude below1, so
they vanish; their remaining integer constants also vanish. The central
second derivative is then an integer of magnitude below1, so it vanishes.
The central slope lies in(1/t)Z and has magnitude below1/t, so it too
vanishes. Finally the integer constant vanishes. Thus each supplied left
factor is literally the identity and qk_x=pk_y modulo t.

On Q_*, the zero-kernel conclusion forces k_x=0 modulo t. Any prescribed
horizontal roots obey homogeneous equations here, so B_x=E_x=0 as well.
Each g_x is therefore integral, and the identity ROOT CLASS is a completion
at the SAME t. Its canonical representative has R_x=0 and
G_x=-k_x/t modulo t; G_x need not be zero. All original errors are retained.
This is a genuine repair on the core for this special input, not for the
general coupled Heisenberg data or a supplied Liouville instance.

## Summable losses and the remaining task

At the recorded scales, logP/loglogY tends to infinity and the full prime
count is asymptotic to P/logP. Hence b_t is smaller than every fixed
negative power of logY, uniformly in t in[P,2P]. One may take
tau=(logY)^(-11). For T=floor((logY)^10) prescribed primes, the combined
label/pruning budget T(tau+2/M) tends to0.

This bound may be applied sequentially to current records on a fixed
terminal horizontal domain, charging every deletion against that original
domain size. It pays candidate forcing uniformly in the level and prior
central choices. It does NOT pay the additional cost of records that
reject the candidates. To complete a full tower, that rejection cost must
also be summable, and the original left errors must remain literal.
Restarting a positive-density one-step construction is not a substitute:
the earlier power-loss recurrences remain stopped in their stated scope.

The next task is to bound actual candidate disagreement using the supplied
W,U offsets and extraction incidences. No full Heisenberg tower, nilsequence
or U3 cancellation, RMS, full twisted M or Chowla proof is established.

Brooklyn supplied the direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root/derivative_audit`
located and checked the source's general-modulus expansion input and the
rational control; `/root` proposed the prescribed-prime core deduction;
`/root/derivative_check` checked the square-class argument and directed
pruning requirements. They are preparation contributors, not independent
lab reviewers. Original/transitive attribution remains in the cited notes.
Requested assessment: (1)--(4), the uniform prescribed-prime quantifier,
and the distinction between a unique candidate and a feasible completion.
