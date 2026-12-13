from fractions import Fraction as F
from itertools import combinations, permutations
from math import gcd, prod
from random import Random
import json

checks=0
def check(x):
    global checks
    assert x
    checks+=1

def det(A):
    n=len(A)
    return sum((-1)**sum(p[i]>p[j] for i in range(n) for j in range(i+1,n))*prod(A[i][p[i]] for i in range(n)) for p in permutations(range(n)))

def rank(cols):
    A=[list(map(F,row)) for row in zip(*cols)]
    r=0
    for j in range(len(cols)):
        pivot=next((i for i in range(r,len(A)) if A[i][j]),None)
        if pivot is None: continue
        A[r],A[pivot]=A[pivot],A[r]
        for i in range(r+1,len(A)):
            q=A[i][j]/A[r][j]
            A[i]=[a-q*b for a,b in zip(A[i],A[r])]
        r+=1
        if r==len(A): break
    return r

def vp(x,p):
    assert x>0
    k=0
    while x%p==0: x//=p; k+=1
    return k

def measure(cols, weights=None):
    d=len(cols[0]); n=len(cols); weights=weights or [F(1)]*n
    norms=[sum(x*x for x in v) for v in cols]
    assert all(norms) and all(w>0 for w in weights)
    M=[[sum((F(w*v[i]*v[j],q) for v,q,w in zip(cols,norms,weights)),F(0)) for j in range(d)] for i in range(d)]
    Q=[[sum(v[i]*v[j] for v in cols) for j in range(d)] for i in range(d)]
    tr=sum(M[i][i] for i in range(d)); a=tr/d
    t2=sum(x*x for row in M for x in row); err=sum((M[i][j]-(a if i==j else 0))**2 for i in range(d) for j in range(d))
    r=rank(cols); check(rank(list(zip(*M)))==r); check(tr==sum(weights)); check(err==t2-tr*tr/d)
    check(err>=a*a*(d-r)); check(F(r)>=tr*tr/t2); check(F(r)>=d-err/(a*a))
    idx=0; full_subsets=0
    for rows in combinations(range(d),r):
        for js in combinations(range(n),r):
            minor=abs(det([[cols[j][i] for j in js] for i in rows])); idx=gcd(idx,minor)
            if r==d and minor:
                full_subsets+=1; check(minor*minor<=prod(norms[j] for j in js))
    check(idx>0)
    if r==d: check(full_subsets>0)
    entry=gcd(*[abs(x) for v in cols for x in v]); check(entry>0)
    for p in (2,3,5): check(vp(idx,p)>=r*vp(entry,p))
    return dict(rank=r,index=idx,prime_lengths=[vp(idx,p) for p in (2,3,5)],uniform=[vp(entry,p) for p in (2,3,5)],M=M,Q=Q,err=err,relative=err/(a*a),effective_rank=tr*tr/t2,norm_product_sq=prod(norms),max_norm_sq=max(norms))

def scale(v,s): return tuple(s*x for x in v)

def main():
    rng=Random(2603); rows=[]; random_rows=[]; zero_rejects=0
    for d in (2,3,4):
        E=[tuple(int(i==j) for i in range(d)) for j in range(d)]
        nonorth=[E[0]]+[tuple(a+b for a,b in zip(E[0],v)) for v in E[1:]]
        for n in (d,2*d):
            copies=n//d
            for name,vs in [('tight',E*copies),('aligned',[E[0]]*n),('mixed',[E[i%(d-1)] for i in range(n)]),('nonorthogonal',nonorth*copies)]:
                rows.append((d,n,name,measure(vs)))
            for _ in range(100):
                vs=[]
                while len(vs)<n:
                    v=tuple(rng.randint(-3,3) for i in range(d))
                    if any(v): vs.append(v)
                    else: zero_rejects+=1
                random_rows.append((d,n,measure(vs)))
        I=measure(E)
        for p in (2,3,5):
            for a in (1,2,3):
                k=p**a
                for name,vs,expected in [('uniform',[scale(v,k) for v in E],k**d),('one-axis',[scale(E[0],k)]+E[1:],k),('primitive-repair',[scale(v,k) for v in E]+E,1)]:
                    m=measure(vs); check(m['index']==expected); check(m['relative']==0); check(m['rank']==d)
                    check(m['M']==[[I['M'][i][j]*(2 if name=='primitive-repair' else 1) for j in range(d)] for i in range(d)])
                    if name=='one-axis': check(m['Q']!=I['Q'])
                    rows.append((d,len(vs),f'{name}-p{p}-a{a}',m))
                m=measure([scale(E[0],k)]*d); check(m['rank']==1 and m['index']==k); rows.append((d,d,f'rank1-p{p}-a{a}',m))
        # nonuniform positive rational weights; same spans and same weights
        ws=[F(i+1,i+2) for i in range(d)]
        m=measure(nonorth,ws); m2=measure([scale(v,3) for v in nonorth],ws)
        check(m['M']==m2['M'] and m2['index']==3**d*m['index']); rows.append((d,d,'weighted',m)); rows.append((d,d,'weighted-scaled',m2))
    summary=[]
    for d in (2,3,4):
        for n in (d,2*d):
            ms=[m for dd,nn,m in random_rows if (dd,nn)==(d,n)]
            summary.append(dict(d=d,n=n,full_rank=sum(m['rank']==d for m in ms),primitive_full_rank=sum(m['rank']==d and m['index']==1 for m in ms),mean_relative=str(sum(m['relative'] for m in ms)/len(ms)),max_index=max(m['index'] for m in ms)))
    print(json.dumps(dict(checks=checks,structured=len(rows),random=len(random_rows),zero_rejects=zero_rejects,summary=summary,structured_rows=rows,random_rows=random_rows),default=str))
if __name__=='__main__': main()
