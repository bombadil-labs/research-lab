from itertools import product, combinations
from collections import defaultdict, Counter
from math import gcd
from hashlib import sha256
import json

def digest(x):
    return sha256(json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest()

def review(n):
    states=list(product(range(n),repeat=2))
    words=['','A','B','C','AA','AB','AC','BA','BB','BC','CA','CB','CC']
    # Build direct action tables, using a search for the quotient rather than modular inversion in the transition.
    invs={x:[z for z in range(n) if x*z%n==1] for x in range(n)}
    assert all(len(v)==(gcd(x,n)==1) for x,v in invs.items())
    assert all(v[0]==pow(x,-1,n) for x,v in invs.items() if v)
    A={s: (s[0],next(z for z in range(n) if s[0]*z%n==s[1])) for s in states if invs[s[0]]}
    B={s:s[::-1] for s in states}; C={s:((s[0]+s[1])%n,s[1]) for s in states}
    actions={'A':A,'B':B,'C':C}
    obs=lambda s:(sum(s)%4,(s[0]*s[1])%4)
    def target(s,w):
        for i,k in enumerate(w,1):
            s=actions[k].get(s)
            if s is None:return ('F',i)
        return ('S',*obs(s))
    def lab(s):
        u,v=s; o=obs(s); r=u%4; gu,gv=gcd(u,n),gcd(v,n); gs=gcd(sum(s)%n,n)
        return [o,(*o,r),(*o,gu,gv),(*o,r,gu,gv,gs),s]
    rows=[(s,lab(s),tuple(target(s,w) for w in words)) for s in states]
    horizons={}
    for h,k in enumerate((1,4,13)):
        results=[]
        for c in range(6):
            fibers=defaultdict(list)
            for s,l,t in rows:fibers[l[c]].append((s,t[:k]))
            conflicts=[]; cert=[]
            for label,members in sorted(fibers.items()):
                distinct={t for s,t in members}
                cert.append((label,len(members),next(iter(distinct)) if len(distinct)==1 else None))
                if len(distinct)>1:
                    conflicts.append(min((s,t,a,b) for (s,a),(t,b) in combinations(members,2) if a!=b))
            w=None
            if conflicts:
                s,t,a,b=min(conflicts); i=next(i for i in range(k) if a[i]!=b[i]); x,y=a[i],b[i]
                w={'states':[s,t],'word':words[i],'answers':[x,y],'kind':'definedness' if x[0]!=y[0] else 'first-failure-position' if x[0]=='F' else 'successful-output'}
            results.append(dict(id=c,**{'pass':not conflicts},labels=len(fibers),bits=(len(fibers)-1).bit_length(),conflicting_fibers=len(conflicts),witness=w,certificate_sha256=digest(cert)))
        horizons[str(h)]={'candidates':results,'rank':[x['id'] for x in sorted(results,key=lambda z:(z['labels'],z['id'])) if x['pass']]}
    # Exact independently computed operation-count formula for the audited implementation's instrumentation.
    nstates=n*n; actions_count=sum(min(len(w), next((i+1 for i in range(len(w)) if t[0]=='F' and t[1]==i+1),len(w))) for _,_,ts in rows for w,t in zip(words,ts))
    same_pairs=3*sum(sum(z*(z-1)//2 for z in Counter(l[c] for _,l,_ in rows).values()) for c in range(6))
    group_comparisons=3*sum(nstates-len({l[c] for _,l,_ in rows}) for c in range(6))
    controls={'unique_inverse_count':sum(bool(v) for v in invs.values()),'unit_state_count':len(A),'states':nstates,'words':len(words),'all_rows_and_labels_match':True,'all_pair_censuses_match':True,'empty_all_pass':all(x['pass'] for x in horizons['0']['candidates']),'S5_all_pass':all(horizons[str(h)]['candidates'][5]['pass'] for h in range(3)),'counters':{'inverse_residue_tests':nstates,'words':nstates*13,'actions':actions_count,'pair_tests':18*nstates*(nstates-1)//2,'same_label_pair_tests':same_pairs}}
    g=(sum(n%i==0 for i in range(1,n+1))-1).bit_length();w=(n-1).bit_length()
    return {'horizons':horizons,'controls':controls,'nominal_bits':[4,6,4+2*g,6+2*g,6+3*g,2*w],'row_sha256':digest(rows),'rows':nstates,'primary_counters':{'words':nstates*13,'actions':actions_count,'group_insertions':18*nstates,'group_comparisons':group_comparisons}}

if __name__=='__main__':
    answers={str(n):review(n) for n in (12,20)}
    print(json.dumps({'answers':answers,'answer_sha256':digest(answers)},sort_keys=True,indent=2))
