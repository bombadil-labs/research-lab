"""One frozen A/alpha - I/2 test using the published Barker interval matrix.

Standard library only. Validates the packet with its pinned published checker
first, then reuses its exact rational/outward 160-bit interval operations.
No new matrix contractions, integration, basis or threshold search.
"""
import argparse
from fractions import Fraction as F
import hashlib
import importlib.util
import json
from pathlib import Path
import subprocess
import sys

CHECKER_SHA = 'fe8674656d7230b85c0333b5dbc30b2c481fcaa58e7126ebb233a5bdaf05fdd2'
MATRIX_SHA = '4bee48f1d699dc6e6782d39158cb203b522ee21a9c86bcd9ebe0129dd497e7b5'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def interval_record(x):
    return {'lower_rational': str(x[0]), 'upper_rational': str(x[1])}


def schur(matrix, arithmetic):
    """Retain the first failed interval; failure alone is not a negative witness."""
    work = [row[:] for row in matrix]
    pivots = []
    for k in range(len(work)):
        pivot = work[k][k]
        if pivot[0] <= 0:
            return {'status': 'INCONCLUSIVE', 'positive_pivots': len(pivots),
                    'pivots': [interval_record(x) for x in pivots],
                    'first_failed_index': k, 'first_failed_pivot': interval_record(pivot)}
        pivots.append(pivot)
        for i in range(k+1, len(work)):
            for j in range(k+1, i+1):
                update = arithmetic.divide_positive(
                    arithmetic.multiply(work[i][k], work[j][k]), pivot)
                work[i][j] = arithmetic.subtract(work[i][j], update)
                work[j][i] = work[i][j]
    return {'status': 'CERTIFIED_POSITIVE_DEFINITE', 'positive_pivots': len(pivots),
            'pivots': [interval_record(x) for x in pivots],
            'minimum_pivot_lower_rational': str(min(x[0] for x in pivots))}


def controls(arithmetic):
    point = lambda x: (F(x), F(x))
    one, zero, two = point(1), point(0), point(2)
    results = {
        'identity': schur([[one, zero], [zero, one]], arithmetic),
        'indefinite': schur([[one, two], [two, one]], arithmetic),
        'singular': schur([[one, one], [one, one]], arithmetic),
    }
    assert results['identity']['status'] == 'CERTIFIED_POSITIVE_DEFINITE'
    assert results['identity']['positive_pivots'] == 2
    assert results['indefinite']['status'] == 'INCONCLUSIVE'
    assert results['indefinite']['first_failed_index'] == 1
    assert F(results['indefinite']['first_failed_pivot']['upper_rational']) < 0
    assert results['singular']['status'] == 'INCONCLUSIVE'
    assert results['singular']['first_failed_index'] == 1
    assert results['singular']['first_failed_pivot'] == interval_record(zero)
    return results


def main():
    if not __debug__:
        raise RuntimeError('Run without -O; assertions enforce the certificate')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--packet-dir', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    packet = args.packet_dir.resolve()
    output = args.output.resolve()
    if packet == output.parent or packet in output.parents:
        raise ValueError('Outputs must remain outside the input packet')
    checker = packet/'barker_cubic_matrix_check.py'
    matrix_path = packet/'barker-cubic-dirichlet-results.json'
    producer = packet/'barker_cubic_dirichlet.py'
    assert digest(checker) == CHECKER_SHA, 'Published checker pin mismatch'
    assert digest(matrix_path) == MATRIX_SHA, 'Published matrix pin mismatch'
    validation = output.with_name(output.stem+'-input-validation.json')
    subprocess.run([sys.executable, str(checker), '--receipt', str(matrix_path),
                    '--producer', str(producer), '--output', str(validation)], check=True)
    validated = json.loads(validation.read_text())
    assert validated['status'] == 'PASS' and validated['positive_pivots'] == 29
    assert validated['receipt_sha256'] == MATRIX_SHA and validated['checker_sha256'] == CHECKER_SHA
    spec = importlib.util.spec_from_file_location('published_barker_matrix_arithmetic', checker)
    arithmetic = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(arithmetic)
    assert arithmetic.BITS == 160 and arithmetic.SCALE == 1 << 160
    control_results = controls(arithmetic)
    data = json.loads(matrix_path.read_text())
    n = len(data['basis'])
    assert n == 29
    matrix = [[None]*n for _ in range(n)]
    for row in data['matrix_lower']:
        i, j = row['i'], row['j']
        matrix[i][j] = matrix[j][i] = arithmetic.interval(row['enclosure'])
    alpha = matrix[0][0]
    assert alpha[0] > 0
    normalized = [[arithmetic.divide_positive(x, alpha) for x in row] for row in matrix]
    half = (F(1, 2), F(1, 2))
    for i in range(n):
        normalized[i][i] = arithmetic.subtract(normalized[i][i], half)
    outcome = schur(normalized, arithmetic)
    result = {
        'status': outcome['status'], 'form': 'A/alpha - (1/2) I_29',
        'basis': data['basis'], 'dimension': n, 'outward_rounding_bits': 160,
        'controls': control_results, 'certificate': outcome,
        'alpha': interval_record(alpha), 'matrix_sha256': MATRIX_SHA,
        'published_checker_sha256': CHECKER_SHA, 'producer_sha256': digest(producer),
        'input_validation': {'path': validation.name, 'sha256': digest(validation)},
        'source_inputs': data['inputs'], 'script_sha256': digest(Path(__file__)),
        'scope': 'If positive, every nonzero vector in the fixed cubic space has Rayleigh quotient strictly above alpha/2. No full spectral gap or low-mass exclusion.',
        'limitations': ['Saved matrix enclosures and derivation adopted.',
                       'No contractions, quadrature, threshold, degree, or precision search.',
                       'A failed interval pivot alone is inconclusive, not a negative vector.'],
    }
    output.write_text(json.dumps(result, indent=2)+'\n', encoding='utf-8', newline='\n')
    print(json.dumps({'status': result['status'], 'dimension': n,
                      'positive_pivots': outcome['positive_pivots'],
                      'minimum_pivot_lower_rational': outcome.get('minimum_pivot_lower_rational'),
                      'output': str(output)}))


if __name__ == '__main__':
    main()
