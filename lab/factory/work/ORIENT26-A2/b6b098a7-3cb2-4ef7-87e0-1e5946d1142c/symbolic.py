import sympy as s
from sympy.polys.fields import field
from sympy.polys.rings import ring
from sympy.polys.domains import GF
from sympy.polys.matrices import DomainMatrix
F,b=field('b',GF(5)); R,y=ring('y',F)
H=(y**3+1)**2-b**2*y
Hp=H.diff(y); Hpp=Hp.diff(y)
# invert H' via extended euclidean
v0,v1=R.zero,R.one;r0,r1=H,Hp
while r1:
 q,r=r0.div(r1);r0,r1=r1,r;v0,v1=v1,v0-q*v1
assert r0.degree()==0
w=(Hpp*v0*F(3)/r0.LC)%H
cols=[]
for j in range(6):
 t=(y**(j+1))%H
 out=(t.diff(y)-w*t)%H
 cols.append([out.get((i,),F.zero) for i in range(6)])
from sympy.polys.matrices.dense import ddm_berk
mat=[[cols[j][i] for j in range(6)] for i in range(6)]
g=[x[0] for x in ddm_berk(mat,F)];print('g',g)
Z,z=ring('z',F);G=sum((Z(c)*z**(6-i) for i,c in enumerate(g)),Z.zero)
Gshift=G.compose(z,z-1);res=G.resultant(Gshift);print('resultant',res)
