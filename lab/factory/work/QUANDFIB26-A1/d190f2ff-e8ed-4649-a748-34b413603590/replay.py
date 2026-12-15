from collections import defaultdict

def mul(x,y,n):
 a,u=x;b,v=y;return ((a+u*b)%n,u*v%n)
def close(gens,n):
 G={(0,1)}; todo=[(0,1)]
 while todo:
  a=todo.pop()
  for b in gens:
   t=mul(a,b,n)
   if t not in G:G.add(t);todo.append(t)
 return G

def kind(G,n):
 L=dict(G); B=(2,L[2]);A=(1,L[1]); P=[(0,1)]
 for i in range(1,n//2+1):P.append(mul(P[-1],B,n))
 if P[-1]!=(0,1) or len(set(P[:-1]))!=n//2:raise AssertionError('B order')
 q=P.index(mul(A,A,n));j=next(i for i,b in enumerate(P[:-1]) if mul(A,B,n)==mul(b,A,n))
 h=n//2
 if j==1:return 'C' if q%2 else 'Ab'
 if j==h-1:return 'D' if q==0 else 'Q'
 if j==1+h//2:return 'M'
 if j==h//2-1:return 'SD'
 raise AssertionError((j,q))

for k in (3,4,5):
 n=2**k; groups=set()
 for u in range(1,n,2):
  for v in range(1,n,4):
   w=(v-1)//2;d=u-1-w
   cond=(2*w*d)%n==0 and ((1+u)*d)%n==0
   G=close([(1,u),(2,v)],n);regular=len(G)==n and len(dict(G))==n
   assert regular==cond,(k,u,v,regular,cond)
   if regular:groups.add(frozenset(G))
 fibers=defaultdict(set)
 for G in groups:
  L=dict(G); typ=kind(G,n)
  assert all(L[(a+L[a]*b)%n]==L[a]*L[b]%n for a in range(n) for b in range(n))
  for s in range(k):
   z=2**s;m=(1+(L[1]-1)*z)%n
   if all((L[a]-1)*z%n==(m-1)*a%n for a in range(n)):
    fibers[s,m].add(typ)
 for s in range(1,k):
  r=k-s
  for m in range(3,n,2):
   got=fibers[s,m]
   if (m-1)%(2**(s+1)):want=set()
   else:
    c=(m-1)//2**s
    if c%4==0:want={'C'}
    elif k==3:want={'Ab','D','Q'}
    elif r==2:want={'Ab','M','D','Q','SD'}
    else:want={'Ab','M'}
   assert got==want,(k,s,m,got,want)
 print(k,'regular pairs',len(groups),'nontrivial nonunit fibers', {key:sorted(v) for key,v in fibers.items() if key[0] and key[1]!=1})
