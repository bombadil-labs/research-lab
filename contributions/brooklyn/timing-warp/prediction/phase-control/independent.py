"""Independent source/selection and centered-covariance calculation; no producer import."""
if not __debug__:
    raise RuntimeError('Assertions must be enabled')
from collections import defaultdict
import csv
import argparse
from fractions import Fraction as F
from hashlib import sha256
import io
import json
from pathlib import Path
import zipfile
import mido

HERE = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--archive", type=Path, required=True)
args = parser.parse_args()
hashfile = lambda p: sha256(p.read_bytes()).hexdigest()
p = json.loads((HERE/'protocol.json').read_text())
s = json.loads((HERE/'selection.json').read_text())
assert hashfile(HERE/'protocol.json') == s['protocol_sha256'] == '751ce16ff8170f5bd6dda916df28d7aaf3c15048bc6c7f20da5f35e3b32aa9a5'
archive = args.archive
assert hashfile(archive) == p['source']['archive_sha256']
with zipfile.ZipFile(archive) as z:
    raw = z.read('groove/info.csv')
    assert sha256(raw).hexdigest() == p['source']['csv_sha256']
    metadata = list(csv.DictReader(io.StringIO(raw.decode())))
    assert sorted({r['drummer'] for r in metadata}-{'drummer1'}) == [r['drummer'] for r in s['records']]
    for selected in s['records']:
        candidates = sorted((r for r in metadata if r['drummer'] == selected['drummer']
            and (r['split'],r['beat_type'],r['time_signature']) == ('train','beat','4-4')
            and 'eval' not in r['session'].lower() and F(r['bpm']) > 0
            and F(r['duration']) >= 1+F(7680)/F(r['bpm'])), key=lambda r:r['midi_filename'])
        assert len(candidates) == selected['eligible_count']
        if candidates:
            assert selected['metadata'] == candidates[0]
            data = z.read('groove/'+candidates[0]['midi_filename'])
            assert data == (HERE/selected['local_file']).read_bytes()
            assert sha256(data).hexdigest() == selected['sha256']
        else:
            assert selected['status'] == 'NO_ELIGIBLE_METADATA'

def analyze(selected):
    midi = mido.MidiFile(HERE/selected['local_file'])
    assert (midi.type,len(midi.tracks),midi.ticks_per_beat) == (0,1,480)
    tick, tempo, meter, events = 0, None, False, []
    for message in midi.tracks[0]:
        assert isinstance(message.time,int) and message.time >= 0
        tick += message.time
        if message.type == 'set_tempo':
            assert message.tempo > 0
            assert (tempo is None and tick == 0) or message.tempo == tempo
            tempo = message.tempo
        if message.type == 'time_signature':
            assert (message.numerator,message.denominator) == (4,4)
            assert meter or tick == 0
            meter = True
        if message.type == 'note_on' and message.velocity > 0:
            assert tempo is not None and meter and message.channel == 9
            lo, rem = divmod(tick,120)
            q = lo+int(rem>60)
            events.append({'index':len(events),'tick':tick,'q':q,'pitch':message.note,
                           'target':F(tick*tempo,480_000_000)})
    assert tick >= 61440
    train = [e for e in events if e['q'] < 256]
    test = [e for e in events if 256 <= e['q'] < 512]
    assert train and test and max(e['tick'] for e in train) <= 30660 < min(e['tick'] for e in test)
    xm = sum(F(e['q'],4) for e in train)/len(train)
    ym = sum(e['target'] for e in train)/len(train)
    denominator = sum((F(e['q'],4)-xm)**2 for e in train)
    assert denominator > 0
    b = sum((F(e['q'],4)-xm)*(e['target']-ym) for e in train)/denominator
    a = ym-b*xm
    assert b > 0
    pitches, cells = defaultdict(list), defaultdict(list)
    for e in train:
        residual = e['target']-a-b*F(e['q'],4)
        pitches[e['pitch']].append((e['q']//16,residual))
        cells[(e['pitch'],e['q']%16)].append((e['q']//16,residual))
    def fitted(group):
        return {k:sum(r for _,r in rows)/len(rows) for k,rows in group.items()
                if len({bar for bar,_ in rows}) >= 4}
    pt, jt = fitted(pitches), fitted(cells)
    scored = []
    for e in test:
        key = (e['pitch'],e['q']%16)
        A = a+b*F(e['q'],4)
        P = A+pt.get(e['pitch'],F(0))
        J = A+jt.get(key,pt.get(e['pitch'],F(0)))
        scored.append(dict(e,A=A,P=P,J=J,pitch_supported=e['pitch'] in pt,joint_supported=key in jt))
    def metrics(subset):
        return {arm:{'mse':sum((e[arm]-e['target'])**2 for e in subset)/len(subset),
                     'mae':sum(abs(e[arm]-e['target']) for e in subset)/len(subset)}
                for arm in ('A','P','J')} if subset else None
    scores = metrics(scored)
    gain = 1-scores['J']['mse']/scores['P']['mse'] if scores['P']['mse'] else None
    return dict(drummer=selected['drummer'],status='PASS',a=a,b=b,train_count=len(train),test_count=len(test),
                all_positive_note_count=len(events),pitch_offsets=[{'pitch':k,'offset':v} for k,v in sorted(pt.items())],
                joint_offsets=[{'pitch':k[0],'phase':k[1],'offset':v} for k,v in sorted(jt.items())],
                metrics=scores,gain=gain,training_events=train,test_events=scored,
                per_bar=[dict(bar=bar,count=sum(e['q']//16==bar for e in scored),
                              metrics=metrics([e for e in scored if e['q']//16==bar])) for bar in range(16,32)])

records = []
for selected in s['records']:
    if selected['status'] != 'SELECTED':
        records.append(dict(drummer=selected['drummer'],status=selected['status']))
        continue
    try:
        records.append(analyze(selected))
    except (AssertionError,ValueError) as e:
        records.append(dict(drummer=selected['drummer'],status='STOP',failure=repr(e)))
chosen = [r for r in records if r['status'] != 'NO_ELIGIBLE_METADATA']
complete = bool(chosen) and all(r['status']=='PASS' and r['gain'] is not None for r in chosen)
macro = sum(r['gain'] for r in chosen)/len(chosen) if complete else None
report = dict(records=records,macro_relative_gain=macro,protocol_sha256=hashfile(HERE/'protocol.json'),
              selection_sha256=hashfile(HERE/'selection.json'),verifier_sha256=hashfile(Path(__file__)))
(HERE/'independent.json').write_text(json.dumps(report,default=str,indent=2)+'\n',encoding='utf-8')
print(json.dumps({'records':[{k:r[k] for k in ('drummer','status','train_count','test_count','gain','failure') if k in r} for r in records],
                  'macro_relative_gain':macro},default=str))
