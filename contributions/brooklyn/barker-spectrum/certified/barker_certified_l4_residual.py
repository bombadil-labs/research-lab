"""Validated fourth moment of the true local cubic residual.

Root, Codex session01a21a8d-14b0-72a2-be27-b5ea53bd5d7a.
Uses the public certified model/coefficient receipt and the generalized moment
engine by derivative_audit. No full third-moment or spectral support claim.
"""
from pathlib import Path
from fractions import Fraction
import hashlib
import json
import time

HERE = Path(__file__).resolve().parent
PUBLIC = HERE
from flint import arb, ctx
from barker_certified_coefficients import normal_modes, local_square_root, interval_record
from barker_certified_energy import read_ball
from barker_certified_moments import gaussian_moment, frame_probabilities

ZERO = (0, 0, 0, 0, 0)  # rate power, then four Gaussian powers


def constant(x):
    return {ZERO: x}


def variable(i):
    return {tuple(int(j == i) for j in range(5)): 1}


def add(*polys):
    out = {}
    for poly in polys:
        for key, value in poly.items():
            out[key] = out.get(key, 0) + value
    return out


def scale(poly, scalar):
    return {key: value*scalar for key, value in poly.items()}


def multiply(*polys):
    out = constant(1)
    for poly in polys:
        product = {}
        for left, a in out.items():
            for right, b in poly.items():
                key = tuple(x+y for x, y in zip(left, right))
                product[key] = product.get(key, 0) + a*b
        out = product
    return out


def moment_key(*indices):
    key = [0]*4
    for i in indices:
        key[i] += 2
    return tuple(key)


def residual_polynomial(rate, b, a2):
    z = [variable(i+1) for i in range(4)]
    squares = [multiply(v, v) for v in z]
    m0 = rate[moment_key()]
    A = add(constant(m0), *(scale(add(squares[i], constant(-1)),
                                  (rate[moment_key(i)]-m0)/2) for i in range(4)))
    B = constant(0)
    for i in range(4):
        mi = rate[moment_key(i)]
        component = add(scale(z[i], mi),
                        scale(add(multiply(squares[i], z[i]), scale(z[i], -3)),
                              (rate[moment_key(i, i)]-3*mi)/6))
        component = add(component, *(scale(multiply(z[i], add(squares[j], constant(-1))),
                                           (rate[moment_key(i, j)]-mi)/2)
                                     for j in range(4) if j != i))
        B = add(B, scale(component, b[i]))
    U = add(variable(0), scale(A, -1))
    V = add(multiply(variable(0), add(*(scale(z[i], b[i]) for i in range(4)))), scale(B, -1))
    U2, V2 = multiply(U, U), multiply(V, V)
    fourth = add(scale(multiply(U2, U2), 3*a2*a2),
                 scale(multiply(U2, V2), 2*a2), multiply(V2, V2))
    assert all(k[0] <= 4 and sum(k[1:]) <= 12 for k in fourth)
    return fourth


def constant_rate_control():
    kappa = Fraction(7, 10)
    keys = [moment_key()] + [moment_key(i) for i in range(4)]
    keys += [moment_key(i, j) for i in range(4) for j in range(i, 4)]
    rate = {a: kappa*gaussian_moment(a) for a in keys}
    poly = residual_polynomial(rate, [Fraction(i+1, 7) for i in range(4)], Fraction(1, 6))
    substituted = {}
    for (k, *alpha), value in poly.items():
        key = tuple(alpha)
        substituted[key] = substituted.get(key, 0) + value*kappa**k
    assert all(value == 0 for value in substituted.values())


