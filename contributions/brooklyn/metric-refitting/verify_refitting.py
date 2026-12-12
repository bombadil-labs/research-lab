"""Independent exact-distance checks for the regular-grid phase-set solver.

This oracle never maintains sweep state. It evaluates circular distances
directly on the endpoints and open cells of the complete arrangement.
"""
from argparse import ArgumentParser
from fractions import Fraction as Q
from importlib.util import module_from_spec, spec_from_file_location
from itertools import combinations_with_replacement
from pathlib import Path
import hashlib
import json


def score(events, weights, tau, epsilon, phase):
    phase %= tau
    return sum((weight for event, weight in zip(events, weights)
                if min((event-phase) % tau, (phase-event) % tau) <= epsilon), Q())


def boundaries(events, tau, epsilon):
    points = {Q(), tau}
    if epsilon < tau/2:
        for event in events:
            points.update(((event-epsilon) % tau, (event+epsilon) % tau))
    return points


def probes(points):
    ordered = sorted(points)
    return ordered + [(a+b)/2 for a, b in zip(ordered, ordered[1:])]


def contains(intervals, phase, tau):
    # Either representative of the identified seam is sufficient.
    if phase == 0 or phase == tau:
        return any(a == 0 or b == tau for a, b in intervals)
    return any(a <= phase <= b for a, b in intervals)


def assert_output(events, weights, tau, epsilon, threshold, intervals):
    intervals = list(intervals)
    previous = None
    points = boundaries(events, tau, epsilon)
    for interval in intervals:
        assert len(interval) == 2, ('not an interval', interval)
        a, b = interval
        assert isinstance(a, Q) and isinstance(b, Q), ('non-Fraction output', interval)
        assert 0 <= a <= b <= tau, ('outside fundamental interval', interval, tau)
        assert previous is None or previous < a, ('unsorted or unmerged intervals', intervals)
        previous = b
        points.update((a, b))
    assert any(a == 0 for a,b in intervals) == any(b == tau for a,b in intervals), ('incomplete seam representatives', intervals)
    # Including OUTPUT boundaries detects spurious boundaries inside a cell.
    for phase in probes(points):
        expected = score(events, weights, tau, epsilon, phase) >= threshold
        actual = contains(intervals, phase, tau)
        assert actual == expected, {
            'events': events, 'weights': weights, 'tau': tau,
            'epsilon': epsilon, 'threshold': threshold, 'phase': phase,
            'expected': expected, 'intervals': intervals,
        }
    return intervals


def load_solver(path, function):
    spec = spec_from_file_location('metric_refitting_under_test', path)
    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return getattr(module, function)


