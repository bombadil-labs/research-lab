"""Arb contraction of all 29 actual R8 resonant coefficients through degree 3.

See barker-cubic-coefficients.md for the exact mode and conditional Wick formulas.
The default run is a constant-rate algebra control, NOT Barker moment evidence.
--certified obtains the 15 interval moments from barker_certified_moments.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import flint
from flint import arb, arb_mat, ctx

ZERO = (0, 0, 0, 0)
PRECISION = 160
GROUPS = ((0,), (1,), (2, 3), (4, 5), (6,), (7,), (8, 9, 10, 11))
COORDINATES = ('A+', 'A-', 'B+', 'B-')


def constant(value):
    return {ZERO: arb(value)}


def linear(values):
    return {tuple(int(i == j) for i in range(4)): arb(value)
            for j, value in enumerate(values)}


def add(*polys):
    result = {}
    for poly in polys:
        for powers, value in poly.items():
            result[powers] = result.get(powers, arb(0)) + value
    return result


def scale(poly, scalar):
    return {powers: scalar * value for powers, value in poly.items()}


def multiply(*polys):
    result = constant(1)
    for poly in polys:
        product = {}
        for left, a in result.items():
            for right, b in poly.items():
                powers = tuple(x + y for x, y in zip(left, right))
                product[powers] = product.get(powers, arb(0)) + a * b
        result = product
    return result


def identity(n):
    return arb_mat([[int(i == j) for j in range(n)] for i in range(n)])


def diagonal(values):
    return arb_mat([[value if i == j else 0 for j in range(len(values))]
                    for i, value in enumerate(values)])


def normal_modes():
    coords = ((0, 0), (1, 0), (0, 1), (1, 1))
    lookup = {site: i for i, site in enumerate(coords)}
    D = arb_mat(8, 4)
    L = 4 * identity(4)
    for n, site in enumerate(coords):
        for axis, step in enumerate(((1, 0), (0, 1))):
            for sign in (-1, 1):
                neighbor = tuple(site[i] + sign * step[i] for i in range(2))
                if neighbor in lookup:
                    D[2*n + axis, lookup[neighbor]] = arb(sign) / 2
                    L[n, lookup[neighbor]] = -1
    B = arb_mat(12, 12)
    scalar = identity(4) + L + D.transpose() * D
    for i in range(4):
        for j in range(4):
            B[i, j] = scalar[i, j]
        for j in range(8):
            B[i, 4+j] = B[4+j, i] = -D[j, i]
    for j in range(8):
        B[4+j, 4+j] = 4
    characters = [arb_mat([[arb((-1)**(a*x+b*y))/2] for x, y in coords])
                  for a, b in ((0, 0), (1, 0), (0, 1), (1, 1))]
    eigenvalues = [arb(3), arb(9)/2]
    for sign, count, center, radical in ((-1, 2, 19, 17), (1, 2, 19, 17),
                                         (-1, 1, 23, 57), (1, 1, 23, 57)):
        eigenvalues.extend([(arb(center)+sign*arb(radical).sqrt())/4] * count)
    eigenvalues.extend([arb(4)] * 4)
    columns = []
    for j, character in enumerate((0, 0, 1, 2, 1, 2, 3, 3)):
        u = characters[character]
        du = D * u
        denom = 4 - eigenvalues[j]
        norm = (1 + 1/(2*denom**2)).sqrt()
        phase = -1 if j == 0 else 1
        columns.append([phase*u[i, 0]/norm for i in range(4)]
                       + [phase*du[i, 0]/(denom*norm) for i in range(8)])
    for u in characters:
        du = D * u
        columns.append([arb(0)]*4 + [arb(2).sqrt()*entry
            for n in range(4) for entry in (du[2*n+1, 0], -du[2*n, 0])])
    V = arb_mat([[columns[j][i] for j in range(12)] for i in range(12)])
    return D, B, V, eigenvalues, coords


def local_square_root(site):
    """Exact radical square root with diagonal quadratic order A+,A-,B+,B-."""
    sigma = (-1)**sum(site)
    spatial = ((arb(1)/arb(2).sqrt(), arb(sigma)/arb(2).sqrt()),
               (arb(1)/arb(2).sqrt(), -arb(sigma)/arb(2).sqrt()))
    H = arb_mat(4, 4)
    taus = []
    for channel, nu in enumerate((arb(86)/1593, arb(2)/43)):
        for branch, sign in enumerate((1, -1)):
            tau = (nu + sign*(nu**2 + 4*nu).sqrt())/4
            taus.append(tau)
            norm = (nu/4 + tau**2).sqrt()
            oS, oV = nu.sqrt()/(2*norm), tau/norm
            for axis in range(2):
                H[axis, 2*channel+branch] = spatial[channel][axis]*(oS/2+nu.sqrt()*oV/4)
                H[2+axis, 2*channel+branch] = spatial[channel][axis]*nu.sqrt()*oV
    return H, taus


def check_residual(name, residual, checks):
    tolerance = arb(2)**(-100)
    entries = [residual[i, j] for i in range(residual.nrows())
               for j in range(residual.ncols())]
    if not all(value.is_finite() and value.contains(0) and abs(value) < tolerance
               for value in entries):
        raise AssertionError(f'{name}: residual does not enclose zero within 2^-100')
    checks[name] = {'entries': len(entries), 'encloses_zero': True,
                    'absolute_bound': '2^-100'}


def build_coefficient_maps():
    """Return real even-polynomial maps in the i-phased orthonormal basis."""
    D, B, V, eigenvalues, coords = normal_modes()
    checks = {}
    check_residual('normal_basis_orthogonality', V.transpose()*V-identity(12), checks)
    check_residual('normal_basis_eigenvectors', B*V-V*diagonal(eigenvalues), checks)
    source_v0 = [-1/arb(6).sqrt()]*4 + [arb(s)/arb(24).sqrt()
                                            for s in (-1, -1, 1, -1, -1, 1, 1, 1)]
    check_residual('source_observable_phase',
                   arb_mat([[V[i, 0]-source_v0[i]] for i in range(12)]), checks)
    inv_omega = diagonal([1/value.sqrt() for value in eigenvalues])
    J4 = arb_mat([[int((i+2) % 4 == j) for j in range(4)] for i in range(4)])
    maps = {'degree1_f': constant(0)}
    labels = [('g%d_j%d_k%d' % (g, j, k), g, j, k)
              for g, group in enumerate(GROUPS) for j in group for k in group]
    maps.update({label: constant(0) for label, _, _, _ in labels})
    for n, site in enumerate(coords):
        F = arb_mat(4, 12)
        for axis in range(2):
            F[axis, 4+2*n+axis] = 1
            for j in range(4):
                F[2+axis, j] = D[2*n+axis, j]
        A = F*V*inv_omega
        H, taus = local_square_root(site)
        G = H.inv()*A
        R = G.transpose()*G
        check_residual(f'site{n}_covariance', A*A.transpose()-H*H.transpose(), checks)
        check_residual(f'site{n}_conditional_rows', G*G.transpose()-identity(4), checks)
        check_residual(f'site{n}_quadratic_diagonal', H.transpose()*J4*H-diagonal(taus), checks)
        m = [linear([G[i, j] for i in range(4)]) for j in range(12)]
        w = [sum((V[4+2*n+axis, j]*V[4+2*n+axis, 0] for axis in range(2)), arb(0))
             for j in range(12)]
        l = arb_mat([[arb(3).sqrt()*V[4+2*n+i, 0] if i < 2 else 0]
                     for i in range(4)])
        b = arb_mat([[arb(3).sqrt()*w[j]/eigenvalues[j].sqrt()] for j in range(12)])
        check_residual(f'site{n}_measurable_position', b-A.transpose()*l, checks)
        check_residual(f'site{n}_local_source_norm', arb_mat([[w[0]-arb(1)/12]]), checks)
        lh = H.transpose()*l
        L = linear([lh[i, 0] for i in range(4)])
        maps['degree1_f'] = add(maps['degree1_f'], scale(add(multiply(m[0], L), constant(w[0])), -1))
        for label, group, j, k in labels:
            cubic = add(multiply(m[0], m[j], m[k]), scale(m[k], -R[0, j]),
                        scale(m[j], -R[0, k]), scale(m[0], -R[j, k]))
            quadratic_jk = add(multiply(m[j], m[k]), constant(-R[j, k]))
            quadratic_0k = add(multiply(m[0], m[k]), constant(-R[0, k]))
            quadratic_0j = add(multiply(m[0], m[j]), constant(-R[0, j]))
            P = add(multiply(L, cubic), scale(quadratic_jk, w[0]),
                    scale(quadratic_0k, w[j]), scale(quadratic_0j, -w[k]))
            normalization = arb(2).sqrt() if group == 0 else arb(1)
            maps[label] = add(maps[label], scale(P, -1/(2*normalization)))
    maps = {label: {powers: value for powers, value in poly.items()
                    if all(power % 2 == 0 for power in powers)}
            for label, poly in maps.items()}
    assert len(maps) == 29
    assert all(sum(powers) <= 4 for poly in maps.values() for powers in poly)
    return maps, checks, taus


def moment_keys():
    keys = {ZERO}
    for i in range(4):
        keys.add(tuple(2*int(k == i) for k in range(4)))
        for j in range(i, 4):
            keys.add(tuple(2*int(k == i)+2*int(k == j) for k in range(4)))
    return keys


def gaussian_moments(rate=1):
    result = {}
    for powers in moment_keys():
        value = arb(rate)
        for power in powers:
            value *= {0: 1, 2: 1, 4: 3}[power]
        result[powers] = value
    return result


def contract(maps, moments):
    if set(moments) != moment_keys():
        raise ValueError('Expected precisely the 15 even moment keys in four coordinates')
    if not all(isinstance(value, arb) and value.is_finite() for value in moments.values()):
        raise ValueError('Every moment must be a finite Arb enclosure')
    return {label: sum((value*moments[powers] for powers, value in poly.items()), arb(0))
            for label, poly in maps.items()}


def constant_rate_control(maps, checks):
    coefficients = contract(maps, gaussian_moments())
    check_residual('constant_rate_degree1', arb_mat([[coefficients['degree1_f']+arb(2)/3]]), checks)
    check_residual('constant_rate_all_28_cubics',
                   arb_mat([[value] for label, value in coefficients.items() if label != 'degree1_f']), checks)
    m2 = sum((value*value for value in coefficients.values()), arb(0))
    check_residual('constant_rate_retained_m2', arb_mat([[m2-arb(4)/9]]), checks)
    return coefficients


def interval_record(value):
    return {'ball': value.str(60, more=True),
            'lower_rational': str(value.lower().fmpq()),
            'upper_rational': str(value.upper().fmpq())}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--certified', action='store_true', help='Use certified Barker moments instead of constant-rate controls')
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    ctx.prec = PRECISION
    maps, checks, taus = build_coefficient_maps()
    constant_rate_control(maps, checks)
    moment_engine_metadata = None
    if args.certified:
        import barker_certified_moments as moment_engine
        moments = moment_engine.compute_moments()
        moment_engine_metadata = {
            'script_sha256': hashlib.sha256(Path(moment_engine.__file__).read_bytes()).hexdigest(),
            'S': moment_engine.S, 'panel_denominator': moment_engine.PANEL_DENOMINATOR,
            'order': moment_engine.ORDER, 'absolute_budget': moment_engine.ABSOLUTE_BUDGET}
        if ctx.prec != PRECISION:
            raise ArithmeticError('Moment engine changed the declared Arb precision')
        mode = 'certified_barker_moments'
        parameters = {'beta_J': '5', 'kappa': '7/10', 'continuous_beta_scaled_out': True}
    else:
        moments = gaussian_moments()
        mode = 'constant_rate_algebra_control_only'
        parameters = {'constant_rate': '1', 'not_barker_quadrature': True}
    coefficients = contract(maps, moments)
    alpha = -coefficients['degree1_f']
    m2 = sum((value*value for value in coefficients.values()), arb(0))
    if not m2.is_finite():
        raise ArithmeticError('Nonfinite retained m2 enclosure')
    lower = max(m2.lower().fmpq(), 0)
    report = {
        'scope': mode, 'precision_bits': PRECISION, 'python_flint': flint.__version__,
        'parameters': parameters, 'moment_engine': moment_engine_metadata, 'coordinate_order': COORDINATES,
        'basis_phase': 'degree1=i*z0; every cubic=i times the basis in HERMITE-BOUNDS',
        'group_mode_indices': GROUPS, 'local_quadratic_eigenvalues': [interval_record(t) for t in taus],
        'checks': checks, 'moments': {','.join(map(str, key)): interval_record(value)
                                    for key, value in sorted(moments.items())},
        'coefficients': {label: interval_record(value) for label, value in coefficients.items()},
        'alpha': interval_record(alpha), 'retained_m2_component': interval_record(m2),
        'retained_m2_lower_bound_rational': str(lower),
        'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'limitations': ['No Hermite tail enclosure here', 'No m3 energy enclosure here',
                        'No low-rate spectral mass certificate',
                        'Certified mode inherits moment-engine integration and tail assumptions']}
    output = args.output or Path(__file__).with_name('barker-certified-coefficients-' + ('barker' if args.certified else 'control') + '.json')
    output.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8', newline='\n')
    print(json.dumps({'report': str(output), 'scope': mode, 'coefficient_count': len(coefficients),
                      'control_groups': len(checks), 'alpha': alpha.str(25),
                      'retained_m2': m2.str(25)}, indent=2))


if __name__ == '__main__':
    main()
