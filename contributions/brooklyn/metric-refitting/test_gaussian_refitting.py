"""Exact controls for enclosure, complete coverage, boundaries and validation."""
from fractions import Fraction as F
from math import factorial
import unittest

from gaussian_refitting import (
    _distance_extrema, exp_negative_bounds, gaussian_phase_cells,
    gaussian_subdivision_atlas,
)


def independent_exp_bounds(x):
    """Positive Taylor for exp(x), a geometric tail, then reciprocal bounds."""
    if not x:
        return F(1), F(1)
    n = 100
    partial = sum((x**j / factorial(j) for j in range(n + 1)), F(0))
    first = x**(n + 1) / factorial(n + 1)
    tail = first / (1 - x / (n + 2))
    return 1 / (partial + tail), 1 / partial


class GaussianTests(unittest.TestCase):
    def cells(self, times=(0,), weights=(1,), sigmas=(F(1, 4),),
              period=1, threshold=F(1, 2), depth=5, bits=24):
        return gaussian_phase_cells(times, weights, sigmas, period, threshold,
                                    max_depth=depth, precision_bits=bits)

    def test_exp_certification(self):
        for bits in (1, 8, 24):
            for x in (F(0), F(1, 100), F(1, 2), F(3, 4), F(2), F(7), F(24)):
                lo, hi = exp_negative_bounds(x, precision_bits=bits)
                reflo, refhi = independent_exp_bounds(x)
                self.assertTrue(0 <= lo <= reflo <= refhi <= hi <= 1)
                self.assertLessEqual(hi - lo, F(1, 2**bits))
        self.assertEqual(exp_negative_bounds(10**100, precision_bits=80),
                         (0, F(1, 2**80)))

    def test_extrema_including_cusps_and_seam(self):
        self.assertEqual(_distance_extrema(F(0), F(1), F(1, 3), F(1)), (0, F(1, 2)))
        self.assertEqual(_distance_extrema(F(0), F(1, 2), F(1, 4), F(1)), (0, F(1, 4)))
        self.assertEqual(_distance_extrema(F(1, 2), F(1), F(1, 4), F(1)),
                         (F(1, 4), F(1, 2)))
        self.assertEqual(_distance_extrema(F(3, 4), F(1), F(0), F(1)), (0, F(1, 4)))
        self.assertEqual(_distance_extrema(F(0), F(1, 4), F(1, 2), F(1)),
                         (F(1, 4), F(1, 2)))

    def test_complete_cover_and_score_bounds(self):
        times, weights, sigmas = (F(-1, 7), F(7, 3)), (F(2, 5), F(3, 5)), (F(1, 5), F(1, 2))
        cells = self.cells(times, weights, sigmas)
        self.assertEqual(cells[0].left, 0)
        self.assertEqual(cells[-1].right, 1)
        self.assertLessEqual(len(cells), 32)
        self.assertEqual([c.right for c in cells[:-1]], [c.left for c in cells[1:]])
        for c in cells:
            self.assertTrue(0 <= c.score_lower <= c.score_upper <= 1)
            if c.status == "accepted":
                self.assertGreaterEqual(c.score_lower, F(1, 2))
            elif c.status == "rejected":
                self.assertLess(c.score_upper, F(1, 2))
            else:
                self.assertEqual(c.status, "unresolved")
                self.assertEqual(c.right-c.left, F(1, 32))
            for phi in (c.left, (c.left+c.right)/2, c.right):
                lo = hi = F(0)
                for t, w, s in zip(times, weights, sigmas):
                    d = (phi-t) % 1
                    d = min(d, 1-d)
                    a, b = independent_exp_bounds(d*d/(2*s*s))
                    lo += w*a
                    hi += w*b
                self.assertTrue(c.score_lower <= lo <= hi <= c.score_upper)

    def test_no_false_negative_at_seam_equality(self):
        cells = self.cells(threshold=1, depth=4)
        self.assertEqual(cells[0].status, "unresolved")
        self.assertEqual(cells[-1].status, "unresolved")
        self.assertEqual(cells[0].score_upper, 1)
        self.assertEqual(cells[-1].score_upper, 1)
        self.assertTrue(any(c.status == "rejected" for c in cells))

    def test_threshold_shortcuts_and_depth_zero(self):
        self.assertEqual([c.status for c in self.cells(threshold=0)], ["accepted"])
        self.assertEqual([c.status for c in self.cells(threshold=2)], ["rejected"])
        self.assertEqual([c.status for c in self.cells(depth=0)], ["unresolved"])
        # A narrow Gaussian's huge exponent does not require a huge Taylor sum.
        self.assertEqual(self.cells(sigmas=(F(1, 10**100),), depth=0)[0].score_lower, 0)

    def test_duplicates_permutation_scale_and_zero_weight(self):
        base = self.cells()
        self.assertEqual(base, self.cells((0, 2, F(1, 3)), (F(1, 4), F(3, 4), 0),
                                         (F(1, 4), F(1, 4), 2)))
        a = self.cells((F(1, 3), F(5, 4)), (F(1, 3), F(2, 3)), (F(1, 5), F(1, 3)))
        b = self.cells((F(5, 4), F(1, 3)), (F(2, 3), F(1, 3)), (F(1, 3), F(1, 5)))
        self.assertEqual(a, b)
        scaled = self.cells((0,), (1,), (F(3, 4),), period=3)
        self.assertEqual([(c.left*3, c.right*3, *c[2:]) for c in base], scaled)

    def test_atlas_retains_all_subdivisions(self):
        rows = list(gaussian_subdivision_atlas([0], [1], [F(1, 4)], 2, F(1, 2),
                                              2, max_depth=2, precision_bits=12))
        self.assertEqual([s for s, _, _ in rows], [1, 2, 3, 4])
        for s, period, cells in rows:
            self.assertEqual(period, F(2, s))
            self.assertEqual(len(cells), 1)
            self.assertEqual(cells[0].status, "rejected")
        self.assertEqual(list(gaussian_subdivision_atlas([0], [1], [1], 1, 2, 0,
                                                        max_depth=0, precision_bits=1)), [])

    def test_validation_before_extreme_threshold_or_empty_atlas(self):
        bad = [dict(times=()), dict(weights=(0,)), dict(sigmas=(0,)),
               dict(times=(0, 1)), dict(weights=(-1, 2)), dict(period=0), dict(depth=-1)]
        for kw in bad:
            with self.subTest(kw=kw), self.assertRaises(ValueError):
                self.cells(threshold=-1, **kw)
        for kw in [dict(times=(0.0,)), dict(weights=(True,)), dict(sigmas=(1.0,)),
                   dict(period=True), dict(threshold=0.5), dict(depth=True), dict(bits=F(2))]:
            with self.subTest(kw=kw), self.assertRaises(TypeError):
                self.cells(**kw)
        with self.assertRaises(ValueError):
            self.cells(bits=0)
        with self.assertRaises(ValueError):
            list(gaussian_subdivision_atlas([0], [1], [0], 1, 2, 0,
                                            max_depth=0, precision_bits=1))
        for x in (True, 0.0):
            with self.assertRaises(TypeError):
                exp_negative_bounds(x, precision_bits=2)
        with self.assertRaises(ValueError):
            exp_negative_bounds(-1, precision_bits=2)


if __name__ == "__main__":
    unittest.main()
