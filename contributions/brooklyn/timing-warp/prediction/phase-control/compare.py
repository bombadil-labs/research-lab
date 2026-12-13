"""Compare independent source calculation to every producer prediction and score."""
if not __debug__:
    raise RuntimeError('Assertions must be enabled')
from collections import defaultdict
from fractions import Fraction as F
from hashlib import sha256
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
r = json.loads((HERE/'results.json').read_text())
i = json.loads((HERE/'independent.json').read_text())
assert r['status'] == 'PASS'
assert r['protocol_sha256'] == i['protocol_sha256']
assert r['selection_sha256'] == i['selection_sha256']
assert F(r['macro']['mean_relative_J_vs_P']) == F(i['macro_relative_gain'])
assert len(r['records']) == len(i['records']) == 9
train_count = test_count = 0

def check_scores(actual, expected, count):
    assert actual['count'] == count
    for arm in ('A','P','J'):
        if not count:
            assert actual[arm] is None
        else:
            for upper,lower in [('MSE','mse'),('MAE','mae')]:
                assert F(actual[arm][upper]) == F(expected[arm][lower])
    for new,old in [('J','P'),('J','A'),('P','A')]:
        base = F(expected[old]['mse']) if count else F(0)
        gain = 1-F(expected[new]['mse'])/base if base else None
        assert (F(actual[new+'_vs_'+old]) if actual[new+'_vs_'+old] is not None else None) == gain

for actual, expected in zip(r['records'],i['records']):
    assert actual['selection']['drummer'] == expected['drummer']
    assert actual['status'] == expected['status']
    if expected['status'] != 'PASS':
        continue
    assert F(actual['model']['a_seconds']) == F(expected['a'])
    assert F(actual['model']['b_seconds_per_quarter']) == F(expected['b'])
    assert actual['all_positive_note_count'] == expected['all_positive_note_count']
    train_count += expected['train_count']
    test_count += expected['test_count']
    for label in ('training','test'):
        aa, ee = actual[label+'_events'], expected[label+'_events']
        assert len(aa) == len(ee) == expected['train_count' if label=='training' else 'test_count']
        for a,e in zip(aa,ee):
            for key in ('index','tick','q','pitch'):
                assert a[key] == e[key]
            assert (a['bar'],a['phase']) == (e['q']//16,e['q']%16)
            assert F(a['target']) == F(e['target'])
            if label == 'test':
                for arm in ('A','P','J'):
                    assert F(a['predictions'][arm]) == F(e[arm])
                    assert F(a['errors'][arm]) == F(e[arm])-F(e['target'])
                assert a['P_supported'] == e['pitch_supported']
                assert a['J_supported'] == e['joint_supported']
            else:
                assert F(a['residual']) == F(e['target'])-F(expected['a'])-F(expected['b'])*F(e['q'],4)
        groups = defaultdict(list)
        for e in ee:
            groups[(e['q']//16,e['pitch'],e['q']%16)].append(e['index'])
        collisions = [dict(bar=b,pitch=p,phase=q,event_indices=ids) for (b,p,q),ids in sorted(groups.items()) if len(ids)>1]
        assert actual['train_collisions' if label=='training' else 'test_collisions'] == collisions
    for arm,joint in [('P',False),('J',True)]:
        groups = defaultdict(list)
        for e in expected['training_events']:
            groups[(e['pitch'],e['q']%16) if joint else e['pitch']].append(e)
        assert len(actual['model'][arm]) == len(groups)
        for cell in actual['model'][arm]:
            key = (cell['pitch'],cell['phase']) if joint else cell['pitch']
            rows = groups[key]
            bars = sorted({e['q']//16 for e in rows})
            assert cell['count'] == len(rows) and cell['bars'] == bars and cell['supported'] == (len(bars)>=4)
            mean = sum(F(e['target'])-F(expected['a'])-F(expected['b'])*F(e['q'],4) for e in rows)/len(rows)
            assert F(cell['mean_residual']) == mean
    pt = {v['pitch']:F(v['offset']) for v in expected['pitch_offsets']}
    jt = {(v['pitch'],v['phase']):F(v['offset']) for v in expected['joint_offsets']}
    for label,rows in [('train',expected['training_events']),('test',expected['test_events'])]:
        ps = [e['pitch'] in pt for e in rows]
        js = [(e['pitch'],e['q']%16) in jt for e in rows]
        assert actual['coverage'][label] == dict(count=len(rows),P_supported=sum(ps),J_supported=sum(js),
            J_fallback_P=sum(p and not j for p,j in zip(ps,js)),J_fallback_zero=sum(not p and not j for p,j in zip(ps,js)))
    check_scores(actual['metrics'],expected['metrics'],expected['test_count'])
    assert len(actual['per_bar']) == len(expected['per_bar']) == 16
    for a,e in zip(actual['per_bar'],expected['per_bar']):
        assert a['bar'] == e['bar']
        check_scores(a,e['metrics'],e['count'])
    cutoff = F(30660*actual['midi_metadata']['tempo_us_per_quarter'],480_000_000)
    assert F(actual['information_cutoff_seconds']) == cutoff
    for arm in ('A','P','J'):
        assert actual['predictions_not_after_cutoff'][arm] == [e['index'] for e in expected['test_events'] if F(e[arm])<=cutoff]
    assert actual['ignored_later_count'] == expected['all_positive_note_count']-expected['train_count']-expected['test_count']
gains = [F(e['gain']) for e in i['records'] if e['status']=='PASS']
assert r['macro']['selected_count'] == len(gains) == 8
assert [r['macro'][key] for key in ('positive','zero','negative')] == [sum(g>0 for g in gains),sum(g==0 for g in gains),sum(g<0 for g in gains)]
receipt = dict(status='PASS',training_events=train_count,test_events=test_count,records=8,per_bar_scores=128,
    macro_percent_approx=100*float(F(i['macro_relative_gain'])),
    hashes={name:sha256((HERE/name).read_bytes()).hexdigest() for name in ('protocol.json','selection.json','run.py','results.json','independent.py','independent.json','compare.py')})
(HERE/'verification.json').write_text(json.dumps(receipt,indent=2)+'\n',encoding='utf-8')
print(json.dumps(receipt))
