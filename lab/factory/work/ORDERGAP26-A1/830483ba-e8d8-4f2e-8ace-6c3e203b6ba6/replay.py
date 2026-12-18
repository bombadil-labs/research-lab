import numpy as np, itertools as it
from collections import defaultdict
def tuples(w,k):
    for j in range(1,k+1):
        for g in it.product(range(w),repeat=j):
            if j+sum(g)>=w and g==min(g[i:]+g[:i] for i in range(j)): yield g
def positions(g):return tuple(it.accumulate((0,)+tuple(x+1 for x in g[:-1])))
def certificate(w,f,k):
    d=1<<(w-1); m=np.zeros((2,d,d),dtype=np.int64)
    for a in range(d):
        for b in range(2):
            e=a+(b<<(w-1));m[(f>>e)&1,a,e>>1]+=1
    p=m.sum(axis=0);pw=[np.eye(d,dtype=np.int64)]
    for _ in range(w):pw.append(pw[-1]@p)
    assert np.all(pw[w-1]==1) and np.all(pw[w]==2)
    out={}
    for g in tuples(w,k):
        vec=[]
        for bs in it.product(range(2),repeat=len(g)):
            a=m[bs[0]]@pw[g[0]]
            for b,h in zip(bs[1:],g[1:]):a=a@m[b]@pw[h]
            vec.append(int(np.trace(a)))
        assert sum(vec)==2**(len(g)+sum(g))
        out[g]=vec
    return out
def direct(w,f,n,s):
    x=np.arange(1<<n,dtype=np.int64); v=np.zeros_like(x)
    for i in s:
        a=sum(((x>>((i+b)%n))&1)<<b for b in range(w));v=(v<<1)|((f>>a)&1)
    return np.bincount(v,minlength=1<<len(s)).tolist()
def clipped(sig,g,w):
    c=tuple(min(x,w-1) for x in g);j=len(g);i=min(range(j),key=lambda i:c[i:]+c[:i]);v=sig[c[i:]+c[:i]]
    return [v[sum(b<<(j-1-k) for k,b in enumerate(bs[i:]+bs[:i]))]*(1<<(sum(g)-sum(c))) for bs in it.product(range(2),repeat=j)]
S={}
for f in [765,1995,27030,38505,0,43690]:
    sig=certificate(4,f,3);S[f]=sig;count=0
    for n in range(4,13):
        for j in range(1,4):
            for tail in it.combinations(range(1,n),j-1):
                s=(0,)+tail;g=tuple(b-a-1 for a,b in zip(s,s[1:]+(n,)))
                assert direct(4,f,n,s)==clipped(sig,g,4);count+=1
    print('oracle',f,count)
assert all(S[765][g]==S[1995][g] for g in S[765] if len(g)<=2)
assert all(S[27030][g]==S[38505][g] for g in S[27030] if len(g)<=2)
print('triple',next((g,v,S[1995][g]) for g,v in S[765].items() if len(g)==3 and v!=S[1995][g]))
print('aliases',[(f,direct(4,f,3,(0,)),direct(4,f,6,(0,3))) for f in (765,1995)])
def essential(h,m,i):return any(((h>>x)^(h>>(x^(1<<i))))&1 for x in range(1<<m))
def perm(h,m,i):return all(((h>>x)^(h>>(x^(1<<i))))&1 for x in range(1<<m))
def walsh(h,m):return [sum((-1)**(((h>>x)&1)^((u&x).bit_count()&1)) for x in range(1<<m)) for u in range(1<<m)]
def rot(a,p,n):return ((a<<p)|(a>>(n-p)))&((1<<n)-1) if p else a
for w in range(5,9):
    gs=list(tuples(w,3));unique={};raw=skips=terms=0
    for C in [(0,w-1)]+[(0,c,w-1) for c in range(1,w-1)]:
        m=len(C);q=1<<m;core=sum(1<<c for c in C);A=((1<<w)-1)^core
        hs=[h for h in range(1<<q) if all(essential(h,m,i) for i in range(m))]
        co=np.array([walsh(h,m) for h in hs],dtype=np.int64)
        cm=[sum(1<<C[i] for i in range(m) if u>>i&1) for u in range(q)]
        sig=np.zeros((len(hs),len(gs)),dtype=np.int64)
        for z,g in enumerate(gs):
            j=len(g);n=j+sum(g);ps=positions(g);target=union=0
            for p in ps:target^=rot(A,p,n);union|=rot(core,p,n)
            if target&~union:skips+=1;continue
            shifted=[[rot(c,p,n) for c in cm] for p in ps];last={v:i for i,v in enumerate(shifted[-1])}
            for pre in it.product(range(q),repeat=j-1):
                t=target
                for row,u in zip(shifted,pre):t^=row[u]
                if t not in last:continue
                pr=np.ones(len(hs),dtype=np.int64)
                for u in pre+(last[t],):pr*=co[:,u]
                sig[:,z]+=pr*(1<<((3-m)*j));terms+=1
        for i,h in enumerate(hs):
            full=perm(h,m,0) or perm(h,m,m-1)
            f=sum((((x&A).bit_count()&1)^((h>>sum(((x>>c)&1)<<i for i,c in enumerate(C)))&1))<<x for x in range(1<<w))
            s=tuple(int(v) for v in sig[i]);raw+=1
            if f in unique:assert unique[f]==(s,full)
            unique[f]=(s,full)
    def classes(k):
        c=defaultdict(list)
        for f,(s,full) in unique.items():c[tuple(v for v,g in zip(s,gs) if len(g)<=k)].append(full)
        cross=[v for v in c.values() if any(v) and not all(v)]
        return len(c),len(cross),sum(v.count(False) for v in cross)
    print('grammar',w,raw,len(unique),sum(v[1] for v in unique.values()),classes(2),classes(3),len(gs),skips,terms)
