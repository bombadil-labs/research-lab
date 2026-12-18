"""Frozen STATIC/RECENT annotation comparison. No audio or live-product changes."""
import argparse
from collections import Counter
import csv
from fractions import Fraction
from hashlib import sha256
import importlib.util
import json
import math
from pathlib import Path
import platform
import random
from zipfile import ZipFile

HERE = Path(__file__).resolve().parent
PROTOCOL_SHA = '57fa3dc6f9c076379cbbf78ba2dd53e6073e8bc476caa387e6414189eb20caad'
EXCLUSIONS_SHA = 'c367fd72cf9e3feed54d53eeef1bccee34eeefa1d108e34abfabcdf3e81509ff'
BASE_SHA = 'ba56ac0d141303b96be18df4145c227442f106008db3b81cf1342944ec457871'
BASE = None


def require(ok, message):
    if not ok:
        raise ValueError(message)


def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def load_base(path):
    require(digest(path) == BASE_SHA, 'Changed base producer')
    spec = importlib.util.spec_from_file_location('frozen_static', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def new(path, value):
    with path.open('x', encoding='utf-8', newline='\n') as f:
        f.write(json.dumps(value, indent=2, allow_nan=False) + '\n')


def inputs(archive):
    require(digest(HERE/'protocol.json') == PROTOCOL_SHA, 'Changed protocol')
    require(digest(HERE/'exclusions.json') == EXCLUSIONS_SHA, 'Changed exclusions')
    protocol = json.loads((HERE/'protocol.json').read_text(encoding='utf-8'))
    require(digest(archive) == protocol['archive_sha256'], 'Changed archive')
    with ZipFile(archive) as z:
        require(sha256(z.read('groove/info.csv')).hexdigest() == protocol['csv_sha256'], 'Changed CSV')
    return dict(protocol=PROTOCOL_SHA, exclusions=EXCLUSIONS_SHA, base=BASE_SHA,
                archive=protocol['archive_sha256'], csv=protocol['csv_sha256'])


def select(archive):
    pins = inputs(archive)
    excluded = set(json.loads((HERE/'exclusions.json').read_text())['members'])
    with ZipFile(archive) as z:
        rows = list(csv.DictReader(z.read('groove/info.csv').decode('utf-8-sig').splitlines()))
        records = []
        for drummer in sorted({r['drummer'] for r in rows}):
            eligible = []
            for r in rows:
                if r['drummer'] != drummer:
                    continue
                bpm, duration = float(r['bpm']), float(r['duration'])
                require(math.isfinite(bpm) and math.isfinite(duration), 'Nonfinite metadata')
                if (r['split'] == 'train' and r['beat_type'] == 'beat' and r['time_signature'] == '4-4'
                        and 'eval' not in r['session'].lower() and bpm > 0 and duration >= 40
                        and 'groove/'+r['midi_filename'] not in excluded):
                    eligible.append(r)
            item = dict(drummer=drummer, eligible_count=len(eligible), status='NO_ELIGIBLE')
            if eligible:
                row = min(eligible, key=lambda r: r['midi_filename'])
                member = 'groove/'+row['midi_filename']
                raw = z.read(member)
                item.update(status='SELECTED', member=member, metadata=row,
                            source_sha256=sha256(raw).hexdigest(), bytes=len(raw))
            records.append(item)
    new(HERE/'selection.json', dict(schema=1, pins=pins, code_sha256=digest(__file__),
                                   excluded=sorted(excluded), records=records))


def residuals(model, pairs):
    out = []
    for t, pitch in pairs:
        p = BASE.predict(model, t, pitch)
        if p['group'] != 'identity':
            out.append(t-(model['A']+model['H']*p['slot']+p['mean']))
    return out


def stream(model, training_pairs, suffix_pairs, enabled=True):
    training_pairs = BASE.observations(training_pairs)
    suffix_pairs = BASE.observations(suffix_pairs)
    require(all(0 <= t < 16 for t, _ in training_pairs), 'Training cutoff')
    require(all(16 <= t < 32 for t, _ in suffix_pairs), 'Suffix cutoff')
    history = training_pairs+suffix_pairs
    calibration = residuals(model, training_pairs)
    calibration_mean = math.fsum(calibration)/len(calibration) if calibration else None
    updates = []
    for b in (16, 20, 24, 28):
        raw = [(t, p) for t, p in history if b-8 <= t < b]
        recent = residuals(model, raw)
        mean = math.fsum(recent)/len(recent) if recent else None
        offset = mean-calibration_mean if len(recent) >= 16 and calibration else 0.0
        if not enabled:
            offset = 0.0
        updates.append(dict(b=b, raw_count=len(raw), eligible_count=len(recent),
                            recent_mean=mean, calibration_count=len(calibration),
                            calibration_mean=calibration_mean, offset=offset))
    predictions = []
    for t, pitch in suffix_pairs:
        p = BASE.predict(model, t, pitch)
        index = min(3, int((t-16)//4))
        predictions.append(dict(identity=t, static=p, recent=p['value']+p['alpha']*updates[index]['offset'],
                                update_b=updates[index]['b']))
    return dict(updates=updates, predictions=predictions)


def metrics(population, events):
    out = {}
    for arm in ('identity', 'static', 'recent'):
        values = [p['static']['value'] if arm == 'static' else p[arm] for p in population['predictions']]
        errors = [v-e['clean'] for v, e in zip(values, events)]
        changes = [abs(v-e['observed']) for v, e in zip(values, events)]
        require(len(errors) == len(events) and bool(errors), 'Metric population')
        out[arm] = dict(count=len(errors), mse=math.fsum(v*v for v in errors)/len(errors),
                        mae=math.fsum(abs(v) for v in errors)/len(errors),
                        max_absolute_change=max(changes),
                        fraction_moved_gt_1ms=sum(v > .001 for v in changes)/len(changes))
    return out


def populations(model, train, test, clean):
    training = [(e['observed'], e['pitch']) for e in train]
    out = {}
    for name, events in (('noisy', test), ('clean', clean)):
        out[name] = stream(model, training, [(e['observed'], e['pitch']) for e in events])
        out[name]['metrics'] = metrics(out[name], events)
    return out


def alias_model(pairs, h):
    times = [t for t, _ in pairs]
    _, c, s = BASE.concentration(times, h)
    a = h*math.atan2(s, c)/math.tau
    first = [BASE.nearest((t-a)/h) for t in times]
    a, h = BASE.ols(times, first)
    second = [BASE.nearest((t-a)/h) for t in times]
    a, h = BASE.ols(times, second)
    require(.075 <= h <= .300, 'Alias final OLS outside range')
    return dict(A=a, H=h, training_slots=second, groups=BASE.group_table(pairs, second, a, h))


def improvement(base, candidate):
    return (base-candidate)/base if base > 0 else None


def case(events, member, seed):
    rng = random.Random(int.from_bytes(sha256(f'{member}:{seed}'.encode()).digest(), 'big'))
    noisy = []
    for e in events:
        jitter = rng.randint(-10000, 10000)
        noisy.append(dict(e, jitter_us=jitter,
                          observed=float(Fraction(e['clean_exact'])+Fraction(jitter, 1000000))))
    noisy.sort(key=lambda e: (e['observed'], e['source_index']))
    train = [e for e in noisy if 0 <= e['observed'] < 16]
    test = [e for e in noisy if 16 <= e['observed'] < 32]
    clean = sorted((dict(e, observed=e['clean']) for e in events if 16 <= e['clean'] < 32),
                   key=lambda e: (e['observed'], e['source_index']))
    require(len(train) >= 32 and len(test) >= 32 and bool(clean), 'Insufficient observations')
    pairs = [(e['observed'], e['pitch']) for e in train]
    model = BASE.fit_inferred(pairs)
    main = populations(model, train, test, clean)
    aliases = []
    seen = {model['H']}
    core = {k: model[k] for k in ('A', 'H', 'training_slots', 'groups')}
    for name, h in (('half', model['H']/2), ('double', model['H']*2)):
        item = dict(name=name, initial_h=h)
        if not .075 <= h <= .300:
            item.update(status='OUT_OF_RANGE')
        elif h in seen:
            item.update(status='DUPLICATE_INITIAL')
        else:
            seen.add(h)
            try:
                alternate = alias_model(pairs, h)
                item.update(status='PASS', model=alternate, equal_final_H=alternate['H'] == model['H'],
                            equal_core=alternate == core,
                            populations=populations(alternate, train, test, clean))
            except ValueError as e:
                item.update(status='STOP', reason=str(e))
        aliases.append(item)
    ranges = {}
    for population in ('noisy', 'clean'):
        branches = [main[population]]+[a['populations'][population] for a in aliases if a['status'] == 'PASS']
        ranges[population] = [[min(b['predictions'][i]['recent'] for b in branches),
                               max(b['predictions'][i]['recent'] for b in branches)]
                              for i in range(len(main[population]['predictions']))]
    m = main['noisy']['metrics']
    gains = dict(recent_vs_static=improvement(m['static']['mse'], m['recent']['mse']),
                 static_vs_identity=improvement(m['identity']['mse'], m['static']['mse']),
                 recent_vs_identity=improvement(m['identity']['mse'], m['recent']['mse']))
    counts = Counter(e['source_index'] for e in train+clean)
    reference = {e['source_index'] for e in events if 0 <= e['clean'] < 32}
    return dict(seed=seed, status='PASS', model=model, training_events=train, test_events=test,
                clean_events=clean, populations=main, aliases=aliases, ranges=ranges,
                improvements=gains, clean_stream_boundary=dict(
                    duplicated_source_indices=sorted(i for i, n in counts.items() if n > 1),
                    omitted_pristine_source_indices=sorted(reference-set(counts)),
                    extra_source_indices=sorted(set(counts)-reference)))


def aggregate(records):
    names = ('recent_vs_static', 'static_vs_identity', 'recent_vs_identity')
    if not records or any(r['status'] != 'PASS' or len(r['cases']) != 2 for r in records):
        return None
    if any(c['improvements'][k] is None for r in records for c in r['cases'] for k in names):
        return None
    per_record = [{**{'drummer': r['drummer'], 'member': r['member']},
                   **{k: math.fsum(c['improvements'][k] for c in r['cases'])/2 for k in names}}
                  for r in records]
    return dict(recordings=len(records), per_record=per_record,
                means={k: math.fsum(r[k] for r in per_record)/len(records) for k in names},
                signs={k: dict(improved=sum(r[k] > 0 for r in per_record),
                               worsened=sum(r[k] < 0 for r in per_record),
                               unchanged=sum(r[k] == 0 for r in per_record)) for k in names})


def run(archive):
    require(not (HERE/'results.json').exists(), 'Results already exist')
    pins = inputs(archive)
    selection = json.loads((HERE/'selection.json').read_text())
    require(selection['pins'] == pins and selection['code_sha256'] == digest(__file__), 'Selection pins')
    records = []
    with ZipFile(archive) as z:
        for chosen in selection['records']:
            record = dict(chosen)
            if chosen['status'] == 'SELECTED':
                raw = z.read(chosen['member'])
                require(sha256(raw).hexdigest() == chosen['source_sha256'], 'Member hash')
                try:
                    events, meta = BASE.load_midi(raw)
                    record.update(source=meta, cases=[])
                    for seed in (2026121301, 2026121302):
                        try:
                            record['cases'].append(case(events, chosen['member'], seed))
                        except ValueError as e:
                            record['cases'].append(dict(seed=seed, status='STOP', reason=str(e)))
                    record['status'] = 'PASS' if all(c['status'] == 'PASS' for c in record['cases']) else 'STOP'
                except ValueError as e:
                    record.update(status='STOP', reason=str(e))
            records.append(record)
    report = dict(schema=1, pins=pins, code_sha256=digest(__file__),
                  selection_sha256=digest(HERE/'selection.json'), python=platform.python_version(),
                  records=records, macro=aggregate(records))
    new(HERE/'results.json', report)
    print(json.dumps(dict(status='RECORDED', records=len(records), macro=report['macro'])))


def self_test():
    # Synthetic fixed eligible group makes the added correction exactly observable.
    group = dict(count=100, bars=10, mean=0.0, variance=.001, alpha=.25, eligible=True)
    model = dict(A=0.0, H=.125, groups={'joint': {}, 'pitch': {'36': group}})
    train = [(i*.125+.01, 36) for i in range(128)]
    suffix = [(16+i*.125+.03, 36) for i in range(120)]
    result = stream(model, train, suffix)
    require(abs(result['updates'][0]['offset']) < 1e-12, 'Initial offset')
    require(abs(result['updates'][1]['offset']-.01) < 1e-12, 'Raw recent offset')
    off = stream(model, train, suffix, enabled=False)
    require(all(p['recent'] == BASE.predict(model, t, pitch)['value']
                for p, (t, pitch) in zip(off['predictions'], suffix)), 'Disabled equals static')
    altered = [(t, p) for t, p in suffix if t < 20]+[(20.0, 99), (20.0, 99), (24.1, 99)]
    other = stream(model, train, altered)
    require(other['updates'][:2] == result['updates'][:2], 'Current/future cutoff')
    tied = stream(model, train, [(16.0, 36), (16.0, 36), (20.0, 36)])
    require(tied['predictions'][0] == tied['predictions'][1], 'Equal timestamp state')
    require(all(u['offset'] == 0 for u in stream(model, train, [(16.0, 99)])['updates'][2:]),
            'Insufficient history fallback')
    require(aggregate([dict(status='NO_ELIGIBLE')]) is None, 'Missing drummer withholds macro')
    for bad in ([(16.0, 36, 1)], [(15.9, 36)]):
        try:
            stream(model, train, bad)
        except ValueError:
            pass
        else:
            raise ValueError('Invalid predictor interface accepted')
    print(json.dumps(dict(self_test='PASS', code_sha256=digest(__file__))))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    action = parser.add_mutually_exclusive_group(required=True)
    action.add_argument('--select', action='store_true')
    action.add_argument('--run', action='store_true')
    action.add_argument('--self-test', action='store_true')
    parser.add_argument('--archive', type=Path)
    parser.add_argument('--base-file', type=Path, default=HERE.parent/'observed-correction/run.py')
    args = parser.parse_args()
    BASE = load_base(args.base_file)
    if args.self_test:
        self_test()
    else:
        require(args.archive is not None, '--archive required')
        select(args.archive) if args.select else run(args.archive)
