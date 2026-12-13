"""Recompute the frozen report from the MIDI without importing run.py."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; do not use Python -O")

from collections import Counter, defaultdict
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path

import mido

HERE = Path(__file__).resolve().parent
protocol_path = HERE / 'protocol.json'
result_path = HERE / 'results.json'
protocol = json.loads(protocol_path.read_text(encoding='utf-8'))
report = json.loads(result_path.read_text(encoding='utf-8'))
source = HERE.parent / 'data' / 'selected-performance.mid'
hashfile = lambda p: sha256(p.read_bytes()).hexdigest()
assert report['status'] == 'PASS'
assert hashfile(protocol_path) == report['protocol_sha256'] == '2d8dd5adfe67ab6f43ec17678353ef466899b141831eaf21169112d956bc26b5'
assert hashfile(source) == report['source_sha256'] == protocol['source']['sha256']
assert hashfile(HERE / 'run.py') == report['runner_sha256']

# This source's independently checked constant tempo gives a direct tick map.
midi = mido.MidiFile(source)
assert midi.type == 0 and midi.ticks_per_beat == 480 and len(midi.tracks) == 1
rows, tick, tempo = [], 0, None
for message in midi.tracks[0]:
    tick += message.time
    if message.type == 'set_tempo':
        assert message.tempo == 638298 and (tempo is not None or tick == 0)
        tempo = message.tempo
    if message.type == 'time_signature':
        assert (message.numerator, message.denominator) == (4, 4)
    if message.type == 'note_on' and message.velocity:
        assert tempo == 638298 and message.channel == 9
        lower, remainder = divmod(tick, 120)
        q = lower + int(remainder > 60)
        rows.append(dict(index=len(rows), tick=tick, q=q, pitch=message.note,
                         target=F(tick * 638298, 480_000_000)))
assert tick >= 61440
train = [r for r in rows if r['q'] < 256]
test = [r for r in rows if 256 <= r['q'] < 512]
assert len(train) == report['train_count'] and len(test) == report['test_count']
assert len(rows) == report['all_positive_note_count']
assert max(r['tick'] for r in train) <= 30660 < min(r['tick'] for r in test)

xmean = sum(F(r['q'], 4) for r in train) / len(train)
ymean = sum(r['target'] for r in train) / len(train)
b = sum((F(r['q'], 4)-xmean)*(r['target']-ymean) for r in train) / sum((F(r['q'], 4)-xmean)**2 for r in train)
a = ymean - b*xmean
assert a == F(report['model']['a_seconds']) and b == F(report['model']['b_seconds_per_quarter'])
groups = defaultdict(list)
for r in train:
    groups[(r['pitch'], r['q'] % 16)].append(r)
offsets, supported = {}, set()
assert len(groups) == len(report['model']['template'])
for entry in report['model']['template']:
    key = (entry['pitch'], entry['phase'])
    group = groups[key]
    bars = sorted(set(r['q']//16 for r in group))
    residual = sum(r['target']-a-b*F(r['q'], 4) for r in group)/len(group)
    offsets[key] = residual if len(bars) >= 4 else F(0)
    if len(bars) >= 4:
        supported.add(key)
    assert bars == entry['bars'] and len(group) == entry['count']
    assert residual == F(entry['mean_residual']) and offsets[key] == F(entry['offset'])
    assert entry['supported'] == (key in supported)

errors, keys = [], []
for raw, saved in zip(test, report['test_events'], strict=True):
    for key in ('index', 'tick', 'q', 'pitch'):
        assert raw[key] == saved[key]
    assert raw['target'] == F(saved['target'])
    key = (raw['pitch'], raw['q'] % 16)
    base = a+b*F(raw['q'], 4)
    pred = base+offsets.get(key, F(0))
    assert base == F(saved['baseline_prediction']) and pred == F(saved['template_prediction'])
    assert saved['supported'] == (key in supported)
    eb, ep = base-raw['target'], pred-raw['target']
    assert eb == F(saved['baseline_error']) and ep == F(saved['template_error'])
    errors.append((raw['q']//16, eb, ep, base, pred))
    keys.append(key)

def check_scores(subset, saved):
    assert len(subset) == saved['count']
    if not subset:
        assert saved['baseline'] is None and saved['template'] is None
        return
    mses = []
    for index, name in ((1, 'baseline'), (2, 'template')):
        mse = sum(row[index]**2 for row in subset)/len(subset)
        mae = sum(abs(row[index]) for row in subset)/len(subset)
        assert mse == F(saved[name]['mse_seconds_squared'])
        assert mae == F(saved[name]['mae_seconds'])
        assert abs(float(saved[name]['rmse_seconds_decimal_approx'])**2-float(mse)) < 1e-15
        mses.append(mse)
    if mses[0]:
        assert 1-mses[1]/mses[0] == F(saved['relative_mse_improvement'])

check_scores(errors, report['metrics'])
for saved in report['per_bar']:
    check_scores([r for r in errors if r[0] == saved['bar']], saved)
assert {p['bar'] for p in report['per_bar']} == set(range(16, 32))
assert sum(key in supported for key in keys) == report['test_supported_count']
assert sum(key not in supported for key in keys) == report['test_fallback_count']
for selection, field in ((train, 'train_collisions'), (test, 'test_collisions')):
    collisions = defaultdict(list)
    for r in selection:
        collisions[(r['q']//16, r['pitch'], r['q']%16)].append(r['index'])
    expected = {k: v for k, v in collisions.items() if len(v) > 1}
    actual = {(r['bar'], r['pitch'], r['phase']): r['event_indices'] for r in report[field]}
    assert actual == expected

cutoff = F(30660*638298, 480_000_000)
receipt = dict(status='PASS', method='Independent direct tick conversion and centered-covariance Fraction OLS; no run.py import',
               checked_training_events=len(train), checked_test_events=len(test), checked_bars=16,
               checked_template_classes=len(groups), checked_supported_classes=len(supported),
               scored_predictions_at_or_before_cutoff={'baseline': sum(r[3] <= cutoff for r in errors),
                                                      'template': sum(r[4] <= cutoff for r in errors)},
               source_sha256=hashfile(source), protocol_sha256=hashfile(protocol_path),
               result_sha256=hashfile(result_path), runner_sha256=hashfile(HERE/'run.py'),
               verifier_sha256=hashfile(Path(__file__)))
(HERE/'verification.json').write_text(json.dumps(receipt, indent=2)+'\n', encoding='utf-8')
print(json.dumps(receipt))
