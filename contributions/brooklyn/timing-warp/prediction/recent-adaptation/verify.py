"""Independent adaptation audit; imports only the pinned OLD arithmetic verifier."""
import argparse
from collections import Counter
import csv
from fractions import Fraction
from hashlib import sha256
import importlib.util
import json
import math
from pathlib import Path
from zipfile import ZipFile

HERE=Path(__file__).resolve().parent
PROTOCOL_SHA='57fa3dc6f9c076379cbbf78ba2dd53e6073e8bc476caa387e6414189eb20caad'
EXCLUSIONS_SHA='c367fd72cf9e3feed54d53eeef1bccee34eeefa1d108e34abfabcdf3e81509ff'
OLD_SHA='5259f5f1b408fcb1fb78fd470e95b84f8852eba70a95a3de0ec008b6869c1743'
BASE_PRODUCER_SHA='ba56ac0d141303b96be18df4145c227442f106008db3b81cf1342944ec457871'
B=None
CHECKS=0

def check(ok,label):
    global CHECKS
    if not ok:raise ValueError(label)
    CHECKS+=1

def digest(path):return sha256(Path(path).read_bytes()).hexdigest()

def load_old(path):
    check(digest(path)==OLD_SHA,'Changed old verifier')
    spec=importlib.util.spec_from_file_location('old_independent_arithmetic',path)
    module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
    return module

def same(actual,expected,path='value'):
    if isinstance(expected,dict):
        check(isinstance(actual,dict) and actual.keys()==expected.keys(),path+': keys')
        for k in expected:same(actual[k],expected[k],path+'/'+k)
    elif isinstance(expected,list):
        check(isinstance(actual,list) and len(actual)==len(expected),path+': length')
        for i,(a,e) in enumerate(zip(actual,expected)):same(a,e,path+'/'+str(i))
    elif isinstance(expected,float):
        tolerance=1e-12 if path.endswith(('/mse','/variance')) else 1e-10
        check(type(actual) in (float,int) and math.isfinite(actual) and abs(actual-expected)<=tolerance,path+': numeric')
    else:check(type(actual)==type(expected) and actual==expected,path+': exact')

def static_prediction(model,t,pitch):
    a,h,groups=model;n=math.floor((t-a)/h+.5)
    value,key,g=B.prediction({'pitch':pitch},n,a,h,groups,t)
    if key is None:return dict(value=value,slot=n,group='identity',count=0,mean=None,variance=None,alpha=0.0)
    label=('joint:' if len(key)==2 else 'pitch:')+':'.join(map(str,key))
    return dict(value=value,slot=n,group=label,**g)

def residual(model,t,pitch):
    p=static_prediction(model,t,pitch)
    if p['group']=='identity':return None
    return t-(model[0]+model[1]*p['slot']+p['mean'])

def update_table(model,train,suffix):
    calibration=[r for t,p in train if (r:=residual(model,t,p)) is not None]
    baseline=math.fsum(calibration)/len(calibration) if calibration else None
    out=[]
    for b in (16,20,24,28):
        raw=[(t,p) for t,p in train+suffix if b-8<=t<b]
        rs=[r for t,p in raw if (r:=residual(model,t,p)) is not None]
        m=math.fsum(rs)/len(rs) if rs else None
        offset=m-baseline if len(rs)>=16 and baseline is not None else 0.0
        out.append(dict(b=b,raw_count=len(raw),eligible_count=len(rs),recent_mean=m,
                        calibration_count=len(calibration),calibration_mean=baseline,offset=offset))
    return out

def expected_population(model,train,events):
    pairs=[(e['observed'],e['pitch']) for e in events]
    updates=update_table(model,[(e['observed'],e['pitch']) for e in train],pairs)
    predictions=[]
    for t,p in pairs:
        old=static_prediction(model,t,p);b=16+4*math.floor((t-16)/4)
        check(b in (16,20,24,28),'Event update interval')
        offset=next(u['offset'] for u in updates if u['b']==b)
        predictions.append(dict(identity=t,static=old,recent=old['value']+old['alpha']*offset,update_b=b))
    metrics={}
    for arm in ('identity','static','recent'):
        values=[p['static']['value'] if arm=='static' else p[arm] for p in predictions]
        errors=[v-e['clean'] for v,e in zip(values,events)]
        changes=[abs(v-e['observed']) for v,e in zip(values,events)]
        check(bool(errors),'Nonempty metric population')
        metrics[arm]=dict(count=len(errors),mse=math.fsum(e*e for e in errors)/len(errors),
                          mae=math.fsum(abs(e) for e in errors)/len(errors),max_absolute_change=max(changes),
                          fraction_moved_gt_1ms=sum(e>.001 for e in changes)/len(changes))
    return dict(updates=updates,predictions=predictions,metrics=metrics)