def run(solve):
    counts = {'named': 0, 'exhaustive': 0, 'transformations': 0,
              'refinements': 0, 'negative_oracle_controls': 0, 'invalid_inputs': 0}

    def check(events, weights, tau, epsilon, threshold):
        events, weights = list(map(Q, events)), list(map(Q, weights))
        tau, epsilon, threshold = map(Q, (tau, epsilon, threshold))
        total = sum(weights)
        assert total > 0
        weights, threshold = [w/total for w in weights], threshold/total
        output = solve(events, weights, tau, epsilon, threshold)
        return assert_output(events, weights, tau, epsilon, threshold, output)

    named = [
        ([0], [1], 1, 0, 1),                         # seam singleton
        ([Q(1,3)], [1], 1, 0, 1),                  # interior singleton
        ([0, Q(1,4)], [1, 1], 1, Q(1,8), 2),      # start/end coincidence
        ([Q(1,8), Q(7,8)], [1, 1], 1, Q(1,8), 2),# seam-only intersection
        ([0, Q(1,2)], [1, 1], 1, Q(1,4), 2),      # two singleton intersections
        ([0, 0, 1, -1], [0, 1, 2, 3], 1, 0, 6),  # duplicate residues
        ([0], [1], 1, Q(1,2), 1),                 # exactly full radius
        ([0], [1], 1, 2, 2),                      # full radius, impossible threshold
        ([Q(7,3),0], [0,1], Q(3,2), 0, 0),       # zero-weight event, full set
        ([-3, Q(7,3)], [Q(2,7), Q(5,7)], Q(3,2), Q(2,5), Q(5,7)),
    ]
    for case in named:
        check(*case)
        counts['named'] += 1

    # Every multiset of up to three weighted events from this finite alphabet.
    # Normalize integer salience weights exactly in check(); this covers
    # zero and duplicate events and thresholds outside [0,1].
    alphabet = [(Q(r,4), Q(w)) for r in range(4) for w in range(3)]
    for size in range(1, 4):
        for atoms in combinations_with_replacement(alphabet, size):
            events, weights = zip(*atoms)
            total = sum(weights)
            if not total:
                continue
            for epsilon in map(Q, [0, Q(1,8), Q(1,4), Q(3,8), Q(1,2), Q(5,8)]):
                for numerator in range(-1, int(2*total)+2):
                    threshold = Q(numerator, 2)
                    check(events, weights, 1, epsilon, threshold)
                    counts['exhaustive'] += 1

    for events, weights, tau, epsilon, threshold in named:
        events, weights = list(map(Q, events)), list(map(Q, weights))
        tau, epsilon, threshold = map(Q, (tau, epsilon, threshold))
        # Exact scale covariance, period shifts, permutation, and splitting
        # one event's weight cannot change the represented phase set.
        check([3*t for t in events], weights, 3*tau, 3*epsilon, threshold)
        check([t+(i-2)*tau for i,t in enumerate(events)], weights, tau, epsilon, threshold)
        check(events[::-1], weights[::-1], tau, epsilon, threshold)
        check(events+[events[0]], [weights[0]/2]+weights[1:]+[weights[0]/2],
              tau, epsilon, threshold)
        counts['transformations'] += 4

    # Refinement invariance is checked at the full common arrangement, not
    # just at a mesh: every coarse accepted phase maps to a fine accepted one.
    for atoms in combinations_with_replacement(alphabet, 2):
        events, weights = zip(*atoms)
        if not sum(weights):
            continue
        for epsilon in (Q(), Q(1,8), Q(1,3)):
            for threshold in (Q(), Q(1,2), sum(weights)):
                coarse = check(events, weights, 1, epsilon, threshold)
                for factor in (2,3,4):
                    fine_tau = Q(1,factor)
                    fine = check(events, weights, fine_tau, epsilon, threshold)
                    points = boundaries(events, Q(1), epsilon)
                    fine_points = boundaries(events, fine_tau, epsilon)
                    points.update(x+j*fine_tau for j in range(factor) for x in fine_points)
                    for phase in probes(points):
                        assert score(events, weights, fine_tau, epsilon, phase) >= score(events, weights, Q(1), epsilon, phase)
                        if contains(coarse, phase, Q(1)):
                            assert contains(fine, phase % fine_tau, fine_tau)
                    counts['refinements'] += 1

    # Verify the oracle rejects endpoint loss, seam loss, and false filling.
    mutants = [
        (([Q(1,3)], [1], 1, 0, 1), []),
        (([Q(1,8),Q(7,8)], [1,1], 1, Q(1,8), 2), []),
        (([0], [1], 1, Q(1,8), 1), [(Q(), Q(1))]),
        (([0], [1], 1, Q(1,2), 1), [(Q(), Q(1,2))]),
    ]
    for case, output in mutants:
        try:
            assert_output(*case, output)
        except AssertionError:
            counts['negative_oracle_controls'] += 1
        else:
            raise AssertionError(('oracle accepted deliberate mutation', case, output))

    invalid = [
        ([],[],1,0,1), ([0],[1,0],1,0,1),
        ([0],[-1],1,0,1), ([0],[0],1,0,1), ([0],[2],1,0,1),
        ([0],[1],0,0,1), ([0],[1],-1,0,1), ([0],[1],1,-1,1),
        ([0.0],[1],1,0,1), ([False],[1],1,0,1),
        ([0],[True],1,0,1), ([0],[1.0],1,0,1),
        ([0],[1],True,0,1), ([0],[1],1,False,1), ([0],[1],1,0,True),
        ([0],[1],1.0,0,1),
        ([0],[1],1,0.0,1), ([0],[1],1,0,1.0),
    ]
    for case in invalid:
        try:
            solve(*case)
        except (TypeError, ValueError):
            counts['invalid_inputs'] += 1
        else:
            raise AssertionError(('invalid input accepted', case))
    return counts


if __name__ == '__main__':
    parser = ArgumentParser()
    parser.add_argument('--module', type=Path, default=Path(__file__).with_name('metric_refitting.py'))
    parser.add_argument('--function', default='compatible_phases')
    parser.add_argument('--receipt', type=Path)
    args = parser.parse_args()
    solver = load_solver(args.module.resolve(), args.function)
    counts = run(solver)
    receipt = {
        'status': 'PASS', 'checks': counts,
        'solver_path': str(args.module.resolve()),
        'solver_sha256': hashlib.sha256(args.module.read_bytes()).hexdigest(),
        'checker_sha256': hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        'scope': 'Exact finite rational-set verification; no perception or audio validation.',
    }
    rendered = json.dumps(receipt, indent=2) + '\n'
    print(rendered, end='')
    if args.receipt:
        args.receipt.write_text(rendered, encoding='utf-8')
