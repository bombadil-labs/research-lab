from itertools import combinations
from math import gcd
from functools import reduce
from random import Random
import json

def mul(A,B): return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def div(B):
    r=len(B[0]); assert r in (1,2)
    return reduce(gcd,(abs(t[0][0] if r==1 else t[0][0]*t[1][1]-t[0][1]*t[1][0]) for t in combinations(B,r)),0)
def vp(n,p):
    if n==0:return None
    n=abs(n); v=0
    while n%p==0:n//=p;v+=1
    return v
def factor(g):
    p=2
    while p*p<=g and g%p:p+=1
    return p if g%p==0 else g

def saturate(B):
    C=[row[:] for row in B]; r=len(C[0]); g=div(C); assert g
    while g>1:
        q=factor(g)
        if all(row[0]%q==0 for row in C): j=0; v=[1]+[0]*(r-1)
        else:
            assert r==2
            row=next(row for row in C if row[0]%q)
            j=1;v=[(-row[1]*pow(row[0],-1,q))%q,1]
        nums=[sum(a*b for a,b in zip(row,v)) for row in C]
        assert all(n%q==0 for n in nums)
        for row,n in zip(C,nums):row[j]=n//q
        new=div(C);assert new*q==g;g=new
    return C

def det(A):
    if len(A)==1:return A[0][0]
    return sum((-1)**j*a*det([row[:j]+row[j+1:] for row in A[1:]]) for j,a in enumerate(A[0]))

def diag(*a):return [[v if i==j else 0 for j in range(len(a))] for i,v in enumerate(a)]
def step(B,A):
    Bn=mul(A,B);g=div(B);gn=div(Bn);r=len(B[0]); C=saturate(B)
    if not gn:return Bn,{'rank_drop':True,'rank_after':int(any(any(row) for row in Bn))}
    d=div(mul(A,C));assert gn==g*d,(B,A,C,gn,g,d)
    rows=[]
    for p in (2,3,5):
        h=vp(g,p);hn=vp(gn,p);delta=vp(d,p);e=min(vp(a,p) for row in A for a in row if a)
        assert hn==h+delta and delta>=r*e
        amb=vp(det(A),p) if len(A)==len(A[0]) and det(A) else None
        rows.append(dict(p=p,h=h,after=hn,increment=delta,uniform=e,ambient=amb))
    return Bn,dict(g=g,after=gn,local_index=d,rank=r,prime_rows=rows)

def run():
    structured={}
    def case(name,B,A):structured[name]=step(B,A)[1]
    for p in (2,3,5):
        for a in (1,2,3):
            case(f'off-{p}-{a}',[[1],[0]],diag(1,p**a));case(f'on-{p}-{a}',[[1],[0]],diag(p**a,1))
        case(f'nonprimitive-{p}',[[p],[0]],diag(p,1))
        case(f'plane-{p}',[[1,0],[0,1],[0,0]],diag(1,1,p**2))
        for e in (0,1,2):case(f'uniform-{p}-{e}',[[1,0],[0,1]],[[p**e,p**e],[0,p**e]])
    case('kill',[[1],[0]],diag(0,1));case('inject',[[1]],[[1],[0]])
    for p in (2,3,5):
        case(f'fixed-{p}',[[1,0],[0,1]],diag(p,p));case(f'scaled-target-{p}',[[1,0],[0,1]],diag(1,1))
    rng=Random(2601);summary={}
    for r in (1,2):
        s=dict(chains=100,rejected_starts=0,preserved_steps=0,rank_drop_steps=0,prime_checks=0,nonzero_increments=0,strict_uniform=0,ambient_overstates=0,ambient_understates=0)
        for _ in range(100):
            d=rng.randint(r,4);B=[[rng.randint(-3,3) for _ in range(r)] for _ in range(d)];depth=rng.randint(1,5)
            if not div(B):s['rejected_starts']+=1;continue
            for _ in range(depth):
                A=[[rng.randint(-3,3) for _ in range(d)] for _ in range(rng.randint(r,4))]
                B,res=step(B,A);d=len(B)
                if res.get('rank_drop'):s['rank_drop_steps']+=1;break
                s['preserved_steps']+=1
                for x in res['prime_rows']:
                    s['prime_checks']+=1;s['nonzero_increments']+=x['increment']>0;s['strict_uniform']+=x['increment']>r*x['uniform']
                    if x['ambient'] is not None:
                        s['ambient_overstates']+=x['ambient']>x['increment'];s['ambient_understates']+=x['ambient']<x['increment']
        summary[r]=s
    return dict(seed=2601,structured=structured,summary=summary)
if __name__=='__main__': print(json.dumps(run(),indent=2))
