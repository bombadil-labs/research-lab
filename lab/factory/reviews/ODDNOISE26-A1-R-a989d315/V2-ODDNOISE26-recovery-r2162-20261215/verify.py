from fractions import Fraction as F
from sympy import Matrix

def model(L,p,e):
    N=1<<L; mask=N-1
    def rot(x): return ((x<<1)&mask)|(x>>(L-1))
    def canon(x):
        a=x
        for _ in range(L-1): x=rot(x); a=min(a,x)
        return a
    cs=[canon(x) for x in range(N)]; reps=sorted(set(cs)); idx={x:i for i,x in enumerate(reps)}; dest=[idx[x] for x in cs]; K=len(reps)
    P=[]
    for x in reps:
        probs=[]
        for i in range(L):
            a,b,c=[(x>>j)%2 for j in [(i-1)%L,i,(i+1)%L]]
            probs.append((1-e if a else e) if a==c else (p if b else 1-p))
        row=[F(0)]*K
        for y in range(N):
            w=F(1)
            for i,z in enumerate(probs):w*=z if (y>>i)&1 else 1-z
            row[dest[y]]+=w
        assert sum(row)==1;P.append(row)
    def solve(ids, rhs):
        A=Matrix([[int(i==j)-P[i][j] for j in ids] for i in ids]); B=Matrix(rhs)
        return [F(v) for v in A.inv()*B]
    ids=list(range(1,K-1)); s=[F(0)]+solve(ids,[P[i][-1] for i in ids])+[F(1)];d=[F(0)]+solve(ids,[1]*len(ids))+[F(0)]
    if not e:return s[1],d[1]
    T=solve(list(range(K-1)),[1]*(K-1))[0];alpha=1-P[0][0];S=sum(P[0][i]*s[i] for i in range(1,K))/alpha;D=sum(P[0][i]*d[i] for i in range(1,K))/alpha
    assert T==(1/alpha+D)/S
    return T,S,D,alpha

for L in (3,5,7):
    for p in (F(1,4),F(1,2),F(3,4)):
        e=F(1,1000);h,d0=model(L,p,F(0));T,s,d,a=model(L,p,e);lam=L*e;m=(L-1)//2;q=1-p;delta=min(p,q)
        assert h==1/(2*sum((p/q)**(2*j) for j in range(m+1))-(p/q)**(2*m))
        assert d0==sum((q/p)**(2*j) for j in range(m))/p**2
        B=1-lam*(1-e)**(L-1)/a+lam*d0; M=(L-1)/(delta**(2*(L-1))*(1-e)**((L-1)*(L-2)//2)); R=T*lam*h
        assert abs(s-h)<=B and d<=d0+B*M
        if B<h: assert 1/(1+B/h)<=R<=(lam/a)*(1+a*(d0+B*M))/(1-B/h)
        if p==F(1,2):assert 1<=R<=(1+4*e*L*L)/(1-4*e*L*L)
        print(L,str(p),str(h),str(d0),f'{float(R):.9g}',flush=True)
