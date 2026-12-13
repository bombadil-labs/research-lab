"""One frozen annotation-only comparison. No waveform or parameter search."""
from collections import defaultdict
from decimal import Decimal, localcontext
from fractions import Fraction as F
from hashlib import sha256
import importlib.metadata
import json
from pathlib import Path
import platform

import mido

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PROTOCOL_SHA = '2d8dd5adfe67ab6f43ec17678353ef466899b141831eaf21169112d956bc26b5'


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def slot(tick):
    return (2 * tick + 119) // 240


def extract(path):
    midi = mido.MidiFile(path)
    require(midi.type == 0 and len(midi.tracks) == 1, 'Expected format 0, one track')
    require(midi.ticks_per_beat == 480, 'Expected PPQ 480')
    tick, time, tempo = 0, F(0), 500000
    events, tempo_events, signatures = [], [], []
    for message_index, msg in enumerate(midi.tracks[0]):
        require(isinstance(msg.time, int) and msg.time >= 0, 'Invalid delta ticks')
        if msg.time:
            require(tempo == 638298, 'Elapsed time under unexpected tempo')
        tick += msg.time
        time += F(msg.time * tempo, 480 * 1_000_000)
        if msg.type == 'set_tempo':
            require(msg.tempo == 638298, 'Contradictory tempo')
            tempo = msg.tempo
            tempo_events.append({'tick': tick, 'tempo': tempo})
        if msg.type == 'time_signature':
            require((msg.numerator, msg.denominator) == (4, 4), 'Contradictory meter')
            signatures.append({'tick': tick, 'numerator': 4, 'denominator': 4})
        if msg.type == 'note_on' and msg.velocity > 0:
            require(msg.channel == 9, 'Non-percussion positive note-on')
            q = slot(tick)
            events.append({'index': len(events), 'message_index': message_index,
                           'tick': tick, 'q': q, 'bar': q // 16, 'phase': q % 16,
                           'pitch': msg.note, 'velocity': msg.velocity,
                           'channel': msg.channel, 'target': time})
    require(tick >= 61440, 'Recording too short')
    require(tempo_events and signatures, 'Required tempo/meter metadata absent')
    return events, {'format': midi.type, 'ppq': 480, 'end_tick': tick,
                    'duration_seconds': time, 'tempo_events': tempo_events,
                    'time_signatures': signatures}


