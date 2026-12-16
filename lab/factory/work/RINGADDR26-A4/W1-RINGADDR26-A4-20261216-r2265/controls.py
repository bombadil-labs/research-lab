"""Exact author controls for f=z+1, monomial p and q. No timing claim."""
import json

def J(e,l): return e-(1<<(l-1).bit_length()) if l else e

def one(e,a): return max(max(0,min(e,a+J(e,l),J(e,max(0,l-a)))-(e-l)) for l in range(1,e+1))

def arithmetic(e,a):
    # all first-hit path cosets, compressed by depth, parity, and ideal inclusion
    j=0
    for l in range(1,e+1):
        h=(l+a-1)//a
        if h%2: j=max(j,min(e,h*a+J(e,l))-(h-1)*a-(e-l))
        even=J(e,l); odd=-1
        for k in range(1,(e-l)//a+1):
            b=min(e,k*a+J(e,l+k*a))
            if k%2: odd=max(odd,b)
            else: even=max(even,b)
        if odd>=0:
            j=max(j,odd-(e-a),min(odd,even)-(e-l-a))
    return j

def orbit(e,a,j):
    size=1<<e; mask=size-1
    def z(x): return (x^(x<<1))&mask
    def zm(x,k):
        for _ in range(k): x=z(x)
        return x
    def depth(x):return e-((x&-x).bit_length()-1) if x else 0
    def p(x):return (x<<a)&mask
    def q(x):return (x<<j)&mask
    rep=[-1]*size; twist=[0]*size; rs=[]
    for x in range(size):
        if rep[x]>=0:continue
        rs.append(x); y=x;k=0
        while rep[y]<0:
            rep[y]=x;twist[y]=k;k+=1;y=z(y)
        assert y==x
    # A[x] = center mod f^b; F(x) as zero coset
    A={x:(0,J(e,depth(x))) for x in rs}
    order=sorted(rs,key=depth,reverse=True)
    for x in order:
        if not x:continue
        c,b=A[x];y=p(x);r=rep[y];k=twist[y]
        d=zm(q(x)^p(c),(-k)%e);g=min(e,a+b)
        c0,b0=A[r]
        if (c0^d)&((1<<min(g,b0))-1):return False,len(rs),None
        if g>b0:A[r]=(d&((1<<g)-1),g)
    # choose one output per orbit, lifting from the root to leaves
    D={0:0}
    for x in reversed(order):
        if not x:continue
        y=p(x);c,b=A[x];rhs=zm(D[rep[y]],twist[y])^q(x)
        assert rhs&((1<<a)-1)==0
        v=rhs>>a
        common=min(b,e-a)
        assert ((v^c)&((1<<common)-1))==0
        v|=c&~((1<<(e-a))-1)
        assert ((v^c)&((1<<b)-1))==0
        D[x]=v
    table=[zm(D[rep[x]],twist[x]) for x in range(size)]
    assert table[0]==0
    assert all(table[z(x)]==z(table[x]) and (table[p(x)]^p(table[x]))==q(x) for x in range(size))
    return True,len(rs),size

def direct(e,a,j):
    # all output bits for all nonzero states; original equations, no orbit reduction
    size=1<<e; mask=size-1; rhsbit=1<<((size-1)*e); piv={}
    def v(x,b):return 1<<((x-1)*e+b) if x and 0<=b<e else 0
    def add(row):
        while row& (rhsbit-1):
            k=(row&(rhsbit-1)).bit_length()-1
            if k not in piv:piv[k]=row;return True
            row^=piv[k]
        return not row
    for x in range(1,size):
        zx=(x^(x<<1))&mask; px=(x<<a)&mask; qx=(x<<j)&mask
        for b in range(e):
            if not add(v(zx,b)^v(x,b)^v(x,b-1)):return False
            if not add(v(px,b)^v(x,b-a)^(rhsbit if qx>>b&1 else 0)):return False
    return True

if __name__=='__main__':
    small=0
    for e in [2,4,8]:
        for a in range(1,e):
            t=arithmetic(e,a)
            for j in range(e+1):
                o=orbit(e,a,j)[0];d=direct(e,a,j)
                assert o==d==(j>=t),(e,a,j,t,o,d)
                small+=1
    large=[]
    for j in [4,5]:
        result=orbit(16,5,j)
        assert result[0]==(j>=arithmetic(16,5))
        large.append(dict(e=16,a=5,j=j,single_input_threshold=one(16,5),path_threshold=arithmetic(16,5),feasible=result[0],orbits=result[1],verified_witness_states=result[2]))
    print(json.dumps({'small_matched_direct_orbit_arithmetic':small,'targeted_deeper':large,'square_zero_e8_a5':arithmetic(8,5),'cycle_only_failure_e2_a1':arithmetic(2,1)},indent=2))
