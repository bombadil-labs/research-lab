import itertools as it, random, json
from math import gcd

def add(A,B,n):
    return {((x+u)%n,(y+v)%n) for x,y in A for u,v in B}
def span(cols,n):
    S={(0,0)}
    for x,y in cols:
        S=add(S,{(k*x%n,k*y%n) for k in range(n)},n)
    return S
def ratio(a,b):
    assert b and a%b==0
    return a//b
def defect(L,M,f,n,S=None):
    image=lambda A:{f(z) for z in A}
    ker=lambda A:{z for z in A if f(z)==0}
    S=add(L,M,n) if S is None else S
    return ratio(len(image(L)&image(M)),len(image(L&M))),ratio(len(ker(S)),len(add(ker(L),ker(M),n)))
rows=[]; direct=0; controls=0
for p in (2,3,5):
    for r in (1,2,3):
        n=p**r; V=set(it.product(range(n),repeat=2)); f=lambda z:z[0]
        for a,b in it.product(range(r+1),repeat=2):
            L={(x,y) for x,y in V if (x-y)%p**a==0}; M={(x,y) for x,y in V if y%p**b==0}
            # (1,1) in L, (1,0) in M generate V.
            q=defect(L,M,f,n,V); assert q==(p**min(a,b),)*2
            if n<=25:
                assert add(L,M,n)==V; direct+=1
            rows.append([p,r,a,b,*q])
        # Nested controls (full group and coordinate line); injective and zero maps.
        A=span([(1,1)],n); B=span([(1,0)],n)
        for L,M,g,S in [(A,V,f,V),(V,A,f,V),(A,B,lambda z:z,V),(A,B,lambda z:0,V)]:
            # For injective f the kernel test below uses zero tuple.
            if g((0,0))==(0,0):
                g=lambda z:z[0]*n+z[1]
            assert defect(L,M,g,n,S)==(1,1); controls+=1
rng=random.Random(2602); random_rows=[]
for p,r in it.product((2,3),(1,2)):
    n=p**r
    for i in range(30):
        cols=[(rng.randrange(n),rng.randrange(n)) for _ in range(4)]
        L,M=span(cols[:2],n),span(cols[2:],n)
        for name,f in [('x',lambda z:z[0]),('x+y',lambda z:sum(z)%n)]:
            q=defect(L,M,f,n); assert q[0]==q[1]
            random_rows.append([p,r,i,cols,name,*q])
crt=[]
for n in (6,36):
    V=set(it.product(range(n),repeat=2)); X={x for x,y in V if (x-y)%2==0 and y%3==0}; Y={(x+y)%n for x,y in V if x%3==0 and y%2==0}
    assert X==Y==set(range(n)); crt.append([n,len(X),len(Y)])
print(json.dumps({'structured':len(rows),'direct_sum':direct,'controls':controls,'random':len(random_rows),'nonzero_random':sum(row[-1]>1 for row in random_rows),'crt':crt,'rows':rows,'random_rows':random_rows},separators=(',',':')))
