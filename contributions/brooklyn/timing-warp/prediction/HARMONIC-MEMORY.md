# Certified retuning of harmonic memory

Brooklyn's adaptive-rhythm question asks for a frequency-adapting oscillator
that learns harmonic structure and phase-dependent response from recurring
events. Frequency selection remains unresolved in the timing studies.
This note addresses a narrower computational requirement: reevaluating past
harmonic evidence at a changed candidate frequency without replaying every
event.

Ordinary harmonic state cannot support this operation exactly. Additional
age moments support an approximation with an explicit deterministic error,
exact causal updates, and bounds for comparing any declared finite set of
candidate frequencies. This is an application of classical Taylor expansion
and moment transport, not a novelty claim, tracker-convergence theorem or
empirical result. Independent mathematical review is requested.

## Exact state and observation contract

There are finitely many events up to each current time t, at times t_j<=t,
with known nonnegative weights a_j. Fix decay rate gamma>=0, an anchor
angular frequency omega0, integer H>=1, harmonic orders k=1,...,H, and
integer L>=0.
Use retrospective constant-frequency phase, relative to the current time:

    F_k(omega,t)
      = sum_j a_j exp(-gamma*(t-t_j)) exp(-i*k*omega*(t-t_j)).
    W(t) = sum_j a_j exp(-gamma*(t-t_j)).

The target is F_k/W when W>0. Empty history is explicitly unavailable.
Finite nonnegative input sums suffice; no noise or periodicity assumption.
An infinite past would require convergence of all used weighted moments.

Changing omega reinterprets the past with one constant frequency. This is
different from integrating a time-varying phase along its historic path.

## Why ordinary harmonic state cannot be exactly retuned

Take omega0>0 and T=2*pi/omega0. At the same current time t, compare:
A: one event of weight1 at age u;
B: one event of weight exp(gamma*T) at age u+T.

Both have exactly the same W and every F_k(omega0,t), for all integer k.
At omega0+delta their kth coefficients differ by exp(-i*k*delta*T).
They therefore differ for generic delta. Appending identical common events
preserves the collision.

Thus a state containing only these harmonic sums and W cannot implement
exact retrospective retuning for all allowed inputs. This is a specific
state-sufficiency obstruction, not an impossibility for all finite machines,
timestamp storage, or algorithms with additional moment state.
For gamma=0 the example already uses equal unit weights.

## Additional moments give a deterministic error certificate

Write u_j=t-t_j, z_k=gamma+i*k*omega0. Maintain complex moments

    B_(k,l)(t) = sum_j a_j exp(-z_k*u_j) u_j^l/l!,
                    l=0,...,L,

and real nonnegative moments

    A_l(t) = sum_j a_j exp(-gamma*u_j) u_j^l/l!,
                    l=0,...,L+1.

Thus A_0=W. Define, for any real delta,

    Fhat_k(omega0+delta,t)
       = sum_(l=0)^L (-i*k*delta)^l B_(k,l)(t).

Then, exactly,

    |F_k(omega0+delta,t)-Fhat_k(omega0+delta,t)|
       <= |k*delta|^(L+1) A_(L+1)(t).                 (1)

Proof: Taylor's integral remainder for exp(-ix), along real x, has modulus
at most |x|^(L+1)/(L+1)!, because every derivative of exp(-ix) has modulus1.
Apply this at x=k*delta*u_j, multiply by a_j exp(-gamma*u_j), and sum.
No unproved probabilistic independence or asymptotic approximation is used.

After division by W>0 the bound is a certificate for normalized coherence.
It holds simultaneously for every real delta at each t. A frequency chosen
from the data is consequently covered by the same deterministic bound.
A large bound is uninformative, not a pass. More fixed anchors or moments
can be maintained from initialization. Adding them later requires retained
history or a separately justified reconstruction; the existing truncated
state does not supply missing higher moments or new anchors for free.

If all current event ages are <=U, the normalized error is at most

    (|k*delta| U)^(L+1)/(L+1)!.

Do not use this age bound for an untruncated exponential history.
The maintained A_(L+1)/W remains the valid data-dependent bound there.
A hard window needs explicit removal of expired contributions; its cost
is not hidden in this exponential-memory construction.

## Exact causal updates of the augmented state

For an interval Delta>=0 containing no event, the binomial identity gives

    B_(k,l)(t+Delta)
      = exp(-z_k*Delta)
        sum_(r=0)^l Delta^(l-r)/(l-r)! B_(k,r)(t).      (2)

The A_l update is the same expression with z_k replaced by gamma.
At a new event, add its weight only to B_(k,0) and A_0; higher moments
receive zero because the new event has age0. Simultaneous events may be
combined by adding their weights. Initial empty states are zero.

Equivalently, between events, dot B_(k,0)=-z_k B_(k,0) and
dot B_(k,l)=B_(k,l-1)-z_k B_(k,l) for l>=1, with the analogous real cascade.
The finite-event update (2), not a numerical ODE solver, is the specified
exact mathematical operation. It follows directly by replacing u_j with
u_j+Delta. Hence the state always represents the actual past, despite
changes in the frequency at which the polynomial is evaluated.

With direct triangular updates, storage is H(L+1) complex and L+2 real
scalars; work per event is O(H(L+1)^2+(L+2)^2), plus exponentials and the
evaluation of time-gap powers. Evaluating all H orders at one frequency
costs O(H(L+1)) arithmetic operations by Horner evaluation. These are
real/complex arithmetic counts, not finite-precision or real-time benchmarks.

