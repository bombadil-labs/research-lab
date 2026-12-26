"""Certified 29-dimensional Barker Dirichlet form; no new quadrature.

Default: algebra controls and the actual first column only. --full additionally
forms all 435 independent entries and tests A-alpha/2 e0 e0^T by interval LDL.
Do not run --full until the frozen implementation has been reviewed.

All basis vectors have the common phase i. Linear forms are represented as
A.X+i B.Y with real coefficients; conjugation changes B's sign. Conditional
means and bilinear covariances are real, so every matrix entry is real by
construction, including the ordered degenerate cubic directions.
"""
from __future__ import annotations

import argparse
import hashlib
import importlib
import json
from math import prod
from pathlib import Path
import sys
import time

import flint
from flint import arb, arb_mat, ctx, fmpq

PRECISION = 256
ZERO = (0, 0, 0, 0)
EXPECTED_INPUTS = {
    'geometry': '1e76bad52f1fa2857d6fc4ee0045a3e1f754adef4cbbc1ade00478d054e7f352',
    'rate_moments': 'ec8d38f899bd7b3fed4f8faf414d51600f63387799d924252745c04398f13e55',
    'coefficients': '8d806fae9a12503e1aa8d114b93635a455d7081ac4db6bd2c960a745206f8923',
}


def finite(x):
    if not x.is_finite():
        raise ArithmeticError('Nonfinite interval')
    return x


def read_ball(record):
    lo_q, hi_q = fmpq(record['lower_rational']), fmpq(record['upper_rational'])
    if lo_q > hi_q:
        raise ValueError('Inverted rational interval')
    lo, hi = arb(lo_q), arb(hi_q)
    if not lo.is_finite() or not hi.is_finite():
        raise ValueError('Invalid rational interval')
    return finite((lo+hi)/2 + arb(0, ((hi-lo)/2).abs_upper()))


def record(x):
    finite(x)
    return {'ball': x.str(60, more=True),
            'lower_rational': str(x.lower().fmpq()),
            'upper_rational': str(x.upper().fmpq())}


def dot(a, b):
    return sum((x*y for x, y in zip(a, b)), arb(0))


def compositions(n, k=4):
    if k == 1:
        yield (n,)
    else:
        for i in range(n+1):
            for tail in compositions(n-i, k-1):
                yield (i,)+tail


def moment_keys():
    return {tuple(2*x for x in a) for n in range(4) for a in compositions(n)}


def gaussian(alpha):
    return prod(prod(range(1, a, 2)) for a in alpha)


def near_zero(x, name, checks, tolerance=None):
    tolerance = tolerance if tolerance is not None else arb(2)**-140
    if not x.is_finite() or not x.contains(0) or not abs(x) < tolerance:
        raise AssertionError(f'{name}: {x}')
    checks[name] = True


def basis(groups):
    # Form id=2*(12*flipped+mode)+conjugated. The common i phase is implicit.
    z = lambda j: 2*j
    rows = [('degree1_f', [(arb(1), (z(0),))])]
    for g, group in enumerate(groups):
        for j in group:
            for k in group:
                norm = arb(2).sqrt() if g == 0 else arb(1)
                terms = [(1/norm, (z(0), z(j), z(k)^1))]
                if j == k:
                    terms.append((-arb(2 if g == 0 else 1)/norm, (z(0),)))
                rows.append((f'g{g}_j{j}_k{k}', terms))
    if len(rows) != 29:
        raise AssertionError('Wrong basis dimension')
    return rows


def difference(terms):
    return [(a, tuple(i+24 for i in ids)) for a, ids in terms] + [(-a, ids) for a, ids in terms]


def pairing(left, right, expectation):
    return finite(sum((a*b*expectation(tuple(sorted(tuple(i^1 for i in ids)+js)))
                       for a, ids in left for b, js in right), arb(0)))


