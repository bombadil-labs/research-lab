from fractions import Fraction as Q
from collections import Counter
N=10000
sp=[0]*(N+1); mu=[0]*(N+1); logs=[{} for _ in sp]; lam=[{} for _ in sp]; div=[[] for _ in sp]
for i in range(2,N+1):
    if not sp[i]:
        for j in range(i,N+1,i):
            if not sp[j]: sp[j]=i
mu[1]=1
for n in range(2,N+1):
    p=sp[n]; j=n//p; mu[n]=0 if j%p==0 else -mu[j]
    logs[n]=logs[j].copy(); logs[n][(p,)]=logs[n].get((p,),0)+1
    if len(logs[n])==1: lam[n]={(p,):1}
for d in range(1,N+1):
    for n in range(d,N+1,d): div[n].append(d)
def scalar(c): return {():c} if c else {}
def add(a,b,s=1):
    a=a.copy()
    for k,v in b.items():
        a[k]=a.get(k,0)+s*v
        if not a[k]: del a[k]
    return a
def mul(a,b):
    c={}
    for k,v in a.items():
        for l,w in b.items():
            h=tuple(sorted(k+l)); c[h]=c.get(h,0)+v*w
    return {k:v for k,v in c.items() if v}
def scale(a,c): return {k:v*c for k,v in a.items() if v*c}
one=lambda n:scalar(1); delta=lambda a:lambda n:scalar(int(n==a)); M=lambda n:scalar(mu[n]); V=lambda n:lam[n]; signed=lambda n:scalar((-1)**n*(n%5-2)); log=lambda n:logs[n]
fs=[one,delta(1),delta(6),M,V,signed]; bs=[2,3,5,7]
def T(f,b,n): return f(n//b) if n%b==0 else {}
def D(f,n): return mul(log(n),f(n))
def conv(f,g,n):
    out={}
    for d in div[n]: out=add(out,mul(f(d),g(n//d)))
    return out
counts=Counter()
def check(k,a,b):
    assert a==b,(k,a,b)
    counts[k]+=1
for n in range(1,N+1):
    check('mu_identity',conv(one,M,n),delta(1)(n)); check('log_integral',conv(one,V,n),log(n)); check('mobius_log',conv(M,log,n),V(n))
    for f in fs:
        for b in bs:
            check('commutator',add(mul(log(n),T(f,b,n)),T(lambda j:D(f,j),b,n),-1),mul(log(b),T(f,b,n)))
            for a in bs: check('shift_composition',T(lambda j:T(f,b,j),a,n),T(f,a*b,n))
    for f,g in [(one,M),(M,V),(delta(6),signed)]: check('leibniz',mul(log(n),conv(f,g,n)),add(conv(lambda j:D(f,j),g,n),conv(f,lambda j:D(g,j),n)))
def riesz(f,X):
    out={}
    for n in range(1,int(X)+1): out=add(out,scale(f(n),X/n-1))
    return out
for f in fs:
    for X in map(Q,[1,2,3,6,'7/2',23,100,'301/2',1000,10000]):
        for b in bs: check('riesz_shift',riesz(lambda n:T(f,b,n),X),riesz(f,X/b))
    for n in [1,2,3,4,6,8,9,25]:
        left={}; right={}
        for j in range(1,n+1):
            term=scale(f(j),Q(n,j)); right=add(right,term)
            if j<n: left=add(left,term)
        check('log_slope_jump',add(right,left,-1),f(n))
    for m in [12,31]:
        P=lambda g,n:g(n) if n<=m else {}
        for b in bs:
            for n in range(1,b*m+1):
                v=T(lambda j:P(f,j),b,n)
                check('boundary',add(P(lambda j:T(f,b,j),n),v,-1),scale(v,-1) if n>m else {})
print(dict(counts))
