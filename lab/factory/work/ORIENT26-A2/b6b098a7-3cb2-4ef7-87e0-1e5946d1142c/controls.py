import sympy as s
from itertools import combinations
import json
x,z=s.symbols('x z'); p=5; n=6
P=lambda f:s.Poly(f,x,modulus=p)
mod=lambda A:A.applyfunc(lambda v:int(v)%p)
def mul(f,h):
    return s.Matrix(6,6,lambda i,j:int((P(h*x**j).rem(f)).nth(i))%p)
def tr(A): return int(s.trace(A))%p
def cp(A):return [int(v)%p for v in A.charpoly(z).all_coeffs()]
def poly(c):return P(sum(v*x**(len(c)-1-i) for i,v in enumerate(c)))
def disc(f):return int(f.discriminant())%p
def norm_square(f):return poly(cp(mod(mul(f,x)**2)))
def pf(A):
    if A.rows==0:return 1
    return sum((-1)**(j+1)*int(A[0,j])*pf(A.extract([i for i in range(1,A.rows) if i!=j],[i for i in range(1,A.rows) if i!=j])) for j in range(1,A.rows))%p
def pair_sum(f):
    D=mul(f,x); pairs=list(combinations(range(6),2)); idx={v:i for i,v in enumerate(pairs)}; U=s.zeros(15)
    def add(i,j,k,v):
        if i!=j:U[idx[tuple(sorted((i,j)))],k]+=v if i<j else -v
    for k,(i,j) in enumerate(pairs):
        for a in range(6):add(a,j,k,D[a,i]);add(i,a,k,D[a,j])
    return int(U.det())%p
def chart_core(f):
    assert disc(f)!=0
    D=mul(f,x); deriv=s.zeros(6)
    for j in range(1,6):deriv[j-1,j]=j%p
    hp=f.diff(); inv=s.invert(hp,f); w=(hp.diff()*inv*3).rem(f)
    L=mod(mul(f,inv.as_expr())*(deriv-mul(f,w.as_expr()))*mul(f,hp.as_expr()))
    M=mod(L*D); G=s.Matrix(6,6,lambda i,j:tr(mul(f,x**(i+j))))
    e=s.Matrix([1,0,0,0,0,0]); J=e*G[0,:]
    assert mod(D*M-(M-s.eye(6))*D-J*D)==s.zeros(6)
    g=cp(M); gz=s.Poly(sum(v*z**(6-i) for i,v in enumerate(g)),z,modulus=p)
    R=int(gz.resultant(s.Poly(gz.as_expr().subs(z,z-1),z,modulus=p)))%p
    b=[tr(mod(D*M**(2*j))) for j in range(3)]
    Q=mod(G*(2*M+J-s.eye(6))); assert mod(Q+Q.T)==s.zeros(6)
    return dict(g=g,b=b,R=R,pf=pf(Q))
def chart(f,d):
    assert d*d%p==disc(f)
    c=chart_core(f); g=c['g']; pp=(c['pf']*pow(d,-1,p)-1)*3%p
    assert (pp*pp+pp-g[2]-4*g[4]-16*g[6])%p==0
    return dict(c2=g[4],c3=g[6],b=c['b'],p=pp)
def solve(A,b):
    a=[[int(v)%p for v in list(A.row(i))+[b[i]]] for i in range(A.rows)]; counts=dict(mul=0,sub=0,inverse=0)
    for j in range(len(a)):
        k=next(i for i in range(j,len(a)) if a[i][j]);a[j],a[k]=a[k],a[j]
        v=pow(a[j][j],-1,p);counts['inverse']+=1
        a[j]=[v*t%p for t in a[j]];counts['mul']+=len(a[j])
        for i in range(len(a)):
            if i==j or not a[i][j]:continue
            v=a[i][j];a[i]=[(u-v*w)%p for u,w in zip(a[i],a[j])];counts['mul']+=len(a[i]);counts['sub']+=len(a[i])
    return [r[-1] for r in a],counts
def inverse_chart(c):
    g=[1,0,(c['p']**2+c['p']-4*c['c2']-16*c['c3'])%p,0,c['c2'],0,c['c3']]
    T=mul(poly(g),x); phi=s.Matrix([[c['b'][0],0,c['b'][1],0,c['b'][2],0]]); e=s.Matrix([1,0,0,0,0,0]);
    cols=[]
    for i in range(6):
        for j in range(6):
            U=s.zeros(6);U[i,j]=1;cols.append(s.Matrix(list(mod(U*T-(T-s.eye(6))*U))))
    v,cost=solve(s.Matrix.hstack(*cols),list(e*phi));f=poly(cp(s.Matrix(6,6,v)))
    q=chart_core(f);d=q['pf']*pow((1+2*c['p'])%p,-1,p)%p
    assert q['R']!=0 and q['g']==g
    assert chart(f,d)==c
    return f,d,cost
def decode(H,alpha,beta):
    assert alpha*alpha%p==int(-H.nth(5))%p and beta*beta%p==int(-H.nth(1))%p
    delta=int(H.nth(3))*3%p; gamma=(delta+alpha*beta)%p
    f=P(x**6+alpha*x**5+beta*x+gamma)
    assert delta and gamma*gamma%p==int(H.nth(0))%p and norm_square(f)==H
    return f
positive=P(x**6+x+1); reflected=P(x**6-x+1); negative=P(x**6+1)
H=norm_square(positive); assert H==norm_square(reflected); assert disc(H)!=0
D=2; Psum=pair_sum(positive); ds=D*Psum%p; c=chart(H,ds);assert chart_core(H)['R']==4
H2,ds2,cost=inverse_chart(c); assert H2==H and ds2==ds
out=[]
for original,a,b,d in [(positive,0,1,2),(reflected,0,4,3)]:
    f=decode(H2,a,b); assert f==original
    r=pair_sum(f); assert r and d*d%p==disc(f) and d*r%p==ds2
    assert ds2*pow(r,-1,p)%p==d
    out.append(dict(f=cp(mul(f,x)),disc=disc(f),d=d,pair_sum=r,branch=[a,b],decoded=True))
Hneg=norm_square(negative); assert disc(negative)!=0 and disc(Hneg)==0
print(json.dumps(dict(H=cp(mul(H,x)),H_disc=disc(H),H_orientation=ds,chart=c,chart_diagnostics=chart_core(H),inverse_solve_counts=cost,branches=out,negative=dict(f=cp(mul(negative,x)),H=cp(mul(Hneg,x)),H_disc=disc(Hneg)),scope='Only frozen three inputs; F5 coefficient arithmetic; costs measured only modular solve; SymPy det/charpoly/poly and other costs uninstrumented'),indent=2))
