# An obstruction to all-state Rule 30 ancestry potentials

Brooklyn's period-two Rule 30 investigation proposed proving an ancestry-width
inequality using a local potential on a stack of inverse cell computations.
The unrestricted intermediate-state version of that proposal fails: **no
nearest-neighbor additive potential in the class below can have a positive
initial charge per ancestry layer.** An exact integer circulation certificate
proves this for real coefficients, not just rational search candidates.
The same certificate also survives restricting intermediate stacks to the
exact one-step image under arbitrary top input, as proved below.

The obstruction concerns the specified proof method. It does not disprove the
ancestry inequality, exclude potentials on a restricted reachable-state space,
or settle any Rule 30 nonperiodicity conjecture. This is an unassessed external
contribution, with author checks and a request for independent lab review.

## The original target and its local model

The historical target is AW:

    3 h(Q) + epsilon(Q) <= bitlength(Q)

for every positive odd finite negative row Q, where h is its legal finite
two-step ancestry depth and epsilon(Q)=q_2 XOR q_3. Bits are numbered from one
at the least significant end, with zeros beyond the support. The center is
prescribed to alternate 1,0. The GM model keeps a necessary no-11 condition on
the sampled neighbor; it does not assert physical right-half realizability for
every allowed sequence. The source relates AW to a period-two horizon bound;
this contribution neither needs nor independently verifies that equivalence.

One inverse layer stores s=(a,b,c,d)=(X_(i-1),X_i,Y_(i-1),Y_i), encoded
8a+4b+2c+d. Its input q_i gives

    T(s,q) = (b, q XOR (a OR b), d, b XOR (c OR d)).

It starts at I(r)=(0,r,1,1), encoded 3+4r, for a branch bit r. In a height-k
stack, the top layer consumes q_i and each lower layer consumes the OLD last
bit of the layer above:

    t_1=T(s_1,q_i),    t_j=T(s_j,last(s_(j-1))) for j>=2.

The new upper last bit belongs to column i+1 and must not be used instead.
Every predecessor starts with Y_1=1 and has Y_2=1-r. Thus internal legality
is precisely no adjacent zero branch bits; the top join is (1-r_1)q_2=0.
An ancestry stack accepts when every core is zero at the end of the canonical
positive odd top word. For zero input, the zero core is absorbing and its only
predecessor is itself, so the zero-core condition gives finite row tails.

This identifies a fixed local alphabet, not a fixed-size global predictor:
the full height-k core space has size 16^k.

## The exact potential class rejected

It suffices to consider the epsilon=0 class, with the following six monitor
phases. Integers in the certificate name these phases.

| Phase | Meaning | Input and next phase |
| --- | --- | --- |
| 0 | start | Read 1, go to 1 |
| 1 | one bit read | Read a, go to 2+a; if a=1, require the top core's first bit to be 1 |
| 2 | second bit was 0 | Read 0, go to 4 |
| 3 | second bit was 1 | Read 1, go to 5 |
| 4 | first three bits checked; last bit 0 | Read a, go to 4+a |
| 5 | first three bits checked; last bit 1 | Read a, go to 4+a |

The phase-1 first-bit test reads r_1 from the top core after the first column.
The third bit equals the second, imposing epsilon=0. Canonical ending allows
phase 5 (and the padded one-bit phase 1); only phase 5 is used in this proof.

Choose arbitrary real tables A_b,C_b on the 16 cores and B_b on ordered core
pairs, and define, for k>=1,

    Phi_b(s_1,...,s_k) = A_b(s_1)
                         + sum_(j=1)^(k-1) B_b(s_j,s_(j+1)) + C_b(s_k).

The rejected requirements are:

1. There is c>0 such that Phi_0>=c k on every initial stack I(r_1),...,I(r_k)
   with no adjacent zero branch choices. The intended AW charge is c=3.
2. Phi_5(0,...,0)=0 for every k>=1.
3. Each monitor/input transition has a finite bound on Phi_old-Phi_new that
   is independent of k and of the stack. The intended bound is 1 per column.

