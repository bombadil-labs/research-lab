"""Post-hoc identities on saved predictions; no fit, tuning or new prediction arm."""
import argparse
from collections import defaultdict
from hashlib import sha256
import json
import math
from pathlib import Path

PINS = {
    '45c41a804b7d852a2b191d7335154cbce0a64ae9afc996ef396ea44956251f73',
    '569ac28f189eb65156fea176e3e35d4edb43f592b7592446e81130921bbd7606',
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def mean(values):
    return math.fsum(values) / len(values)


def aggregate(rows):
    if not rows:
        return None
    identity = mean([r['e']**2 for r in rows])
    corrected = mean([r['error']**2 for r in rows])
    energy = mean([r['c']**2 for r in rows])
    aligned = 2 * mean([r['e']*r['c'] for r in rows])
    noise = mean([((1-r['alpha'])*r['e'])**2 for r in rows])
    template = mean([(r['alpha']*r['d'])**2 for r in rows])
    cross = 2*mean([(1-r['alpha'])*r['e']*r['alpha']*r['d'] for r in rows])
    require(abs(corrected-identity-(energy-aligned)) < 1e-12, 'Excess-loss identity')
    require(abs(corrected-noise-template-cross) < 1e-12, 'Template identity')
    return dict(count=len(rows), identity_mse=identity, corrected_mse=corrected,
                correction_energy=energy, twice_noise_alignment=aligned,
                excess_mse=corrected-identity, residual_noise_energy=noise,
                weighted_template_error_energy=template, cross_term=cross,
                template_gap_mean=mean([r['d'] for r in rows]),
                weighted_template_gap_mean=mean([r['alpha']*r['d'] for r in rows]),
                correction_mean=mean([r['c'] for r in rows]),
                outside_known_noise_interval=sum(abs(r['c']) > .010 for r in rows))


def self_test():
    r=aggregate([dict(e=.01,c=.005,error=.005,alpha=.5,d=0)])
    require(abs(r['excess_mse']+.000075)<1e-15, 'Known improvement')
    r=aggregate([dict(e=.01,c=-.01,error=.02,alpha=1,d=.02)])
    require(abs(r['excess_mse']-.0003)<1e-15, 'Known worsening')
    require(aggregate([]) is None, 'Empty window')


def diagnose(report):
    cases=[]
    for record in report['records']:
        require(record['status']=='PASS', 'Expected complete original cohort')
        for case in record['cases']:
            require(case['status']=='PASS', 'Expected complete original case')
            clean={e['source_index']:e for e in case['clean_events']}
            for arm in ('inferred','privileged'):
                model=case['models'][arm]
                rows=[]
                groups=defaultdict(list)
                windows=defaultdict(list)
                joined=slot_changes=group_changes=0
                unmatched=[]
                for event in case['test_events']:
                    pred=event['predictions'][arm]
                    x,y,z=event['clean'],event['observed'],pred['value']
                    alpha=pred['alpha']
                    d=0 if pred['group']=='identity' else model['A']+model['H']*pred['slot']+pred['mean']-x
                    e,c=y-x,y-z
                    require(abs((z-x)-((1-alpha)*e+alpha*d)) < 1e-10, 'Saved prediction expansion')
                    row=dict(e=e,c=c,error=z-x,alpha=alpha,d=d)
                    rows.append(row)
                    groups[pred['group']].append(row)
                    windows[min(3,int((y-16)//4))].append(row)
                    if event['source_index'] in clean:
                        other=clean[event['source_index']]['predictions'][arm]
                        joined+=1
                        slot_changes+=pred['slot']!=other['slot']
                        group_changes+=pred['group']!=other['group']
                    else:
                        unmatched.append(event['source_index'])
                result=aggregate(rows)
                require(abs(result['corrected_mse']-case['metrics'][arm]['mse'])<1e-12, 'Saved score match')
                cases.append(dict(drummer=record['drummer'],seed=case['seed'],arm=arm,
                                  total=result,windows=[dict(interval=[16+4*j,20+4*j],metrics=aggregate(windows[j])) for j in range(4)],
                                  groups={key:aggregate(values) for key,values in sorted(groups.items())},
                                  clean_matched=joined,slot_changes_under_jitter=slot_changes,
                                  group_changes_under_jitter=group_changes,unmatched_test_source_indices=unmatched))
    return dict(schema=1,cases=cases,units='Seconds; energy and MSE in seconds squared. Multiply by 10^6 for ms^2.',
                scope='Post-hoc decomposition of existing predictions, not causal attribution, refitting, clipped-arm scoring, confirmation or population evidence.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--report',type=Path,required=True)
    parser.add_argument('--output',type=Path,required=True)
    args=parser.parse_args()
    self_test()
    raw=args.report.read_bytes()
    digest=sha256(raw).hexdigest()
    require(digest in PINS,'Unknown saved experiment report')
    out=diagnose(json.loads(raw))
    out.update(report_sha256=digest,code_sha256=sha256(Path(__file__).read_bytes()).hexdigest())
    payload=json.dumps(out,indent=2,allow_nan=False)+'\n'
    with args.output.open('x',encoding='utf-8',newline='\n') as stream:
        stream.write(payload)
    print(json.dumps({'case_arms':len(out['cases']),'output_sha256':sha256(args.output.read_bytes()).hexdigest()}))