def fit(events):
    # The only training admission is the frozen supplied slot annotation.
    train = [e for e in events if 0 <= e['q'] <= 255]
    require(train, 'Empty training set')
    xs = [F(e['q'], 4) for e in train]
    ys = [e['target'] for e in train]
    n = len(train)
    sx, sy = sum(xs), sum(ys)
    denom = n * sum(x*x for x in xs) - sx*sx
    require(denom > 0, 'Zero training variance')
    b = (n * sum(x*y for x, y in zip(xs, ys)) - sx*sy) / denom
    a = (sy - b*sx) / n
    require(b > 0, 'Nonpositive fitted tempo')
    groups = defaultdict(list)
    for e in train:
        groups[(e['pitch'], e['q'] % 16)].append(e)
    template = {}
    for key, rows in sorted(groups.items()):
        bars = sorted({e['q'] // 16 for e in rows})
        mean = sum(e['target'] - a - b*F(e['q'], 4) for e in rows) / len(rows)
        template[key] = {'count': len(rows), 'bars': bars, 'supported': len(bars) >= 4,
                         'mean_residual': mean, 'offset': mean if len(bars) >= 4 else F(0)}
    return a, b, template


def predict(model, q, pitch):
    a, b, template = model
    base = a + b*F(q, 4)
    entry = template.get((pitch, q % 16))
    supported = entry is not None and entry['supported']
    return base, base + (entry['offset'] if supported else 0), supported


def sqrt_decimal(x):
    with localcontext() as ctx:
        ctx.prec = 40
        return str((Decimal(x.numerator) / Decimal(x.denominator)).sqrt())


def scores(rows):
    if not rows:
        return {'count': 0, 'baseline': None, 'template': None, 'relative_mse_improvement': None}
    out = {'count': len(rows)}
    for name in ('baseline', 'template'):
        errors = [e[name + '_error'] for e in rows]
        mse = sum(x*x for x in errors) / len(errors)
        out[name] = {'mse_seconds_squared': mse, 'mae_seconds': sum(map(abs, errors))/len(errors),
                     'rmse_seconds_decimal_approx': sqrt_decimal(mse)}
    base = out['baseline']['mse_seconds_squared']
    out['relative_mse_improvement'] = ((base - out['template']['mse_seconds_squared'])/base
                                      if base else None)
    return out


def collisions(events):
    groups = defaultdict(list)
    for e in events:
        groups[(e['bar'], e['pitch'], e['phase'])].append(e['index'])
    return [{'bar': b, 'pitch': p, 'phase': q, 'event_indices': ids}
            for (b, p, q), ids in sorted(groups.items()) if len(ids) > 1]


def self_check():
    for tick, expected in [(0, 0), (59, 0), (60, 0), (61, 1), (180, 1),
                           (181, 2), (30660, 255), (30661, 256), (61380, 511), (61381, 512)]:
        require(slot(tick) == expected, 'Slot tie/boundary control')
    offsets = {0: F(1, 100), 4: F(-1, 100), 8: F(-1, 100), 12: F(1, 100)}
    rows = [{'q': 16*j+p, 'pitch': 36,
             'target': F(1) + F(3, 5)*F(16*j+p, 4) + d}
            for j in range(8) for p, d in offsets.items()]
    model = fit(rows)
    require(model[:2] == (F(1), F(3, 5)), 'Synthetic affine recovery')
    require(all(model[2][(36, p)]['offset'] == d for p, d in offsets.items()), 'Template recovery')
    require(predict(model, 256, 37)[0] == predict(model, 256, 37)[1], 'Unseen fallback')
    sparse = fit([{'q': q, 'pitch': 38, 'target': F(2)+F(q, 4)} for q in (0, 4, 16)])
    require(not predict(sparse, 256, 38)[2] and predict(sparse, 256, 38)[:2] == (F(66), F(66)),
            'Insufficient-bar fallback')
    future = [{'q': 256, 'pitch': 36, 'target': F(999)}, {'q': 700, 'pitch': 40, 'target': F(888)}]
    changed = [dict(e, target=e['target']+123) for e in future]
    require(fit(rows+future) == fit(rows+changed) == model, 'Test/later target leakage')
    require(all(predict(fit(rows+changed), q, p) == predict(model, q, p)
                for q in (256, 511) for p in range(128)), 'Frozen all-pitch predictions')
    return {'slot_controls': 10, 'synthetic_training_rows': len(rows),
            'exact_affine_and_four_offsets': 'PASS', 'fallback_controls': 2,
            'no_test_or_later_target_leakage': 'PASS', 'prediction_controls': 256}


def encode(value):
    if isinstance(value, F):
        return str(value)
    raise TypeError(type(value).__name__)


def main():
    output = HERE / 'results.json'
    require(not output.exists(), 'Refusing to overwrite a frozen result')
    protocol_path = HERE / 'protocol.json'
    receipt = {'status': 'STOP', 'python': platform.python_version(),
               'mido': importlib.metadata.version('mido'), 'runner_sha256': digest(Path(__file__)),
               'protocol_sha256': digest(protocol_path)}
    try:
        require(receipt['protocol_sha256'] == PROTOCOL_SHA, 'Frozen protocol hash mismatch')
        protocol = json.loads(protocol_path.read_text(encoding='utf-8'))
        source = ROOT / 'data' / 'selected-performance.mid'
        receipt.update(source_path=protocol['source']['path'], source_sha256=digest(source))
        require(receipt['source_sha256'] == protocol['source']['sha256'], 'Source hash mismatch')
        receipt['self_checks'] = self_check()
        events, receipt['midi_metadata'] = extract(source)
        train = [e for e in events if 0 <= e['q'] <= 255]
        test = [e for e in events if 256 <= e['q'] <= 511]
        require(train and test, 'Empty train/test split')
        require(all(e['tick'] <= 30660 for e in train), 'Training chronology failure')
        require(all(e['tick'] > 30660 for e in test), 'Test chronology failure')
        model = fit(events)
        a, b, table = model
        # Actual-data leakage control changes only targets outside the training set.
        changed = [dict(e, target=e['target']+F(17, 13)) if e['q'] > 255 else e for e in events]
        require(fit(changed) == model, 'Actual-data test/later target leakage')
        scored = []
        for e in test:
            base, pred, supported = predict(model, e['q'], e['pitch'])
            scored.append(dict(e, baseline_prediction=base, template_prediction=pred,
                               baseline_error=base-e['target'], template_error=pred-e['target'],
                               supported=supported))
        receipt.update(status='PASS', model={'a_seconds': a, 'b_seconds_per_quarter': b,
                       'template': [dict(pitch=p, phase=q, **row) for (p, q), row in table.items()]},
                       all_positive_note_count=len(events), train_count=len(train), test_count=len(test),
                       ignored_later_count=sum(e['q'] > 511 for e in events),
                       training_events=[dict(e, residual=e['target']-a-b*F(e['q'], 4)) for e in train],
                       test_events=scored, metrics=scores(scored),
                       per_bar=[dict(bar=j, **scores([e for e in scored if e['bar'] == j])) for j in range(16, 32)],
                       train_supported_count=sum(predict(model, e['q'], e['pitch'])[2] for e in train),
                       test_supported_count=sum(e['supported'] for e in scored),
                       test_fallback_count=sum(not e['supported'] for e in scored),
                       train_collisions=collisions(train), test_collisions=collisions(test),
                       actual_target_mutation_control='PASS',
                       information_cutoff_seconds=F(30660*638298, 480*1_000_000),
                       predictions_not_after_cutoff={name: [e['index'] for e in scored
                           if e[name+'_prediction'] <= F(30660*638298, 480*1_000_000)]
                           for name in ('baseline', 'template')},
                       error_convention='prediction minus target',
                       limits=protocol['limits'], selection_history=protocol['source']['selection_history'])
        require(digest(source) == receipt['source_sha256'] and digest(protocol_path) == PROTOCOL_SHA,
                'Input changed during execution')
    except Exception as exc:
        receipt.update(status='STOP', failure=f'{type(exc).__name__}: {exc}')
    output.write_text(json.dumps(receipt, indent=2, default=encode)+'\n', encoding='utf-8')
    print(json.dumps({'status': receipt['status'], 'metrics': receipt.get('metrics'),
                      'failure': receipt.get('failure'), 'result_sha256': digest(output)}, default=encode))
    return 0 if receipt['status'] == 'PASS' else 1


if __name__ == '__main__':
    raise SystemExit(main())
