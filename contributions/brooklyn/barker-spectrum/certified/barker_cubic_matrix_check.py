"""Independent stdlib dyadic-interval Schur check of a saved Barker matrix.

Reads exact rational endpoints; does not import the producer, Arb, or quadrature.
Positive pivots exclude only the declared finite direct-overlap witness.
"""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path

BITS = 160
SCALE = 1 << BITS


def outward(lo, hi):
    assert lo <= hi
    return (F((lo.numerator*SCALE)//lo.denominator, SCALE),
            F(-((-hi.numerator*SCALE)//hi.denominator), SCALE))


def interval(row):
    lo, hi = F(row['lower_rational']), F(row['upper_rational'])
    assert lo <= hi
    return lo, hi


def subtract(x, y):
    return outward(x[0]-y[1], x[1]-y[0])


def multiply(x, y):
    values = [a*b for a in x for b in y]
    return outward(min(values), max(values))


def divide_positive(x, y):
    assert y[0] > 0
    values = [a/b for a in x for b in y]
    return outward(min(values), max(values))


def overlap(x, y):
    return max(x[0], y[0]) <= min(x[1], y[1])


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def schur_pivots(matrix):
    work = [row[:] for row in matrix]
    pivots = []
    for k in range(len(work)):
        pivot = work[k][k]
        assert pivot[0] > 0, ('nonpositive_or_unresolved_pivot', k, pivot)
        pivots.append(pivot)
        # A different recurrence from the producer's interval LDL factors.
        for i in range(k+1, len(work)):
            for j in range(k+1, i+1):
                update = divide_positive(multiply(work[i][k], work[j][k]), pivot)
                work[i][j] = subtract(work[i][j], update)
                work[j][i] = work[i][j]
    return pivots


def main():
    if not __debug__:
        raise RuntimeError('Run without -O so certificate checks remain enabled')
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--receipt', type=Path, required=True)
    parser.add_argument('--producer', type=Path, required=True)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    data = json.loads(args.receipt.read_text())
    assert data['status'] == 'PASS' and data['mode'] == 'full'
    assert data['script_sha256'] == digest(args.producer)
    assert data['precision_bits'] == 256 and data['python_flint'] == '0.9.0'
    assert data['moment_count'] == 35 and len(data['basis']) == 29
    assert len(set(data['basis'])) == 29 and data['basis'][0] == 'degree1_f'
    assert len(data['checks']) == 2413
    assert all(v is True or (isinstance(v,dict) and v.get('encloses_zero') is True)
               for v in data['checks'].values())
    packet = args.producer.resolve().parent
    for source in data['inputs'].values():
        assert digest(packet/source['path']) == source['sha256']
    coeffs = json.loads((packet/data['inputs']['coefficients']['path']).read_text())
    assert coeffs['basis_phase'] == 'degree1=i*z0; every cubic=i times the basis in HERMITE-BOUNDS'
    matrix = [[None]*29 for _ in range(29)]
    seen = set()
    for row in data['matrix_lower']:
        i, j = row['i'], row['j']
        assert isinstance(i, int) and isinstance(j, int) and 0 <= j <= i < 29
        assert (i, j) not in seen
        seen.add((i, j))
        matrix[i][j] = matrix[j][i] = interval(row['enclosure'])
    assert seen == {(i,j) for i in range(29) for j in range(i+1)}
    assert len(data['matrix_lower']) == 435 and len(data['first_column']) == 29
    for i, label in enumerate(data['basis']):
        assert overlap(matrix[i][0], interval(data['first_column'][i]))
        g = interval(coeffs['coefficients'][label])
        assert overlap(matrix[i][0], (-g[1], -g[0]))
    alpha = matrix[0][0]
    assert alpha[0] > 0 and overlap(alpha, interval(coeffs['alpha']))
    normalized = [[divide_positive(x, alpha) for x in row] for row in matrix]
    normalized[0][0] = subtract(normalized[0][0], (F(1,2), F(1,2)))
    # Tiny fixed controls: certified positive and definitely failing matrices.
    one, zero = (F(1),F(1)), (F(0),F(0))
    assert len(schur_pivots([[one,zero],[zero,one]])) == 2
    try:
        schur_pivots([[one,(F(2),F(2))],[(F(2),F(2)),one]])
    except AssertionError:
        pass
    else:
        raise AssertionError('Negative control incorrectly accepted')
    pivots = schur_pivots(normalized)
    assert data['certificate']['status'] == 'certified_positive_definite_overlap_form'
    stored = data['certificate']['normalized_pivots']
    assert len(stored) == 29 and all(interval(p)[0] > 0 for p in stored)
    result = {
        'status': 'PASS', 'method': 'independent Fraction interval Schur elimination',
        'outward_rounding_bits': BITS, 'entry_count': len(seen),
        'positive_pivots': len(pivots),
        'pivots': [{'lower_rational':str(a),'upper_rational':str(b)} for a,b in pivots],
        'minimum_pivot_lower_rational': str(min(a for a,b in pivots)),
        'receipt_sha256': digest(args.receipt), 'producer_sha256': digest(args.producer),
        'checker_sha256': digest(Path(__file__)), 'inputs':data['inputs'],
        'scope': 'Positive Q excludes only the full29 direct-overlap trial family; no full spectral gap or mass-zero claim.',
        'limits': 'Saved matrix enclosures and source derivation adopted; no contractions or quadrature rerun.'}
    args.output.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8',newline='\n')
    print(json.dumps({k:result[k] for k in ['status','entry_count','positive_pivots','minimum_pivot_lower_rational','receipt_sha256']}))


if __name__ == '__main__':
    main()
