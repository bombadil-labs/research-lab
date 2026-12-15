from fractions import Fraction as F
from itertools import product

def solve(a,b):
    n=len(a); a=[list(row)+list(rhs) for row,rhs in zip(a,b)]
    for i in range(n):
        j=next(j for j in range(i,n) if a[j][i]); a[i],a[j]=a[j],a[i]
        z=a[i][i];a[i]=[v/z for v in a[i]]
        for j in range(n):
            if i!=j and a[j][i]:
                z=a[j][i];a[j]=[u-z*v for u,v in zip(a[j],a[i])]
    return [row[n:] for row in a]

def check(L,p,e):
    N=1<<L; mask=N-1
    def rep(x): return min(((x<<i)|(x>>(L-i)))&mask for i in range(L))
    reps=sorted(set(rep(x) for x in range(N))); idx={x:i for i,x in enumerate(reps)}
    def row(x,noise):
        prob=[]
        for i in range(L):
            a=(x>>((i-1)%L))&1; b=(x>>i)&1; c=(x>>((i+1)%L))&1
            prob.append((1-noise if a else noise) if a==c else (p if b else 1-p))
        r=[F(0)]*len(reps)
        for y in range(N):
            w=F(1)
            for i,v in enumerate(prob):w*=v if (y>>i)&1 else 1-v
            r[idx[rep(y)]]+=w
        assert sum(r)==1
        return r
    def absorbed(noise):
        P=[row(x,noise) for x in reps]; n=len(P); A=[[F(i==j)-P[i][j] for j in range(1,n-1)] for i in range(1,n-1)]
        z=solve(A,[[P[i][-1],F(1)] for i in range(1,n-1)])
        return P,[[F(0),F(0)]]+z+[[F(1),F(0)]]
    P0,z0=absorbed(F(0)); P,z=absorbed(e); h,d0=z0[idx[1]]
    m=L//2; T=(p/(1-p))**2
    assert h==1/(2*sum(T**j for j in range(m+1))-T**m)
    assert d0==sum((1/T)**j for j in range(m))/p**2
    alpha=1-P[0][0]; s=sum(P[0][i]*z[i][0] for i in range(1,len(P)))/alpha; d=sum(P[0][i]*z[i][1] for i in range(1,len(P)))/alpha
    n=len(P); direct=solve([[F(i==j)-P[i][j] for j in range(n-1)] for i in range(n-1)],[[F(1)] for i in range(n-1)])[0][0]
    assert direct==(1/alpha+d)/s
    eta=1-L*e*(1-e)**(L-1)/alpha; B=eta+L*e*d0
    beta=min(p,1-p)**(2*(L-1))*(1-e)**((L-1)*(L-2)//2); M=(L-1)/beta
    assert abs(s-h)<=B and d<=d0+B*M
    if p==F(1,2) and e*L*L<=F(1,4):
        assert d<=4*L*L*e/alpha
        assert abs(s-e/alpha)<=e*d
    if L==7 and p==F(1,4):assert P0[idx[rep(3)]][0]==F(9,256) and P0[idx[rep(5)]][0]==0
    print(f'L={L} p={p} eps={e} orbits={n} h={h} d0={d0} relative ratio={float(direct*L*e*h):.9g}; all assertions passed')
for L in (3,5,7):
    for p in (F(1,4),F(1,2),F(3,4)):check(L,p,F(1,1000))