def group_serialization(groups):
    out={'joint':{},'pitch':{}}
    for key,g in groups.items():out['joint' if len(key)==2 else 'pitch'][':'.join(map(str,key))]=g
    return out

def expected_alias(train,initial_h):
    times=[e['observed'] for e in train]
    real=math.fsum(math.cos(2*math.pi*t/initial_h) for t in times)
    imag=math.fsum(math.sin(2*math.pi*t/initial_h) for t in times)
    phase=initial_h*math.atan2(imag,real)/(2*math.pi)
    first=[math.floor((t-phase)/initial_h+.5) for t in times]
    a,h=B.ols(first,times)
    check(math.isfinite(a) and math.isfinite(h) and h>0,'Alias first OLS')
    labels=[math.floor((t-a)/h+.5) for t in times]
    a,h=B.ols(labels,times)
    check(math.isfinite(a) and math.isfinite(h) and .075<=h<=.300,'Alias final OLS')
    groups=B.group_stats(train,labels,a,h)
    return dict(A=a,H=h,training_slots=labels,groups=group_serialization(groups)),(a,h,groups)

def gain(base,candidate):return (base-candidate)/base if base>0 else None

def audit_case(case,events,member,seed):
    check(case['status']=='PASS' and case['seed']==seed,'Case status/seed')
    noisy=B.corrupt(events,member,seed)
    train=[e for e in noisy if 0<=e['observed']<16]
    test=[e for e in noisy if 16<=e['observed']<32]
    clean=sorted((dict(e,observed=e['clean']) for e in events if 16<=e['clean']<32),
                 key=lambda e:(e['observed'],e['source_index']))
    check(len(train)>=32 and len(test)>=32 and bool(clean),'Case populations')
    check(case['training_events']==train and case['test_events']==test and case['clean_events']==clean,'Exact input populations')
    model=B.audit_model(case['model'],'inferred',train)
    main={name:expected_population(model,train,ev) for name,ev in [('noisy',test),('clean',clean)]}
    same(case['populations'],main,'main')
    check(len(case['aliases'])==2,'Two alias records')
    primary=case['model'];core={k:primary[k] for k in ('A','H','training_slots','groups')}
    seen={primary['H']};branches=[main]
    for saved,(name,h) in zip(case['aliases'],[('half',primary['H']/2),('double',primary['H']*2)]):
        check(saved['name']==name and saved['initial_h']==h,'Exact alias initial period')
        if not .075<=h<=.300:
            same(saved,dict(name=name,initial_h=h,status='OUT_OF_RANGE'),'alias');continue
        if h in seen:
            same(saved,dict(name=name,initial_h=h,status='DUPLICATE_INITIAL'),'alias');continue
        seen.add(h)
        try:serial,alt=expected_alias(train,h)
        except ValueError:
            check(saved['status']=='STOP' and isinstance(saved.get('reason'),str),'Alias independently STOP');continue
        check(saved['status']=='PASS','Alias PASS')
        same(saved['model'],serial,'alias/model')
        check(saved['equal_final_H']==(saved['model']['H']==primary['H']),'Exact H equality flag')
        check(saved['equal_core']==(saved['model']==core),'Exact model equality flag')
        pops={n:expected_population(alt,train,ev) for n,ev in [('noisy',test),('clean',clean)]}
        same(saved['populations'],pops,'alias/populations');branches.append(pops)
    ranges={}
    for name in ('noisy','clean'):
        ranges[name]=[[min(b[name]['predictions'][i]['recent'] for b in branches),
                       max(b[name]['predictions'][i]['recent'] for b in branches)]
                      for i in range(len(main[name]['predictions']))]
    same(case['ranges'],ranges,'ranges')
    m=main['noisy']['metrics']
    gains=dict(recent_vs_static=gain(m['static']['mse'],m['recent']['mse']),
               static_vs_identity=gain(m['identity']['mse'],m['static']['mse']),
               recent_vs_identity=gain(m['identity']['mse'],m['recent']['mse']))
    same(case['improvements'],gains,'improvements')
    counts=Counter(e['source_index'] for e in train+clean)
    ref={e['source_index'] for e in events if 0<=e['clean']<32}
    boundary=dict(duplicated_source_indices=sorted(i for i,n in counts.items() if n>1),
                  omitted_pristine_source_indices=sorted(ref-set(counts)),extra_source_indices=sorted(set(counts)-ref))
    same(case['clean_stream_boundary'],boundary,'boundary')
    return gains,dict(training=len(train),noisy=len(test),clean=len(clean),duplicate_ids=len(boundary['duplicated_source_indices']),
                      omitted_ids=len(boundary['omitted_pristine_source_indices']),extra_ids=len(boundary['extra_source_indices']))

