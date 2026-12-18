# Exact witness replay (stdlib; not the vectorized full census implementation).
from collections import Counter
from math import log2
F,G=765,1995
W=4
def bit(r,x,n,k):
    return (r>>sum(((x>>((k+j)%n))&1)<<j for j in range(W)))&1
def pairs(r,n,k):
    c=Counter((bit(r,x,n,0),bit(r,x,n,k)) for x in range(1<<n))
    return [c[a,b] for a in range(2) for b in range(2)]
def block(r,m):
    c=Counter(sum(((r>>((x>>k)&15))&1)<<k for k in range(m)) for x in range(1<<(m+3)))
    return [c[i] for i in range(1<<m)]
def fiber(r,n):
    c=Counter(sum(bit(r,x,n,k)<<k for k in range(n)) for x in range(1<<n))
    return dict(Counter(c.values()))
for r in (F,G):
    assert all(any(((r>>i)^(r>>(i^(1<<j))))&1 for i in range(16)) for j in range(4))
assert all(((F>>i)^(F>>(i+8)))&1 for i in range(8))
for n in range(1,9):
    for k in range(n):
        a,b=pairs(F,n,k),pairs(G,n,k)
        if n>=4: assert a==b
        print(n,k,a,b)
for k in range(1,4):
    # two outputs using 4+k independent bits, no wrapping inside either window
    n=4+k
    assert pairs(F,n,k)==pairs(G,n,k)==[1<<(n-2)]*4
c=block(G,3)
assert c==[6,10,10,6,10,6,6,10]
assert block(F,3)==[8]*8
delta=sum(v/64*log2(v/8) for v in c)
print('delta',delta,'gap',delta/3)
for n in range(4,13):
    print(n,fiber(F,n),fiber(G,n))
