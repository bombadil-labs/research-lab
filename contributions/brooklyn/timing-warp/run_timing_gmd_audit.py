"""Frozen annotation-only augmentation audit; never reads or renders audio."""
from dataclasses import asdict
from fractions import Fraction as F
from hashlib import sha256
import importlib.metadata
import json
from pathlib import Path

import mido
from timing_warp_audit import Landmark, solve_warp, verify_result

ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
PROTOCOL = ROOT / 'protocol.json'
END = F(8)
ELL, U = F(1, 2), F(2)
TOLERANCES = [F(0), F(1, 500), F(1, 200), F(1, 100)]


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def encode(value):
    if isinstance(value, F):
        return str(value)
    raise TypeError(type(value).__name__)


def draw(arm, seed, index):
    raw = sha256(f'{arm}:{seed}:{index}'.encode('ascii')).digest()
    return int.from_bytes(raw[:8], 'big') % 21 - 10


def extract(path, receipt):
    midi = mido.MidiFile(path)
    if midi.ticks_per_beat <= 0 or midi.type == 2:
        raise ValueError('SMPTE/asynchronous files are outside this protocol')
    time, tempo, all_events = F(0), 500000, []
    for msg in mido.merge_tracks(midi.tracks):
        time += F(msg.time * tempo, midi.ticks_per_beat * 1_000_000)
        if msg.type == 'set_tempo':
            tempo = msg.tempo
        if msg.type == 'note_on' and msg.velocity > 0:
            all_events.append({'index': len(all_events), 'time': time,
                               'pitch': msg.note, 'channel': msg.channel})
    assert len(all_events) == receipt['selected']['positive_velocity_percussion_hits']
    assert all(e['channel'] == 9 for e in all_events)
    assert abs(float(time) - midi.length) < 1e-8
    if time < END:
        raise ValueError('Selected performance shorter than frozen eight-second window')
    events = [e for e in all_events if 0 <= e['time'] <= END]
    if not events:
        raise ValueError('No events in frozen window; no silent substitution')
    return events, time


def corrupt(events, arm, seed):
    knots = [F(j, 4) + (F(0) if j in (0, 32)
                       else F(draw('common', seed, j), 1000))
             for j in range(33)]
    if arm == 'common':
        assert all(F(1, 2) <= 1 / (4 * (b-a)) <= 2
                   for a, b in zip(knots, knots[1:]))
    answer = []
    for e in events:
        t = e['time']
        if arm == 'common':
            j = min(int(t * 4), 31)
            x = knots[j] + (t - F(j, 4)) * 4 * (knots[j+1] - knots[j])
        elif arm == 'independent':
            amplitude = min(F(1, 100), t, END-t)
            x = t + F(draw('independent', seed, e['index']), 10) * amplitude
        else:
            raise ValueError(arm)
        assert 0 <= x <= END and abs(x-t) <= F(1, 100)
        answer.append(x)
    return answer


def pair_certificate(landmarks):
    # Independent of the interval solver: two original constraints suffice.
    ordered = sorted(enumerate(landmarks), key=lambda row: row[1].time)
    for p, (i, a) in enumerate(ordered):
        for j, b in ordered[p+1:]:
            delta = b.time-a.time
            lower_excess = a.lower + ELL*delta - b.upper
            upper_excess = b.lower - a.upper - U*delta
            if max(lower_excess, upper_excess) > 0:
                return {'indices': [i, j], 'labels': [a.label, b.label],
                        'delta': delta, 'lower_excess': lower_excess,
                        'upper_excess': upper_excess,
                        'constraints': [asdict(a), asdict(b)]}
    return None


def main():
    protocol = json.loads(PROTOCOL.read_text(encoding='utf-8'))
    assert protocol['seeds'] == list(range(16))
    assert protocol['window_seconds'] == [0, 8]
    assert [F(v) for v in protocol['output_warp_slopes']] == [ELL, U]
    assert [[F(v) for v in pair] for pair in protocol['fixed_anchors']] == [[F(0), F(0)], [END, END]]
    assert [F(v) for v in protocol['target_halfwidth_seconds']] == TOLERANCES
    receipt = json.loads((DATA/'selection-receipt.json').read_text(encoding='utf-8'))
    path = DATA/'selected-performance.mid'
    assert digest(path) == receipt['selected']['file_sha256']
    events, duration = extract(path, receipt)
    runs, summary = [], {}
    for arm in ['common', 'independent']:
        summary[arm] = {str(tol): 0 for tol in TOLERANCES}
        for seed in protocol['seeds']:
            inputs = corrupt(events, arm, seed)
            for tolerance in TOLERANCES:
                landmarks = [Landmark(x, e['time']-tolerance,
                                      e['time']+tolerance, f"note:{e['index']}")
                             for x, e in zip(inputs, events)]
                landmarks += [Landmark(F(0), F(0), F(0), 'start'),
                              Landmark(END, END, END, 'end')]
                result = solve_warp(landmarks, ELL, U)
                assert verify_result(landmarks, ELL, U, result)
                certificate = pair_certificate(landmarks)
                # Each accepted case has a checked witness; each rejected case
                # must additionally have a directly checkable original pair.
                assert result.feasible == (certificate is None)
                if arm == 'common' or tolerance == F(1, 100):
                    assert result.feasible  # Predetermined controls, not efficacy.
                summary[arm][str(tolerance)] += int(result.feasible)
                runs.append({'arm': arm, 'seed': seed, 'tolerance': tolerance,
                             'inputs': inputs, 'result': asdict(result),
                             'independent_pair_certificate': certificate})
    report = {'purpose': protocol['purpose'], 'protocol_sha256': digest(PROTOCOL),
              'source_midi_sha256': digest(path), 'events': events,
              'full_midi_duration_seconds': duration,
              'event_count': len(events), 'seeds_per_arm': len(protocol['seeds']),
              'feasible_counts': summary, 'runs': runs,
              'runner_sha256': digest(Path(__file__)),
              'checker_sha256': digest(ROOT/'timing_warp_audit.py'),
              'mido_version': importlib.metadata.version('mido'),
              'qualification': 'One performance, synthetic timestamp corruptions; no audio or model benchmark'}
    output = DATA/'augmentation-results.json'
    output.write_text(json.dumps(report, default=encode, indent=2)+'\n', encoding='utf-8')
    print(json.dumps({'event_count': len(events), 'feasible_counts': summary,
                      'cases': len(runs), 'result_sha256': digest(output)}))


if __name__ == '__main__':
    main()
