import itertools as it, math, json, hashlib, time
from collections import defaultdict, Counter

def canonical(x): return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def sha(x): return hashlib.sha256(canonical(x)).hexdigest()
WORDS=['']+[''.join(w) for k in (1,2) for w in it.product('ABC',repeat=k)]
def labels(u,v,n):
    o=((u+v)%4,(u*v)%4); a=u%4; b=math.gcd(u,n); c=math.gcd(v,n); d=math.gcd((u+v)%n,n)
    return [o,o+(a,),o+(b,c),o+(a,b,c),o+(a,b,c,d),(u,v)]
def primary(n):
    states=list(it.product(range(n),repeat=2)); ctr=Counter(); rows=[]
    for u,v in states:
        answers=[]
        for w in WORDS:
            ctr['words']+=1; x,y=u,v
            for i,a in enumerate(w,1):
                ctr['actions']+=1
                if a=='A':
                    if math.gcd(x,n)!=1: answers.append(('F',i)); break
                    x,y=x,(pow(x,-1,n)*y)%n
                elif a=='B': x,y=y,x
                else: x=(x+y)%n
            else: answers.append(('S',(x+y)%4,x*y%4))
        rows.append(((u,v),labels(u,v,n),tuple(answers)))
    result={}
    for h,k in enumerate((1,4,13)):
        out=[]
        for c in range(6):
            groups=defaultdict(list)
            for s,l,a in rows: groups[l[c]].append((s,a[:k])); ctr['group_insertions']+=1
            bad=[]; cert=[]
            for label,g in sorted(groups.items()):
                first,ans=g[0]; other=None
                for s,a in g[1:]:
                    ctr['group_comparisons']+=1
                    if a!=ans and other is None: other=(s,a)
                if other: bad.append((first,other[0],ans,other[1]))
                cert.append((label,len(g),ans if other is None else None))
            witness=None
            if bad:
                s,t,a,b=min(bad,key=lambda z:z[:2]); i=next(i for i in range(k) if a[i]!=b[i]); z,q=a[i],b[i]
                witness={'states':[s,t],'word':WORDS[i],'answers':[z,q],'kind':'definedness' if z[0]!=q[0] else 'first-failure-position' if z[0]=='F' else 'successful-output'}
            out.append({'id':c,'pass':not bad,'labels':len(groups),'bits':(len(groups)-1).bit_length(),'conflicting_fibers':len(bad),'witness':witness,'certificate_sha256':sha(cert)})
        result[str(h)]={'candidates':out,'rank':[z['id'] for z in sorted((z for z in out if z['pass']),key=lambda z:(z['labels'],z['id']))]}
    return result,rows,dict(ctr)

def validation(n, result,rows):
    # Independent step table by direct enumeration, candidate labels recomputed separately.
    ctr=Counter(); states=[(i,j) for i in range(n) for j in range(n)]; inv={}
    for i in range(n):
        matches=[]
        for j in range(n):
            ctr['inverse_residue_tests']+=1
            if i*j%n==1: matches.append(j)
        assert len(matches)==(1 if math.gcd(i,n)==1 else 0)
        if matches:
            inv[i]=matches[0]; assert inv[i]==pow(i,-1,n)
    table={}; summary={}
    for u,v in states:
        ans=[]
        for word in WORDS:
            p=(u,v); tag=None; ctr['words']+=1
            for i,a in enumerate(word):
                ctr['actions']+=1; x,y=p
                if a=='A' and x not in inv: tag=('F',i+1); break
                p={'A':lambda:(x,inv[x]*y%n),'B':lambda:(y,x),'C':lambda:((x+y)%n,y)}[a]()
            if tag is None: tag=('S',sum(p)%4,(p[0]*p[1])%4)
            ans.append(tag)
        table[(u,v)]=tuple(ans)
        o=(sum((u,v))%4,u*v%4); g=lambda x:max(d for d in range(1,n+1) if n%d==0 and x%d==0)
        summary[(u,v)]=[o,(*o,u%4),(*o,g(u),g(v)),(*o,u%4,g(u),g(v)),(*o,u%4,g(u),g(v),g((u+v)%n)),(u,v)]
    assert len(rows)==n*n and all(a==table[s] and l==summary[s] for s,l,a in rows)
    for h,k in enumerate((1,4,13)):
        for c in range(6):
            found=None; bad=set(); labels_seen={summary[s][c] for s in states}
            for i,s in enumerate(states):
                for t in states[i+1:]:
                    ctr['pair_tests']+=1
                    if summary[s][c]!=summary[t][c]: continue
                    ctr['same_label_pair_tests']+=1
                    a,b=table[s][:k],table[t][:k]
                    if a!=b:
                        bad.add(summary[s][c])
                        if found is None:
                            j=next(j for j in range(k) if a[j]!=b[j]); z,q=a[j],b[j]
                            found={'states':[s,t],'word':WORDS[j],'answers':[z,q],'kind':'definedness' if z[0]!=q[0] else 'first-failure-position' if z[0]=='F' else 'successful-output'}
            r=result[str(h)]['candidates'][c]
            assert (not bad)==r['pass'] and len(bad)==r['conflicting_fibers'] and len(labels_seen)==r['labels'] and found==r['witness']
    assert all(z['pass'] for z in result['0']['candidates']) and all(result[str(h)]['candidates'][5]['pass'] for h in range(3))
    return {'unique_inverse_count':len(inv),'unit_state_count':len(inv)*n,'states':len(states),'words':len(WORDS),'all_rows_and_labels_match':True,'all_pair_censuses_match':True,'empty_all_pass':True,'S5_all_pass':True,'counters':dict(ctr)}

def main():
    out={}; ledger={}
    for n in (12,20):
        t=time.perf_counter(); result,rows,counters=primary(n); exec_s=time.perf_counter()-t
        t=time.perf_counter(); controls=validation(n,result,rows); val_s=time.perf_counter()-t
        g=(len([i for i in range(1,n+1) if n%i==0])-1).bit_length(); w=(n-1).bit_length()
        out[str(n)]={'horizons':result,'controls':controls,'nominal_bits':[4,6,4+2*g,6+2*g,6+3*g,2*w],'row_sha256':sha(rows),'rows':len(rows),'primary_counters':counters}
        ledger[str(n)]={'execution_seconds':exec_s,'validation_seconds':val_s}
    print(json.dumps({'words':WORDS,'answers':out,'answer_sha256':sha(out),'ledger':ledger},sort_keys=True,indent=2))
if __name__=='__main__': main()
