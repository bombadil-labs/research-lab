"""Certified finite recurrence batching; standard-library research prototype.

Brooklyn's question; implementation/experiment by codex:
01a21a8d-14b0-72a2-be27-b5ea53bd5d7a:/root. No independent review.
"""
from fractions import Fraction as F
from math import isqrt, factorial
from time import perf_counter
from statistics import median
import importlib.util
import json
from pathlib import Path
import sys

BITS = 160
S = 1 << BITS
EPSILON = F(1, 100)
K = 4
COUNTS = {}


def record(name):
    COUNTS[name] = COUNTS.get(name, 0) + 1


def ceildiv(a, b):
    return -((-a)//b)


class I:
    def __init__(self, lo, hi=None):
        self.lo, self.hi = lo, lo if hi is None else hi
        assert self.lo <= self.hi

    def __add__(self, other):
        other = box(other)
        return I(self.lo+other.lo, self.hi+other.hi)

    __radd__ = __add__

    def __neg__(self):
        return I(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-box(other))

    def __mul__(self, other):
        other = box(other)
        p = [a*b for a in (self.lo, self.hi)
             for b in (other.lo, other.hi)]
        return I(min(p)//S, ceildiv(max(p), S))

    __rmul__ = __mul__

    def __truediv__(self, other):
        other = box(other)
        if other.lo <= 0:
            raise ArithmeticError('Unresolved positive denominator')
        pairs = [(a*S, b) for a in (self.lo, self.hi)
                 for b in (other.lo, other.hi)]
        return I(min(a//b for a, b in pairs),
                 max(ceildiv(a, b) for a, b in pairs))

    def sqrt(self):
        if self.lo < 0:
            raise ArithmeticError('Unresolved nonnegative radicand')
        a, b = isqrt(self.lo*S), isqrt(self.hi*S)
        return I(a, b + (b*b != self.hi*S))

    @property
    def radius(self):
        return F(self.hi-self.lo, 2*S)


def box(q):
    if isinstance(q, I):
        return q
    q = F(q)
    return I(q.numerator*S//q.denominator,
             ceildiv(q.numerator*S, q.denominator))


def exp_minus(q):
    assert q >= 0
    record('exponentials')
    term = total = F(1)
    k = 0
    while True:
        following = term*q/(k+1)
        ratio = q/(k+2)
        if ratio < 1:
            tail = following/(1-ratio)
            if tail <= F(1, 1 << (BITS+24)):
                low, high = box(1/(total+tail)), box(1/total)
                return I(low.lo, high.hi)
        k += 1
        term = following
        total += term


def iconv(a, b):
    """Exact signed integer convolution via balanced base-2**bits digits."""
    record('integer_convolutions')
    bound = min(len(a), len(b))*max(map(abs, a))*max(map(abs, b))
    if not bound:
        return [0]*(len(a)+len(b)-1)
    bits = (2*bound).bit_length()
    base, half = 1 << bits, 1 << (bits-1)
    def pack(values):
        result = 0
        for value in reversed(values):
            result = (result << bits) + value
        return result
    product = pack(a)*pack(b)
    COUNTS['largest_packed_product_bits'] = max(
        COUNTS.get('largest_packed_product_bits', 0), abs(product).bit_length())
    result = []
    for _ in range(len(a)+len(b)-1):
        digit = (product+half) % base-half
        result.append(digit)
        product = (product-digit) >> bits
    assert product == 0
    return result


def convolution(a, b):
    ac = [(v.lo+v.hi)//2 for v in a]
    bc = [(v.lo+v.hi)//2 for v in b]
    ar = [max(c-v.lo, v.hi-c) for c, v in zip(ac, a)]
    br = [max(c-v.lo, v.hi-c) for c, v in zip(bc, b)]
    center = iconv(ac, bc)
    errors = [iconv(list(map(abs, ac)), br),
              iconv(ar, list(map(abs, bc))), iconv(ar, br)]
    error = [sum(v) for v in zip(*errors)]
    return [I((c-e)//S, ceildiv(c+e, S))
            for c, e in zip(center, error)]


def prepare(z, H, a, b):
    n = len(z)-1
    assert 1 <= H and 1 <= a <= b <= n-H
    # Exact affine invariance removes a common offset and scale from BOTH arms.
    span = max(z)-min(z)
    data = [box((v-z[0])/span) for v in z] if span else [box(0)]*len(z)
    changes = [0]
    for j in range(1, len(z)):
        changes.append(changes[-1]+(z[j] != z[j-1]))
    xconstant = changes[n] == changes[n-H]
    undefined = [xconstant or changes[n-lag] == changes[n-lag-H]
                 for lag in range(a, b+1)]
    return data, undefined


def correlation(m, error=F(0)):
    Z, X, XX, Y, YY, XY = m
    vx, vy = Z*XX-X*X, Z*YY-Y*Y
    if vx.lo <= 0 or vy.lo <= 0:
        raise ArithmeticError('Unresolved positive variance')
    raw = (Z*XY-X*Y)/(vx.sqrt()*vy.sqrt())
    e = box(error).hi
    result = I(max(-S, raw.lo-e), min(S, raw.hi+e))
    if result.radius > EPSILON:
        raise ArithmeticError('Unresolved total score precision')
    return result


def direct(z, H, a, b):
    data, undefined = prepare(z, H, a, b)
    n = len(z)-1
    x = [data[n-j] for j in range(H+1)]
    result = []
    for lag, missing in zip(range(a, b+1), undefined):
        if missing:
            result.append(None)
            continue
        base, w = exp_minus(F(1, lag)), box(1)
        moments = [box(0) for _ in range(6)]
        for j in range(H+1):
            y = data[n-lag-j]
            terms = [w, w*x[j], w*x[j]*x[j], w*y, w*y*y, w*x[j]*y]
            moments = [v+t for v, t in zip(moments, terms)]
            w = w*base
        result.append(correlation(moments))
    return result


def batch(z, H, a, b):
    data, undefined = prepare(z, H, a, b)
    if all(undefined):
        return [None]*len(undefined)
    n, W = len(z)-1, b-a+1
    x = [data[n-j] for j in range(H+1)]
    r = [data[n-a-t] for t in range(W+H)]
    r2 = [v*v for v in r]
    U = H*(F(1, a)-F(1, b))
    rho = U**(K+1)/factorial(K+1)
    assert rho < 1
    error = rho/(1-rho)
    assert error < EPSILON
    base = exp_minus(F(1, a))
    g = [box(1)]
    for _ in range(H):
        g.append(g[-1]*base)
    powers = [box(F(j, H)) for j in range(H+1)]
    u = [box(H*(F(1, a)-F(1, lag))) for lag in range(a, b+1)]
    c = [box(1) for _ in range(W)]
    moments = [[box(0) for _ in range(6)] for _ in range(W)]
    for k in range(K+1):
        gx = [v*y for v, y in zip(g, x)]
        p0, px = sum(g, box(0)), sum(gx, box(0))
        pxx = sum((v*y for v, y in zip(gx, x)), box(0))
        A = convolution(g[::-1], r)
        B = convolution(g[::-1], r2)
        C = convolution(gx[::-1], r)
        for t in range(W):
            terms = [p0, px, pxx, A[t+H], B[t+H], C[t+H]]
            moments[t] = [v+c[t]*vnew for v, vnew in zip(moments[t], terms)]
        if k < K:
            g = [v*p for v, p in zip(g, powers)]
            c = [v*p/(k+1) for v, p in zip(c, u)]
    return [None if missing else correlation(m, error)
            for missing, m in zip(undefined, moments)]


def self_check():
    count = 0
    for na in range(1, 13):
        for nb in range(1, 13):
            a = [((i*17+na*7) % 41)-20 for i in range(na)]
            b = [((i*13+nb*3) % 37)-18 for i in range(nb)]
            expected = [sum(a[j]*b[t-j] for j in range(na)
                            if 0 <= t-j < nb) for t in range(na+nb-1)]
            assert iconv(a, b) == expected
            count += 1
    a, b = [I(-3, 7), I(12, 19)], [I(-5, 2), I(-11, 3)]
    out = convolution(a, b)
    import itertools
    for endpoints in itertools.product(*[(v.lo, v.hi) for v in a+b]):
        aa, bb = endpoints[:2], endpoints[2:]
        for t in range(3):
            value = sum(aa[j]*bb[t-j] for j in range(2) if 0 <= t-j < 2)
            assert out[t].lo*S <= value <= out[t].hi*S
    assert box(F(1, 3)).lo*3 <= S <= box(F(1, 3)).hi*3
    q = box(2).sqrt()
    assert q.lo*q.lo <= 2*S*S <= q.hi*q.hi
    assert exp_minus(F(0)).lo == exp_minus(F(0)).hi == S
    return count


def candidates(scores, a):
    defined = [(a+i, s) for i, s in enumerate(scores) if s is not None]
    if not defined:
        return []
    lower = max(s.lo for _, s in defined)
    return [lag for lag, s in defined if s.hi >= lower]


def run(reference_path):
    checks = self_check()
    spec = importlib.util.spec_from_file_location('fraction_reference', reference_path)
    ref = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ref)
    for H in (64, 256):
        n, a, b = 4*H-1, H, 3*H-1
        cases = {
            'ramp': [F(i) for i in range(n+1)],
            'pulse13': [F(i % 13 == 0) for i in range(n+1)],
            'nearconstant7': [F(10**6)+F(i % 7, 10**12) for i in range(n+1)],
            'constant': [F(1) for _ in range(n+1)],
            'flatpast': [F(0 if i < 3*H-1 else (-1)**i) for i in range(n+1)]}
        for name, z in cases.items():
            times, ops, scores = {'direct': [], 'batch': []}, {}, {}
            try:
                for rep in range(3):
                    order = [('direct', direct), ('batch', batch)]
                    if rep % 2:
                        order.reverse()
                    for label, function in order:
                        COUNTS.clear()
                        start = perf_counter()
                        scores[label] = function(z, H, a, b)
                        times[label].append(perf_counter()-start)
                        ops[label] = dict(COUNTS)
                for d, q in zip(scores['direct'], scores['batch']):
                    assert (d is None) == (q is None)
                    if d is not None:
                        assert max(d.lo, q.lo) <= min(d.hi, q.hi)
                        assert d.radius <= EPSILON and q.radius <= EPSILON
                checked = 0
                for lag in sorted({a, a+1, (a+b)//2, b-1, b}):
                    v, _ = ref.score(z, H, lag)
                    for label in scores:
                        s = scores[label][lag-a]
                        assert (v is None) == (s is None)
                        if s is not None:
                            assert max(F(s.lo, S), v.lo) <= min(F(s.hi, S), v.hi)
                    checked += 1
                # Known exact ties must survive the conservative candidate rule.
                keep = {label: candidates(v, a) for label, v in scores.items()}
                period = 1 if name == 'ramp' else 13 if name == 'pulse13' else 7 if name == 'nearconstant7' else None
                if period:
                    for values in keep.values():
                        assert all(lag in values for lag in range(a, b+1) if lag % period == 0)
                result = {'case': name, 'H': H, 'lags': [a, b], 'bits': BITS,
                          'epsilon': str(EPSILON), 'K': K, 'checks': 'PASS',
                          'undefined': sum(v is None for v in scores['batch']),
                          'seconds': times, 'median_seconds': {k: median(v) for k, v in times.items()},
                          'operations': ops, 'reference_lags': checked,
                          'integer_convolution_self_checks': checks,
                          'candidate_counts': {k: len(v) for k, v in keep.items()},
                          'max_radius': {k: str(max((v.radius for v in vals if v is not None), default=F(0))) for k, vals in scores.items()}}
            except (ArithmeticError, AssertionError) as error:
                result = {'case': name, 'H': H, 'checks': 'UNRESOLVED',
                          'reason': str(error), 'seconds': times}
            print(json.dumps(result), flush=True)


if __name__ == '__main__':
    default = Path(__file__).resolve().parent.parent/'recurrence-search'/'run.py'
    run(Path(sys.argv[1]) if len(sys.argv) > 1 else default)
