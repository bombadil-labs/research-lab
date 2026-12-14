import sympy as s, json
from itertools import combinations
x,z,b=s.symbols('x z b'); p=5; n=6
# Symbolic certificate independent of the target's Euclidean/Berkowitz routine.
# H'=y^5+y^2-b^2; in K[y]/H, w=H''/(2H')=-(y^4+y)/b^2.
H=x**6+2*x**3-b*b*x+1
# Build reduced columns via explicit recurrence x^6=-2*x^3+b^2*x-1.
def rem(e): return s.rem(s.expand(e),H,x).expand()
W=-(x**4+x)/b**2
cols=[]
for j in range(6):
    v=rem(x**(j+1)); u=rem(s.diff(v,x)-W*v)
    cols.append(s.Matrix([u.coeff(x,i) for i in range(6)]))
M=s.Matrix.hstack(*cols)
# Clear denominators first; reduce coefficients of the integer-polynomial charpoly mod 5.
def modrat(a):
    num,den=s.cancel(a).as_numer_denom()
    N=s.Poly(num,b,modulus=5); D=s.Poly(den,b,modulus=5)
    assert not D.is_zero
    return s.cancel(N.as_expr()/D.as_expr())
cc=(b*b*M).charpoly(z).all_coeffs()
g=[modrat(c/b**(2*i)) for i,c in enumerate(cc)]
assert g==[1,0,0,0,-1,0,-1/b**6],g
# An alternative Sylvester determinant with polynomial coefficients, then reduce mod 5.
G=z**6-z**2-1/b**6
# resultant over QQ(b), reduce numerator and denominator after exact calculation
res=modrat(s.resultant(G,G.subs(z,z-1),z))
assert res==-1/b**30,res
# Finite controls; independent companion, trace form and 6x6 inverse via column recurrence.
def mod(A): return A.applyfunc(lambda v:int(v)%5)
def pm(e): return s.Poly(e,x,modulus=5)
def comp(f):
    D=s.zeros(6)
    for i in range(5): D[i+1,i]=1
    for i in range(6): D[i,5]=-int(f.nth(i))%5
    return D
def ev(f,D):
    Q=s.zeros(D.rows); I=s.eye(D.rows)
    for c in f.all_coeffs(): Q=mod(Q*D+int(c)*I)
    return Q
def char(D): return [int(c)%5 for c in D.charpoly(z).all_coeffs()]
def pol(cs):return pm(sum(c*x**(len(cs)-1-i) for i,c in enumerate(cs)))
def inv(A):
    # exact modular adjugate/inverse, no target 36-dimensional solve
    d=int(A.det())%5
    assert d
    return mod(pow(d,-1,5)*A.adjugate())
def norm(f): return pol(char(mod(comp(f)**2)))
def disc(f): return int(f.discriminant())%5
def pf(A):
    if not A.rows:return 1
    return sum((-1)**(j+1)*int(A[0,j])*pf(A.extract([i for i in range(1,A.rows) if i!=j],[i for i in range(1,A.rows) if i!=j])) for j in range(1,A.rows))%5
def Sdet(f):
    D=comp(f); basis=list(combinations(range(6),2))
    # coefficient of e_i wedge e_j in D e_k wedge e_l + e_k wedge D e_l
    U=s.Matrix(15,15,lambda a,c: D[basis[a][0],basis[c][0]]*(basis[a][1]==basis[c][1]) - D[basis[a][1],basis[c][0]]*(basis[a][0]==basis[c][1]) + D[basis[a][1],basis[c][1]]*(basis[a][0]==basis[c][0]) - D[basis[a][0],basis[c][1]]*(basis[a][1]==basis[c][0]))
    return int(U.det())%5
def core(f):
    D=comp(f); E=s.zeros(6)
    for j in range(1,6): E[j-1,j]=j
    Hp=ev(f.diff(),D); Hpp=ev(f.diff().diff(),D)
    L=mod(inv(Hp)*E*Hp-3*Hpp*inv(Hp)); M=mod(L*D)
    G=s.Matrix(6,6,lambda i,j:int(s.trace(mod(D**(i+j))))%5)
    e=s.eye(6)[:,0]; J=e*G[0,:]
    assert mod(D*M-(M-s.eye(6))*D-J*D)==s.zeros(6)
    Q=mod(G*(2*M+J-s.eye(6))); assert mod(Q+Q.T)==s.zeros(6)
    g=char(M); gz=s.Poly(sum(c*z**(6-i) for i,c in enumerate(g)),z,modulus=5)
    R=int(gz.resultant(s.Poly(gz.as_expr().subs(z,z-1),z,modulus=5)))%5
    return g,[int(s.trace(mod(D*M**(2*j))))%5 for j in range(3)],pf(Q),R
fplus=pm(x**6+x+1); fminus=pm(x**6-x+1); fneg=pm(x**6+1)
h=norm(fplus); assert norm(fminus)==h and disc(h)==4
cs,bs,pfval,r=core(h); pp=(pfval*pow(2,-1,5)-1)*3%5
assert (cs,bs,pfval,r,pp)==([1,0,0,0,4,0,4],[0,4,4],2,4,0)
# Inputs to independent inverse are only chart coordinates and branch choices.
c2,c3=4,4; pp=0; bs=[0,4,4]; coeff=[1,0,(pp*pp+pp-4*c2-16*c3)%5,0,c2,0,c3]
T=comp(pol(coeff)); U=mod(T-s.eye(6)); e=s.eye(6)[:,0]; phi=[bs[0],0,bs[1],0,bs[2],0]
# B_j=U^j B_0+v_j; v_0=0, v_{j+1}=U v_j+e phi_j.
vs=[s.zeros(6,1)]
for j in range(6):vs.append(mod(U*vs[-1]+e*phi[j]))
# companion last column gives B_6=-sum coeff[6-j] B_j; solve for B_0
P=ev(pol(coeff),U); rhs=mod(-vs[6]-sum((coeff[6-j]*vs[j] for j in range(6)),s.zeros(6,1)))
B0=mod(inv(P)*rhs); B=s.Matrix.hstack(*[mod(U**j*B0+vs[j]) for j in range(6)])
assert mod(B*T-U*B)==e*s.Matrix([phi]); h2=pol(char(B)); assert h2==h
_,_,pf2,_=core(h2); dH=pf2*pow((1+2*pp)%5,-1,5)%5
out=[]
for beta,original in [(1,fplus),(4,fminus)]:
    alpha=0;delta=int(h2.nth(3))*3%5;gamma=(delta+alpha*beta)%5
    ff=pm(x**6+alpha*x**5+beta*x+gamma);assert ff==original and norm(ff)==h2
    S=Sdet(ff); d=dH*pow(S,-1,5)%5
    assert d*d%5==disc(ff)
    out.append(dict(f=char(comp(ff)),S=S,d=d))
assert out[0]['S']==1 and out[0]['d']==2 and out[1]['S']==4 and out[1]['d']==3
assert disc(fneg)!=0 and disc(norm(fneg))==0
print(json.dumps(dict(symbolic_g=[str(c) for c in g],symbolic_R=str(res),H=char(comp(h2)),chart=dict(p=pp,c2=c2,c3=c3,b=bs),dH=dH,branches=out,collision_disc=disc(norm(fneg)),checks='passed; only frozen cases; independent 6x6 recurrence inverse'),indent=2))
