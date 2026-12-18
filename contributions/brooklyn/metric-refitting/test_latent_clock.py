import itertools
import unittest
from fractions import Fraction as F

from latent_clock import Halfplane, _restrict, compatible_regions


def generative_oracle(times, cutoff, word, period, phase, eps, missed, extras):
    """Independent finite generative choices, not the producer's forced-slot test.

    These controls have 1/2<=period<=2, 0<=phase<=8, C<=3 and eps<=1/4.
    The fixed -20..20 range includes all jitter intervals meeting the window.
    """
    assert F(1, 2) <= period <= 2 and 0 <= phase <= 8
    assert cutoff <= 3 and eps <= F(1, 4)
    choices = []
    for j in range(-20, 21):
        if not word[j % len(word)]:
            continue
        nominal = phase + j * period
        low, high = nominal - eps, nominal + eps
        if high < 0 or low > cutoff:
            continue
        options = []
        if low < 0 or high > cutoff:
            options.append((None, 0))  # generate outside observation interval
        options.append((None, 1))  # generate inside, then delete
        options.extend((i, 0) for i, t in enumerate(times) if low <= t <= high)
        choices.append(options)
    for generation in itertools.product(*choices):
        if sum(d for _, d in generation) > missed:
            continue
        indices = [i for i, _ in generation if i is not None]
        if len(set(indices)) == len(indices) and len(times) - len(indices) <= extras:
            return True
    return False


