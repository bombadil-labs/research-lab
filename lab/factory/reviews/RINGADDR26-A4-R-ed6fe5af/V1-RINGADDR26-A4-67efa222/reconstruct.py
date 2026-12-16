import json, random

def mulraw(x,y):
 r=0
 while y:
  if y&1:r^=x
  x<<=1;y>>=1
 return r

def divrem(x,f):
 q=0
 while x and x.bit_length()>=f.bit_length():
  k=x.bit_length()-f.bit_length();q^=1<<k;x^=f<<k
 return q,x

def power(f,k):
 r=1
 for _ in range(k):r=mulraw(r,f)
 return r

def ring(f,e):
 mod=power(f,e); n=1<<(mod.bit_length()-1)
 def mul(x,y):return divrem(mulraw(x,y),mod)[1]
 def val(x):
  if not x:return e
  v=0
  while v<e:
   q,r=divrem(x,f)
   if r:break
   x=q;v+=1
  return v
 return n,mul,val

def ceilpow(h):return 1<<(h-1).bit_length()
def stab(e,v):return max(0,e-ceilpow(e-v))
def formula(e,a,j):
 if a==e:return j==e
 if a==0:raise ValueError('unit excluded')
 for v in range(e):
  k=(e-v+a-1)//a
  if k%2 and min(e,v+(k-1)*a+j)<min(e,k*a+stab(e,v)):
   return False,('root',v,k)
 for v in range(e):
  even=stab(e,v);odd=None
  for k in range(1,v//a+1):
   b=min(e,k*a+stab(e,v-k*a))
   if k%2:
    if min(e,e-a+j)<b:return False,('spread',v,k)
    odd=max(odd or 0,b)
   else:even=max(even,b)
  if odd is not None and min(e,v-a+j)<min(even,odd):return False,('parity',v,even,odd)
 return True,None

def orbit_solver(f,e,p,q):
 n,mul,val=ring(f,e)
 reps=[];where={};z=2
 for x in range(n):
  if x in where:continue
  orb=[];y=x
  while y not in where:
   where[y]=(x,len(orb));orb.append(y);y=mul(z,y)
  assert y==x
  reps.append((x,len(orb)))
 shifts={0:list(range(n))}
 def shift(t):
  if t not in shifts:
   shifts[t]=[mul(z,y) for y in shift(t-1)]
  return shifts[t]
 domains={x:({0} if x==0 else {d for d in range(n) if shift(length)[d]==d}) for x,length in reps}
 pm=[mul(p,d) for d in range(n)]
 for x,length in sorted(reps,key=lambda t:val(t[0])):
  if x==0:continue
  y,t=where[pm[x]];qx=mul(q,x)
  allowed={pm[d]^qx for d in domains[x]}
  domains[y].intersection_update(d for d in tuple(domains[y]) if shift(t)[d] in allowed)
  if not domains[y]:return False
 return all(domains.values())

def run():
 rng=random.Random(2268);cases=[]
 for f,e in [(3,2),(3,4),(3,8),(7,2),(7,4)]:
  n,mul,val=ring(f,e)
  if f==3 and e<=4:
   pairs=[(p,q) for p in range(1,n) if val(p)>0 for q in range(n)]
  else:
   pairs=[(power(f,a),0 if j==e else power(f,j)) for a in range(1,e) for j in range(e+1)]
   for _ in range(45):
    p=rng.choice([x for x in range(1,n) if val(x)>0]);q=rng.randrange(n);pairs.append((p,q))
  mismatch=[];yes=0;unit_factor_cases=0
  for p,q in pairs:
   a,j=val(p),val(q)
   pred,why=formula(e,a,j);actual=orbit_solver(f,e,p,q)
   yes+=actual
   unit_factor_cases+=(p!=power(f,a) or (q!=0 and q!=power(f,j)))
   if pred!=actual:mismatch.append(dict(p=p,q=q,a=a,j=j,pred=pred,actual=actual,why=why))
  cases.append(dict(f=f,e=e,states=n,cases=len(pairs),feasible=yes,nonmonomial=unit_factor_cases,mismatches=mismatch))
 targeted=[dict(e=16,a=5,j=j,result=formula(16,5,j)) for j in range(3,6)]
 print(json.dumps(dict(cases=cases,targeted=targeted),indent=2))
if __name__=='__main__':run()
