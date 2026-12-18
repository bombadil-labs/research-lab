# Quantitative cost and a sharp lift-or-restrict alternative

The finite-region lift now gives a density-based choice: either lift a
region while retaining nearly the original sharp-edge density, or restrict
to its complement and increase that density. This note proves the choice
and gives sufficient parameter bounds. Those bounds expose a substantial
depth cost; they do not yet establish an affordable long tower.

The source models are Cedric Pilatte,
[arXiv:2604.26564v1, Section 3, Lemma 3.2, and Appendix A.2, Lemma A.3](https://arxiv.org/html/2604.26564v1).
We use the previously proved quadratic region and exception estimates,
not either source lemma with its scalar constants unchanged. No novelty
claim or new arithmetic cancellation estimate is made.

**Follow-up:** [QUADRATIC-ITERATION.md](QUADRATIC-ITERATION.md) proves the
conditional finite iteration proposed below and audits its cost. This
particular sufficient prescription falls short of the centering scales;
the proposed next step at the end of this note is now completed there.

## Density split using the original sharp graph

Assume all hypotheses of [QUADRATIC-REGION-LIFT.md](QUADRATIC-REGION-LIFT.md)
with `L>=1`. Write

```text
N=|A|,
d=|Q_0|/(N M^2),        delta<=d<=1,
kappa=3 delta^5/200000, alpha=kappa/2,
Delta=8M^2 E_v+E_p+8E_t.
```

The upper bound on `d` follows from sharp target uniqueness. Keep
`Q_0` as the original directed `R_1` graph; `Q` is its symmetric closure
and `R` the symmetric retained graph. For any set `W subset A`, let
`Q_0[W]` denote edges with both endpoints in `W`.

Choose a breadth-first ball `S=V_j`, `j<L`, whose directed `R` boundary
has at most `|R|/L` edges, as in the region note. Put `T=A minus S` and
`F_S=|(Q_0 intersect R)[S]|`. The existing fixed roots lift `S` and
preserve all these `F_S` edges with their original `R_1` budgets.
Moreover `|S|>=alpha N` and

```text
F_S+|Q_0[T]| >= |Q_0|-|R|/L-Delta
              >= (d-rho)N M^2,
rho=1/L+Delta/(N M^2).                              (1)
```

To check the loss accounting, partition `Q_0` into edges internal to
`S`, internal to `T`, and crossing the cut. Crossing edges in `R` cost
at most `|R|/L`. Crossing edges outside `R` and missing internal-`S`
edges are disjoint subsets of `Q minus R`, so their combined cost is
at most `Delta`, not twice that budget. Also `|R|<=|Q|<=N M^2`, since
the symmetric graph still has sharp target uniqueness. No symmetry of
`Q_0` is assumed. Both edge orientations are counted throughout.

**Alternative.** Let `0<epsilon<delta` and suppose

```text
rho <= epsilon alpha/2.                             (2)
```

Then at least one of the following holds:

- The lifted set `S`, of size at least `alpha N`, has at least
  `(d-epsilon)|S|M^2` preserved sharp edges.
- The nonempty proper subset `T` has size at most `(1-alpha)N`, and

```text
|Q_0[T]|/(|T|M^2)
 > d+epsilon |S|/(2|T|)
 >= d+epsilon alpha/[2(1-alpha)].                   (3)
```

Indeed, if the first conclusion fails, substitute
`F_S<(d-epsilon)|S|M^2` into (1). Because
`rho N<=epsilon alpha N/2<=epsilon |S|/2`, the result is (3).
It also forces `T` to be nonempty. Thus if `S=A`, the lift conclusion
necessarily holds. The restriction keeps the same original phases and
sharp graph on `T`; it does not spend another reversal factor.

For a relative density loss at most `theta`, taking
`epsilon<=theta delta` suffices. This is a genuine density alternative;
the earlier seed lower bound alone was not an internal-density estimate.

## Uniform budgets for finite depth

Here are sufficient conditions that pay the region theorem and (2).
All constants below are independent of the finite depth. Let `K>=1`
be one absolute constant large enough for the two estimates in
QUADRATIC-COVERING.md to hold simultaneously:

```text
I_C <= K N C^9 eta_C^(-5),
L_C <= K N [M+C^9 eta_C^(-5)].                       (4)
```

This retains the original estimates' absolute constant; it is not a
numerically certified value for it. Use `Lambda=12288` and set

```text
C_k=16 Lambda^k (0<=k<=L),       C_star=16 Lambda^(L+1),
eta=delta^4/5000*(tau/2)^L,      eta_star=tau eta/2.
```

The parameter family has `L+2` members. At `C_k` use `eta_C=eta`, and
at `C_star` use `eta_C=eta_star`. Define

```text
F=sum_C C^9 eta_C^(-5),          F_star=C_star^9 eta_star^(-5),
J=23400*64^3+210600*64^5,        H_budget=16K+J.
```

Since the first part is a geometric sum,

```text
F/F_star
 =1+(tau/2)^5 sum_(k=0)^L Lambda^(9(k-L-1))
 <=1+(tau/2)^5/(Lambda^9-1)<2.                      (5)
```

With at least `kappa M` candidate primes, (4) and the exception formulas
give

```text
E_v/N <= K F/(kappa M),
E_t/(N M^2) <= K tau/kappa * [L+2+F/M],
E_p/(N M^2) = G/M,
G=sum_C [23400(64C)^3/(tau eta_C)
        +210600(64C)^5/(tau^2 eta_C^2)].             (6)
```

The equality for `E_p` uses the thresholds
`T_(1,C)=tau eta_C M/100`, `T_(2,C)=(tau eta_C M)^2/100`.
We can bound `G<=JF`: all `eta_C>=eta_star`, and
`sum_C C^a<2C_star^a` for `a=3,5`. Also
`eta_star<=tau/2`, since `eta<=1`. Therefore, writing
`a_3=23400*64^3` and `a_5=210600*64^5`,

```text
G <= a_3 C_star^3 eta_star^(-2)
     +(a_5/2) C_star^5 eta_star^(-4)
  <= J F_star <= JF.                                (7)
```

This argument does not assert `eta_C<=tau/2` at the nonterminal levels,
which can be false, in particular for `L=0` and small `tau`.
Using `tau<=1` and `kappa<=1` in (6)-(7) yields

```text
Delta/(N M^2)
 <= H_budget F/(kappa M)+8K tau(L+2)/kappa.          (8)
```

For any target `0<zeta<=1`, it is sufficient to choose

```text
0<tau<=min(1,zeta kappa/[16K(L+2)]),
M >= max(100/delta^2,
         8K F/kappa^2,
         2H_budget F/(kappa zeta),
         2(2C_star+1)/eta_star),
h >= 1000 P^2 (512C_star)^2.                        (9)
```

Then the initial density threshold, seed-survival bound, terminal size
and smallness conditions all hold, and `Delta<=zeta N M^2`.
These are conditions on the actual number of available primes in
`[P,2P]`, not permission to choose `M` independently of that interval.

For the alternative (2), a concrete sufficient choice is

```text
L >= 4/(epsilon alpha),       zeta=epsilon alpha/4,  (10)
```

followed by (9). Indeed `1/L+zeta<=epsilon alpha/2`. Equations (5)-(10)
are uniform in `N` and in the supplied phase configuration.

## Cost exposed by the calculation

The terminal factor has the exact logarithm

```text
log F_star = 9log16+9(L+1)logLambda+5log10000
             +20log(1/delta)+5log(1/tau)
             +5L log(2/tau).                       (11)
```

For fixed positive `delta,zeta`, choosing `tau` at its upper bound in
(9) gives

```text
log F_star = 5L log L+O_(delta,zeta,K)(L)
  as L tends to infinity.                          (12)
```

Thus this sufficient prime-count prescription has a depth cost of
order `exp(O(L log L))`, with its explicit leading contribution shown
in (11). The separate precision requirement on `h/P^2` is exponential
in `L`. These describe this construction's sufficient budgets, not
necessary lower bounds for every possible proof or an impossibility
theorem. In the joint choice (10), `epsilon` and `zeta` may change with
`L`; use (11) directly rather than treating those constants as fixed.

The restriction branch strictly increases density, and sharp geometry
caps that density at one. This is useful for a future iteration argument,
but that argument must track the parameter floor, available prime count,
physical precision, vertex losses and successive lift errors. This note
does not claim that the required costs fit the intended short-interval
regime or the number of lifts needed for arithmetic cancellation.

## Controls, remaining work and attribution

The split (1) pays for missing internal edges as well as the boundary.
Ignoring either term would yield an unjustified density claim. Using
only the symmetrized graph's `R_2` density would also leave a tolerance
change to pay at the next iteration; the alternative deliberately tracks
preserved edges of the original `R_1` graph.

A supplied configuration meeting the region and numerical hypotheses
but satisfying neither alternative would refute the claim. The bounded
study stops at the density split and sufficient cost calculation. Next,
audit a finite iteration with a fixed lower density floor: determine
whether restrictions must terminate in a useful lift, how many vertices
can be lost, and whether repeated lifts meet the actual scale budget.
Long propagation in the required regime, global structure, full
nilsequence control, weighted RMS centering and the full twisted moment
M remain unproved. No Liouville correlation estimate is established.

Brooklyn supplied the research direction. In source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` formulated the
density alternative and sufficient parameter choices;
`/root/binary_transfer_audit` checked the geometric sums, budget constants
and depth dependence; `/root/triple_obstruction` checked the directed
density split and removed a duplicate exceptional-loss charge. They are
preparation contributors, not independent lab reviewers. The source
lift-or-restrict framework remains attributed to Pilatte and its cited work.

Requested lab check: verify the disjoint loss accounting in (1), the
strict restriction increment, the terminal bound for `G`, and (9)-(12).
Evidence is a written deduction with contributor checks, not a numerical
experiment, formal build or independent lab validation. No canonical
lab state, admission or Chowla proof is claimed.