def expected_selection(archive,exclusions):
    raw=archive.read('groove/info.csv');check(sha256(raw).hexdigest()==B.CSV_SHA,'CSV hash')
    rows=list(csv.DictReader(raw.decode('utf-8-sig').splitlines()));out=[]
    for drummer in sorted({r['drummer'] for r in rows}):
        eligible=[]
        for r in rows:
            if r['drummer']!=drummer:continue
            bpm,duration=Fraction(r['bpm']),Fraction(r['duration'])
            if (r['split']=='train' and r['beat_type']=='beat' and r['time_signature']=='4-4'
                and 'eval' not in r['session'].lower() and bpm>0 and duration>=40
                and 'groove/'+r['midi_filename'] not in exclusions):eligible.append(r)
        row=dict(drummer=drummer,eligible_count=len(eligible),status='NO_ELIGIBLE')
        if eligible:
            meta=min(eligible,key=lambda r:r['midi_filename']);member='groove/'+meta['midi_filename'];raw=archive.read(member)
            row.update(status='SELECTED',member=member,metadata=meta,source_sha256=sha256(raw).hexdigest(),bytes=len(raw))
        out.append(row)
    return out

def verify(args):
    check(digest(HERE/'protocol.json')==PROTOCOL_SHA,'Protocol hash')
    check(digest(HERE/'exclusions.json')==EXCLUSIONS_SHA,'Exclusions hash')
    check(digest(args.archive)==B.ARCHIVE_SHA,'Archive hash')
    exclusions=json.loads((HERE/'exclusions.json').read_text())['members']
    selection=json.loads((HERE/'selection.json').read_text());report=json.loads(args.report.read_text())
    pins=dict(protocol=PROTOCOL_SHA,exclusions=EXCLUSIONS_SHA,base=BASE_PRODUCER_SHA,archive=B.ARCHIVE_SHA,csv=B.CSV_SHA)
    check(selection['pins']==report['pins']==pins,'All declared pins')
    check(report['schema']==selection['schema']==1,'Schema')
    check(report['code_sha256']==selection['code_sha256']==digest(HERE/'run.py'),'Producer hash')
    check(report['selection_sha256']==digest(HERE/'selection.json'),'Selection hash')
    check(selection['excluded']==sorted(set(exclusions)),'Exclusions exactly')
    totals=Counter();per_record=[];incomplete=False
    with ZipFile(args.archive) as archive:
        selected=expected_selection(archive,set(exclusions))
        check(selection['records']==selected,'Independent metadata selection')
        check(len(report['records'])==len(selected),'All drummers retained')
        for chosen,record in zip(selected,report['records']):
            if chosen['status']=='NO_ELIGIBLE':
                same(record,chosen,'unselected');incomplete=True;continue
            for k,v in chosen.items():
                if k!='status':same(record[k],v,'record/'+k)
            check(record['status']=='PASS','Selected STOP requires separate failure audit')
            events,metadata=B.midi(archive.read(chosen['member']))
            check(record['source']==metadata,'Independent binary MIDI parse')
            check(len(record['cases'])==2,'Two seeds');gains=[]
            for case,seed in zip(record['cases'],(2026121301,2026121302)):
                g,t=audit_case(case,events,chosen['member'],seed);gains.append(g);totals.update(t);totals['cases']+=1
            totals['recordings']+=1
            means={k:math.fsum(g[k] for g in gains)/2 if all(g[k] is not None for g in gains) else None for k in gains[0]}
            per_record.append(dict(drummer=chosen['drummer'],member=chosen['member'],**means))
    names=('recent_vs_static','static_vs_identity','recent_vs_identity');macro=None
    if per_record and not incomplete and all(r[k] is not None for r in per_record for k in names):
        macro=dict(recordings=len(per_record),per_record=per_record,
                    means={k:math.fsum(r[k] for r in per_record)/len(per_record) for k in names},
                    signs={k:dict(improved=sum(r[k]>0 for r in per_record),worsened=sum(r[k]<0 for r in per_record),
                                  unchanged=sum(r[k]==0 for r in per_record)) for k in names})
    same(report['macro'],macro,'macro')
    return dict(status='PASS',report_sha256=digest(args.report),producer_sha256=digest(HERE/'run.py'),
                selection_sha256=digest(HERE/'selection.json'),verifier_sha256=digest(__file__),old_verifier_sha256=OLD_SHA,
                pins=pins,totals=dict(totals),checks=CHECKS,old_checks=B.COUNTS,macro_recomputed=macro,
                scope='Independent MIDI/selection/jitter/static model/update/alias/prediction/metric audit. Saved primary search candidate checked, not exhaustive winner enumeration. Selected STOP cases require separate audit. Same preparation team; no interval or population certificate.')

