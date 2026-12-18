import numpy as np, json, hashlib, math
from collections import Counter
from itertools import product

def H(c):
    a=np.asarray(c,dtype=np.float64); a=a[a>0]; p=a/a.sum(); return float(-np.dot(p,np.log2(p)))

def labels(x):
    _,ix,inv,c=np.unique(x,return_index=True,return_inverse=True,return_counts=True)
    canon=np.empty(len(ix),dtype=np.int64); canon[np.argsort(ix)]=np.arange(len(ix)); return canon[inv],c

def hist_hash(x,c):
    return hashlib.sha256(np.column_stack((x,c)).astype('<u8').tobytes()).hexdigest()

def model(n):
    x=np.arange(1<<n,dtype=np.int64); e=x.copy()
    for off in [0,2]:
        z=e.copy()
        for i in range(0,n,4):
            a,b,c=[(off+i+j)%n for j in range(3)]
            z^=(((e>>a)&(e>>b)&1)<<c)
        e=z
    assert len(np.unique(e))==len(x)
    # zero maps to zero; nonlinearity witness 1,2
    assert e[3] != (e[1]^e[2])
    assert any(int(e[1<<i]).bit_count()!=1 for i in range(n)) or e[3].bit_count()!=2
    return x,e

def sensor(x,n,b,o):
    y=np.zeros_like(x)
    for k in range(n//b):
        a=sum((x>>((o+k*b+j)%n))&1 for j in range(b))
        y=y*(b+1)+a
    return y

def cell(x,e,n,b,o):
    y=sensor(x,n,b,o); base=int(y.max())+1
    _,marg=np.unique(y,return_counts=True); h=H(marg); d=[]; dig=[]; xt=x.copy(); zc=[]
    for t in range(17):
        yt=y[xt]; _,mc=np.unique(yt,return_counts=True); assert np.array_equal(marg,mc)
        k,c=np.unique(y*base+yt,return_counts=True); val=H(c)-h; d.append(val); dig.append(hist_hash(k,c)); zc.append(len(k)==len(marg)); assert (abs(val)<1e-10)==zc[-1]; xt=e[xt]
    p,c=labels(y); A=[H(c)]; sizes=[len(c)]; fixed=None
    for t in range(1,129):
        q,c=labels(y*(1<<n)+p[e]); A.append(H(c)); sizes.append(len(c)); assert len(c)>=sizes[-2]
        # actual refinement direction: (old class,new class) count equals new class count
        assert len(np.unique(p*(1<<n)+q))==len(c)
        if np.array_equal(p,q): fixed=t; p=q; break
        p=q
    mult=Counter(map(int,np.bincount(p))); witness=None
    idx=np.argsort(p,kind='stable'); j=np.flatnonzero(p[idx[:-1]]==p[idx[1:]])
    if len(j): witness=[int(idx[j[0]]),int(idx[j[0]+1])]
    return {'H0':h,'D':d,'d':[v/h for v in d],'joint_sha256':dig,'factor_lags':[i for i,z in enumerate(zc) if z],'A':A,'classes':sizes,'fixed_at':fixed,'U_or_upper':n-A[-1],'size_hist':dict(sorted(mult.items())),'collision':witness}

def fits(c):
    t=np.arange(1,17); grid=np.arange(17); rows=[]
    for z in np.arange(9)/4:
        train=np.abs(np.array(c[4]['d'])[1:]-np.interp(t*(2/4)**z,grid,c[2]['d']))
        pred=(np.interp(t*(2/8)**z,grid,c[2]['d'])+np.interp(t*(4/8)**z,grid,c[4]['d']))/2
        err=np.abs(np.array(c[8]['d'])[1:]-pred)
        rows.append([float(z),float(train.mean()),float(err.mean()),float(train[:8].mean()),float(err[:8].mean())])
    m=min(r[1] for r in rows); best=next(r for r in rows if r[1]<=m+1e-12)
    return {'rows_z_train_test_train8_test8':rows,'selected_z':best[0],'passes':best[2]<=.10 and best[2]<=rows[0][2]-.02 and best[2]<=rows[4][2]-.02 and best[0] not in (0,1)}

def calibration():
    xs=list(product(range(2),repeat=3)); ys=[(a^b,b^c,c^a) for a,b,c in xs]
    assert all(Counter((x[i],x[j]) for x in xs)==Counter((x[i],x[j]) for x in ys) for i,j in product(range(3),repeat=2))
    return {'ordered_pairs_equal':9,'full_history_classes':[len(set(xs)),len(set(ys))],'U':[0,1],'complement_witness':[[0,0,0],[1,1,1]]}

out={'calibration':calibration(),'nonlinear':{}}
for n in (8,16):
    x,e=model(n)
    for o in (0,1):
        cs={b:cell(x,e,n,b,o) for b in (2,4,8)}
        # verify nested observations pointwise using block sums explicitly
        for b in (2,4):
            digits=[sum((x>>((o+k*b+j)%n))&1 for j in range(b)] for k in range(n//b)]
            v=np.zeros_like(x)
            for k in range(0,len(digits),2):v=v*(2*b+1)+digits[k]+digits[k+1]
            assert np.array_equal(v,sensor(x,n,2*b,o))
        out['nonlinear'][f'N{n}o{o}']={'cells':cs,'fits':fits(cs)}
# only primary N16o0 selects z; other rows are diagnostics, comparison uses same z
z=out['nonlinear']['N16o0']['fits']['selected_z']
for v in out['nonlinear'].values():v['frozen_z_row']=next(row for row in v['fits']['rows_z_train_test_train8_test8'] if row[0]==z)
print(json.dumps(out,sort_keys=True,indent=2))
