"""Frozen observed-timestamp annotation experiment; no audio or learned detector.

Standalone stdlib + installed mido. --select and --run refuse overwrites.
The predictor interfaces receive no evaluator identities or clean timestamps.
"""
import argparse
from collections import defaultdict
import csv
from fractions import Fraction
from hashlib import sha256
import importlib.metadata
import io
import json
import math
from pathlib import Path
import platform
import random
import zipfile

import mido

HERE = Path(__file__).resolve().parent
PROTOCOL = HERE / 'protocol.md'
EXCLUSIONS = HERE.parent / 'phase-control/selection.json'
PINS = {
    'protocol': (PROTOCOL, 'edc7703462d0a1dec2ff9e825777ddaca0fe27f3a58d58928f559226d4603787'),
    'exclusions': (EXCLUSIONS, 'bc453615c6822e3398dce50d3be317d7cbccb3a347d5d0306d5c4c896ef1248f'),
    'pilot': (HERE.parent.parent / 'data/selection-receipt.json', 'd8dadff179b91d504d73dba71e19ed51b6d30632735abff2e440f4b06d463d4e'),
}
ARCHIVE_SHA256 = '651cbc524ffb891be1a3e46d89dc82a1cecb09a57c748c7b45b844c4841dcc1e'
CSV_SHA256 = '3e17eef2f18012c0160c183ad5b106964eb429876cceb1eee1b746def4e6b11b'
SIGMA2 = 10000 * 10001 / (3 * 10**12)
SEEDS = (20261213, 20261214)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def checked_inputs(archive_path):
    for name, (path, expected) in PINS.items():
        require(digest(path) == expected, 'Changed input: ' + name)
    require(digest(archive_path) == ARCHIVE_SHA256, 'Changed archive')
    with zipfile.ZipFile(archive_path) as archive:
        require(sha256(archive.read('groove/info.csv')).hexdigest() == CSV_SHA256, 'Changed CSV')
    return {**{name: expected for name, (_, expected) in PINS.items()},
            'archive': ARCHIVE_SHA256, 'csv': CSV_SHA256}


def atomic_new(path, data):
    """Exclusive creation; a failed write remains visible and must not be reused."""
    payload = json.dumps(data, indent=2, allow_nan=False) + '\n'
    with path.open('x', encoding='utf-8', newline='\n') as stream:
        stream.write(payload)


def select(archive_path):
    require(not (HERE / 'selection.json').exists(), 'Selection already exists')
    pins = checked_inputs(archive_path)
    old = json.loads(EXCLUSIONS.read_text(encoding='utf-8-sig'))
    excluded = {r['member'] for r in old['records'] if r['status'] == 'SELECTED'}
    pilot = json.loads(PINS['pilot'][0].read_text(encoding='utf-8-sig'))
    excluded.add(pilot['selected']['archive_member'])
    with zipfile.ZipFile(archive_path) as archive:
        rows = list(csv.DictReader(archive.read('groove/info.csv').decode('utf-8-sig').splitlines()))
    records = []
    with zipfile.ZipFile(archive_path) as archive:
        for drummer in sorted({r['drummer'] for r in rows}):
            eligible = []
            for row in rows:
                if row['drummer'] != drummer:
                    continue
                bpm, duration = float(row['bpm']), float(row['duration'])
                require(math.isfinite(bpm) and math.isfinite(duration), 'Nonfinite metadata')
                if (row['split'] == 'train' and row['beat_type'] == 'beat'
                        and row['time_signature'] == '4-4' and 'eval' not in row['session'].lower()
                        and bpm > 0 and duration >= 40
                        and 'groove/' + row['midi_filename'] not in excluded):
                    eligible.append(row)
            entry = {'drummer': drummer, 'eligible_count': len(eligible), 'status': 'NO_ELIGIBLE'}
            if eligible:
                row = min(eligible, key=lambda r: r['midi_filename'])
                member = 'groove/' + row['midi_filename']
                raw = archive.read(member)
                entry.update(status='SELECTED', metadata=row, member=member,
                             source_sha256=sha256(raw).hexdigest(), bytes=len(raw))
            records.append(entry)
    atomic_new(HERE / 'selection.json', {'schema': 1, 'pins': pins,
               'code_sha256': digest(Path(__file__)), 'excluded': sorted(excluded),
               'attribution': 'Google LLC; CC BY 4.0; Gillick et al., ICML 2019', 'records': records})


