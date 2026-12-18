"""Finite-depth binary CTW with KT nodes and half stop/split weights.

Contexts are supplied in center,left1,right1,left2,right2 order at depth five.
Counts never rescale. Natural-log mixture probabilities are diagnostic;
arithmetic coding uses rounded 15-bit probabilities, so its bitstream does
not inherit an exact ideal-CTW redundancy bound. Floating-point behavior is
part of this local experimental decoder implementation.
"""
import math


class CTW:
    def __init__(self, depth=5):
        if not isinstance(depth, int) or not 0 <= depth <= 16:
            raise ValueError("depth must be an integer from 0 to 16")
        self.depth = depth
        size = 1 << (depth + 1)
        self._n = [[0, 0] for _ in range(size)]
        self._pe = [0.0] * size
        self._pw = [0.0] * size

    @property
    def log_probability(self):
        return self._pw[1]

    def _path(self, context_bits):
        if len(context_bits) != self.depth or any(b not in (0, 1) for b in context_bits):
            raise ValueError("context must contain depth binary values")
        path = [1]
        for bit in context_bits:
            path.append(2 * path[-1] + int(bit))
        return path

    def _apply(self, path, bit):
        for node in path:
            counts = self._n[node]
            self._pe[node] += math.log((counts[bit] + 0.5) / (sum(counts) + 1))
            counts[bit] += 1
        for node in reversed(path):
            if node >= 1 << self.depth:
                self._pw[node] = self._pe[node]
            else:
                stop = self._pe[node]
                split = self._pw[2 * node] + self._pw[2 * node + 1]
                hi, lo = max(stop, split), min(stop, split)
                self._pw[node] = hi + math.log1p(math.exp(lo - hi)) - math.log(2)

    def counts(self, context_bits):
        """Return positive integer frequencies summing to32768 without updating."""
        path = self._path(context_bits)
        saved = [(node, self._n[node][:], self._pe[node], self._pw[node]) for node in path]
        before = self.log_probability
        deltas = []
        for bit in (0, 1):
            self._apply(path, bit)
            deltas.append(self.log_probability - before)
            for node, n, pe, pw in saved:
                self._n[node][:] = n
                self._pe[node], self._pw[node] = pe, pw
        high = max(deltas)
        weights = [math.exp(d - high) for d in deltas]
        p0 = weights[0] / sum(weights)
        c0 = max(1, min(32767, math.floor(p0 * 32768 + 0.5)))
        return [c0, 32768 - c0]

    def update(self, context_bits, bit):
        if bit not in (0, 1):
            raise ValueError("symbol must be binary")
        self._apply(self._path(context_bits), int(bit))
