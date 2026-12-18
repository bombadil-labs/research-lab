"""Exact-rational enclosures for a frozen scalar recurrence search experiment.

External preparation: codex:01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root.
No floating-point value controls a certificate. Not an audio benchmark.
"""
from fractions import Fraction as F
from math import isqrt
from time import perf_counter
import json

BITS = 120
SCALE = 1 << BITS
COUNTS = {}


def count(name):
    COUNTS[name] = COUNTS.get(name, 0) + 1


def floor_grid(x):
    return F((x.numerator * SCALE) // x.denominator, SCALE)


def ceil_grid(x):
    return -floor_grid(-x)


class I:
    def __init__(self, lo, hi=None):
        self.lo = floor_grid(F(lo))
        self.hi = ceil_grid(F(lo if hi is None else hi))
        assert self.lo <= self.hi

    def __add__(self, other):
        other = box(other)
        count("add")
        return I(self.lo + other.lo, self.hi + other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-box(other))

    def __mul__(self, other):
        other = box(other)
        count("multiply")
        products = [a*b for a in (self.lo, self.hi)
                    for b in (other.lo, other.hi)]
        return I(min(products), max(products))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = box(other)
        assert other.lo > 0
        count("divide")
        return self * I(1 / other.hi, 1 / other.lo)

    def sqrt(self):
        assert self.lo >= 0
        count("sqrt")
        def lower(x):
            return F(isqrt((x.numerator * SCALE * SCALE)
                           // x.denominator), SCALE)
        lo, hi = lower(self.lo), lower(self.hi)
        if hi * hi != self.hi:
            hi += F(1, SCALE)
        return I(lo, hi)

    @property
    def radius(self):
        return (self.hi - self.lo) / 2


def box(x):
    return x if isinstance(x, I) else I(x)


def exp_minus(q):
    """Enclose exp(-q) for exact q>=0 using the positive exp(q) series."""
    assert q >= 0
    count("exp")
    term = total = F(1)
    k = 0
    while True:
        following = term * q / (k + 1)
        ratio = q / (k + 2)
        if ratio < 1:
            tail = following / (1 - ratio)
            if tail <= F(1, 1 << 140):
                return I(1 / (total + tail), 1 / total)
        k += 1
        term = following
        total += term
        count("taylor_terms")


def score(z, H, lag):
    n = len(z) - 1
    x = [z[n-j] - z[n] for j in range(H+1)]
    y = [z[n-j-lag] - z[n-lag] for j in range(H+1)]
    if not any(x) or not any(y):
        return None, None
    base = exp_minus(F(1, lag))
    weights = [I(1)]
    for j in range(H):
        weights.append(weights[-1] * base)
    total = sum(weights, I(0))
    weights = [w / total for w in weights]
    mx = sum((w*v for w, v in zip(weights, x)), I(0))
    my = sum((w*v for w, v in zip(weights, y)), I(0))
    vx = sum((w*v*v for w, v in zip(weights, x)), I(0)) - mx*mx
    vy = sum((w*v*v for w, v in zip(weights, y)), I(0)) - my*my
    cov = sum((w*v*u for w, v, u in zip(weights, x, y)), I(0)) - mx*my
    if vx.lo <= 0 or vy.lo <= 0:
        raise ArithmeticError("Unresolved positive variance")
    sigma_x, sigma_y = vx.sqrt(), vy.sqrt()
    denominator = sigma_x * sigma_y
    if denominator.lo <= 0:
        raise ArithmeticError("Unresolved denominator precision")
    raw = cov / denominator
    clipped = I(max(F(-1), raw.lo), min(F(1), raw.hi))
    return clipped, sigma_y


def evaluate(z, H, a, b, epsilon, adaptive):
    COUNTS.clear()
    start = perf_counter()
    outputs, cells = {}, []
    anchors = 0
    # Include actual data-bound scan in adaptive cost.
    L = max(abs(z[i+1]-z[i]) for i in range(len(z)-1)) if adaptive else None

    def visit(left, right):
        nonlocal anchors
        if left > right:
            return
        s = (left + right) // 2
        r, sigma = score(z, H, s)
        anchors += 1
        if r is not None and r.radius > epsilon:
            raise ArithmeticError("Unresolved score precision")
        outputs[s] = r
        if left == right:
            return
        if r is not None:
            h = max(s-left, right-s)
            d = H * max(abs(F(1,left)-F(1,s)),
                        abs(F(1,right)-F(1,s)))
            c = (exp_minus(d/2) * sigma - L*h).lo
            if c > 0:
                error = (I(d) + I(L*h)/I(c)).hi
                if error + r.radius <= epsilon:
                    enclosure = I(max(F(-1), r.lo-error),
                                  min(F(1), r.hi+error))
                    for lag in range(left, right+1):
                        if lag != s:
                            outputs[lag] = enclosure
                    cells.append((left, right, s))
                    return
        visit(left, s-1)
        visit(s+1, right)

    if adaptive:
        visit(a, b)
    else:
        for lag in range(a,b+1):
            r, _ = score(z, H, lag)
            if r is not None and r.radius > epsilon:
                raise ArithmeticError("Unresolved score precision")
            outputs[lag] = r
            anchors += 1
    elapsed = perf_counter() - start
    return outputs, {"anchors": anchors, "skipped": b-a+1-anchors,
                     "certified_cells": cells, "seconds": elapsed,
                     "operations": dict(COUNTS)}


def self_check():
    assert (I(F(1,3)) + I(F(2,3))).lo <= 1
    assert (I(F(1,3)) + I(F(2,3))).hi >= 1
    p = I(-2,3)*I(-5,7)
    assert p.lo == -15 and p.hi == 21
    q = I(1,2)/I(3,4)
    assert q.lo <= F(1,4) and q.hi >= F(2,3)
    s = I(2).sqrt()
    assert s.lo*s.lo <= 2 <= s.hi*s.hi
    assert exp_minus(F(0)).lo == exp_minus(F(0)).hi == 1
    e = exp_minus(F(1))
    assert F(1,3) < e.lo < e.hi < F(1,2)
    exact, _ = score([F(i) for i in range(20)], 4, 3)
    assert exact.lo <= 1 <= exact.hi


def main():
    self_check()
    N, H, a, b = 255, 64, 64, 191
    cases = {
        "ramp": [F(i) for i in range(N+1)],
        "pulse13": [F(i % 13 == 0) for i in range(N+1)],
        "nearconstant7": [F(10**6) + F(i % 7,10**12) for i in range(N+1)],
        "constant": [F(1) for i in range(N+1)],
        "flatpast": [F(0 if i < 191 else (-1)**i) for i in range(N+1)],
    }
    results = []
    for name, z in cases.items():
        for epsilon in (F(1,10), F(1,100)):
            try:
                fast, fm = evaluate(z,H,a,b,epsilon,True)
                full, em = evaluate(z,H,a,b,epsilon,False)
            except ArithmeticError as error:
                results.append({"case":name, "epsilon":str(epsilon),
                                "checks":"UNRESOLVED", "reason":str(error)})
                print(json.dumps(results[-1]), flush=True)
                continue
            assert set(fast) == set(full) == set(range(a,b+1))
            for lag in full:
                assert (fast[lag] is None) == (full[lag] is None)
                if full[lag] is not None:
                    assert fast[lag].radius <= epsilon
                    assert fast[lag].lo <= full[lag].lo
                    assert full[lag].hi <= fast[lag].hi
                    if (name == "ramp" or
                        name == "pulse13" and lag % 13 == 0 or
                        name == "nearconstant7" and lag % 7 == 0):
                        assert fast[lag].lo <= 1 <= fast[lag].hi
            results.append({"case":name, "epsilon":str(epsilon),
                            "adaptive":fm, "exhaustive":em,
                            "undefined":sum(r is None for r in full.values()),
                            "checks":"PASS"})
            print(json.dumps(results[-1]), flush=True)
    return results


if __name__ == "__main__":
    main()
