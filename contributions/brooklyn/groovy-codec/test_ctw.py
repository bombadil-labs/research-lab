"""Compare CTW against independent exact rational tree-mixture enumeration."""
import copy
from fractions import Fraction
import itertools
import math
import unittest

from ctw import CTW


def reference(samples):
    # All five depth<=2 prunings. Root stop has prior1/2; each root-split
    # choice has prior1/8, since both internal children choose stop/split.
    trees = [(((),), Fraction(1, 2))]
    for left_split, right_split in itertools.product((False, True), repeat=2):
        leaves = []
        for first, split in enumerate((left_split, right_split)):
            leaves += [(first, last) for last in (0, 1)] if split else [(first,)]
        trees.append((tuple(leaves), Fraction(1, 8)))
    total = Fraction(0)
    for leaves, prior in trees:
        counts = {leaf: [0, 0] for leaf in leaves}
        probability = prior
        for context, bit in samples:
            leaf = next(leaf for leaf in leaves if context[:len(leaf)] == leaf)
            n = counts[leaf]
            probability *= Fraction(2 * n[bit] + 1, 2 * (sum(n) + 1))
            n[bit] += 1
        total += probability
    return total


class CTWTests(unittest.TestCase):
    def test_exact_five_tree_mixture(self):
        contexts = ((0, 0), (0, 1), (1, 0), (1, 1), (0, 0), (1, 1))
        for bits in itertools.product((0, 1), repeat=len(contexts)):
            model, samples = CTW(2), []
            for context, bit in zip(contexts, bits):
                before = reference(samples)
                p0 = reference(samples + [(context, 0)]) / before
                c0 = min(32767, max(1, (p0.numerator * 65536 // p0.denominator + 1) // 2))
                saved = copy.deepcopy(model.__dict__)
                self.assertEqual(model.counts(context), [c0, 32768 - c0])
                self.assertEqual(model.__dict__, saved)
                samples.append((context, bit))
                model.update(context, bit)
                self.assertAlmostEqual(model.log_probability, math.log(float(reference(samples))), places=12)

    def test_causality_and_repeated_queries(self):
        model = CTW()
        context = (0, 1, 0, 1, 0)
        self.assertEqual(model.counts(context), [16384, 16384])
        for i in range(100):
            self.assertEqual(model.counts(context), model.counts(context))
            model.update(context, i % 3 == 0)
        left, right = copy.deepcopy(model), copy.deepcopy(model)
        self.assertEqual(left.counts(context), right.counts(context))
        left.update(context, 0)
        right.update(context, 1)
        self.assertNotEqual(left.log_probability, right.log_probability)

    def test_no_rescale_and_quantization_boundary(self):
        model = CTW(0)
        for _ in range(40000):
            model.update((), 0)
        self.assertEqual(model._n[1], [40000, 0])
        self.assertEqual(model.counts(()), [32767, 1])
        self.assertTrue(math.isfinite(model.log_probability))
        model.update((), 1)
        self.assertEqual(model._n[1], [40000, 1])

    def test_invalid(self):
        for depth in (-1, 17, 1.5):
            with self.assertRaises(ValueError):
                CTW(depth)
        model = CTW(2)
        for context in ((0,), (0, 2)):
            with self.assertRaises(ValueError):
                model.counts(context)
        with self.assertRaises(ValueError):
            model.update((0, 1), 2)


if __name__ == "__main__":
    unittest.main()