class Site:
    """Caches only scalar contractions, scoped to one site and then released."""
    def __init__(self, n, geom, normal, moments, checks):
        D, B, V, values, coords = normal
        self.moments = moments
        self.mean_cache = {}
        self.weight_cache = {}
        self.unconditional_cache = {(): arb(1)}
        self.stats = {'weighted_requests': 0, 'mean_products': 0}
        omega = [x.sqrt() for x in values]
        F = arb_mat(4, 12)
        for axis in range(2):
            F[axis, 4+2*n+axis] = 1
            for j in range(4):
                F[2+axis, j] = D[2*n+axis, j]
        A = F*V*geom.diagonal([1/w for w in omega])
        H, taus = geom.local_square_root(coords[n])
        G = H.inv()*A
        geom.check_residual(f'site{n}_condition_rows', G*G.transpose()-geom.identity(4), checks)
        M = arb_mat([[arb(int(i == j))-2*sum((V[4+2*n+a, i]*V[4+2*n+a, j]
                       for a in range(2)), arb(0)) for j in range(12)] for i in range(12)])
        Xflip = geom.diagonal(omega)*M*geom.diagonal([1/w for w in omega])
        geom.check_residual(f'site{n}_momentum_flip_involution', M*M-geom.identity(12), checks)
        geom.check_residual(f'site{n}_position_flip_involution', Xflip*Xflip-geom.identity(12), checks)
        root2 = arb(2).sqrt()
        forms = []
        for flipped in (False, True):
            for j in range(12):
                ax = [Xflip[j, k]/root2 if flipped else arb(int(j == k))/root2 for k in range(12)]
                by = [-M[j, k]/root2 if flipped else -arb(int(j == k))/root2 for k in range(12)]
                forms.extend([(ax, by), (ax, [-b for b in by])])
        self.means = [[sum((forms[2*i][0][j]*G[k, j] for j in range(12)), arb(0))
                       for k in range(4)] for i in range(24)]
        self.full_cov = [[dot(a, c)-dot(b, d) for c, d in forms] for a, b in forms]
        self.cov = [[self.full_cov[i][j]-dot(self.means[i//2], self.means[j//2])
                     for j in range(48)] for i in range(48)]
        geom.check_residual(f'site{n}_conditional_covariance_symmetry',
                            arb_mat(self.cov)-arb_mat(self.cov).transpose(), checks)

    def mean_product(self, ids):
        ids = tuple(sorted(i//2 for i in ids))
        if ids in self.mean_cache:
            return self.mean_cache[ids]
        if len(ids) % 2:
            return arb(0)
        poly = {ZERO: arb(1)}
        for i in ids:
            out = {}
            for alpha, value in poly.items():
                for k, coefficient in enumerate(self.means[i]):
                    if coefficient == 0:
                        continue
                    beta = tuple(a+int(j == k) for j, a in enumerate(alpha))
                    out[beta] = out.get(beta, arb(0)) + value*coefficient
            poly = out
        # Discard odd coordinates only after the entire product of means.
        result = sum((coefficient*self.moments[alpha] for alpha, coefficient in poly.items()
                      if all(a % 2 == 0 for a in alpha)), arb(0))
        self.mean_cache[ids] = finite(result)
        self.stats['mean_products'] += 1
        return result

    def weighted(self, ids):
        ids = tuple(sorted(ids))
        self.stats['weighted_requests'] += 1
        if ids in self.weight_cache:
            return self.weight_cache[ids]
        if len(ids) > 6:
            raise ValueError('Degree exceeds saved moment coverage')
        if len(ids) % 2:
            return arb(0)

        def visit(rest, unpaired):
            if not rest:
                return self.mean_product(unpaired)
            first, tail = rest[0], rest[1:]
            result = visit(tail, unpaired+(first,))
            for j, other in enumerate(tail):
                result += self.cov[first][other]*visit(tail[:j]+tail[j+1:], unpaired)
            return result

        result = finite(visit(ids, ()))
        self.weight_cache[ids] = result
        return result

    def unconditional(self, ids):
        ids = tuple(sorted(ids))
        if ids in self.unconditional_cache:
            return self.unconditional_cache[ids]
        if len(ids) % 2:
            return arb(0)
        first, tail = ids[0], ids[1:]
        result = sum((self.full_cov[first][other]*self.unconditional(tail[:j]+tail[j+1:])
                      for j, other in enumerate(tail)), arb(0))
        self.unconditional_cache[ids] = finite(result)
        return result


def load_inputs(packet):
    paths = {'geometry': packet/'barker_certified_coefficients.py',
             'rate_moments': packet/'barker-certified-l4-residual.json',
             'coefficients': packet/'barker-certified-coefficients-barker.json'}
    data = {k: p.read_bytes() for k, p in paths.items()}
    hashes = {k: {'path': paths[k].name, 'sha256': hashlib.sha256(raw).hexdigest()}
              for k, raw in data.items()}
    for k, expected in EXPECTED_INPUTS.items():
        if hashes[k]['sha256'] != expected:
            raise ValueError(f'Input differs from the reviewed frozen packet: {k}')
    rate = json.loads(data['rate_moments'])
    coeffs = json.loads(data['coefficients'])
    parameters = {'beta_J': '5', 'kappa': '7/10',
                  'coordinate_order': ['A+', 'A-', 'B+', 'B-']}
    groups = [[0], [1], [2, 3], [4, 5], [6], [7], [8, 9, 10, 11]]
    if (rate['status'] != 'PASS' or rate['moments']['parameters'] != parameters or
            coeffs['parameters'] != {'beta_J': '5', 'kappa': '7/10', 'continuous_beta_scaled_out': True} or
            coeffs['coordinate_order'] != parameters['coordinate_order'] or
            coeffs['group_mode_indices'] != groups or
            coeffs['basis_phase'] != 'degree1=i*z0; every cubic=i times the basis in HERMITE-BOUNDS'):
        raise ValueError('Wrong model, conditional coordinates, or phased basis')
    moments = {}
    for row in rate['moments']['moments']:
        alpha = tuple(row['alpha'])
        if row['k'] == 1 and sum(alpha) <= 6:
            if alpha in moments:
                raise ValueError('Duplicate moment')
            moments[alpha] = read_ball(row['enclosure'])
    if set(moments) != moment_keys() or len(moments) != 35:
        raise ValueError('Expected all 35 even rate moments through degree six')
    if not all(x.is_finite() and x > 0 for x in moments.values()):
        raise ValueError('Nonpositive or nonfinite even rate moment')
    return moments, coeffs, hashes


def preflight(geom, normal, rows, moments, coeffs):
    checks = {}
    # Reuse all published geometric/conditional source identities.
    _, existing, _ = geom.build_coefficient_maps()
    checks.update(existing)
    constant = {a: arb(gaussian(a)) for a in moment_keys()}
    first = [arb(0) for _ in rows]
    deltas = [difference(t) for _, t in rows]
    counts = []
    for n in range(4):
        start = time.perf_counter()
        site = Site(n, geom, normal, constant, checks)
        if n == 0:
            for i, (_, a) in enumerate(rows):
                for j, (_, b) in enumerate(rows[:i+1]):
                    near_zero(pairing(a, b, site.unconditional)-int(i == j),
                              f'orthonormal_gram_{i}_{j}', checks)
        # Conditional rate=1 contraction versus independent unconditional Wick.
        for i, j in ((0, 0), (1, 0), (1, 1), (4, 7), (12, 18), (28, 28)):
            near_zero(pairing(deltas[i], deltas[j], site.weighted)-
                      pairing(deltas[i], deltas[j], site.unconditional),
                      f'site{n}_constant_dirichlet_{i}_{j}', checks)
        del site
        site = Site(n, geom, normal, moments, {})
        for i, a in enumerate(deltas):
            forward = pairing(a, deltas[0], site.weighted)/2
            backward = pairing(deltas[0], a, site.weighted)/2
            near_zero(forward-backward, f'site{n}_first_column_hermitian_{i}', checks)
            first[i] += forward
        counts.append({'site': n, 'seconds': time.perf_counter()-start,
                       'cache_entries': len(site.weight_cache), **site.stats})
        print(f'preflight site {n+1}/4: {counts[-1]}', flush=True)
        del site
    # Actual Barker reversibility, not the rate=1 surrogate, supplies this law.
    for i, (label, _) in enumerate(rows):
        expected = -read_ball(coeffs['coefficients'][label])
        near_zero(first[i]-expected, f'actual_first_column_{label}', checks, arb('1e-24'))
    near_zero(first[0]-read_ball(coeffs['alpha']), 'actual_alpha', checks, arb('1e-24'))
    return checks, first, counts


def full_matrix(geom, normal, rows, moments, checks):
    size = len(rows)
    matrix = [[arb(0) for _ in rows] for _ in rows]
    deltas = [difference(t) for _, t in rows]
    stats = []
    for n in range(4):
        start = time.perf_counter()
        site = Site(n, geom, normal, moments, {})
        for i in range(size):
            for j in range(i+1):
                x = pairing(deltas[i], deltas[j], site.weighted)/2
                y = pairing(deltas[j], deltas[i], site.weighted)/2
                near_zero(x-y, f'hermitian_site{n}_{i}_{j}', checks)
                matrix[i][j] += x
            print(f'matrix site {n+1}/4 row {i+1}/29', flush=True)
        stats.append({'site': n, 'seconds': time.perf_counter()-start,
                      'weighted_cache': len(site.weight_cache),
                      'mean_cache': len(site.mean_cache), **site.stats})
        print(f'matrix site complete: {stats[-1]}', flush=True)
        del site
    for i in range(size):
        if not matrix[i][i].is_finite() or not matrix[i][i] > 0:
            raise ArithmeticError('Dirichlet diagonal not strictly positive')
        for j in range(i):
            matrix[j][i] = matrix[i][j]
    return matrix, stats


def quadratic(matrix, vector):
    return finite(sum((vector[i]*matrix[i][j]*vector[j]
                       for i in range(len(vector)) for j in range(len(vector))), arb(0)))


def certify_overlap_form(matrix):
    """Outward interval LDL, or an explicitly evaluated rational negative vector."""
    n = len(matrix)
    # Normalize by computed alpha to keep the tested pivots near unit scale.
    alpha = matrix[0][0]
    if not alpha.is_finite() or not alpha > 0:
        raise ArithmeticError('Invalid alpha')
    q = [[finite(x/alpha) for x in row] for row in matrix]
    q[0][0] -= arb(1)/2
    L = [[arb(int(i == j)) for j in range(n)] for i in range(n)]
    pivots = []
    for k in range(n):
        pivot = finite(q[k][k]-sum((L[k][j]*L[k][j]*pivots[j] for j in range(k)), arb(0)))
        pivots.append(pivot)
        if not pivot > 0:
            result = {'status': 'inconclusive', 'stopped_pivot': k,
                      'normalized_pivots': [record(x) for x in pivots]}
            if pivot < 0:
                vector = [arb(0)]*n
                vector[k] = arb(1)
                for i in range(k-1, -1, -1):
                    vector[i] = -sum((L[j][i]*vector[j] for j in range(i+1, k+1)), arb(0))
                rationals = [str(finite(x).mid().fmpq()) for x in vector]
                exact = [arb(fmpq(x)) for x in rationals]
                value = quadratic(q, exact)
                result.update(vector=rationals, normalized_quadratic=record(value))
                if value < 0:
                    result['status'] = 'certified_negative_overlap_witness'
            return result
        for i in range(k+1, n):
            L[i][k] = finite((q[i][k]-sum((L[i][j]*L[k][j]*pivots[j]
                                         for j in range(k)), arb(0)))/pivot)
    return {'status': 'certified_positive_definite_overlap_form',
            'normalized_pivots': [record(x) for x in pivots],
            'meaning': 'Rules out only this 29-dimensional inverse-energy overlap witness; not a spectral gap.'}


def ldl_controls():
    positive = certify_overlap_form([[arb(2), arb(0)], [arb(0), arb(3)]])
    negative = certify_overlap_form([[arb(2), arb(2)], [arb(2), arb(3)]])
    assert positive['status'] == 'certified_positive_definite_overlap_form'
    assert negative['status'] == 'certified_negative_overlap_witness'
    return {'positive_control': positive['status'], 'negative_control': negative['status']}


def main():
    if not __debug__:
        raise RuntimeError('Run without -O so certificate controls remain enabled')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--packet-dir', type=Path, required=True,
                        help='Existing public certified directory; read-only inputs')
    parser.add_argument('--full', action='store_true', help='Evaluate full matrix only after review')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    packet = args.packet_dir.resolve()
    if args.output.resolve().parent == packet:
        raise ValueError('Keep this preparation output outside the authoritative input packet')
    if flint.__version__ != '0.9.0':
        raise RuntimeError('This implementation is scoped to python-flint 0.9.0')
    ctx.prec = PRECISION
    started = time.perf_counter()
    moments, coeffs, inputs = load_inputs(packet)
    sys.path.insert(0, str(packet))
    geom = importlib.import_module('barker_certified_coefficients')
    if Path(geom.__file__).resolve() != packet/'barker_certified_coefficients.py':
        raise ValueError('Wrong geometry module imported')
    normal = geom.normal_modes()
    rows = basis(geom.GROUPS)
    checks, first, preflight_stats = preflight(geom, normal, rows, moments, coeffs)
    result = {'scope': 'Actual R8 beta1 J5 kappa7/10; full 29 i-phased resonant cubic basis',
              'mode': 'full' if args.full else 'preflight_only',
              'precision_bits': PRECISION, 'python_flint': flint.__version__,
              'basis': [name for name, _ in rows], 'moment_count': len(moments),
              'checks': checks, 'ldl_controls': ldl_controls(),
              'first_column': [record(x) for x in first],
              'preflight_stats': preflight_stats, 'inputs': inputs,
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'limitations': ['No new quadrature; saved rate intervals adopted.',
                             'Constant-rate checks do not assume Gibbs reversibility.',
                             'Positive overlap form is not a spectral-gap certificate.']}
    if args.full:
        matrix, stats = full_matrix(geom, normal, rows, moments, checks)
        for i in range(len(rows)):
            near_zero(matrix[i][0]-first[i], f'full_first_column_{i}', checks, arb('1e-40'))
        result.update(matrix_lower=[{'i': i, 'j': j, 'enclosure': record(matrix[i][j])}
                                    for i in range(29) for j in range(i+1)],
                      matrix_stats=stats, certificate=certify_overlap_form(matrix))
    if ctx.prec != PRECISION:
        raise ArithmeticError('Unexpected precision change')
    result['elapsed_seconds'] = time.perf_counter()-started
    result['status'] = 'PASS'
    args.output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8', newline='\n')
    print(json.dumps({'status': result['status'], 'mode': result['mode'],
                      'seconds': result['elapsed_seconds'], 'output': str(args.output)}), flush=True)


if __name__ == '__main__':
    main()
