import sympy as S, numpy as np
from itertools import product
z=S.symbols('z'); D=S.Poly((z-1)**2*(z+1),z,modulus=5)
def pol(f):
 p=S.Poly(f,z,domain=S.QQ); return S.Poly.from_dict({m:int(c.p)%5*pow(int(c.q)%5,-1,5)%5 for m,c in p.terms()},z,modulus=5)
def rem(f): return pol(f).rem(D)
def v(f):
 p=rem(f); return tuple(int(p.nth(i))%5 for i in range(3))
def mul(a,b):return v(sum(a[i]*z**i for i in range(3))*sum(b[i]*z**i for i in range(3)))
def rref(rows):
 a=np.array(rows,dtype=np.int64).reshape(-1,9)%5; piv=[]; k=0
 for j in range(9):
  q=next((i for i in range(k,len(a)) if a[i,j]),None)
  if q is None:continue
  a[[k,q]]=a[[q,k]]; a[k]=a[k]*pow(int(a[k,j]),-1,5)%5
  for i in range(len(a)):
   if i!=k:a[i]=(a[i]-a[i,j]*a[k])%5
  piv.append(j);k+=1
 return a[:k],piv
U={v(c*z**k):(c,k) for c,k in product(range(1,5),range(10))};assert len(U)==40 and v(z**10)==v(1)
# action via multiplication matrices, each row vector holds three consecutive triples
T={a:np.array([mul(a,v(z**k)) for k in range(3)]) for a in U}
I=S.eye(3); P0=I.copy();P0[0,2]=z+1
Pdiag=I;P1=S.Matrix([[1,-z,0],[0,z*z-1,0],[0,0,1]]);P2=S.Matrix([[1,-z*(4+2*z),0],[0,z*z-1,0],[0,0,1]]);Pc=S.Matrix([[1,-z,1-2*z],[0,z*z-1,z*(z-1)],[0,0,(z-1)**2]])
Fdiag=S.diag(z,1/z,1); F1=Fdiag.copy();F1[0,1]=1;F2=Fdiag.copy();F2[0,1]=4+2*z;Fc=F1.copy();Fc[0,2]=Fc[1,2]=1

def zero5(f):
 n,d=S.fraction(S.cancel(f));return pol(n).is_zero and not pol(d).is_zero

def native(f):
 n,d=S.fraction(S.cancel(f));p,q=pol(n),pol(d);g=S.gcd(p,q);p=p.exquo(g);q=q.exquo(g);return len(q.terms())==1

def invunit(a):return next(b for b in U if mul(a,b)==v(1))
for name,F,P in [('diag',Fdiag,Pdiag),('block1',F1,P1),('block4+2z',F2,P2),('coupled',Fc,Pc),('conjugate',P0*Fc*P0.inv(),P0*Pc)]:
 assert all(zero5(x) for x in F*P-P*S.diag(z,1/z,1));assert zero5(F.det()-1); assert all(native(x) for x in F.inv())
 for j in range(3):
  g=S.gcd(S.gcd(pol(P[0,j]),pol(P[1,j])),pol(P[2,j])); assert g.degree()==0 or len(g.terms())==1
 Q=(D.as_expr()*P.inv()).applyfunc(S.cancel);assert all(native(x) for x in Q)
 rows=[]
 for j,k in product(range(3),range(3)):rows.append(sum((v(S.cancel(Q[i,j]*z**k)) for i in range(3)),()))
 B,piv=rref(rows)
 def preserves(a,b,c):
  X=np.concatenate((B[:,3:6]@T[a],B[:,:3]@T[b],B[:,6:]@T[c]),axis=1)%5
  for k,j in enumerate(piv):X=(X-X[:,j,None]*B[k])%5
  return not X.any()
 weak=[(a,b,v(1)) for a,b in product(U,repeat=2) if preserves(a,b,v(1))];strong=[(a,invunit(a),v(s)) for a,s in product(U,(1,4)) if preserves(a,invunit(a),v(s))]
 print(name,'Cdim',len(B),'B',B.tolist(),'weak normalized',len(weak),'strong',len(strong))
 for typ,L in [('weak',weak),('strong',strong)]:
  if not L:continue
  a,b,c=L[0];ca,ka=U[a];cb,kb=U[b];cc,kc=U[c]; ua=ca*z**ka;ub=cb*z**kb;uc=cc*z**kc
  if typ=='strong':ub=S.Rational(pow(ca,-1,5))*z**(-ka);uc=cc
  H=(P*S.Matrix([[0,ua,0],[ub,0,0],[0,0,uc]])*P.inv()).applyfunc(S.cancel)
  assert all(native(x) for x in H) and all(native(x) for x in H.inv()); assert all(zero5(x) for x in H*F-F.inv()*H)
  if typ=='strong':assert all(zero5(x) for x in H*H-I)
  def reduce_laurent(f):
   n,d=S.fraction(S.cancel(f));p,q=pol(n),pol(d);g=S.gcd(p,q);p=p.exquo(g);q=q.exquo(g);(k,),coef=q.terms()[0];return S.expand(p.as_expr()*pow(int(coef)%5,-1,5)/z**k)
  HH=H.applyfunc(reduce_laurent); print(typ,'lifts',ua,ub,uc,'H',HH)
# Full coupled glue's CRT images and a specific failed third-track compatibility.
# Read coefficients from the computed RREF above (conjugate has the same C).
assert len(B)==4
local_plus=[];local_minus=[]
for row in B:
 triple=[row[i:i+3] for i in (0,3,6)]
 local_plus.append([int(x)%5 for t in triple for x in (sum(t),t[1]+2*t[2])])
 local_minus.append([int(t[0]-t[1]+t[2])%5 for t in triple])
print('coupled CRT evaluations (value,derivative at +1) and values at -1:',local_plus,local_minus)
X=np.r_[B[0,3:6],B[0,:3],B[0,6:]]; Y=X.copy()
for k,j in enumerate(piv): Y=(Y-Y[j]*B[k])%5
print('pure reciprocal swap fixed third sign +1, row 1 reduction residual:',Y.tolist());assert Y.any()
assert not preserves(v(1),v(1),v(1));assert preserves(v(1),v(1),v(4))
