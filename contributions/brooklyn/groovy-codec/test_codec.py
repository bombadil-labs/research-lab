"""Exact finite codec checks; no performance or scientific-result claim."""
import itertools
import random
import unittest
from unittest.mock import patch

from codec import HEADER, decode, encode, rank_support, unrank_support, update
from ctw import CTW


class CodecTests(unittest.TestCase):
    def test_small_grids(self):
        rng = random.Random(813)
        for width in (1, 5, 64):
            for height in (1, 2, 17):
                examples = [[[b] * width for _ in range(height)] for b in (0, 1)]
                examples += [[[rng.randrange(2) for _ in range(width)] for _ in range(height)]]
                for grid in examples:
                    for mode in range(5):
                        self.assertEqual(decode(encode(grid, mode)), grid)

    def test_exhaustive_small(self):
        for bits in itertools.product((0, 1), repeat=9):
            grid = [list(bits[i:i + 3]) for i in range(0, 9, 3)]
            for mode in range(5):
                self.assertEqual(decode(encode(grid, mode)), grid)

    def test_combinadic(self):
        for width in range(1, 9):
            for count in range(width + 1):
                for pos in itertools.combinations(range(width), count):
                    self.assertEqual(unrank_support(rank_support(pos), count, width), set(pos))

    def test_rescale_and_prefix(self):
        rng = random.Random(91)
        prefix = [[rng.randrange(2) for _ in range(5)] for _ in range(7)]
        suffix = [[rng.randrange(2) for _ in range(5)] for _ in range(5)]
        # Capture model queries, proving a changed future cannot alter earlier queries.
        def queries(grid, mode):
            out = []
            def capture(counts, bit):
                out.append(tuple(counts))
                update(counts, bit)
            with patch("codec.update", side_effect=capture):
                encode(grid, mode)
            return out
        for mode in range(3):
            a = queries(prefix, mode)
            self.assertEqual(a, queries(prefix + suffix, mode)[:len(a)])
        for mode in (0, 1, 2):
            grid = [[0] * 128 for _ in range(160)]
            self.assertEqual(decode(encode(grid, mode)), grid)

    def test_reject_invalid(self):
        for grid in ([], [[]], [[0], [0, 1]], [[2]]):
            with self.assertRaises(ValueError):
                encode(grid)
        data = encode([[0, 1], [1, 0]])
        corrupted = bytearray(data)
        corrupted[HEADER.size] ^= 128
        for invalid in (b"", data[:-1], data + b"x", b"BAD!" + data[4:], corrupted):
            with self.assertRaises(ValueError):
                decode(invalid)
        with self.assertRaises(ValueError):
            decode(data, max_cells=3)

    def test_tree_encoder_prefix_and_corruption(self):
        rng = random.Random(407)
        prefix = [[rng.randrange(2) for _ in range(7)] for _ in range(9)]
        suffix = [[rng.randrange(2) for _ in range(7)] for _ in range(6)]
        original = CTW.counts
        def queries(grid):
            observed = []
            def capture(model, features):
                counts = original(model, features)
                observed.append((features, tuple(counts)))
                return counts
            with patch.object(CTW, "counts", capture):
                encode(grid, 4)
            return observed
        first = queries(prefix)
        self.assertEqual(first, queries(prefix + suffix)[:len(first)])
        blob = encode(prefix, 4)
        bad = bytearray(blob)
        bad[-1] ^= 1
        for damaged in (blob[:-1], blob + b"x", bad):
            with self.assertRaises(ValueError):
                decode(damaged)


if __name__ == "__main__":
    unittest.main()
