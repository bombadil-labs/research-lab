"""Frozen annotation experiment; adapted from rhythm-prediction-20261213-0147/run.py.

Copied Fraction OLS/score helpers, with explicit pitch-only control and joint
fallback to pitch. Standalone: no import of another experiment or private code.
"""
from collections import defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction as F
from hashlib import sha256
import importlib.metadata
import json
from pathlib import Path
import platform
import argparse
import zipfile

import mido

HERE = Path(__file__).resolve().parent
PIN = '751ce16ff8170f5bd6dda916df28d7aaf3c15048bc6c7f20da5f35e3b32aa9a5'
SELECTION_PIN = 'bc453615c6822e3398dce50d3be317d7cbccb3a347d5d0306d5c4c896ef1248f'


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def slot(tick):
    return (2*tick+119)//240


def extract(path):
    midi = mido.MidiFile(path)
    require(midi.type == 0 and len(midi.tracks) == 1, 'Expected format0, one track')
    require(midi.ticks_per_beat == 480, 'Expected PPQ480')
    tick, time, tempo, meter = 0, F(0), None, None
    events, tempos, meters = [], [], []
    for index, msg in enumerate(midi.tracks[0]):
        require(isinstance(msg.time, int) and msg.time >= 0, 'Invalid delta tick')
        if msg.time:
            require(tempo is not None and meter == (4, 4), 'Missing tick0 tempo/meter')
            time += F(msg.time*tempo, 480*1_000_000)
        tick += msg.time
        if msg.type == 'set_tempo':
            require(msg.tempo > 0, 'Nonpositive tempo')
            require((tempo is None and tick == 0) or msg.tempo == tempo, 'Missing/changed tempo')
            tempo = msg.tempo
            tempos.append({'tick': tick, 'tempo': tempo})
        if msg.type == 'time_signature':
            value = (msg.numerator, msg.denominator)
            require(value == (4, 4) and (meter is not None or tick == 0), 'Missing/contradictory meter')
            meter = value
            meters.append({'tick': tick, 'numerator': 4, 'denominator': 4})
        if msg.type == 'note_on' and msg.velocity > 0:
            require(msg.channel == 9, 'Non-percussion positive note-on')
            q = slot(tick)
            events.append({'index': len(events), 'message_index': index, 'tick': tick,
                           'q': q, 'bar': q//16, 'phase': q % 16, 'pitch': msg.note,
                           'channel': msg.channel, 'velocity': msg.velocity, 'target': time})
    require(tempo is not None and meter == (4, 4), 'Required declarations absent')
    require(tick >= 61440, 'Fewer than32 source bars')
    return events, {'format': midi.type, 'tracks': 1, 'ppq': 480, 'end_tick': tick,
                    'duration_seconds': time, 'tempo_us_per_quarter': tempo,
                    'tempo_events': tempos, 'time_signatures': meters}


