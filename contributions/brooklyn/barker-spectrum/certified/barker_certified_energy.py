"""Validated local Barker derivative energy and retained degree-three energy.

Uses the same fixed Mellin/Gauss-Legendre protocol as the rate-moment engine.
The separate derivation is in barker-local-retained-energy.md.
"""
from math import comb, factorial
from fractions import Fraction
from pathlib import Path
import hashlib
import json
import time

from flint import arb, acb, fmpq, ctx
import flint
import barker_certified_moments as engine
from barker_certified_coefficients import normal_modes, local_square_root, interval_record


def add_term(terms, key, value):
    terms[key] = terms.get(key, 0) + value


def squared_rate_terms(probabilities, scales, kappa):
    """Partial fractions in L_d=(1+A_d exp(t))^-1, also for (r')^2."""
    square, derivative = {}, {}
    indices = sorted(probabilities)
    for i in indices:
        p = kappa**2 * probabilities[i]**2
        add_term(square, (i, 2), p)
        for j, factor in ((2, 1), (3, -2), (4, 1)):
            add_term(derivative, (i, j), factor*p)
    for pos, i in enumerate(indices):
        for j in indices[pos+1:]:
            ratio = scales[j]/scales[i]
            gap = 1-ratio
            p = 2*kappa**2*probabilities[i]*probabilities[j]
            add_term(square, (i, 1), p/gap)
            add_term(square, (j, 1), -p*ratio/gap)
            add_term(derivative, (i, 1), -2*p*ratio/gap**3)
            add_term(derivative, (j, 1), 2*p*ratio**2/gap**3)
            add_term(derivative, (i, 2), p*ratio/gap**2)
            add_term(derivative, (j, 2), p*ratio/gap**2)
    return square, derivative


def partial_fraction_control():
    p = {-1: Fraction(1, 7), 0: Fraction(2, 7), 1: Fraction(4, 7)}
    scales = {-1: Fraction(1, 5), 0: Fraction(1), 1: Fraction(5)}
    kappa = Fraction(7, 10)
    sq, dsq = squared_rate_terms(p, scales, kappa)
    for u in (Fraction(0), Fraction(1, 13), Fraction(1), Fraction(17)):
        l = {d: 1/(1+a*u) for d, a in scales.items()}
        rate = kappa*sum(p[d]*l[d] for d in p)
        derivative = -kappa*sum(p[d]*(l[d]-l[d]**2) for d in p)
        assert sum(v*l[d]**j for (d, j), v in sq.items()) == rate**2
        assert sum(v*l[d]**j for (d, j), v in dsq.items()) == derivative**2


def reflect_terms(terms):
    constant = arb(0)
    positive, negative = {}, {}
    for (d, j), value in terms.items():
        if d >= 0:
            add_term(positive, (d, j), value)
        else:
            constant += value
            for k in range(1, j+1):
                add_term(negative, (-d, k), value*((-1)**k)*comb(j, k))
    return constant, positive, negative


def q_polynomials(z):
    q = {1: acb(1)}
    for j in range(2, 5):
        q[j] = q[j-1]*(j-1-z)/(j-1)
    return q


