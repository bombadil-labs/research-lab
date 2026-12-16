from itertools import product
from time import perf_counter

def rot(x,k,n):
    k%=n; return ((x<<k)|(x>>(n-k)))&((1<<n)-1)

def mul(p,x,n):
    y=0
    for k in range(n):
        if p>>k&1:y^=rot(x,k,n)
    return y

def constraints(rows,nvars,n):
    # all q simultaneously: last n bits are coefficients of q in the RHS
    piv={}; bad=[]
    mask=(1<<nvars)-1
    for r in rows:
        while r&mask:
            i=(r&mask).bit_length()-1
            if i in piv:r^=piv[i]
            else:piv[i]=r;break
        else:
            if r>>nvars:bad.append(r>>nvars)
    return [q for q in range(1<<n) if all((q&b).bit_count()%2==0 for b in bad)]

def orbit(n,p):
    reps=[]; loc={}; periods=[]
    for x in range(1<<n):
        if x in loc:continue
        r=len(reps);reps.append(x);k=0
        while rot(x,k,n) not in loc:
            loc[rot(x,k,n)]=(r,k);k+=1
        periods.append(k)
    offsets=[]; nv=0
    for r,l in enumerate(periods):
        offsets.append(nv)
        if r:nv+=l
    def var(r,k):return (1<<(offsets[r]+k%periods[r])) if r else 0
    rows=[]
    for r,x in enumerate(reps):
        t,a=loc[mul(p,x,n)]
        for i in range(n):
            row=var(t,i-a)
            for k in range(n):
                if p>>k&1:row^=var(r,i-k)
            rhs=sum(((rot(x,k,n)>>i)&1)<<k for k in range(n))
            rows.append(row^(rhs<<nv))
    return constraints(rows,nv,n)

def truth(n,p):
    # independent scalar local rule d on every nonzero configuration;
    # coordinate zero of D(x) is d(x); coordinate i is d(S^-i x).
    nv=(1<<n)-1
    def var(x):return 1<<(x-1) if x else 0
    rows=[]
    for x in range(1<<n):
        r=var(mul(p,x,n))
        for k in range(n):
            if p>>k&1:r^=var(rot(x,k,n))
        rhs=sum((rot(x,k,n)&1)<<k for k in range(n))
        rows.append(r^(rhs<<nv))
    return constraints(rows,nv,n)

def main():
    for n in (2,3,4,5,6,8):
        ps=list(range(1<<n)) if n<=5 else [0,1,2,3,5,7,9,15,(1<<n)-1]
        good=0; h=[]; targets=0; start=perf_counter()
        for p in ps:
            a=orbit(n,p);b=truth(n,p);assert a==b,(n,p,a,b)
            targets+=len(a);good+=1
            if p==3:h=a
            if p and not p&(p-1):assert a==[0]
        assert (3 in h)==(n&(n-1)==0)
        print(n,good,len(ps)*(1<<n),targets,h,round(perf_counter()-start,3))
if __name__=='__main__':main()