def fit(events):
    train = [e for e in events if 0 <= e['q'] <= 255]
    require(train, 'Empty training split')
    n = len(train)
    xs, ys = [F(e['q'], 4) for e in train], [e['target'] for e in train]
    sx, sy = sum(xs), sum(ys)
    denom = n*sum(x*x for x in xs)-sx*sx
    require(denom > 0, 'Zero training grid variance')
    b = (n*sum(x*y for x, y in zip(xs, ys))-sx*sy)/denom
    a = (sy-b*sx)/n
    require(b > 0, 'Nonpositive fitted slope')
    tables = []
    for joint in (False, True):
        groups = defaultdict(list)
        for e in train:
            key = (e['pitch'], e['q'] % 16) if joint else e['pitch']
            groups[key].append(e)
        table = {}
        for key, rows in sorted(groups.items()):
            bars = sorted({e['q']//16 for e in rows})
            mean = sum(e['target']-a-b*F(e['q'], 4) for e in rows)/len(rows)
            table[key] = {'count': len(rows), 'bars': bars, 'supported': len(bars) >= 4,
                          'mean_residual': mean}
        tables.append(table)
    return a, b, tables[0], tables[1]


def predict(model, q, pitch):
    a, b, pitches, joint = model
    A = a+b*F(q, 4)
    p = pitches.get(pitch)
    p_ok = p is not None and p['supported']
    p_offset = p['mean_residual'] if p_ok else F(0)
    j = joint.get((pitch, q % 16))
    j_ok = j is not None and j['supported']
    return {'A': A, 'P': A+p_offset,
            'J': A+(j['mean_residual'] if j_ok else p_offset),
            'P_supported': p_ok, 'J_supported': j_ok}


def sqrt_decimal(x):
    with localcontext() as ctx:
        ctx.prec = 40
        return str((Decimal(x.numerator)/Decimal(x.denominator)).sqrt())


def score(rows):
    out = {'count': len(rows)}
    for name in ('A', 'P', 'J'):
        if not rows:
            out[name] = None
            continue
        errors = [e['errors'][name] for e in rows]
        mse = sum(x*x for x in errors)/len(rows)
        out[name] = {'MSE': mse, 'MAE': sum(map(abs, errors))/len(rows),
                     'RMSE_decimal_approx': sqrt_decimal(mse)}
    for new, old in [('J', 'P'), ('J', 'A'), ('P', 'A')]:
        base = out[old]['MSE'] if rows else F(0)
        out[new+'_vs_'+old] = (base-out[new]['MSE'])/base if base else None
    return out


def collisions(events):
    groups = defaultdict(list)
    for e in events:
        groups[(e['bar'], e['pitch'], e['phase'])].append(e['index'])
    return [{'bar': b, 'pitch': p, 'phase': q, 'event_indices': ids}
            for (b, p, q), ids in sorted(groups.items()) if len(ids) > 1]


def self_check():
    for t, q in [(0, 0), (60, 0), (61, 1), (180, 1), (181, 2),
                 (30660, 255), (30661, 256), (61380, 511), (61381, 512)]:
        require(slot(t) == q, 'Boundary/tie check')
    phase = {0: F(1, 100), 4: F(-1, 100), 8: F(-1, 100), 12: F(1, 100)}
    pitch = {36: F(-1, 50), 38: F(1, 50)}
    rows = [{'q': 16*j+p, 'pitch': k,
             'target': F(1)+F(3, 5)*F(16*j+p, 4)+d+offset}
            for j in range(8) for p, d in phase.items() for k, offset in pitch.items()]
    model = fit(rows)
    require(model[:2] == (F(1), F(3, 5)), 'Exact OLS recovery')
    for k, offset in pitch.items():
        require(model[2][k]['mean_residual'] == offset, 'Pitch recovery')
        for p, d in phase.items():
            pred = predict(model, 256+p, k)
            require(pred['P']-pred['A'] == offset and pred['J']-pred['A'] == offset+d,
                    'Joint recovery/P control')
        fallback = predict(model, 257, k)
        require(not fallback['J_supported'] and fallback['J'] == fallback['P'] != fallback['A'],
                'Unseen phase must fall back to pitch')
    sparse_joint = dict(model[3])
    sparse_joint[(36, 0)] = dict(sparse_joint[(36, 0)], bars=[0], supported=False)
    pred = predict((model[0], model[1], model[2], sparse_joint), 256, 36)
    require(pred['J'] == pred['P'] != pred['A'], 'Unsupported phase fallback')
    unseen = predict(model, 256, 127)
    require(unseen['A'] == unseen['P'] == unseen['J'], 'Unseen pitch fallback')
    sparse = fit([{'q': q, 'pitch': 40, 'target': F(2)+F(q, 4)} for q in (0, 4, 16)])
    require(not predict(sparse, 256, 40)['P_supported'], 'Unsupported pitch')
    future = [{'q': 256, 'pitch': 36, 'target': F(500)}, {'q': 700, 'pitch': 38, 'target': F(600)}]
    changed = [dict(e, target=e['target']+123) for e in future]
    require(fit(rows+future) == fit(rows+changed) == model, 'Test/later leakage')
    require(score([])['J'] is None and score([])['J_vs_P'] is None, 'Empty-bar null')
    return {'status': 'PASS', 'boundary_controls': 9, 'synthetic_rows': len(rows),
            'exact_OLS_pitch_joint': True, 'fallback_controls': 5,
            'test_later_target_leakage': True, 'empty_bar_null': True}


def run_record(selected):
    out = {'selection': selected, 'source_sha256': selected['sha256'], 'status': 'STOP'}
    try:
        path = HERE/selected['local_file']
        require(digest(path) == selected['sha256'] and path.stat().st_size == selected['bytes'],
                'Selected MIDI hash/size changed')
        events, metadata = extract(path)
        train = [e for e in events if 0 <= e['q'] <= 255]
        test = [e for e in events if 256 <= e['q'] <= 511]
        require(train and test, 'Empty train/test')
        require(all(e['tick'] <= 30660 for e in train) and all(e['tick'] > 30660 for e in test),
                'Chronology mismatch')
        model = fit(events)
        changed = [dict(e, target=e['target']+F(17, 13)) if e['q'] > 255 else e for e in events]
        require(fit(changed) == model, 'Actual target leakage')
        a, b, pitches, joint = model
        scored = []
        for e in test:
            pred = predict(model, e['q'], e['pitch'])
            scored.append(dict(e, predictions={n: pred[n] for n in ('A', 'P', 'J')},
                               errors={n: pred[n]-e['target'] for n in ('A', 'P', 'J')},
                               P_supported=pred['P_supported'], J_supported=pred['J_supported']))
        cutoff = F(30660*metadata['tempo_us_per_quarter'], 480*1_000_000)
        coverage = {}
        for label, rows in [('train', train), ('test', test)]:
            ps = [predict(model, e['q'], e['pitch']) for e in rows]
            coverage[label] = {'count': len(rows),
                               'P_supported': sum(p['P_supported'] for p in ps),
                               'J_supported': sum(p['J_supported'] for p in ps),
                               'J_fallback_P': sum(not p['J_supported'] and p['P_supported'] for p in ps),
                               'J_fallback_zero': sum(not p['J_supported'] and not p['P_supported'] for p in ps)}
        out.update(status='PASS', midi_metadata=metadata, all_positive_note_count=len(events),
                   ignored_later_count=sum(e['q'] > 511 for e in events),
                   model={'a_seconds': a, 'b_seconds_per_quarter': b,
                          'P': [dict(pitch=k, **v) for k, v in pitches.items()],
                          'J': [dict(pitch=k[0], phase=k[1], **v) for k, v in joint.items()]},
                   training_events=[dict(e, residual=e['target']-a-b*F(e['q'], 4)) for e in train],
                   test_events=scored, metrics=score(scored), coverage=coverage,
                   per_bar=[dict(bar=j, **score([e for e in scored if e['bar'] == j])) for j in range(16, 32)],
                   train_collisions=collisions(train), test_collisions=collisions(test),
                   information_cutoff_seconds=cutoff,
                   predictions_not_after_cutoff={n: [e['index'] for e in scored if e['predictions'][n] <= cutoff]
                                                 for n in ('A', 'P', 'J')},
                   actual_target_mutation_control='PASS')
        require(digest(path) == selected['sha256'], 'MIDI changed during execution')
    except Exception as exc:
        out.update(status='STOP', failure=f'{type(exc).__name__}: {exc}')
    return out


def encode(value):
    if isinstance(value, F):
        return str(value)
    raise TypeError(type(value).__name__)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive', type=Path, required=True)
    args = parser.parse_args()
    output = HERE/'results.json'
    require(not output.exists(), 'Refusing to overwrite frozen results')
    receipt = {'status': 'STOP', 'runner_sha256': digest(Path(__file__)),
               'protocol_sha256': digest(HERE/'protocol.json'),
               'selection_sha256': digest(HERE/'selection.json'),
               'python': platform.python_version(), 'mido': importlib.metadata.version('mido')}
    try:
        require(receipt['protocol_sha256'] == PIN and receipt['selection_sha256'] == SELECTION_PIN,
                'Frozen protocol/selection changed')
        protocol = json.loads((HERE/'protocol.json').read_text())
        selection = json.loads((HERE/'selection.json').read_text())
        require(selection['protocol_sha256'] == PIN, 'Selection protocol mismatch')
        require(digest(HERE/'select_cohort.py') == selection['selection_script_sha256'], 'Selector code changed')
        archive = args.archive
        require(digest(archive) == protocol['source']['archive_sha256'] == selection['archive_sha256'],
                'Archive hash mismatch')
        with zipfile.ZipFile(archive) as z:
            require(sha256(z.read(protocol['source']['csv_member'])).hexdigest()
                    == protocol['source']['csv_sha256'] == selection['csv_sha256'], 'CSV mismatch')
            for row in selection['records']:
                if row['status'] == 'SELECTED':
                    require(z.read(row['member']) == (HERE/row['local_file']).read_bytes(), 'Archive/member mismatch')
        receipt['self_checks'] = self_check()
        records = [run_record(row) if row['status'] == 'SELECTED'
                   else {'selection': row, 'status': row['status']} for row in selection['records']]
        selected = [r for r in records if r['selection']['status'] == 'SELECTED']
        complete = bool(selected) and all(r['status'] == 'PASS' and r['metrics']['P']['MSE'] > 0
                                         for r in selected)
        macro = None
        if complete:
            gains = [r['metrics']['J_vs_P'] for r in selected]
            macro = {'selected_count': len(gains), 'mean_relative_J_vs_P': sum(gains)/len(gains),
                     'positive': sum(g > 0 for g in gains), 'zero': sum(g == 0 for g in gains),
                     'negative': sum(g < 0 for g in gains)}
        receipt.update(status='PASS' if complete else 'COMPLETE_COHORT_WITHHELD', records=records,
                       macro=macro, macro_withheld_reason=None if complete else 'Selected STOP or P_MSE nonpositive',
                       error_convention='prediction minus target', selection=selection, limits=protocol['limits'])
        require(digest(HERE/'protocol.json') == PIN and digest(HERE/'selection.json') == SELECTION_PIN,
                'Frozen input changed during execution')
    except Exception as exc:
        receipt.update(status='STOP', failure=f'{type(exc).__name__}: {exc}', macro=None)
    output.write_text(json.dumps(receipt, indent=2, default=encode)+'\n', encoding='utf-8')
    print(json.dumps({'status': receipt['status'], 'macro': receipt.get('macro'),
                      'failure': receipt.get('failure'), 'result_sha256': digest(output)}, default=encode))
    return 0 if receipt['status'] != 'STOP' else 1


if __name__ == '__main__':
    raise SystemExit(main())
