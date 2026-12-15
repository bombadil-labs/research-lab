from fractions import Fraction as F
from collections import deque, defaultdict
from itertools import product

def row(x,L,p):
    q=1-p
    bits=[(x>>i)&1 for i in range(L)]
    a=[F(bits[(i-1)%L]) if bits[(i-1)%L]==bits[(i+1)%L] else p if bits[i] else q for i in range(L)]
    r={0:F(1)}
    for i,v in enumerate(a):
        r={z|b*(1<<i):w*u for z,w in r.items() for b,u in ((0,1-v),(1,v)) if u}
    assert sum(r.values())==1
    return r

def reachable(start,L,p):
    R={}; todo=[start]
    while todo:
        x=todo.pop()
        if x in R: continue
        R[x]=row(x,L,p)
        todo.extend(y for y in R[x] if y not in R)
    return R

def solve(R,terminal):
    X=sorted(set(R)-set(terminal)); idx={x:i for i,x in enumerate(X)}
    assert set(terminal)<=set(R)
    good=set(terminal)
    while True:
        g=good|{x for x in R if set(R[x])&good}
        if g==good: break
        good=g
    assert good==set(R)
    assert all(set(R[x])<=set(terminal) for x in terminal)
    A=[[F(x==y)-R[x].get(y,0) for y in X]+[sum(R[x].get(y,0)*v for y,v in terminal.items())] for x in X]
    for i in range(len(X)):
        j=next(j for j in range(i,len(X)) if A[j][i]); A[i],A[j]=A[j],A[i]
        d=A[i][i]; A[i]=[v/d for v in A[i]]
        for j in range(len(X)):
            if i!=j and A[j][i]:
                d=A[j][i]; A[j]=[u-d*v for u,v in zip(A[j],A[i])]
    h={**terminal,**{x:A[idx[x]][-1] for x in X}}
    assert all(h[x]==sum(w*h[y] for y,w in R[x].items()) for x in X)
    return h

def quotient(r,key):
    s=defaultdict(F)
    for y,w in r.items():s[key(y)]+=w
    return dict(s)

def dihedral(x,L):
    b=[(x>>i)&1 for i in range(L)]
    return min(tuple(b[(a+s*i)%L] for i in range(L)) for a in range(L) for s in (-1,1))

def interval(x,L):
    b=[(x>>((2*j)%L))&1 for j in range(L)]
    return sum(b[j]!=b[(j+1)%L] for j in range(L))<=2

def odd(L,p):
    m=L//2;q=1-p; full=(1<<L)-1
    R=reachable(1,L,p);h=solve(R,{0:F(0),full:F(1)})
    t=(p/q)**2
    d=[t**min(i,L-1-i) for i in range(L)]
    H=[sum(d[:k])/sum(d) for k in range(L+1)]
    assert H[1]==q**(2*m)/(2*sum(q**(2*(m-j))*p**(2*j) for j in range(m+1))-p**(2*m))
    D={}; W={}
    for x,r in R.items():
        k=x.bit_count();assert interval(x,L)
        assert h[x]==H[k] and H[k]+H[L-k]==1
        drow=quotient(r,lambda y:dihedral(y,L));wrow=quotient(r,int.bit_count)
        z=dihedral(x,L);assert D.setdefault(z,drow)==drow;assert W.setdefault(k,wrow)==wrow
        v=q if k<=m else p
        expected={k:F(1)} if k in (0,L) else {k-1:(1-v)**2,k:2*v*(1-v),k+1:v*v}
        assert wrow==expected
    assert len(R)==L*(L-1)+2
    print(f'odd L={L} p={p} states={len(R)} dihedral={len(D)} width={len(W)} h={h[1]} mu={2*L*h[1]}')

def even(L,p):
    full=(1<<L)-1; alt=sum(1<<i for i in range(0,L,2));other=full^alt
    for name,start,target,v in [('gc',1,(alt,other),1-p),('ga',alt^1,(0,),p)]:
        R=reachable(start,L,p)
        traps={x:F(int(x in target)) for x in (0,full,alt,other) if x in R}
        h=solve(R,traps)
        rho=((1-v)/v)**2; exp=1/sum(rho**j for j in range(L//2))
        assert h[start]==exp
        print(f'even L={L} p={p} {name} states={len(R)} h={h[start]}')

for L in (3,5,7):
    for p in (F(1,4),F(1,2),F(3,4)):odd(L,p)
for L in (4,6):
    for p in (F(1,4),F(1,2),F(3,4)):even(L,p)
# full domain negative: same width, different transition law
L=7;p=F(1,4)
A={}
for x in range(1<<L):
    k=x.bit_count();r=quotient(row(x,L,p),int.bit_count)
    if k in A and A[k][1]!=r:
        y,old=A[k];print('unrestricted-width collision',L,p,bin(y),old,bin(x),r);break
    A[k]=(x,r)
