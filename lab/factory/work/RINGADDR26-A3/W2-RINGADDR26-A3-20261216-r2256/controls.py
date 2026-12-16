# F2[f]/f^8, z=1+f, p=f^5; direct truth-map constraints.
E=8; n=1<<E; mask=n-1; a=5
z=lambda x: x^((x<<1)&mask)
p=lambda x:(x<<a)&mask

def direct(j):
    basis={}; count=0
    def row(indices,rhs):
        nonlocal count
        count+=1
        m=0
        for x,b in indices:
            if x and 0<=b<E:m^=1<<((x-1)*E+b)
        while m:
            k=m.bit_length()-1
            if k not in basis:
                basis[k]=(m,rhs);return True
            u,v=basis[k];m^=u;rhs^=v
        return not rhs
    for x in range(1,n):
        for b in range(E):
            if not row([(z(x),b),(x,b),(x,b-1)],0):return False,count,len(basis)
            if not row([(p(x),b),(x,b-a)], ((x<<j)>>b)&1):return False,count,len(basis)
    return True,count,len(basis)

def rp(l):return 1<<(l-1).bit_length()
def v(x):return E if not x else (x&-x).bit_length()-1
# Independent explicit orbit assignment, for square-zero p.
def witness(j):
    D={0:0}; q=lambda x:(x<<j)&mask
    def orbit(x):
        o=[];y=x
        while y not in o:o.append(y);y=z(y)
        return o
    def put(x,y):
        for w in orbit(x):D[w]=y;y=z(y)
    def fixed(x,y):
        for _ in orbit(x):y=z(y)
        return y
    def ok(x,y):return fixed(x,y)==y
    # image nonzero first, then remainder of kernel, then leaves
    for x in sorted({p(i) for i in range(n)}-{0}):
        if x in D:continue
        pre=[i for i in range(n) if p(i)==x]
        y=next((y for y in range(n) if ok(x,y) and p(y)==q(x) and all((y^q(i))&((1<<a)-1)==0 for i in pre)),None)
        if y is None:return None
        put(x,y)
    for x in range(1,n):
        if x in D or p(x):continue
        y=next((y for y in range(n) if ok(x,y) and p(y)==q(x)),None)
        if y is None:return None
        put(x,y)
    for x in range(1,n):
        if x in D:continue
        y=next((y for y in range(n) if ok(x,y) and p(y)==(D[p(x)]^q(x))),None)
        if y is None:return None
        put(x,y)
    assert len(D)==n
    assert all(D[z(x)]==z(D[x]) and D[p(x)]^p(D[x])==q(x) for x in range(n))
    return D
for j in [3,4,5]:
    w=witness(j);print('j',j,'direct',direct(j),'orbit witness',w is not None,'checked states',len(w) if w else 0)
for a2 in [4,5,6,7]:
    bounds=[max(0,min(l,min(a2+E-rp(l), E if l<=a2 else E-rp(l-a2), E)-(E-l))) for l in range(1,E+1)]
    print('a',a2,'bounds',bounds,'max',max(bounds))
