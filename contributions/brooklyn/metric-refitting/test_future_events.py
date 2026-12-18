import itertools
import unittest
from fractions import Fraction as F

from future_events import forecast_events, _project
from latent_clock import Halfplane


def emission_oracle(times, cutoff, word, period, phase, eps, dp, ep, df, tau):
    """Enumerate labeled emissions/deletions at a fixed clock, without clipping.

    The fixed range covers these tests: p>=1/2, phase<=3, eps<=1/8, tau<=8.
    Endpoint/interior category existence is exact; no sampled time grid is used.
    """
    assert period >= F(1, 2) and phase <= 3 and eps <= F(1, 8) and tau <= 8
    if tau <= cutoff:
        return False
    choices = []
    for j in range(-20, 21):
        if not word[j % len(word)]:
            continue
        left, right = phase + j * period - eps, phase + j * period + eps
        if right < 0 or left > tau:
            continue
        options = []
        if left < 0:
            options.append((None, 0, 0))
        if dp and left <= cutoff and right >= 0:
            options.append((None, 1, 0))
        if df and right > cutoff and left < tau:
            options.append((None, 0, 1))
        options.extend((i, 0, 0) for i, t in enumerate(times) if left <= t <= right)
        if left <= tau <= right:
            options.append((len(times), 0, 0))
        choices.append(options)
    for history in itertools.product(*choices):
        labels = [i for i, _, _ in history if i is not None]
        if (labels.count(len(times)) == 1 and len(labels) == len(set(labels))
                and len(times) + 1 - len(labels) <= ep
                and sum(a for _, a, _ in history) <= dp
                and sum(b for _, _, b in history) <= df):
            return True
    return False