Anchors and gamma stay fixed. Replacing an anchor by an approximate retuned
state and repeatedly recentering would accumulate error; no such procedure
is covered. Multiple fixed anchors are allowed with proportional storage.
Floating arithmetic would need a separate accumulated rounding-error budget.

## Candidate comparison without hiding approximation error

For a nonempty finite candidate set G and W>0, let
h_k(omega)=Fhat_k(omega,t)/W and let
e_k(omega) be the normalized bound from (1). Choose a declared score

    S(omega) = sum_(k=1)^H v_k |F_k(omega,t)/W|^2,

where v_k>=0 and sum v_k=1. This is a possible computational objective,
not an identification of musical beat, meter or the perceptually correct
clock. In particular, harmonic aliases can score equally well.

Since |F_k/W|<=1, the following bounds hold simultaneously on G:

    lower(omega) = sum_k v_k max(0, |h_k|-e_k)^2,
    upper(omega) = sum_k v_k min(1, |h_k|+e_k)^2.

They follow from the triangle inequality and nonnegative weights. Retain

    G_keep = {omega in G: upper(omega)>=max_(eta in G) lower(eta)}.

Every exact maximizer of S on G is in G_keep: its upper bound is at least
its true score, which is at least every other lower bound. Thus a singleton
G_keep certifies the unique winner of this specified finite comparison;
multiple candidates remain unresolved. This is an arithmetic approximation
certificate, not statistical confidence in a true rhythm. It says nothing
about candidates outside G.

Disjoint score intervals certify a strict ordering; overlapping intervals
do not certify one by this rule. A larger moment order or more fixed anchors,
properly initialized as above, may tighten the bounds. Neither resolves a
genuine tie in the exact score.
No clock-selection performance is asserted by choosing this objective.

## Jitter does not have a variance-only falloff

The target is coherent phase evidence, not literal physical resonator energy.
For a fixed number N>=1 of events t_j=j*T+J_j at omega=2*pi/T, take unit
weights with gamma=0 and evaluate after all N events have arrived. This is
not a random subset selected by a fixed observation-window cutoff.
If J_j are iid and psi(v)=E exp(-iv J_j), then

    E |F_k/N|^2 = 1/N + (1-1/N)|psi(k*omega)|^2.

This follows by splitting diagonal and off-diagonal pairs in the squared
sum. For Gaussian jitter of variance sigma^2, |psi(k*omega)|^2 is
exp(-(k*omega*sigma)^2). However, a common random offset J_j=J with the
same marginal Gaussian law gives |F_k/N|^2=1 exactly. Therefore marginal
jitter variance alone does not determine a universal harmonic falloff.
The iid expression must not be used after fitting a clock to the same
events without a further argument. General jitter laws can have spectral
zeros and revivals rather than a monotone Gaussian penalty.

A kth harmonic treats phase locations separated by 2*pi/k identically.
Independent strengths at different rational locations require combined
modes or additional phase-dependent state; they are not supplied by one
harmonic amplitude. This construction supplies evaluable harmonic evidence,
not that final nonnegative hitbox field or its choice of bandwidth/prior.

## Sources, validation and requested review

[Righetti, Buchli and Ijspeert2006](https://www.robotcub.org/misc/papers/06_Righetti_Buchli_Ijspeert.pdf),
section2.1, equations3,4,7,8 and the opening of2.2 were read, plus the
discussion of multiple attraction basins. Their frequency rule is
dot omega=-epsilon F sin(phi), coupled to the forced oscillator.
Its convergence argument uses a perturbation expansion and a stated
small-remainder hypothesis; no arbitrary-jitter guarantee is adopted here.
It does not directly specify the user's entire learned harmonic gate.

The pinned [OpenAI November24 Fourier package](https://github.com/openai/math/blob/0a7d702ba75db81ba09de7600adeefcd637588c1/preprints/The-logarithmic-exponent-of-finite-Fourier-transforms-November-24-2026/README.md)
was reread only at the README interface. Its gate-count claim concerns full
finite-group linear transforms over appropriate fields. Arbitrary real
event ages and off-grid candidate frequencies do not instantiate that input
by themselves. Quantizing them would incur a separate error and is not
performed here. No claimed practical acceleration or imported proof.

The construction and comparison bounds use classical Taylor remainder,
the binomial identity and triangle inequalities. The authors checked the
written derivation and boundary cases; there is no supplied implementation,
numerical experiment, formal compilation, independent review or practical
speedup measurement. Floating-point error remains an additional obligation.

Please review the state collision, factorial normalization, event-gap and
impulse updates, simultaneous remainder bound, and candidate-retention rule.
The larger question still needs an explicit adaptive frequency/phase-field
model, its alias behavior, and a new confirmation protocol before a tracking
or denoising claim. This note does not alter any frozen recording selection,
empirical score, or correction algorithm in this contribution.

Brooklyn Rose Ludlow supplied the original adaptive-rhythm direction.
The original conversation and drawing were inspected during external
preparation but are not reproduced here; they motivate the question rather
than serve as data for the proof. Within source session
`codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a`, `/root` derived,
checked and prepared this note. Righetti, Buchli and Ijspeert are credited
for the cited adaptive-oscillator background, and OpenAI for its separate
Fourier-complexity source; neither supplies or validates this construction.
No subagent contribution or lab admission is claimed.
