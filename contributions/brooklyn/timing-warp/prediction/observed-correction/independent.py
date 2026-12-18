"""Independent saved-output audit. Does not import or execute the producer."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import random
import struct
from fractions import Fraction
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
PROTOCOL = ROOT / 'protocol.md'
PILOT = ROOT.parent.parent / 'data/selection-receipt.json'
EXCLUSIONS = ROOT.parent / 'phase-control/selection.json'
FROZEN_SELECTION = ROOT / 'frozen-selection.json'
ARCHIVE_SHA = '651cbc524ffb891be1a3e46d89dc82a1cecb09a57c748c7b45b844c4841dcc1e'
CSV_SHA = '3e17eef2f18012c0160c183ad5b106964eb429876cceb1eee1b746def4e6b11b'
PROTOCOL_SHA = 'edc7703462d0a1dec2ff9e825777ddaca0fe27f3a58d58928f559226d4603787'
SIGMA2 = 10000 * 10001 / (3 * 10**12)
COUNTS = {}


def require(ok, label):
    if not ok:
        raise ValueError(label)
    COUNTS[label.split(':', 1)[0]] = COUNTS.get(label.split(':', 1)[0], 0) + 1


def close(actual, expected, label, tol=1e-10):
    require(isinstance(actual, (float, int)) and math.isfinite(actual)
            and abs(actual - expected) <= tol, label)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def midi(data):
    """Parse deltas first, then convert absolute ticks with exact rational time."""
    require(data[:4] == b'MThd', 'midi:header')
    hlen = int.from_bytes(data[4:8], 'big')
    require(hlen == 6, 'midi:header length')
    form, tracks, ppq = struct.unpack('>HHH', data[8:14])
    require((form, tracks, ppq) == (0, 1, 480), 'midi:shape')
    require(data[14:18] == b'MTrk', 'midi:track')
    end = 22 + int.from_bytes(data[18:22], 'big')
    require(end == len(data), 'midi:extent')
    pos, tick, running, message_index = 22, 0, None, -1
    notes, tempos, meters = [], [], []

    def vlq():
        nonlocal pos
        value = 0
        for _ in range(4):
            require(pos < end, 'midi:vlq extent')
            b = data[pos]
            pos += 1
            value = 128 * value + (b & 127)
            if b < 128:
                return value
        raise ValueError('MIDI oversized VLQ')

    while pos < end:
        message_index += 1
        tick += vlq()
        status = data[pos]
        if status >= 128:
            pos += 1
            if status < 240:
                running = status
        else:
            require(running is not None, 'midi:running status')
            status = running
        if status == 255:
            kind = data[pos]
            pos += 1
            size = vlq()
            body = data[pos:pos + size]
            require(len(body) == size, 'midi:meta extent')
            pos += size
            if kind == 81:
                require(size == 3, 'midi:tempo size')
                tempos.append((tick, int.from_bytes(body, 'big')))
            elif kind == 88:
                require(size == 4, 'midi:meter size')
                meters.append((tick, body[0], body[1]))
            elif kind == 47:
                require(size == 0 and pos == end, 'midi:end of track')
        elif status in (240, 247):
            size = vlq()
            pos += size
            require(pos <= end, 'midi:sysex extent')
            running = None
        else:
            require(128 <= status < 240, 'midi:channel status')
            size = 1 if status >> 4 in (12, 13) else 2
            body = data[pos:pos + size]
            require(len(body) == size and all(b < 128 for b in body), 'midi:data')
            pos += size
            if status >> 4 == 9 and body[1] > 0:
                require(status & 15 == 9, 'midi:percussion channel')
                notes.append((message_index, tick, body[0]))
    require(bool(tempos) and tempos[0][0] == 0 and tempos[0][1] > 0,
            'midi:initial tempo')
    tempo = tempos[0][1]
    require(all(v == tempo for _, v in tempos), 'midi:constant tempo')
    require(bool(meters) and meters[0][0] == 0
            and all((n, d) == (4, 2) for _, n, d in meters), 'midi:4/4')
    unit = Fraction(tempo, 480 * 10**6)
    require(tick * unit >= Fraction(1601, 50), 'midi:duration')
    events = [{'source_index': i, 'tick': t, 'pitch': pitch, 'clean': float(t * unit),
               'clean_exact': str(t * unit),
               'q': (2 * t + 119) // 240}
              for i, t, pitch in notes if t * unit <= 40]
    return events, {'duration_exact': str(tick * unit), 'tempo': tempo,
                    'ppq': 480, 'event_count_through_40': len(events)}


def selection(archive):
    raw = archive.read('groove/info.csv')
    require(sha(raw) == CSV_SHA, 'hash:csv')
    rows = list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'))))
    pilot = json.loads(PILOT.read_text())
    previous = json.loads(EXCLUSIONS.read_text())
    excluded = {pilot['selected']['archive_member']}
    excluded.update(r['member'] for r in previous['records'] if r.get('member'))
    result = []
    for drummer in sorted({r['drummer'] for r in rows}):
        eligible = sorted((r for r in rows if r['drummer'] == drummer
                           and r['split'] == 'train' and r['beat_type'] == 'beat'
                           and r['time_signature'] == '4-4' and 'eval' not in r['session'].lower()
                           and Fraction(r['bpm']) > 0 and Fraction(r['duration']) >= 40
                           and 'groove/' + r['midi_filename'] not in excluded),
                          key=lambda r: r['midi_filename'])
        result.append({'drummer': drummer, 'eligible_count': len(eligible),
                       'member': 'groove/' + eligible[0]['midi_filename'] if eligible else None})
    frozen = json.loads(FROZEN_SELECTION.read_text())
    independent = [{k: r.get(k) for k in ('drummer', 'eligible_count', 'member')} for r in frozen['records']]
    require(result == independent, 'selection:frozen selection ledger')
    return result, rows, excluded


def corrupt(events, member, seed):
    rng = random.Random(int(sha((member + ':' + str(seed)).encode()), 16))
    out = []
    for e in events:
        jitter = rng.randint(-10000, 10000)
        out.append(dict(e, jitter_us=jitter,
                        observed=float(Fraction(e['clean_exact']) + Fraction(jitter, 10**6))))
    return sorted(out, key=lambda e: (e['observed'], e['source_index']))


def ols(labels, times):
    n = len(times)
    mn, mt = math.fsum(labels) / n, math.fsum(times) / n
    denominator = math.fsum((v - mn)**2 for v in labels)
    require(denominator > 0, 'ols:nondegenerate')
    h = math.fsum((v - mn) * (t - mt) for v, t in zip(labels, times)) / denominator
    return mt - h * mn, h


def group_stats(train, labels, a, h):
    groups = {}
    for e, n in zip(train, labels):
        residual = e['observed'] - a - h * n
        for key in ((e['pitch'], n % 16), (e['pitch'],)):
            groups.setdefault(key, []).append((residual, n // 16))
    result = {}
    for key, values in groups.items():
        c = len(values)
        bars = len({bar for _, bar in values})
        m = math.fsum(v for v, _ in values) / c
        v = math.fsum((x - m)**2 for x, _ in values) / (c - 1) if c > 1 else 0.0
        result[key] = {'count': c, 'bars': bars, 'mean': m, 'variance': v,
                       'alpha': min(1.0, SIGMA2 / (v * (1 + 1 / c))) if v > 0 else 1.0,
                       'eligible': c >= 8 and (len(key) == 1 or bars >= 4)}
    return result


def prediction(e, n, a, h, groups, time):
    for key in ((e['pitch'], n % 16), (e['pitch'],)):
        g = groups.get(key)
        if g and g['eligible']:
            value = time - g['alpha'] * (time - (a + h * n + g['mean']))
            return value, key, g
    return time, None, None


def metrics(values, targets):
    errors = [v - t for v, t in zip(values, targets)]
    return {'mse': math.fsum(e * e for e in errors) / len(errors),
            'mae': math.fsum(abs(e) for e in errors) / len(errors),
            'max_abs': max(map(abs, errors)),
            'fraction_gt_1ms': sum(abs(e) > .001 for e in errors) / len(errors)}


def audit_model(model, arm, train):
    times = [e['observed'] for e in train]
    if arm == 'privileged':
        labels = [e['q'] for e in train]
    else:
        search = model['search']
        h = search['search_h']
        coarse = search['coarse_h']
        require(.075 <= h <= .300 and .075 <= coarse <= .300, 'clock:search range')
        close(coarse * 10000, round(coarse * 10000), 'clock:coarse lattice')
        close(h * 1000000, round(h * 1000000), 'clock:fine lattice')
        require(abs(h-coarse) <= .000100000001, 'clock:fine neighborhood')
        real = math.fsum(math.cos(2 * math.pi * t / h) for t in times)
        imag = math.fsum(math.sin(2 * math.pi * t / h) for t in times)
        close(search['concentration'], abs(complex(real, imag))/len(times), 'clock:score', 1e-12)
        phase = math.atan2(imag, real) * h / (2 * math.pi)
        initial = [math.floor((t-phase)/h+.5) for t in times]
        a1, h1 = ols(initial, times)
        labels = [math.floor((t-a1)/h1+.5) for t in times]
    require(model['training_slots'] == labels, 'clock:retained labels')
    a, h = ols(labels, times)
    close(model['A'], a, 'clock:OLS intercept')
    close(model['H'], h, 'clock:OLS slope')
    require(h > 0 and (arm != 'inferred' or .075 <= h <= .300), 'clock:final range')
    groups = group_stats(train, labels, a, h)
    actual = {}
    for kind, table in model['groups'].items():
        require(kind in ('joint', 'pitch'), 'groups:kind')
        for key, g in table.items():
            parsed = tuple(map(int, key.split(':')))
            require(len(parsed) == (2 if kind == 'joint' else 1), 'groups:key shape')
            actual[parsed] = g
    require(set(actual) == set(groups), 'groups:complete key set')
    for key, g in groups.items():
        require(set(actual[key]) == set(g), 'groups:fields')
        for field, value in g.items():
            if field in ('count', 'bars', 'eligible'):
                require(actual[key][field] == value, 'groups:' + field)
            else:
                close(actual[key][field], value, 'groups:' + field, 1e-12 if field == 'variance' else 1e-10)
    return a, h, groups


def audit_population(actual, expected, models, clean):
    require(len(actual) == len(expected), 'events:population count')
    values = {arm: [] for arm in ('identity', 'inferred', 'privileged')}
    for saved, e in zip(actual, expected):
        require({k: saved[k] for k in e} == e, 'events:source timing jitter and order')
        require(set(saved) == set(e) | {'predictions'}, 'events:fields')
        require(set(saved['predictions']) == set(values), 'predictions:arms')
        close(saved['predictions']['identity']['value'], e['observed'], 'predictions:identity')
        values['identity'].append(e['observed'])
        for arm, (a, h, groups) in models.items():
            n = e['q'] if arm == 'privileged' else math.floor((e['observed']-a)/h+.5)
            value, key, g = prediction(e, n, a, h, groups, e['observed'])
            p = saved['predictions'][arm]
            close(p['value'], value, 'predictions:value')
            require(p['slot'] == n, 'predictions:slot')
            label = ('joint:' if len(key) == 2 else 'pitch:') + ':'.join(map(str, key)) if key else 'identity'
            require(p['group'] == label, 'predictions:group choice')
            if g:
                for field, v in g.items():
                    if field in ('count', 'bars', 'eligible'):
                        require(p[field] == v, 'predictions:' + field)
                    else:
                        close(p[field], v, 'predictions:' + field, 1e-12 if field == 'variance' else 1e-10)
            else:
                require(p['count'] == 0 and p['mean'] is None and p['variance'] is None
                        and p['alpha'] == 0, 'predictions:fallback metadata')
            values[arm].append(value)
    calculated = {}
    for arm, estimates in values.items():
        m = metrics(estimates, [e['clean'] for e in expected])
        calculated[arm] = {'count': len(expected), 'mse': m['mse'], 'mae': m['mae']}
        if clean:
            calculated[arm].update(max_absolute_change=m['max_abs'], fraction_moved_gt_1ms=m['fraction_gt_1ms'])
    return calculated


def check_metrics(saved, expected):
    require(set(saved) == set(expected), 'metrics:arms')
    for arm in expected:
        require(set(saved[arm]) == set(expected[arm]), 'metrics:fields')
        for k, v in expected[arm].items():
            if k == 'count':
                require(saved[arm][k] == v, 'metrics:count')
            else:
                close(saved[arm][k], v, 'metrics:' + k, 1e-12 if k == 'mse' else 1e-10)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path, required=True, help='Official groove-v1.0.0-midionly.zip')
    parser.add_argument('--report', type=Path, default=ROOT/'results.json')
    parser.add_argument('--output', type=Path, default=ROOT/'verification.json')
    args = parser.parse_args()
    require(not args.output.exists(), 'output:refuse overwrite')
    report = json.loads(args.report.read_text(encoding='utf-8'))
    selection_path = ROOT/'selection.json'
    chosen = json.loads(selection_path.read_text(encoding='utf-8'))
    paths = {
        'archive': (args.archive, ARCHIVE_SHA), 'protocol': (PROTOCOL, PROTOCOL_SHA),
        'exclusions': (EXCLUSIONS,
                       'bc453615c6822e3398dce50d3be317d7cbccb3a347d5d0306d5c4c896ef1248f'),
        'pilot': (PILOT,
                  'd8dadff179b91d504d73dba71e19ed51b6d30632735abff2e440f4b06d463d4e')}
    pins = {k: value[1] for k, value in paths.items()}
    pins['csv'] = CSV_SHA
    require(sha(FROZEN_SELECTION.read_bytes()) == '803a31b7edb3b3eae9109140077ebf09ca48b3d234ddaeeed0bfe018389a35aa', 'hash:frozen original selection')
    for name, (path, expected) in paths.items():
        require(sha(path.read_bytes()) == expected, 'hash:' + name)
    require(report['pins'] == chosen['pins'] == pins, 'hash:declared input pins')
    producer_sha = sha((ROOT/'run.py').read_bytes())
    require(report['code_sha256'] == chosen['code_sha256'] == producer_sha, 'hash:producer')
    require(report['selection_sha256'] == sha(selection_path.read_bytes()), 'hash:selection')
    require(report['schema'] == chosen['schema'] == 1, 'schema:version')
    close(report['sigma2'], SIGMA2, 'variance:declared jitter', 1e-16)
    totals = dict(recordings=0, cases=0, training_events=0, test_events=0, clean_events=0,
                  overlapping_clean_training_events=0)
    record_means, reference_means = [], []
    with ZipFile(args.archive) as archive:
        selected, rows, excluded = selection(archive)
        require(chosen['excluded'] == sorted(excluded), 'selection:exclusions')
        require(len(selected) == len(chosen['records']) == len(report['records']), 'selection:all drummers')
        for expected, frozen, record in zip(selected, chosen['records'], report['records']):
            for k in ('drummer', 'eligible_count'):
                require(frozen[k] == record[k] == expected[k], 'selection:' + k)
            if expected['member'] is None:
                require(frozen['status'] == record['status'] == 'NO_ELIGIBLE', 'selection:none')
                continue
            member = expected['member']
            require(frozen['member'] == record['member'] == member, 'selection:member')
            require(frozen['status'] == 'SELECTED' and record['status'] == 'PASS', 'selection:status')
            raw = archive.read(member)
            for entry in (frozen, record):
                require(entry['source_sha256'] == sha(raw) and entry['bytes'] == len(raw), 'hash:member')
                require(entry['metadata'] == next(r for r in rows if 'groove/'+r['midi_filename'] == member), 'selection:CSV row')
            events, metadata = midi(raw)
            require(record['source'] == metadata, 'midi:source metadata')
            require([c['seed'] for c in record['cases']] == [20261213, 20261214], 'case:seeds')
            totals['recordings'] += 1
            gains, privileged = [], []
            for case in record['cases']:
                require(case['status'] == 'PASS', 'case:status')
                noisy = corrupt(events, member, case['seed'])
                train = [e for e in noisy if 0 <= e['observed'] < 16]
                test = [e for e in noisy if 16 <= e['observed'] < 32]
                clean = [dict(e, observed=e['clean']) for e in events if 16 <= e['clean'] < 32]
                require(len(train) >= 32 and len(test) >= 32, 'case:minimum population')
                require(case['training_events'] == train, 'events:all training data')
                require(set(case['models']) == {'inferred', 'privileged'}, 'models:arms')
                models = {arm: audit_model(case['models'][arm], arm, train) for arm in ('inferred', 'privileged')}
                test_metrics = audit_population(case['test_events'], test, models, False)
                clean_metrics = audit_population(case['clean_events'], clean, models, True)
                check_metrics(case['metrics'], test_metrics)
                check_metrics(case['clean_metrics'], clean_metrics)
                overlap = sorted({e['source_index'] for e in train} & {e['source_index'] for e in clean})
                require(case['clean_training_overlap_source_indices'] == overlap
                        and case['clean_training_overlap_count'] == len(overlap), 'overlap:identities and count')
                base = test_metrics['identity']['mse']
                gain = (base-test_metrics['inferred']['mse'])/base if base else None
                ref = (base-test_metrics['privileged']['mse'])/base if base else None
                for field, value in (('improvement', gain), ('privileged_improvement', ref)):
                    if value is None:
                        require(case[field] is None, 'gain:undefined')
                    else:
                        close(case[field], value, 'gain:' + field)
                gains.append(gain)
                privileged.append(ref)
                totals['cases'] += 1
                totals['training_events'] += len(train)
                totals['test_events'] += len(test)
                totals['clean_events'] += len(clean)
                totals['overlapping_clean_training_events'] += len(overlap)
            record_means.append(math.fsum(gains)/2 if None not in gains else None)
            reference_means.append(math.fsum(privileged)/2 if None not in privileged else None)
    expected_macro = None
    if record_means and None not in record_means:
        expected_macro = dict(recordings=len(record_means), improvement=math.fsum(record_means)/len(record_means),
                              privileged_improvement=math.fsum(reference_means)/len(reference_means),
                              improved=sum(g > 0 for g in record_means), unchanged=sum(g == 0 for g in record_means),
                              worsened=sum(g < 0 for g in record_means))
    if expected_macro is None:
        require(report['macro'] is None, 'macro:undefined')
    else:
        require(set(report['macro']) == set(expected_macro), 'macro:fields')
        for k, v in expected_macro.items():
            if 'improvement' in k:
                close(report['macro'][k], v, 'macro:' + k)
            else:
                require(report['macro'][k] == v, 'macro:' + k)
    receipt = {'status': 'PASS', 'report_sha256': sha(args.report.read_bytes()),
               'producer_sha256': producer_sha, 'verifier_sha256': sha(Path(__file__).read_bytes()),
               'selection_sha256': sha(selection_path.read_bytes()), 'pins': pins,
               'totals': totals, 'checks': COUNTS, 'macro_recomputed': expected_macro,
               'verification_scope': 'Independent binary MIDI parse, exact timing/jitter/splits, metadata selection, clock phase and two OLS fits from saved search h, all groups/predictions/metrics/overlap/macro. Does not certify every real-data period-search winner or population/perceptual claims.',
               'tolerances': {'time': 1e-10, 'MSE': 1e-12},
               'preparation_role': 'Same preparation team; no independent lab validation claim.'}
    with args.output.open('x', encoding='utf-8', newline='\n') as stream:
        json.dump(receipt, stream, indent=2, allow_nan=False)
        stream.write('\n')
    print(json.dumps({'status': 'PASS', 'totals': totals, 'macro': expected_macro,
                      'verification_sha256': sha(args.output.read_bytes())}))


if __name__ == '__main__':
    main()
