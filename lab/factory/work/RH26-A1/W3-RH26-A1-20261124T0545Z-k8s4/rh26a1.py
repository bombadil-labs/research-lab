import json
from math import comb
P=[3,5,7,11,13,17,19,23,31]
N=129
# Sparse monomials x^i y^j, j in {0,1}.
def d(poly,p=None):
    out={}
    def add(i,j,c):
        k=(i,j); v=out.get(k,0)+c
        if p: v%=p
        if v: out[k]=v
        elif k in out: del out[k]
    for (i,j),c in poly.items():
        if not j:
            if i: add(i-1,1,i*c)
        else:
            if i: add(i-1,0,i*c)
            add(i+3,0,-(i+2)*c)
    return out

def power(poly,n,p=None):
    for _ in range(n): poly=d(poly,p)
    return poly

def vp(a,p):
    if a==0: return None # infinity, not a finite sentinel
    a=abs(a); v=0
    while a%p==0: v+=1; a//=p
    return v

def vf(n,p):
    s=0
    while n: n//=p; s+=n
    return s

def main():
    a=[0]*(N+1); a[1]=1
    for n in range(N-1):
        a[n+2]=-2*sum(comb(n,i)*comb(n-i,j)*a[i]*a[j]*a[n-i-j]
                      for i in range(1,n+1,4) for j in range(1,n-i+1,4))
    assert all(bool(a[n])==(n%4==1) for n in range(N+1))
    cross=[]
    for n in range(18):
        b=sum(c for (i,j),c in power({(1,0):1},n).items() if i==0)
        assert b==a[n]; cross.append(str(b))
    assert [a[n] for n in [1,5,9,13,17]]==[1,-12,3024,-4390848,21224560896]
    rows=[]; prime_checks=[]; summary=[]
    for p in P:
        c=a[p]%p; x=power({(1,0):1},p,p); y=power({(0,1):1},p,p)
        assert x==({(0,1):c} if c else {})
        assert y==({(3,0):(-2*c)%p} if c else {})
        assert bool(c)==(p%4==1)
        assert all((a[n+p-1]-c*a[n])%p==0 for n in range(1,N-p+2))
        prime_checks.append(dict(p=p,Ap_mod_p=c,delta_p_x=sorted([i,j,v] for (i,j),v in x.items()),delta_p_y=sorted([i,j,v] for (i,j),v in y.items())))
        rr=[]
        for n in range(1,N+1,4):
            v=vp(a[n],p); b=n//p; h=n*p//(p*p-1)
            r=dict(n=n,p=p,valuation=v,first_bound=b,height_bound=h,factorial_valuation=vf(n,p),strict_first=v>b,strict_height=v>h)
            if p%4==3: assert v>=h>=b
            else: assert v==0
            rr.append(r)
        rows.extend(rr)
        summary.append(dict(p=p,rows=len(rr),strict_first=sum(r['strict_first'] for r in rr),strict_height=sum(r['strict_height'] for r in rr),height_improves=sum(r['height_bound']>r['first_bound'] for r in rr),first_improvement=next((r for r in rr if r['height_bound']>r['first_bound']),None),max_extra=max(r['valuation']-r['height_bound'] for r in rr)))
    return dict(primes=prime_checks,summary=summary,rows=rows,coefficients=[dict(n=n,signed=str(a[n]),absolute=str(abs(a[n]))) for n in range(N+1)],symbolic_crosscheck=cross)

if __name__=='__main__':
    print(json.dumps(main(),indent=2))