class ForecastTests(unittest.TestCase):
    def infer(self, times, cutoff, words=((1,),), pmin=1, pmax=1, eps=0,
              dp=0, ep=0, df=0, budget=50000):
        return forecast_events(times, cutoff, words, period_min=pmin,
                               period_max=pmax, epsilon=eps, missed=dp,
                               extras=ep, future_missed=df, max_nodes=budget)

    def test_ambiguous_prefix_preserves_disconnected_futures(self):
        result = self.infer([0, 1, 2], F(21, 10), ((1,), (1, 1, 1, 0)))
        self.assertEqual(result.status, "COMPLETE")
        self.assertEqual({(f.interval.lower, f.interval.upper) for f in result.forecasts},
                         {(F(3), F(3)), (F(4), F(4))})
        self.assertTrue(all(f.interval.lower_closed and f.interval.upper_closed
                            for f in result.forecasts))
        self.assertFalse(any(f.interval.contains(F(7, 2)) for f in result.forecasts))
        self.assertEqual(result.minimax(), (F(7, 2), F(1, 2)))

    def test_pending_boundary_slot_and_no_double_emission(self):
        for times, expected in (([], True), ([0], False)):
            result = self.infer(times, F(1, 2), pmin=3, pmax=3, eps=1)
            self.assertEqual(result.status, "COMPLETE")
            self.assertEqual(any(f.contains(3, 0, F(3, 4)) for f in result.forecasts),
                             expected)
        self.assertTrue(any(f.contains(3, 0, 2) for f in result.forecasts))

    def test_cutoff_closed_and_separate_omission_budgets(self):
        for dp, df in itertools.product(range(2), repeat=2):
            result = self.infer([], 1, pmin=2, pmax=2, dp=dp, df=df)
            self.assertEqual(result.status, "COMPLETE")
            at = lambda t: any(f.contains(2, 0, t) for f in result.forecasts)
            self.assertEqual(at(2), dp == 1)
            self.assertEqual(at(4), dp == 1 and df == 1)
            self.assertFalse(at(1))
            self.assertFalse(at(6))

    def test_aliases_and_prefix_extras(self):
        result = self.infer([0, F(3, 8), 1, 2], F(21, 10), ((1,), (1, 0)),
                            pmin=F(1, 2), pmax=1, ep=1)
        self.assertEqual(result.status, "COMPLETE")
        self.assertTrue(any(f.region.pattern_index == 0 and f.contains(1, 0, 3)
                            for f in result.forecasts))
        self.assertTrue(any(f.region.pattern_index == 1 and f.contains(F(1, 2), 0, 3)
                            for f in result.forecasts))

    def test_exact_nonmesh_period(self):
        p = F(7, 11)
        result = self.infer([0, p, 2*p], F(3, 2), pmin=F(3, 5), pmax=F(2, 3))
        self.assertEqual(result.status, "COMPLETE")
        self.assertEqual({(f.interval.lower, f.interval.upper) for f in result.forecasts},
                         {(3*p, 3*p)})

    def test_projection_strict_extremal_faces(self):
        hull = ((F(1), F(0)), (F(2), F(0)))
        # A segment open at p=1, closed at p=2.
        interval = _project(hull, (Halfplane(-1, 0, -1, True),), 1, F(0), F(1, 2))
        self.assertEqual((interval.lower, interval.upper), (1, 2))
        self.assertFalse(interval.lower_closed)
        self.assertTrue(interval.upper_closed)
        # If the objective is constant along an open segment, its endpoint is
        # still attained by interior parameter points.
        interval = _project(hull, (Halfplane(-1, 0, -1, True),), 0, F(1), F(1, 2))
        self.assertEqual((interval.lower, interval.upper), (F(1, 2), 1))
        self.assertFalse(interval.lower_closed)
        self.assertTrue(interval.upper_closed)
        interval = _project(hull, (Halfplane(1, 0, 2, True),), 1, F(0), F(1, 2))
        self.assertFalse(interval.upper_closed)

    def test_continuum_projection_with_open_censoring_bound(self):
        # With zero jitter and no events in [0,1], period 2 gives next event
        # anywhere in (1,2), with both endpoints excluded.
        result = self.infer([], 1, pmin=2, pmax=2)
        self.assertEqual(result.status, "COMPLETE")
        self.assertTrue(result.forecasts)
        self.assertEqual({(f.interval.lower, f.interval.upper,
                           f.interval.lower_closed, f.interval.upper_closed)
                          for f in result.forecasts}, {(1, 2, False, False)})
        self.assertEqual(result.minimax(), (F(3, 2), F(1, 2)))

    def test_fixed_clock_emission_oracle(self):
        cases = (((), F(1, 2), F(1, 8), 0, 0, 0),
                 ((F(0), F(1)), F(1), F(1, 8), 0, 0, 0),
                 ((F(0), F(1)), F(3, 2), F(1, 8), 1, 0, 1),
                 ((F(0), F(3, 8), F(1)), F(3, 2), F(1, 8), 0, 1, 1),
                 ((F(0), F(1)), F(3, 2), F(0), 0, 0, 1))
        words = ((1,), (1, 1, 0))
        count = 0
        for times, cutoff, eps, dp, ep, df in cases:
            result = self.infer(times, cutoff, words, pmin=F(1, 2), pmax=1,
                                eps=eps, dp=dp, ep=ep, df=df)
            self.assertEqual(result.status, "COMPLETE")
            for wi, word in enumerate(words):
                for p in (F(1, 2), F(3, 4), F(1)):
                    for phase in sorted({F(0), p/2, p, len(word)*p}):
                        for offset in (F(1, 8), F(1, 4), F(1, 2), F(1), F(2)):
                            tau = cutoff + offset
                            expected = emission_oracle(times, cutoff, word, p, phase,
                                                       eps, dp, ep, df, tau)
                            actual = any(f.region.pattern_index == wi
                                         and f.contains(p, phase, tau)
                                         for f in result.forecasts)
                            self.assertEqual(actual, expected,
                                             (times, cutoff, word, p, phase, tau, dp, ep, df))
                            count += 1
            for f in result.forecasts:
                p, phase = f.region.witness
                tau = (max(cutoff, phase+f.slot*p-eps) + phase+f.slot*p+eps)/2
                self.assertTrue(f.contains(p, phase, tau))
                self.assertTrue(f.interval.contains(tau))
                self.assertTrue(emission_oracle(times, cutoff, f.region.word,
                                                p, phase, eps, dp, ep, df, tau))
        self.assertEqual(count, 525)

    def test_incomplete_and_infeasible_are_distinct(self):
        complete = self.infer([0, 1], F(3, 2))
        for budget in (0, 1, 5, complete.visited - 1):
            partial = self.infer([0, 1], F(3, 2), budget=budget)
            self.assertEqual(partial.status, "INCOMPLETE")
            self.assertLessEqual(partial.visited, budget)
            with self.assertRaises(ValueError):
                partial.minimax()
            for f in partial.forecasts:
                p, phase = f.region.witness
                tau = (f.interval.lower + f.interval.upper)/2
                self.assertTrue(any(g.contains(p, phase, tau) for g in complete.forecasts))
        self.assertTrue(partial.forecasts)
        empty = self.infer([], 1)
        self.assertEqual(empty.status, "COMPLETE")
        self.assertFalse(empty.forecasts)
        with self.assertRaises(ValueError):
            empty.minimax()
        huge = self.infer([], 1, df=10**12, budget=10)
        self.assertEqual(huge.reason, "slot range budget")

    def test_input_validation(self):
        for kw in (dict(times=[0.0]), dict(times=[True]), dict(times=[0, 0]),
                   dict(times=[1, 0]), dict(cutoff=0), dict(eps=F(1, 2)),
                   dict(pmin=2, pmax=1), dict(dp=-1), dict(ep=True),
                   dict(df=-1), dict(df=True), dict(df=1.0), dict(budget=-1),
                   dict(words=()), dict(words=((0,),)), dict(words=((True,),))):
            args = dict(times=[0], cutoff=1)
            args.update(kw)
            with self.assertRaises((TypeError, ValueError)):
                self.infer(**args)


if __name__ == "__main__":
    unittest.main()
