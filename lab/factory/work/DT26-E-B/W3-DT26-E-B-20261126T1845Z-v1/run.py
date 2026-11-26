import hashlib
import itertools
import json
import math
import time
from pathlib import Path

WORDS = [''.join(w) for k in range(3) for w in itertools.product('ABC', repeat=k)]
HORIZONS = (1, 4, 13)

def canonical(obj):
    return json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode('utf-8')

def observe(u, v):
    return ((u+v)%4, (u*v)%4)

def target(n, u, v, word, counts):
    for j, action in enumerate(word, 1):
        counts['action_attempts'] += 1
        if action == 'A':
            counts['inverse_guard_checks'] += 1
            if math.gcd(u, n) != 1:
                return ('failure', j)
            counts['modular_inverse_calls'] += 1
            v = pow(u, -1, n)*v % n
        elif action == 'B':
            u, v = v, u
        elif action == 'C':
            u = (u+v)%n
        else:
            raise ValueError(action)
    return ('success', *observe(u, v))

def summaries(n, u, v):
    o = observe(u,v)
    g, h = math.gcd(u,n), math.gcd(v,n)
    return (o, (o,u%4), (o,g,h), (o,u%4,g,h),
            (o,u%4,g,h,math.gcd((u+v)%n,n)), (u,v))

def assess(rows, candidate, length):
    labels = [r['summaries'][candidate] for r in rows]
    answers = [r['target'][:length] for r in rows]
    occupied = len(set(labels))
    pair_visits = comparisons = 0
    collision = None
    for i in range(len(rows)):
        for j in range(i+1,len(rows)):
            pair_visits += 1
            if labels[i] != labels[j]:
                continue
            comparisons += 1
            if answers[i] != answers[j]:
                k = next(k for k in range(length) if answers[i][k] != answers[j][k])
                a,b = answers[i][k],answers[j][k]
                kind = ('definedness' if a[0]!=b[0] else
                        'first-failure-position' if a[0]=='failure' else 'successful-output')
                collision = {'states':[rows[i]['state'],rows[j]['state']], 'label':labels[i],
                             'word':WORDS[k], 'answers':[a,b], 'kind':kind}
                break
        if collision is not None:
            break
    certificate = None
    if collision is None:
        table = dict(zip(labels, answers))
        certificate = {'same_label_pairs_checked':comparisons,
                       'induced_table_sha256':hashlib.sha256(canonical(sorted(table.items()))).hexdigest()}
    return {'candidate':f'S{candidate}', 'occupied':occupied,
            'index_bits':(occupied-1).bit_length(), 'pass':collision is None,
            'witness':collision, 'certificate':certificate,
            'pair_visits':pair_visits,'answer_comparisons':comparisons}

def run():
    start = time.perf_counter()
    result = {'words':WORDS,'horizon_lengths':HORIZONS,'instances':[]}
    all_rows = {}
    for n in (12,20):
        counts = dict(action_attempts=0,inverse_guard_checks=0,modular_inverse_calls=0)
        rows = [{'state':(u,v),'summaries':summaries(n,u,v),
                 'target':tuple(target(n,u,v,w,counts) for w in WORDS)}
                for u in range(n) for v in range(n)]
        all_rows[n] = rows
        ds = sum(n%d==0 for d in range(1,n+1)); db=(ds-1).bit_length(); rb=(n-1).bit_length()
        horizons = [{'length':k,'candidates':[assess(rows,c,k) for c in range(6)]} for k in HORIZONS]
        for h in horizons:
            h['passing_rank']=[r['candidate'] for r in sorted(h['candidates'],key=lambda r:(r['occupied'],r['candidate'])) if r['pass']]
        result['instances'].append({'n':n,'state_count':len(rows),'nominal_bits':[4,6,4+2*db,6+2*db,6+3*db,2*rb],
             'target_rows_sha256':hashlib.sha256(canonical([(r['state'],r['target']) for r in rows])).hexdigest(),
             'row_count_sha256':hashlib.sha256(canonical(rows)).hexdigest(), 'counts':counts,'horizons':horizons})
    execution_seconds = time.perf_counter()-start
    start = time.perf_counter()
    assert len(WORDS)==13 and WORDS == ['', 'A','B','C','AA','AB','AC','BA','BB','BC','CA','CB','CC']
    for instance in result['instances']:
        n=instance['n']; rows=all_rows[n]
        assert len(rows)==n*n and len({r['state'] for r in rows})==n*n
        probes=eligible=0
        for r in rows:
            u,v=r['state']; assert len(r['target'])==13
            if math.gcd(u,n)==1:
                eligible+=1
                inverses=[z for z in range(n) if (u*z)%n==1]; probes+=n
                assert inverses==[pow(u,-1,n)]
            for w,a in zip(WORDS,r['target']):
                if a[0]=='success':
                    assert len(a)==3 and all(0<=z<4 for z in a[1:])
                else:
                    assert a[0]=='failure' and len(a)==2 and 1<=a[1]<=len(w)
        assert all(c['pass'] for c in instance['horizons'][0]['candidates'])
        assert all(h['candidates'][5]['pass'] for h in instance['horizons'])
        # Independently check passing certificates' exhaustive same-label counts by binomial group sizes;
        # direct witness validation including all earlier pairs is already the primary algorithm.
        from collections import Counter
        for h in instance['horizons']:
            for i,c in enumerate(h['candidates']):
                groups=Counter(r['summaries'][i] for r in rows)
                assert c['occupied']==len(groups)
                if c['pass']:
                    assert c['pair_visits']==len(rows)*(len(rows)-1)//2
                    assert c['answer_comparisons']==sum(k*(k-1)//2 for k in groups.values())
        instance['controls']={'full_state_all_horizons':True,'empty_word_all_candidates':True,
                              'eligible_states_inverse_checked':eligible,'inverse_residue_probes':probes,
                              'domain_word_tag_checks':True,'passing_pair_count_check':True}
    validation_seconds=time.perf_counter()-start
    return result, all_rows, execution_seconds, validation_seconds

if __name__=='__main__':
    from datetime import datetime
    adaptation_seconds=time.time()-datetime.fromisoformat('2026-11-26T18:46:07.791+00:00').timestamp()
    result,rows,exe,val=run()
    ledger={'discovery_seconds':None,'retrieval_seconds':None,'adaptation_elapsed_wall_seconds':adaptation_seconds,
            'execution_local_seconds':exe,'validation_local_seconds':val,
            'command':'python3 run.py','timing_note':'adaptation elapsed includes drafting and tool latency; not comparable pure compute. No full known total.'}
    Path('SUMMARY.json').write_bytes(canonical(result)+b'\n')
    Path('ROWS.json').write_bytes(canonical(rows)+b'\n')
    Path('COSTS.json').write_bytes(canonical(ledger)+b'\n')
    print(json.dumps({'summary':result,'costs':ledger},separators=(',',':')))