def load_midi(raw):
    midi = mido.MidiFile(file=io.BytesIO(raw))
    require(midi.type == 0 and len(midi.tracks) == 1 and midi.ticks_per_beat == 480,
            'Requires type0, one track, PPQ480')
    tick, tempo, meter = 0, None, None
    events = []
    for index, msg in enumerate(midi.tracks[0]):
        require(type(msg.time) is int and msg.time >= 0, 'Invalid delta tick')
        tick += msg.time
        if msg.time:
            require(tempo is not None and meter == (4, 4), 'Missing tick0 tempo/meter')
        if msg.type == 'set_tempo':
            require(msg.tempo > 0 and ((tempo is None and tick == 0) or msg.tempo == tempo),
                    'Missing or changed tempo')
            tempo = msg.tempo
        elif msg.type == 'time_signature':
            value = (msg.numerator, msg.denominator)
            require(value == (4, 4) and ((meter is None and tick == 0) or meter == value),
                    'Missing or changed meter')
            meter = value
        elif msg.type == 'note_on' and msg.velocity > 0:
            require(msg.channel == 9 and tempo is not None and meter == (4, 4),
                    'Nonpercussion hit or missing tick0 metadata')
            seconds = Fraction(tick * tempo, 480 * 1000000)
            if seconds <= 40:
                events.append({'source_index': index, 'tick': tick, 'pitch': msg.note,
                               'clean_exact': str(seconds), 'clean': float(seconds),
                               'q': (2 * tick + 119) // 240})
    require(tempo is not None and meter == (4, 4), 'Missing metadata')
    duration = Fraction(tick * tempo, 480 * 1000000)
    require(duration >= Fraction(1601, 50), 'Actual duration below 32.02 seconds')
    return events, {'tempo': tempo, 'ppq': 480, 'duration_exact': str(duration), 'event_count_through_40': len(events)}


def observations(pairs):
    result = list(pairs)
    require(bool(result), 'Empty observations')
    for pair in result:
        require(type(pair) in (tuple, list) and len(pair) == 2, 'Expected timestamp/pitch pairs only')
        t, pitch = pair
        require(type(t) in (float, int) and math.isfinite(t), 'Invalid timestamp')
        require(type(pitch) is int and 0 <= pitch <= 127, 'Invalid pitch')
    require(all(result[i][0] <= result[i+1][0] for i in range(len(result)-1)), 'Inputs not ordered')
    return result


def nearest(x):
    return math.floor(x + 0.5)


def ols(times, slots):
    require(len(times) == len(slots) and len(times) >= 2, 'OLS size')
    mt, mn = math.fsum(times)/len(times), math.fsum(slots)/len(slots)
    den = math.fsum((n-mn)**2 for n in slots)
    require(den > 0, 'Degenerate clock')
    h = math.fsum((n-mn)*(t-mt) for n, t in zip(slots, times))/den
    a = mt - h*mn
    require(math.isfinite(a) and math.isfinite(h) and h > 0, 'Invalid fitted clock')
    return a, h


def concentration(times, h):
    angles = [math.tau*t/h for t in times]
    c = math.fsum(math.cos(x) for x in angles)
    s = math.fsum(math.sin(x) for x in angles)
    return math.hypot(c, s)/len(times), c, s


def search_clock(times):
    coarse = max((concentration(times, h)[0], h) for h in
                 ((75000 + 100*k)/1000000 for k in range(2251)))
    center = round(coarse[1]*1000000)
    best = max((concentration(times, h)[0], h) for h in
               ((center+j)/1000000 for j in range(-100, 101)) if .075 <= h <= .300)
    score, h = best
    _, c, s = concentration(times, h)
    return h*math.atan2(s, c)/math.tau, h, {'coarse_h': coarse[1], 'search_h': h, 'concentration': score}


def group_table(pairs, slots, a, h):
    joint, pitch = defaultdict(list), defaultdict(list)
    for (t, p), n in zip(pairs, slots):
        item = (t-a-h*n, n//16)
        joint[f'{p}:{n%16}'].append(item)
        pitch[str(p)].append(item)
    tables = {}
    for kind, groups in (('joint', joint), ('pitch', pitch)):
        tables[kind] = {}
        for key, values in sorted(groups.items()):
            c = len(values)
            m = math.fsum(r for r, _ in values)/c
            v = math.fsum((r-m)**2 for r, _ in values)/(c-1) if c > 1 else 0.0
            bars = len({bar for _, bar in values})
            eligible = c >= 8 and (kind == 'pitch' or bars >= 4)
            alpha = min(1.0, SIGMA2/(v*(1+1/c))) if v > 0 else 1.0
            tables[kind][key] = dict(count=c, bars=bars, mean=m, variance=v, alpha=alpha, eligible=eligible)
    return tables


def fit_inferred(pairs):
    pairs = observations(pairs)
    times = [t for t, _ in pairs]
    a, h, search = search_clock(times)
    first = [nearest((t-a)/h) for t in times]
    a, h = ols(times, first)
    second = [nearest((t-a)/h) for t in times]
    a, h = ols(times, second)
    require(.075 <= h <= .300, 'Inferred final OLS outside range')
    return dict(A=a, H=h, search=search, training_slots=second,
                groups=group_table(pairs, second, a, h))


def fit_privileged(pairs, slots):
    pairs = observations(pairs)
    require(len(slots) == len(pairs) and all(type(n) is int for n in slots), 'Invalid reference slots')
    a, h = ols([t for t, _ in pairs], slots)
    return dict(A=a, H=h, training_slots=slots, groups=group_table(pairs, slots, a, h))


def predict(model, t, pitch, slot=None):
    require(type(t) in (int, float) and math.isfinite(t) and type(pitch) is int and 0 <= pitch <= 127,
            'Invalid prediction input')
    n = nearest((t-model['A'])/model['H']) if slot is None else slot
    require(type(n) is int, 'Invalid prediction slot')
    for kind, key in (('joint', f'{pitch}:{n%16}'), ('pitch', str(pitch))):
        group = model['groups'][kind].get(key)
        if group and group['eligible']:
            value = t-group['alpha']*(t-(model['A']+model['H']*n+group['mean']))
            require(math.isfinite(value), 'Nonfinite prediction')
            return dict(value=value, slot=n, group=kind+':'+key, **group)
    return dict(value=t, slot=n, group='identity', count=0, mean=None, variance=None, alpha=0.0)


def scores(events, clean=False):
    result = {}
    for arm in ('identity', 'inferred', 'privileged'):
        errors = [e['predictions'][arm]['value']-e['clean'] for e in events]
        require(bool(errors), 'Empty scored set')
        result[arm] = dict(count=len(errors), mse=math.fsum(x*x for x in errors)/len(errors),
                           mae=math.fsum(abs(x) for x in errors)/len(errors))
        if clean:
            result[arm].update(max_absolute_change=max(map(abs, errors)),
                              fraction_moved_gt_1ms=sum(abs(x) > .001 for x in errors)/len(errors))
    return result


def case(events, member, seed):
    rng = random.Random(int.from_bytes(sha256(f'{member}:{seed}'.encode()).digest(), 'big'))
    noisy = []
    for e in events:
        jitter = rng.randint(-10000, 10000)
        noisy.append(dict(e, jitter_us=jitter, observed=float(Fraction(e['clean_exact'])+Fraction(jitter, 1000000))))
    noisy.sort(key=lambda e: (e['observed'], e['source_index']))
    train = [e for e in noisy if 0 <= e['observed'] < 16]
    test = [dict(e) for e in noisy if 16 <= e['observed'] < 32]
    clean = [dict(e, observed=e['clean']) for e in events if 16 <= e['clean'] < 32]
    require(len(train) >= 32 and len(test) >= 32, 'Fewer than 32 train/test observations')
    pairs = [(e['observed'], e['pitch']) for e in train]
    models = {'inferred': fit_inferred(pairs), 'privileged': fit_privileged(pairs, [e['q'] for e in train])}
    for population in (test, clean):
        for e in population:
            t, p = e['observed'], e['pitch']
            e['predictions'] = {'identity': {'value': t},
                                'inferred': predict(models['inferred'], t, p),
                                'privileged': predict(models['privileged'], t, p, e['q'])}
    metrics = scores(test)
    base = metrics['identity']['mse']
    overlap = sorted({e['source_index'] for e in train} & {e['source_index'] for e in clean})
    return dict(seed=seed, status='PASS', training_events=train, test_events=test, clean_events=clean,
                models=models, metrics=metrics, clean_metrics=scores(clean, True),
                clean_training_overlap_source_indices=overlap, clean_training_overlap_count=len(overlap),
                improvement=(base-metrics['inferred']['mse'])/base if base > 0 else None,
                privileged_improvement=(base-metrics['privileged']['mse'])/base if base > 0 else None)


def run(archive_path):
    require(not (HERE / 'results.json').exists(), 'Results already exist')
    pins = checked_inputs(archive_path)
    selection = json.loads((HERE / 'selection.json').read_text(encoding='utf-8'))
    require(selection['schema'] == 1 and selection['pins'] == pins, 'Selection provenance mismatch')
    require(selection['code_sha256'] == digest(Path(__file__)), 'Code changed since selection')
    records = []
    with zipfile.ZipFile(archive_path) as archive:
        for chosen in selection['records']:
            record = dict(chosen)
            if chosen['status'] == 'SELECTED':
                raw = archive.read(chosen['member'])
                require(sha256(raw).hexdigest() == chosen['source_sha256'], 'Member changed')
                try:
                    events, meta = load_midi(raw)
                    record.update(source=meta, cases=[])
                    for seed in SEEDS:
                        try:
                            record['cases'].append(case(events, chosen['member'], seed))
                        except ValueError as error:
                            record['cases'].append(dict(seed=seed, status='STOP', reason=str(error)))
                    record['status'] = 'PASS' if all(c['status'] == 'PASS' for c in record['cases']) else 'STOP'
                except ValueError as error:
                    record.update(status='STOP', reason=str(error))
            records.append(record)
    selected = [r for r in records if r['status'] != 'NO_ELIGIBLE']
    macro = None
    if selected and all(r['status'] == 'PASS' and all(c['improvement'] is not None for c in r['cases'])
                        for r in selected):
        means = [math.fsum(c['improvement'] for c in r['cases'])/2 for r in selected]
        privileged = [math.fsum(c['privileged_improvement'] for c in r['cases'])/2 for r in selected]
        macro = dict(recordings=len(means), improvement=math.fsum(means)/len(means),
                     privileged_improvement=math.fsum(privileged)/len(privileged),
                     improved=sum(x > 0 for x in means), unchanged=sum(x == 0 for x in means),
                     worsened=sum(x < 0 for x in means))
    report = dict(schema=1, pins=pins, selection_sha256=digest(HERE/'selection.json'),
                  code_sha256=digest(Path(__file__)), python=platform.python_version(),
                  mido=importlib.metadata.version('mido'), sigma2=SIGMA2, records=records, macro=macro,
                  scope='One frozen annotation estimator; no audio, intent, perceptual or population claim')
    atomic_new(HERE / 'results.json', report)


def self_test():
    require([nearest(x) for x in (-1.5, -.5, .5, 1.5)] == [-1, 0, 1, 2], 'Nearest ties')
    require([(2*t+119)//240 for t in (59, 60, 61, 179, 180, 181)] == [0, 0, 1, 1, 1, 2], 'Reference ties')
    times = [.031 + .1234*n for n in range(100)]
    a, h, info = search_clock(times)
    require(abs(h-.1234) <= .0000011, 'Periodic clock search')
    # Independent complex-exponential computation of the frozen coarse winner.
    import cmath
    winner = max((abs(sum(cmath.exp(2j*math.pi*t/hh) for t in times))/len(times), hh)
                 for hh in ((75000+100*k)/1000000 for k in range(2251)))
    require(winner[1] == info['coarse_h'], 'Independent coarse search')
    pairs = [(t, 36) for t in times]
    model = fit_inferred(pairs)
    require(abs(model['H']-.1234) < 1e-12, 'Periodic OLS recovery')
    require(predict(model, 13.0, 99)['value'] == 13.0, 'Unseen pitch fallback')
    const = [(n*.125+.02, 36) for n in range(0, 128, 16)]
    fixed = fit_privileged(const, list(range(0, 128, 16)))
    pred = predict(fixed, 16.03, 36, 128)
    require(pred['group'] == 'joint:36:0' and abs(pred['value']-16.02) < 1e-12, 'Constant shrinkage')
    require(predict(model, 12.4, 36)['group'].startswith('pitch:'), 'Pitch fallback')
    snapshot = json.dumps(model, sort_keys=True)
    predict(model, 999, 36)
    require(json.dumps(model, sort_keys=True) == snapshot, 'Prediction mutated training')
    for bad in ([(float('nan'), 36)], [(0, 36, 999)], [(0, True)]):
        try:
            fit_inferred(bad)
        except ValueError:
            pass
        else:
            raise AssertionError('Invalid/model-extra-field input accepted')
    midi = mido.MidiFile(type=0, ticks_per_beat=480)
    track = mido.MidiTrack()
    midi.tracks.append(track)
    track.extend([mido.MetaMessage('set_tempo', tempo=500000),
                  mido.MetaMessage('time_signature', numerator=4, denominator=4),
                  mido.MetaMessage('set_tempo', tempo=510000, time=480)])
    stream = io.BytesIO()
    midi.save(file=stream)
    try:
        load_midi(stream.getvalue())
    except ValueError as error:
        require('tempo' in str(error), 'Wrong loader rejection')
    else:
        raise AssertionError('Tempo change accepted')
    print(json.dumps({'self_test': 'PASS', 'code_sha256': digest(Path(__file__))}))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument('--select', action='store_true')
    action.add_argument('--self-test', action='store_true')
    action.add_argument('--run', action='store_true')
    parser.add_argument('--archive', type=Path, help='Pinned Groove MIDI v1.0.0 ZIP; required for select/run')
    args = parser.parse_args()
    if (args.select or args.run) and args.archive is None:
        parser.error('--archive is required for --select and --run')
    if args.select:
        select(args.archive)
    elif args.self_test:
        self_test()
    else:
        run(args.archive)