def moment_majorant(alpha, b):
    v = 1/(1-abs(b)/3)
    return engine.gaussian_moment(alpha)*v**(2+sum(alpha)//2)


def errors(alpha, reflected):
    # Fixed independently of outcomes, matching the rate engine's protocol.
    S, width, n = arb(20), arb(1)/4, 24
    strip, c = arb(1)/4, arb(1)/2
    tail, modulus = arb(0), arb(0)
    pi = arb.pi()
    for terms in reflected[1:]:
        for (d, j), value in terms.items():
            mass = value.abs_upper()
            integral_tail = (-pi*S).exp()*sum(
                (arb(comb(j-1, k)*factorial(k))*(S+j)**(j-1-k)/pi**(k+1)
                 for k in range(j)), arb(0))
            tail += mass*3*(-c*5*d).exp()*moment_majorant(alpha, c)*integral_tail/factorial(j-1)
            modulus += mass*(-(c-strip)*5*d).exp()*moment_majorant(alpha, c+strip)*(S+j+2)**(j-1)/(2*factorial(j-1)*(pi/4).sin())
    quadrature = 2*S*modulus*(width/strip)**(2*n)/((2*n+1)*comb(2*n, n)**2)
    return tail.abs_upper(), quadrature.abs_upper()


def compute_energy_moments():
    ctx.prec = 160
    assert (engine.S, engine.PANEL_DENOMINATOR, engine.ORDER, engine.PRECISION) == (20, 4, 24, 160)
    partial_fraction_control()
    p = engine.frame_probabilities()
    scales = {d: arb(5*d).exp() for d in p}
    terms = squared_rate_terms(p, scales, arb(7)/10)
    reflected = [reflect_terms(item) for item in terms]
    keys = list(engine.monomial_keys())
    sums = [{alpha: acb(0) for alpha in keys} for _ in terms]
    for s, weight in engine.quadrature_nodes():
        z = acb(arb(1)/2, s)
        q = q_polynomials(z)
        exponentials = {d: (-5*d*z).exp() for d in range(5)}
        amplitudes = []
        for _, pos, neg in reflected:
            amplitudes.append(tuple(sum((value*exponentials[d]*q[j] for (d, j), value in side.items()), acb(0)) for side in (pos, neg)))
        factor = weight/(2*(arb.pi()*z).sin())
        for alpha in keys:
            plus = engine.F_alpha(z, alpha, sign=1)
            minus = engine.F_alpha(z, alpha, sign=-1)
            for i, (ap, am) in enumerate(amplitudes):
                sums[i][alpha] += factor*(ap*plus+am*minus)
    results, receipts = [], []
    for i, reflection in enumerate(reflected):
        result, receipt = {}, {}
        for alpha in keys:
            raw = sums[i][alpha]
            assert raw.is_finite() and raw.imag.contains(0)
            tail, quadrature = errors(alpha, reflection)
            result[alpha] = reflection[0]*engine.gaussian_moment(alpha)+raw.real+arb(0, tail+quadrature)
            assert result[alpha].is_finite()
            receipt[','.join(map(str, alpha))] = {
                'integral': interval_record(result[alpha]),
                'tail_bound': interval_record(tail),
                'quadrature_bound': interval_record(quadrature),
                'evaluation_radius': interval_record(raw.real.rad())}
        results.append(result)
        receipts.append(receipt)
    return results, receipts


def read_ball(record):
    lower = arb(fmpq(record['lower_rational']))
    upper = arb(fmpq(record['upper_rational']))
    return (lower+upper)/2 + arb(0, ((upper-lower)/2).abs_upper())


def key(*indices):
    powers = [0]*4
    for i in indices:
        powers[i] += 2
    return tuple(powers)


def squared(value):
    # Arb's generic power can return nan for a zero-centered input ball.
    return value*value


def local_energies(rate, square, derivative):
    _, _, V, _, coords = normal_modes()
    site_records = []
    total_remainder = arb(0)
    for site, coordinate in enumerate(coords):
        H, taus = local_square_root(coordinate)
        l = [arb(3).sqrt()*V[4+2*site+i, 0] for i in range(2)]+[arb(0), arb(0)]
        b = [-arb(2).sqrt()*sum((H[i, j]*l[i] for i in range(4)), arb(0)) for j in range(4)]
        a2 = arb(1)/6
        M0 = rate[key()]
        E1 = a2*squared(M0)+sum((squared(b[i])*squared(rate[key(i)]) for i in range(4)), arb(0))
        E3 = a2*sum((squared(rate[key(i)]-M0)/2 for i in range(4)), arb(0))
        for i in range(4):
            E3 += squared(b[i])*(squared(rate[key(i, i)]-3*rate[key(i)])/6+sum((squared(rate[key(i, j)]-rate[key(i)])/2 for j in range(4) if j != i), arb(0)))
        S = a2*square[key()]+sum((squared(b[i])*square[key(i)] for i in range(4)), arb(0))
        for j in range(4):
            S += 4*squared(taus[j])*(a2*derivative[key(j)]+sum((squared(b[i])*derivative[key(i, j)] for i in range(4)), arb(0)))
        residual = S-E1-3*E3
        assert all(value.is_finite() for value in (S, E1, E3, residual))
        assert not residual < 0, 'Inconsistent negative Sobolev residual'
        total_remainder += residual
        site_records.append({name: interval_record(value) for name, value in
                             (('S', S), ('E1', E1), ('E3', E3), ('residual', residual))})
    return site_records, (arb(4)/5*total_remainder).upper()


def main():
    start = time.perf_counter()
    results, receipts = compute_energy_moments()
    coefficient_path = Path(__file__).with_name('barker-certified-coefficients-barker.json')
    coefficient_report = json.loads(coefficient_path.read_text(encoding='utf-8'))
    rate = {tuple(map(int, k.split(','))): read_ball(v) for k, v in coefficient_report['moments'].items()}
    sites, tail = local_energies(rate, *results)
    alpha = read_ball(coefficient_report['alpha'])
    retained = read_ball(coefficient_report['retained_m2_component'])
    m2_lower, m2_upper = retained.lower(), (retained+tail).upper()
    variance_upper = (m2_upper-alpha.lower()*alpha.lower()).upper()
    assert alpha > 0 and variance_upper > 0
    mass_upper = (variance_upper/(variance_upper+alpha.lower()*alpha.lower()/4)).upper()
    assert mass_upper < arb('0.055484')
    report = {'scope': 'local_derivative_energy_and_degree3_posterior',
              'parameters': {'precision_bits': 160, 'S': 20, 'panel_width': '1/4', 'order': 24},
              'python_flint': flint.__version__, 'partial_fraction_exact_controls': 8,
              'r_squared': receipts[0], 'r_prime_squared': receipts[1],
              'sites': sites, 'projected_tail_squared_upper': interval_record(tail),
              'tail_squared_over_alpha_squared': interval_record(tail/alpha**2),
              'full_m2_lower_bound': interval_record(m2_lower),
              'full_m2_upper_bound': interval_record(m2_upper),
              'variance_upper_bound': interval_record(variance_upper),
              'mass_below_half_mean_upper_bound': interval_record(mass_upper),
              'mass_bound_rounded_up': '0.055484',
              'source_coefficients_sha256': hashlib.sha256(coefficient_path.read_bytes()).hexdigest(),
              'dependency_sha256': {name: hashlib.sha256(Path(__file__).with_name(name).read_bytes()).hexdigest()
                                    for name in ('barker_certified_moments.py', 'barker_certified_coefficients.py')},
              'script_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              'elapsed_seconds': time.perf_counter()-start,
              'limitations': ['No m3 Dirichlet integral', 'No positive lower bound for low-rate spectral mass',
                              'Posterior tail is an upper bound, not the actual residual size']}
    output = Path(__file__).with_name('barker-certified-energy.json')
    output.write_text(json.dumps(report, indent=2)+'\n', encoding='utf-8', newline='\n')
    print(json.dumps({'report': str(output), 'tail_squared_upper': str(tail),
                      'tail_squared_over_alpha_squared': str(tail/alpha**2),
                      'mass_below_half_mean_upper_bound': str(mass_upper),
                      'elapsed_seconds': report['elapsed_seconds']}, indent=2))


if __name__ == '__main__':
    main()