For requirement 3, the phase-0 transition is restricted to those initial
stacks. Every subsequent transition admits ALL core words satisfying its top
monitor condition. Lower cores update synchronously as above. No condition
of reachability from an initial stack is imposed on those intermediate words.
At c=3 with per-column bound 1, these inequalities would supply the epsilon=0
part of AW; a full proof would also need the epsilon=1 charge. They may be much
stronger than inequalities only on reachable/co-reachable stacks. The
all-state quantifier was frozen before the LP search.

The claim also rejects the twelve-monitor version that separately handles
epsilon=0 and epsilon=1: its epsilon=0 restriction would have to satisfy these
conditions. It does not cover monitors that retain additional history.

## Why a finite circulation is a proof

For a monitor/input transition b,q->b', make a vertical graph whose vertices
are pairs (s,t) of old and new cores. A top vertex has t=T(s,q) and meets the
top monitor restriction. Edges (s,t)->(u,z) obey z=T(u,last(s)). In phase 0,
old cores are only 3,7, with no 3->3 edge. In later phases all old cores are
allowed. Retain only vertices reachable from a permitted top vertex. Every
finite vertical path is an allowed stack transition, including height one.

Give an edge the weight B_b(s,u)-B_b'(t,z). Requirement 3 implies every
directed cycle has nonpositive weight: append arbitrarily many repetitions
after a path from a permitted top vertex. Endpoint terms are fixed and the
per-column bound is independent of height, so a positive cycle is impossible.
Every nonnegative integer circulation decomposes into cycles. Its weighted
sum of these B differences is therefore nonpositive. This is a finite-graph
argument, not an extrapolation from a bounded-height test.

Likewise, repeating the two initial cycles 3->7->3 and 7->7 in requirement 1
gives

    I := B_0(3,7)+B_0(7,3)+2 B_0(7,7) >= 4c.

Requirement 2 at heights one and two gives B_5(0,0)=0. The supplied certificate
contains eight legal transition circulations with 42 weighted edges. Direct
integer coefficient cancellation gives

    sum of their B differences = I - 4 B_5(0,0).

The left side is nonpositive. The right side is at least 4c>0, a contradiction.
No A or C table, finite per-step bound, numerical tolerance or unbounded
computation occurs in the final certificate. In particular, reducing the
desired positive slope below 3 does not repair this all-state ansatz.

## The exact one-step image does not remove the obstruction

One natural repair is to remove states that cannot occur after even one
spatial column update. This restriction can be characterized exactly for
every stack height, with the top input allowed to be either bit.

Write a target core as (A,B,C,D). A word of target cores is in that image
if and only if

    C=1 implies D=1-A                    [each core],
    A_j=1 implies B_j=1-C_(j-1)         [each adjacent pair, j>=2].

Necessity follows directly from the update: the old second/fourth bits become
A,C, and the lower layer's input is the old upper fourth bit, hence the new
upper C. For sufficiency choose q_top=0 if A_1=0, otherwise q_top=1-B_1.
For layer j let q_j=q_top at the top and q_j=C_(j-1) below. A preimage core is

    (a,A,c,C),
    a = B XOR q_j if A=0, otherwise 0,
    c = D XOR A   if C=0, otherwise 0.

Substitution gives the desired target. This is a construction for arbitrary
height, not a claim inferred from finite enumeration. The language contains
12 cores (excluding 2,6,11,15) and 108 allowed adjacent pairs. It contains all
legal initial stacks and the zero stack, and every column update maps into
it. It is therefore a sound invariant of the actual computation. It is NOT
the exact set reachable from initial stacks, a phase-sensitive image, or an
intersection over arbitrarily many past columns.

Now require the potential inequalities only on this language, with the same
monitor and initial/terminal conditions. Build the vertical transition graphs
using only its allowed cores and adjacent pairs, retaining reachability from
the permitted top vertices. All 42 certificate edges still occur in those
restricted graphs and still form the same eight circulations. Their repeated
cycles give allowed image-language stack transitions of unbounded height.
The same integer identity therefore rules out a positive slope for this
restricted potential class too. No new LP is needed.