def self_test():
    g=dict(count=100,bars=10,mean=0.0,variance=.001,alpha=.25,eligible=True)
    model=(0.0,1.0,{(36,):g})
    train=[(i+.1,36) for i in range(16) for _ in range(2)]
    suffix=[(i+.3,36) for i in range(16,32) for _ in range(2)]
    table=update_table(model,train,suffix)
    same([u['offset'] for u in table],[0.0,.1,.2,.2],'known offsets')
    changed=[(t,p) for t,p in suffix if t<20]+[(20.0,36),(20.0,36),(31.0,36)]
    same(update_table(model,train,changed)[:2],table[:2],'current/future excluded')
    fifteen=[(20.3,36)]*15;sixteen=fifteen+[(20.3,36)]
    same(update_table(model,train,fifteen)[2]['offset'],0.0,'15 fallback')
    same(update_table(model,train,sixteen)[2]['offset'],.2,'16 accepted')
    same(update_table(model,[(t,99) for t,p in train],suffix)[2]['offset'],0.0,'empty calibration')
    fallback=static_prediction(model,20.3,99)
    check(fallback['value']==20.3 and fallback['alpha']==0.0,'identity fallback')
    for bad in (dict(table[0],offset=1.0),dict(table[0],raw_count=999)):
        try:same(bad,table[0],'tamper')
        except ValueError:pass
        else:raise ValueError('Tamper accepted')
    try:same({'recent':1.0},{'recent':0.0},'prediction tamper')
    except ValueError:pass
    else:raise ValueError('Prediction tamper accepted')
    return dict(status='PASS',controls=['known offsets','half-open boundary','15/16 eligibility',
                'empty calibration','identity fallback','offset/count/prediction corruptions'],checks=CHECKS)

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--archive',type=Path)
    parser.add_argument('--base-verifier',type=Path,default=HERE.parent/'observed-correction/independent.py')
    parser.add_argument('--report',type=Path,default=HERE/'results.json')
    parser.add_argument('--output',type=Path,default=HERE/'verification.json')
    parser.add_argument('--self-test',action='store_true')
    args=parser.parse_args();B=load_old(args.base_verifier)
    if args.self_test:print(json.dumps(self_test()))
    else:
        check(args.archive is not None,'--archive required')
        check(not args.output.exists(),'Output already exists')
        result=verify(args);payload=json.dumps(result,indent=2,allow_nan=False)+'\n'
        with args.output.open('x',encoding='utf-8',newline='\n') as f:f.write(payload)
        print(json.dumps(dict(status='PASS',totals=result['totals'],receipt_sha256=digest(args.output))))