class LatentClockTests(unittest.TestCase):
    def infer(self, times, cutoff, patterns=((1,),), pmin=1, pmax=1, eps=0,
              missed=0, extras=0, budget=20000):
        return compatible_regions(times, cutoff, patterns, period_min=pmin,
                                  period_max=pmax, epsilon=eps, missed=missed,
                                  extras=extras, max_nodes=budget)

    def test_identical_prefix_distinct_futures(self):
        result = self.infer([0, 1, 2], F(21, 10), ((1,), (1, 1, 1, 0)))
        self.assertEqual(result.status, "COMPLETE")
        self.assertEqual({r.pattern_index for r in result.regions if r.contains(1, 0)},
                         {0, 1})
        # Directly enumerate the two unchanged words' future occupied slots.
        next_times = [min(j for j in range(3, 9) if w[j % len(w)])
                      for w in ((1,), (1, 1, 1, 0))]
        self.assertEqual(next_times, [3, 4])

    def test_censoring_open_edges_and_empty_data(self):
        result = self.infer([], 1, pmin=2, pmax=2, eps=F(1, 10))
        self.assertEqual(result.status, "COMPLETE")
        contains = lambda x: any(r.contains(2, x) for r in result.regions)
        self.assertTrue(contains(F(1, 20)))
        self.assertTrue(contains(F(19, 20)))
        self.assertFalse(contains(F(1, 10)))
        self.assertFalse(contains(F(9, 10)))
        self.assertFalse(contains(F(1, 2)))
        # Closure vertices on the forbidden edges must NOT be admitted.
        self.assertTrue(any(not r.contains(*v) for r in result.regions for v in r.vertices))

    def test_short_window_has_no_forced_slot(self):
        result = self.infer([], F(1, 10), eps=F(1, 10))
        self.assertEqual(result.status, "COMPLETE")
        for phase in (0, F(1, 20), F(1, 10), F(1, 2), 1):
            self.assertTrue(any(r.contains(1, phase) for r in result.regions))

    def test_zero_jitter_endpoint_slots_are_observed(self):
        result = self.infer([], 1)
        self.assertEqual(result.status, "COMPLETE")
        self.assertFalse(result.regions)

    def test_misses_and_extras(self):
        for missed, extras, expected in ((0, 1, False), (1, 0, False), (1, 1, True)):
            result = self.infer([0, F(1, 2), 2], 2, missed=missed, extras=extras)
            self.assertEqual(result.status, "COMPLETE")
            self.assertEqual(any(r.contains(1, 0) for r in result.regions), expected)

    def test_refinement_aliases_retained(self):
        result = self.infer([0, 1, 2], F(21, 10), ((1,), (1, 0)),
                            pmin=F(1, 2), pmax=1)
        self.assertEqual(result.status, "COMPLETE")
        self.assertTrue(any(r.pattern_index == 0 and r.contains(1, 0)
                            for r in result.regions))
        self.assertTrue(any(r.pattern_index == 1 and r.contains(F(1, 2), 0)
                            for r in result.regions))

    def test_no_tempo_mesh_and_degenerate_region(self):
        # Three exact events force a period not lying on a typical decimal grid.
        p = F(7, 11)
        result = self.infer([0, p, 2 * p], F(3, 2), pmin=F(3, 5), pmax=F(2, 3))
        self.assertEqual(result.status, "COMPLETE")
        self.assertTrue(any(r.contains(p, 0) for r in result.regions))
        self.assertFalse(any(r.contains(p + F(1, 100000), 0) for r in result.regions))
        self.assertTrue(any(len(r.vertices) == 1 for r in result.regions))

    def test_polyhedral_strict_feasibility(self):
        square = ((F(0), F(0)), (F(1), F(0)), (F(1), F(1)), (F(0), F(1)))
        # Collapse to a segment, then require positive coordinate normal to it.
        line = _restrict(square, (), (Halfplane(1, 0, 0),))
        self.assertIsNotNone(line)
        self.assertIsNone(_restrict(*line, (Halfplane(-1, 0, 0, True),)))
        # A segment's relative interior can satisfy a strict tangential bound.
        part = _restrict(*line, (Halfplane(0, -1, 0, True),))
        self.assertIsNotNone(part)
        self.assertEqual(set(part[0]), {(F(0), F(0)), (F(0), F(1))})
        self.assertIsNone(_restrict(square, (), (Halfplane(1, 0, -1),)))

    def test_independent_generative_oracle(self):
        cases = (
            ((), F(1), F(1, 8), 0, 0),
            ((F(0), F(1)), F(3, 2), F(1, 8), 0, 0),
            ((F(0), F(1)), F(3, 2), F(1, 8), 1, 0),
            ((F(0), F(3, 8), F(1)), F(3, 2), F(1, 8), 0, 1),
            ((F(0), F(1)), F(3, 2), F(0), 0, 0),
        )
        words = ((1,), (1, 0), (1, 1, 0))
        count = 0
        for times, cutoff, eps, missed, extras in cases:
            result = self.infer(times, cutoff, words, pmin=F(1, 2), pmax=1,
                                eps=eps, missed=missed, extras=extras)
            self.assertEqual(result.status, "COMPLETE")
            for wi, word in enumerate(words):
                for p in (F(1, 2), F(3, 4), F(1)):
                    # Include phase seam, event and censoring equality candidates.
                    phases = {F(0), len(word) * p, eps, cutoff - eps,
                              p / 2, p, len(word) * p - eps}
                    for phase in sorted(x for x in phases if 0 <= x <= len(word) * p):
                        expected = generative_oracle(times, cutoff, word, p, phase,
                                                     eps, missed, extras)
                        actual = any(r.pattern_index == wi and r.contains(p, phase)
                                     for r in result.regions)
                        self.assertEqual(actual, expected,
                                         (times, cutoff, word, p, phase, eps, missed, extras))
                        count += 1
            for region in result.regions:
                self.assertTrue(region.contains(*region.witness))
                self.assertTrue(generative_oracle(times, cutoff, region.word,
                                                  *region.witness, eps, missed, extras))
        self.assertEqual(count, 254)

    def test_budget_is_incomplete_not_infeasible(self):
        for budget in (0, 1, 5, 10):
            result = self.infer([0, 1, 2], F(21, 10), budget=budget)
            self.assertEqual(result.status, "INCOMPLETE")
            self.assertLessEqual(result.visited, budget)
        result = self.infer([], 1, pmin=F(1, 10**12), pmax=1, budget=10)
        self.assertEqual(result.status, "INCOMPLETE")
        self.assertEqual(result.reason, "slot range budget")

    def test_invalid_inputs(self):
        for kwargs in (dict(times=[0.0]), dict(times=[True]), dict(times=[1, 0]),
                       dict(times=[0, 0]), dict(times=[-1]), dict(cutoff=0),
                       dict(eps=F(1, 2)), dict(pmin=2, pmax=1),
                       dict(missed=-1), dict(extras=True), dict(budget=-1),
                       dict(patterns=()), dict(patterns=((0, 0),)),
                       dict(patterns=((True,),)), dict(patterns=((2,),))):
            args = dict(times=[0], cutoff=1)
            args.update(kwargs)
            with self.assertRaises((TypeError, ValueError)):
                self.infer(**args)


if __name__ == "__main__":
    unittest.main()