def main():
    from barker_certified_l4_moments import compute_moments
    start = time.perf_counter()
    ctx.prec = 256
    constant_rate_control()
    coefficient_path = PUBLIC / 'barker-certified-coefficients-barker.json'
    energy_path = PUBLIC / 'barker-certified-energy.json'
    coefficient = json.loads(coefficient_path.read_text(encoding='utf-8'))
    energy = json.loads(energy_path.read_text(encoding='utf-8'))
    rate = {tuple(map(int, key.split(','))): read_ball(value)
            for key, value in coefficient['moments'].items()}
    _, _, modes, _, sites = normal_modes()
    polynomials = []
    requests = set()
    for n, site in enumerate(sites):
        H, _ = local_square_root(site)
        ell = [arb(3).sqrt()*modes[4+2*n+i, 0] for i in range(2)] + [arb(0), arb(0)]
        b = [-arb(2).sqrt()*sum((H[i, j]*ell[i] for i in range(4)), arb(0)) for j in range(4)]
        raw = residual_polynomial(rate, b, arb(1)/6)
        poly = {key: value for key, value in raw.items() if all(a % 2 == 0 for a in key[1:])}
        assert all(value.is_finite() for value in poly.values())
        polynomials.append(poly)
        requests.update((key[0], key[1:]) for key in poly)
    moments, moment_receipt = compute_moments(sorted(requests), precision=256, S=44,
                                            panel_denominator=4, order=52, absolute_budget='1e-45')
    assert ctx.prec == 256
    results = []
    norm_sum = arb(0)
    for n, poly in enumerate(polynomials):
        fourth = sum((value*moments[(key[0], key[1:])] for key, value in poly.items()), arb(0))
        assert fourth.is_finite() and fourth > 0
        assert fourth.rad() < arb('1e-40')
        upper = fourth.upper()
        norm_upper = upper.sqrt().sqrt().upper()
        norm_sum += norm_upper
        results.append({'site': n, 'terms': len(poly), 'fourth_moment': interval_record(fourth),
                        'L4_norm_upper': interval_record(norm_upper)})
    projected_L4_squared = (norm_sum*norm_sum).upper()
    eta2 = read_ball(energy['projected_tail_squared_upper']).upper()
    probabilities = frame_probabilities()
    cx = probabilities[0] + sum((probabilities[-d] for d in range(1, 5)), arb(0))
    delta2 = (8*arb(7)/10*cx*(eta2+3*projected_L4_squared)).upper()
    rate_L2_delta2 = (8*moments[(2, (0, 0, 0, 0))].sqrt()*projected_L4_squared).upper()
    alpha = read_ball(coefficient['alpha'])
    ratio = delta2/(alpha*alpha*alpha)
    holder_bounds = {}
    for p in (2, 3, 4):
        # Interpolate the residual between L2 and L4, then use rate Lp.
        log_product = (moments[(p, (0, 0, 0, 0))].log()
                       + (p-2)*eta2.log() + 2*projected_L4_squared.log())/p
        bound = (8*log_product.exp()).upper()
        holder_bounds[str(p)] = {'dirichlet_squared_upper': interval_record(bound),
                                 'upper_over_alpha_cubed': interval_record(bound/(alpha*alpha*alpha))}
    improvement = (8*arb(7)/10*eta2)/bound
    assert improvement > 8000000
    sources = [coefficient_path, energy_path, Path(__file__), HERE/'barker_certified_l4_moments.py',
               PUBLIC/'barker_certified_moments.py', PUBLIC/'barker_certified_coefficients.py',
               PUBLIC/'barker_certified_energy.py', HERE/'barker-local-fourth-moment.md']
    receipt = {'status': 'PASS', 'scope': 'Local L4 residual and rare-weight Dirichlet upper bound only',
               'precision_bits': ctx.prec, 'constant_rate_polynomial_control': True,
               'moments': moment_receipt, 'local_residuals': results,
               'projected_L4_squared_upper': interval_record(projected_L4_squared),
               'projected_L2_squared_upper': interval_record(eta2), 'c_x': interval_record(cx),
               'dirichlet_tail_squared_upper': interval_record(delta2),
               'rate_L2_dirichlet_tail_squared_upper': interval_record(rate_L2_delta2),
               'rate_L2_upper_over_alpha_cubed': interval_record(rate_L2_delta2/(alpha*alpha*alpha)),
               'holder_interpolation_bounds': holder_bounds,
               'universal_to_holder4_ceiling_ratio': interval_record(improvement),
               'dirichlet_upper_over_alpha_cubed': interval_record(ratio),
               'source_sha256': {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
                                 for p in sources},
               'elapsed_seconds': time.perf_counter()-start,
               'limitations': ['No retained third moment was computed',
                               'An upper bound is not the actual residual or its energy',
                               'No positive low-rate mass or spectral support claim']}
    output = HERE/'barker-certified-l4-residual.json'
    output.write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8', newline='\n')
    print(json.dumps({'status': 'PASS', 'moment_requests': len(requests),
                      'fourth_moments': [r['fourth_moment']['ball'] for r in results],
                      'dirichlet_upper': interval_record(delta2)['ball'],
                      'rate_L2_dirichlet_upper': interval_record(rate_L2_delta2)['ball'],
                      'rate_L2_upper_over_alpha_cubed': interval_record(rate_L2_delta2/(alpha*alpha*alpha))['ball'],
                      'upper_over_alpha_cubed': interval_record(ratio)['ball'],
                      'holder_upper_over_alpha_cubed': {p: r['upper_over_alpha_cubed']['ball'] for p, r in holder_bounds.items()},
                      'elapsed_seconds': receipt['elapsed_seconds'], 'output': str(output)}))


if __name__ == '__main__':
    main()
