from collections import Counter
E={'a':(0,0),'b':(0,1),'c':(1,0),'d':(1,1)}
C=[(),(('a',),),(('d',),),(('a',),('d',)),(('b','c'),)]
def canon(c):return min(c[i:]+c[:i] for i in range(len(c)))
def vertices(w):return [0]+[E[e][1] for e in w]
def move(w,cs):
 vs=vertices(w);seen={};idx={E[e][0]:c for c in cs for e in c}
 for j,v in enumerate(vs):
  if v in idx:
   c=idx[v];k=next(k for k,e in enumerate(c) if E[e][0]==v);rot=c[k:]+c[:k]
   return w[:j]+rot+w[j:],tuple(x for x in cs if x!=c)
  if v in seen:
   i=seen[v];return w[:i]+w[j:],tuple(sorted(cs+(canon(w[i:j]),)))
  seen[v]=j
 return w,cs
for weights in [(1,1,1,1),(2,1,3,2)]:
 deg=dict(zip(E,weights));total=paired=fixed=0;hist=Counter();signed=Counter()
 def visit(w,v,d):
  global total,paired,fixed
  if v==1:
   for cs in C:
    cs=tuple(sorted(cs));n=d+sum(deg[e] for c in cs for e in c)
    if n>8:continue
    total+=1;y=move(w,cs);assert move(*y)==(w,cs);assert Counter(w+sum(cs,()))==Counter(y[0]+sum(y[1],()));assert vertices(y[0])[-1]==1
    if y==(w,cs):fixed+=1;assert w==('b',) and not cs
    else:paired+=1;assert (len(cs)-len(y[1]))%2==1
    signed[n]+=(-1)**len(cs);hist[n]+=1
  for e,(a,b) in E.items():
   if a==v and d+deg[e]<=8:visit(w+(e,),b,d+deg[e])
 visit((),0,0);assert {k:v for k,v in signed.items() if v}=={1:1};print(weights,total,paired,fixed,dict(sorted(hist.items())))
