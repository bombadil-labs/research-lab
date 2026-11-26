from itertools import product, combinations
from collections import defaultdict
from math import gcd, comb
import hashlib, json

def canonical(x):
    return json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode()
def digest(x): return hashlib.sha256(canonical(x)).hexdigest()
words=['','A','B','C','AA','AB','AC','BA','BB','BC','CA','CB','CC']
result={'words':words,'horizon_lengths':[1,4,13],'instances':[]}; allrows={}
for n in (12,20):
    states=list(product(range(n),repeat=2)); m=len(states)
    inverses={u: [z for z in range(n) if u*z%n==1] for u in range(n)}
    assert all(len(v)==(gcd(u,n)==1) for u,v in inverses.items())
    assert all(v==[pow(u,-1,n)] for u,v in inverses.items() if v)
    actions={'A':{(u,v):(u,next(z for z in range(n) if u*z%n==v)) for u,v in states if inverses[u]},'B':{(u,v):(v,u) for u,v in states},'C':{(u,v):((u+v)%n,v) for u,v in states}}
    obs=lambda s: (sum(s)%4,s[0]*s[1]%4)
    def labels(s):
        u,v=s; o=obs(s); g,h=gcd(u,n),gcd(v,n); r=u%4
        return (o,(o,r),(o,g,h),(o,r,g,h),(o,r,g,h,gcd((u+v)%n,n)),s)
    def answer(s,w):
        for i,a in enumerate(w,1):
            s=actions[a].get(s)
            if s is None:return ('failure',i)
        return ('success',*obs(s))
    rows=[dict(state=s,summaries=labels(s),target=tuple(answer(s,w) for w in words)) for s in states]; allrows[n]=rows
    counts=dict(action_attempts=0,inverse_guard_checks=0,modular_inverse_calls=0)
    for row in rows:
        for w,t in zip(words,row['target']):
            fail=t[0]=='failure'; k=t[1] if fail else len(w)
            counts['action_attempts']+=k; counts['inverse_guard_checks']+=w[:k].count('A');counts['modular_inverse_calls']+=w[:k].count('A')-int(fail)
    horizons=[]
    for k in (1,4,13):
        candidates=[]
        for c in range(6):
            fibers=defaultdict(list)
            for i,row in enumerate(rows):fibers[row['summaries'][c]].append((i,row['target'][:k]))
            pairs=sorted((i,j) for members in fibers.values() for (i,a),(j,b) in combinations(members,2))
            conflict=next(((i,j) for i,j in pairs if rows[i]['target'][:k]!=rows[j]['target'][:k]),None)
            witness=certificate=None
            if conflict is None:
                pair_visits=comb(m,2); comparisons=len(pairs)
                certificate={'same_label_pairs_checked':comparisons,'induced_table_sha256':digest(sorted((label,members[0][1]) for label,members in fibers.items()))}
            else:
                i,j=conflict; a,b=rows[i]['target'],rows[j]['target']; q=next(q for q in range(k) if a[q]!=b[q]); x,y=a[q],b[q]
                pair_visits=i*(2*m-i-1)//2+j-i; comparisons=pairs.index(conflict)+1
                witness={'states':[states[i],states[j]],'label':rows[i]['summaries'][c],'word':words[q],'answers':[x,y],'kind':'definedness' if x[0]!=y[0] else 'first-failure-position' if x[0]=='failure' else 'successful-output'}
            candidates.append({'candidate':f'S{c}','occupied':len(fibers),'index_bits':(len(fibers)-1).bit_length(),'pass':conflict is None,'witness':witness,'certificate':certificate,'pair_visits':pair_visits,'answer_comparisons':comparisons})
        horizons.append({'length':k,'candidates':candidates,'passing_rank':[x['candidate'] for x in sorted(candidates,key=lambda x:(x['occupied'],x['candidate'])) if x['pass']]})
    assert m==n*n and len(set(states))==m and len(words)==13
    assert all(x['pass'] for x in horizons[0]['candidates']) and all(h['candidates'][5]['pass'] for h in horizons)
    assert all(len(row['target'])==13 and all((len(t)==3 and all(0<=z<4 for z in t[1:])) if t[0]=='success' else (len(t)==2 and 1<=t[1]<=len(w)) for w,t in zip(words,row['target'])) for row in rows)
    d=(sum(n%i==0 for i in range(1,n+1))-1).bit_length();r=(n-1).bit_length()
    result['instances'].append({'n':n,'state_count':m,'nominal_bits':[4,6,4+2*d,6+2*d,6+3*d,2*r],'target_rows_sha256':digest([(row['state'],row['target']) for row in rows]),'row_count_sha256':digest(rows),'counts':counts,'horizons':horizons,'controls':{'full_state_all_horizons':True,'empty_word_all_candidates':True,'eligible_states_inverse_checked':len(actions['A']),'inverse_residue_probes':len(actions['A'])*n,'domain_word_tag_checks':True,'passing_pair_count_check':True}})
for name,data,expected in [('SUMMARY',result,'c5e3fe5981c5097b8153644e95f50788176a5ea4cf05906be2cf68743f3c6f09'),('ROWS',allrows,'213b0f139b0c6dfb89e07ddf137b0955aea8325ccbaaa0120d2f9e771470f76d')]:
    h=hashlib.sha256(canonical(data)+b'\n').hexdigest(); print(name,h, 'MATCH' if h==expected else 'MISMATCH');assert h==expected
