# Independent F2[t]/t^e check; shift multiplication 1+t.
def sh(x,e): return (x^(x<<1))&((1<<e)-1)
def pred(e,a,b):
    ceil2=lambda n:1<<(n-1).bit_length()
    return b>=2*a-e and all(b+v>=min(a,e-ceil2(e-a-v)) for v in range(e-a)) and all(b+v>=min(e,a+e-ceil2(e-v)) for v in range(e-a,e))
def solve(e,a,b):
    mask=(1<<e)-1; orb={0:(-1,0)}; reps=[]
    for x in range(1,1<<e):
        if x in orb: continue
        j=len(reps); y=x; k=0
        while y not in orb:
            orb[y]=(j,k);y=sh(y,e);k+=1
        assert y==x;reps.append((x,k))
    def vec(x):
        j,k=orb[x]
        if j<0:return [0]*e
        v=[1<<(j*e+i) for i in range(e)]
        for _ in range(k):v=[v[i]^(v[i-1] if i else 0) for i in range(e)]
        return v
    rows={}
    def add(row,rhs):
        while row:
            k=row.bit_length()-1
            if k not in rows:rows[k]=(row,rhs);return True
            t,r=rows[k];row^=t;rhs^=r
        return rhs==0
    for x,k in reps:
        v=vec(x);w=v[:]
        for _ in range(k):w=[w[i]^(w[i-1] if i else 0) for i in range(e)]
        if not all(add(c^d,0) for c,d in zip(v,w)):return False
    for x in range(1,1<<e):
        v=vec(x);w=vec((x<<a)&mask);rhs=(x<<b)&mask
        for i in range(e):
            if not add(w[i]^(v[i-a] if i>=a else 0),(rhs>>i)&1):return False
    return True
if __name__=='__main__':
    count=0
    for e in (2,4,8):
        for a in range(e//2,e):
            ok=[]
            for b in range(e+1):
                got=solve(e,a,b); want=pred(e,a,b); assert got==want,(e,a,b,got,want);count+=1
                if got:ok.append(b)
            print(e,a,min(ok),ok)
    print('exact systems',count)
    for e in (16,32): print('predicted',e,[(a,next(b for b in range(e+1) if pred(e,a,b))) for a in range(e//2,e)])
