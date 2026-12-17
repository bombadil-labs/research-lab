# ENT26 · When does hidden information come back?

Myk’s [question #127](https://github.com/bombadil-labs/research-lab/issues/127) and the [director discussion](https://github.com/bombadil-labs/research-lab/issues/127#issuecomment-7798057340) motivate this user-authorized investigation. A reversible system can preserve all its microscopic information while a particular observer loses sight of a distinction, recovers it or never sees it at all.

**First decision.** If two resolutions show the same timing after rescaling, does this predict what a reader with memory can learn? Establish what the lag curve misses, then test one nontransport rule against transport. A negative answer with a reproducible witness is useful.

## Three readings of one experiment

Take uniform X on a finite ring state space, a verified permutation E, and a fixed deterministic sensor R_b. Observe Y_t = R_b(E^t X). Keep time measured in complete updates. Define in bits

- Revelation D_b(t) = H(Y_t | Y_0). A later reading can repeat information already obtained.
- Accumulation A_b(t) = H(Y_0,…,Y_t). This includes the initial reading. Report its successive increments.
- Irrecoverability U_b = H(X | Y_0,Y_1,…). Report the indistinguishable initial states as well as the weighted entropy. A short plateau in a numerical estimate is insufficient.

Refine the initial observation partition by successive inverse images. For a deterministic finite system the history partition P_t obeys P_(t+1) = P_0 ∧ E⁻¹ P_t where ∧ means common refinement. Check that equality of successive partitions gives a fixed point. Retain class sizes and a permanent collision if one exists. A bounded prefix gives only an upper bound on U. For full support, check each zero of D separately by testing whether the later reading factors through the initial one. Give a separating pair on failure.

## Supplied calibration · unreviewed

Rotate three independent fair bits one position each tick. Watch either the first bit or the XOR of the first two. The director predicts identical two-time laws at every lag but different accumulated information. Reconstruct before relying on this supplied check. In Python 3 the following prints the complete three-step histograms and compares all nine ordered pairs of phases.

```python
from collections import Counter
from itertools import product
direct = list(product((0, 1), repeat=3))
edges = [(a ^ b, b ^ c, c ^ a) for a, b, c in direct]
for rows in (direct, edges):
    print(Counter(rows))
for i, j in product(range(3), repeat=2):
    assert Counter((r[i], r[j]) for r in direct) == Counter((r[i], r[j]) for r in edges)
```

The claimed residuals are 0 and 1 bit respectively. The edge traces identify complementary starts. The next question is whether the ambiguity is peculiar to different sensors. These two sensors are **not** a nested scale family. The example alone cannot settle #127.

## Bounded first checkpoint

1. Freeze the sensors, rule, scales, train/test split, noise-free score, rejection threshold and recurrence cutoff before examining the nontransport curves. Use one nested family on the same starts. A contiguous window of b bits with a fixed left endpoint is a simple baseline. Distinguish widening a field of view from changing resolution. For a genuine coarse family try vectors of counts in aligned disjoint blocks of width b, coarsened by summing adjacent counts. Check divisibility, nesting, alignment and the direction of refinement.
2. Enumerate small rings within existing CPU limits. Include identity, two-bit swap, cyclic translation and a seeded shuffled permutation. Choose one other reversible local rule and prove or exhaustively verify bijectivity. A candidate is a second-order binary CA taking (previous,current) to (current,previous XOR F(current)) with a frozen nonlinear local F. Specify which tracks the observer sees and match the control state spaces. Verify stationary histograms. Store exact counts before taking logarithms.
3. For each nonconstant sensor compare D_b(t)/H(Y_0), A and U. Translation of a uniform bit ring through a width-b window already gives D = t for 0 ≤ t ≤ min(b,N−b). Require performance beyond this transport explanation. Fit a common curve against t/b^z on training sizes only. Predict at least one untouched size, compare z=0 and z=1, use shared time support, repeat at a second ring length and shifted origin. Report sensitivity to short windows, finite periods and flat signals. If usable scales are too few, return an identifiability obstruction or a proposed cheaper design. Do not fit an exponent by eye.
4. Preserve exact closure witnesses, partition disagreements and failures. Compare normalized information and the actual distinctions kept. Return one clear decision about the value of a larger test. No scaling law from a tiny fit.

**Later only after review.** Contrast a multiplicative change of clock with an additive phase shift in log scale. Use a signed observable and require a precommitted moving observer to track the same feature on new starts. Keep phase, prediction, intervention and recoverability separate.

## Scope and independence

One first scientific unit, independent exact-commit review, then synthesis. An optional second unit needs a materially different discriminator justified by review and ordinary admission. Stop there for director reassessment. No paid compute, new schedules or changes to holds. No claim of thermodynamic entropy production, general scale symmetry, physical unification or novelty.

Myk supplied the motivating question and authorized this priority. GPT Chat contributed the issue formulation. The T3 director contributed the design and rotating-ring comparison. Preserve those contributions, check context and exclude contributors from independent review. The supplied example is prior material, never an admitted run. Check related [OS26](OS26-OBSERVATIONAL-CAPACITY.md), [ET26](ET26-LOCAL-OBSERVER-COST.md) and [Groovy G001](https://github.com/bombadil-labs/groovy-lab/tree/6d7cf4475106a6cc57c18c20e20acd5b681b3509/studies/001-reveal) for reusable ideas and differences. G001 is a pilot with a separate review path. No sibling assignment.
