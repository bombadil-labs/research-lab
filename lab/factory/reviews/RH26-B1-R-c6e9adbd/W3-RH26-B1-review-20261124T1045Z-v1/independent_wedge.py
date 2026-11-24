from itertools import combinations
from math import gcd
from functools import reduce
from random import Random
import json

def minor(M,I,J):
    if len(I)==1:return M[I[0]][J[0]]
    i,k=I;j,l=J
    return M[i][j]*M[k][l]-M[i][l]*M[k][j]
def wedge(B,r):return [minor(B,I,tuple(range(r))) for I in combinations(range(len(B)),r)]
def content(w):return reduce(gcd,w,0)
def valuation(n,p):
    assert n
    v=0
    while n%p==0:v+=1;n//=p
    return v
def determinant(A):
    if len(A)==1:return A[0][0]
    return sum((-1)**j*a*determinant([row[:j]+row[j+1:] for row in A[1:]]) for j,a in enumerate(A[0]))
def check(B,A,r):
    w=wedge(B,r); h=content(w); assert h
    primitive=[v//h for v in w]
    I=list(combinations(range(len(B)),r)); O=list(combinations(range(len(A)),r))
    pushed=[sum(minor(A,K,J)*v for J,v in zip(I,primitive)) for K in O]
    g=content(pushed)
    C=[[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
    assert wedge(C,r)==[h*v for v in pushed]
    if not g:return C,None
    assert content(wedge(C,r))==h*g
    rows=[]
    for p in (2,3,5):
        inc=valuation(g,p); e=min(valuation(abs(a),p) for row in A for a in row if a)
        assert inc>=r*e
        assert valuation(content(wedge(C,r)),p)==valuation(h,p)+inc
        det=abs(determinant(A)) if len(A)==len(A[0]) else 0
        amb=valuation(det,p) if det else None
        if amb is not None:assert amb>=inc
        rows.append((p,inc,e,amb))
    return C,rows

def run():
    rng=Random(2601);summary={}
    for r in (1,2):
        s=dict(chains=100,rejected_starts=0,preserved_steps=0,rank_drop_steps=0,prime_checks=0,nonzero_increments=0,strict_uniform=0,ambient_overstates=0,ambient_understates=0)
        for _ in range(100):
            d=rng.randint(r,4);B=[[rng.randint(-3,3) for _ in range(r)] for _ in range(d)];depth=rng.randint(1,5)
            if not content(wedge(B,r)):s['rejected_starts']+=1;continue
            for _ in range(depth):
                A=[[rng.randint(-3,3) for _ in range(d)] for _ in range(rng.randint(r,4))]
                B,rows=check(B,A,r);d=len(B)
                if rows is None:s['rank_drop_steps']+=1;break
                s['preserved_steps']+=1
                for p,inc,e,amb in rows:
                    s['prime_checks']+=1;s['nonzero_increments']+=inc>0;s['strict_uniform']+=inc>r*e
                    if amb is not None:s['ambient_overstates']+=amb>inc;s['ambient_understates']+=amb<inc
        summary[r]=s
    for p in (2,3,5):
        for a in (1,2,3):
            for A,expect in (([[1,0],[0,p**a]],0),([[p**a,0],[0,1]],a)):
                _,rows=check([[1],[0]],A,1);assert next(x[1] for x in rows if x[0]==p)==expect
        _,rows=check([[p],[0]],[[p,0],[0,1]],1);assert next(x[1] for x in rows if x[0]==p)==1
        _,rows=check([[1,0],[0,1],[0,0]],[[1,0,0],[0,1,0],[0,0,p*p]],2);assert next(x[1] for x in rows if x[0]==p)==0
        for e in (0,1,2):
            q=p**e;_,rows=check([[1,0],[0,1]],[[q,q],[0,q]],2);assert next(x[1] for x in rows if x[0]==p)==2*e
        for q,expected in ((p,2),(1,0)):
            _,rows=check([[1,0],[0,1]],[[q,0],[0,q]],2);assert next(x[1] for x in rows if x[0]==p)==expected
    assert check([[1],[0]],[[0,0],[0,1]],1)[1] is None
    assert check([[1]],[[1],[0]],1)[1] is not None
    # rank loss can erase the inherited index entirely: diag(p,1) then projection to second coordinate
    assert check([[2,0],[0,1]],[[0,1]],2)[1] is None
    return dict(seed=2601,summary=summary,structured_cases=41,extra_rank_loss_control=True)
if __name__=='__main__':print(json.dumps(run(),indent=2))
