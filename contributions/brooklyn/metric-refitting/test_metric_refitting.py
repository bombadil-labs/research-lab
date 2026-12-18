"""Boundary and input controls; independent exhaustive checks are separate."""
from fractions import Fraction as F
import unittest

from metric_refitting import compatible_phases, subdivision_atlas


class RefittingTests(unittest.TestCase):
    def test_singleton_intersection(self):
        self.assertEqual(compatible_phases([0, F(1, 4)], [F(1, 2)]*2, 1, F(1, 8), 1),
                         [(F(1, 8), F(1, 8))])

    def test_seam_singleton(self):
        self.assertEqual(compatible_phases([0], [1], 1, 0, 1), [(0, 0), (1, 1)])

    def test_wrapping_arc(self):
        self.assertEqual(compatible_phases([0], [1], 1, F(1, 8), 1),
                         [(0, F(1, 8)), (F(7, 8), 1)])

    def test_arc_starts_at_seam(self):
        self.assertEqual(compatible_phases([F(1, 8)], [1], 1, F(1, 8), 1),
                         [(0, F(1, 4)), (1, 1)])

    def test_tied_endpoints_merge(self):
        self.assertEqual(compatible_phases([F(1, 4), F(3, 4)], [F(1, 2)]*2, 1, F(1, 4), F(1, 2)),
                         [(0, 1)])

    def test_duplicates_and_zero_weights(self):
        self.assertEqual(compatible_phases([-1, 2, F(1, 3)], [F(1, 4), F(3, 4), 0], 1, 0, 1),
                         [(0, 0), (1, 1)])

    def test_full_and_empty(self):
        for tolerance in [F(1, 2), 1, 10]:
            self.assertEqual(compatible_phases([F(1, 3)], [1], 1, tolerance, 1), [(0, 1)])
        self.assertEqual(compatible_phases([0], [1], 1, 0, 0), [(0, 1)])
        self.assertEqual(compatible_phases([0], [1], 1, 1, 2), [])

    def test_complete_example_atlas(self):
        rows = list(subdivision_atlas([0, F(1, 2), 1, F(3, 2)], [F(1, 4)]*4,
                                     2, F(1, 4), F(1, 20), 1))
        self.assertEqual([s for s, _, _ in rows], list(range(1, 9)))
        self.assertEqual([s for s, _, arcs in rows if arcs], [4, 8])
        self.assertEqual(rows[3][2], [(0, F(1, 20)), (F(9, 20), F(1, 2))])
        self.assertEqual(rows[7][2], [(0, F(1, 20)), (F(1, 5), F(1, 4))])
        self.assertEqual(list(subdivision_atlas([0], [1], 1, 2, 0, 1)), [])

    def test_invalid_inputs(self):
        for args in [([], [], 1, 0, 1), ([0], [], 1, 0, 1),
                     ([0], [0], 1, 0, 1), ([0, 1], [-1, 2], 1, 0, 1),
                     ([0], [1], 0, 0, 1), ([0], [1], 1, -1, 1)]:
            with self.assertRaises(ValueError):
                compatible_phases(*args)
        for args in [([0.0], [1], 1, 0, 1), ([0], [True], 1, 0, 1),
                     ([0], [1], "1", 0, 1), ([0], [1], 1, 0, 0.5)]:
            with self.assertRaises(TypeError):
                compatible_phases(*args)
        for meter, spacing in [(0, 1), (1, 0), (-1, 1), (1, -1)]:
            with self.assertRaises(ValueError):
                list(subdivision_atlas([0], [1], meter, spacing, 0, 1))


if __name__ == "__main__":
    unittest.main()