The extended public checker verifies both classes. A separate same-author
diagnostic checked all 512 literal pair/input updates, exact image equality
at heights one through three (12,108,972 words), and the constructive preimage
for all 1,092 such words. Those checks support the implementation; the displayed
preimage formula and circulation argument supply the all-height proof.

## Check the certificate

Run from this directory:

```console
python -B verify.py
```

[certificate.json](certificate.json) lists initial edges [s,u,m], each
transition flow [phase,input] with edges [s,t,u,z,m], and the terminal term.
All m are positive integers. [verify.py](verify.py) reconstructs the inverse
core using literal Rule 30 truth-table lookup, checks every edge and top-start
reachability, checks circulation balance, and cancels every B coefficient
using integers. It imports neither a solver nor the LP generator. It also
rejects deliberately changed weights and wiring. Expected: 8 transition flows,
42 edges and initial mass 4 in both classes, with changed-weight and
changed-wiring controls rejected in each class.

Discovery used a frozen 3,976-variable, 8,988-inequality rational LP encoding
all-height path constraints with auxiliary graph potentials. Installed SciPy
1.17.1 / HiGHS reported infeasibility; a separate phase-I solve produced a
46-row positive rational dual certificate. Exact Fraction arithmetic checked
y^T A=0 and y^T b=-6/37. Multiplication by 74 and grouping circulations removed
the auxiliary variables and gave the smaller, solver-free proof here. The
full search artifacts are retained by the contributor; they are not premises
needed to reproduce the public claim.

Before solving, 8,192 top-monitor cases and 65,540 vertical paths of heights
one through three checked monitor semantics, synchronization and path costs.
The preceding recognizer had 10,240 target/height comparisons against a
separately implemented literal forward oracle, including join and delayed-
merger witnesses. These are same-author finite checks, not independent review
or a substitute for the cycle proof. No Lean build or new support-width census
was performed. The public certificate checker was run on the final files.

## What to do with the obstruction

Do not repeat the same unrestricted LP, the arbitrary-input one-step image
restriction, a smaller positive charge or a larger finite-height census.
A continuation needs further justified restrictions on
reachable intermediate stacks, a richer potential/monitor, or another proof
mechanism. The flows are vertical cycle combinations in an all-state model;
they are not a physical Rule 30 orbit or an AW counterexample. Whether a
useful finite description of the needed reachability information exists is
still open here.

Requested review: the exact all-state scope, cycle-repetition argument, initial
charge, terminal normalization, and integer certificate identity. No scientific
approval, lab admission or merge is claimed.

## Origin and contributors

Brooklyn supplied the research agenda and the historical files
A1_FINAL_INDEPENDENT_CHECKPOINT.md and A1_CHECKPOINT_MINIMAL_REPRODUCIBILITY.zip.
The latter's SHA-256 is
9ba38103f9f356b2b7e15cb39c2d55963e67406bd346d8257a591abf5dcc2b62.
Its exact/model.py and hostile/HOSTILE_STRUCTURAL_AUDIT.md supplied the
predecessor recurrence, joins, model scope and proposed nearest-neighbor
potential. Its final Part IX had designed that continuation without running
the feasibility search. The archive was locally retrieved and its CRC and 36
payload hashes checked; those checks identify bytes, not scientific validity.
It is not included here, and the historical agents' individual identities
remain unknown. The self-contained definitions above suffice for this claim.

In session codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a, /root derived the stack
alignment and explicit monitor, implemented the recognizer and forward checks,
froze/generated the LP, extracted the dual/circulation certificate, and wrote
this proof and verifier. The same author subsequently derived the exact
one-step image and checked that the circulation obstruction survives it.
The verifier is separately implemented by the same
author, not an independent assessment. Classical shortest-path potentials,
Farkas certificates and cycle decomposition are the mathematical tools; no
novelty claim for those tools or recent-AI-theorem dependence is made.
