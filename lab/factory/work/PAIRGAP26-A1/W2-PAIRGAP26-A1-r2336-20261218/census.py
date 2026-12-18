import numpy as np, json, math, time
from collections import defaultdict, Counter
start=time.monotonic()
cost=Counter(); cap=100_000_000

def charge(k,n):
    if sum(cost.values())+n>cap: raise RuntimeError('cap before '+k)
    cost[k]+=n

def idx_ring(n,w,k):
    x=np.arange(1<<n,dtype=np.uint32)
    return sum(((x>>((k+j)%n))&1)<<j for j in range(w)).astype(np.intp)

def lut(rules,w):
    return ((rules[:,None]>>np.arange(1<<w,dtype=np.uint32))&1).astype(np.uint8)

def sig(l,w):
    # Marginal and 11 counts determine all four ordered counts by stationarity.
    cols=[l.sum(axis=1,dtype=np.int32)]
    meta=[['open_marginal',w,0]]
    def pair(n,k,a,b,kind):
        charge('pair_counts',2*len(l)*len(a))
        cols.append((l[:,a]&l[:,b]).sum(axis=1,dtype=np.int32));meta.append([kind,n,k])
    for k in range(1,w):
        n=w+k;x=np.arange(1<<n,dtype=np.intp);pair(n,k,x&((1<<w)-1),(x>>k)&((1<<w)-1),'open')
    for n in range(w,2*w-1):
        a=idx_ring(n,w,0)
        for k in range(1,n): pair(n,k,a,idx_ring(n,w,k),'ring')
    return np.stack(cols,axis=1),meta

def open_counts(rule,w,m):
    # Direct exact enumeration of the same labelled de Bruijn paths, using all initial vertices and appended bits.
    n=m+w-1;x=np.arange(1<<n,dtype=np.uint32);y=np.zeros(len(x),dtype=np.uint32)
    charge('rate_certificate',m*len(x))
    for k in range(m):y|=((rule>>((x>>k)&((1<<w)-1)))&1)<<k
    return np.bincount(y,minlength=1<<m).tolist()

def ring_counts(rule,w,n,k):
    a=idx_ring(n,w,0);b=idx_ring(n,w,k)
    charge('diagnostic',2*len(a))
    return np.bincount(2*((rule>>a)&1)+((rule>>b)&1),minlength=4).tolist()

def H(c):
    den=sum(c);return -sum((v/den)*math.log2(v/den) for v in c if v)

def fiber(rule,w,n):
    y=np.zeros(1<<n,dtype=np.uint32)
    charge('diagnostic',n*len(y))
    for k in range(n):y|=(((rule>>idx_ring(n,w,k))&1).astype(np.uint32))<<k
    c=np.bincount(y,minlength=1<<n);return {'image_size':int((c>0).sum()),'max_fiber':int(c.max()),'residual_bits':n-H(c.tolist()),'fiber_histogram':dict(Counter(int(v) for v in c if v))}

out={'widths':[],'witness':None,'aliases':[],'controls':[]}
for w in (2,3,4):
    rules=np.arange(1<<(1<<w),dtype=np.uint32);l=lut(rules,w);charge('preparation',l.size)
    indices=np.arange(1<<w);essential=[];permutive=[]
    for j in range(w):
        a=indices[(indices&(1<<j))==0];b=a|(1<<j)
        charge('preparation',2*len(l)*len(a));different=l[:,a]!=l[:,b];essential.append(different.any(axis=1));permutive.append(different.all(axis=1))
    full=np.all(essential,axis=0);end=permutive[0]|permutive[-1];eligible=rules[full];e=l[full];israte=end[full];signatures,meta=sig(e,w)
    groups=defaultdict(list)
    for i,row in enumerate(signatures):groups[tuple(map(int,row))].append(i)
    # Also record open-only groups split by finite rings.
    opens=defaultdict(set)
    for key in groups:opens[key[:w]].add(key)
    split=sum(len(v)>1 for v in opens.values())
    cross=[];matched=0;fullratepairs=0
    for key,ids in groups.items():
        if len(ids)>1:matched+=len(ids)
        controls=[i for i in ids if israte[i]];others=[i for i in ids if not israte[i]]
        if len(controls)>1:fullratepairs+=len(controls)*(len(controls)-1)//2
        if controls and others:cross.extend((int(eligible[i]),int(eligible[controls[0]]),key) for i in others)
    cross.sort(); info={'w':w,'tables':len(rules),'essential':len(eligible),'endpoint_permutive':int(israte.sum()),'signature_classes':len(groups),'matched_tables':matched,'open_classes_split_by_short_rings':split,'fullrate_pairs':fullratepairs,'nonpermutive_matched_to_fullrate':len(cross),'rate_tests':0,'nonuniform_candidates':0}
    for g,f,key in cross:
        for m in range(3,9):
            c=open_counts(g,w,m);info['rate_tests']+=1
            if len(set(c))!=1:
                info['nonuniform_candidates']+=1
                if out['witness'] is None:
                    out['witness']={'w':w,'fullrate_rule':f,'deficient_rule':g,'signature':list(key),'signature_metadata':meta,'m':m,'block_counts':c,'denominator':sum(c),'delta':m-H(c),'rate_gap_lower':(m-H(c))/m,'fullrate_block_counts':open_counts(f,w,m)}
                break
    out['widths'].append(info)
# Negative controls at witness width: constant/single-coordinate support mismatch, biased AND signature, affine matched.
if out['witness']:
    z=out['witness'];w=z['w'];f=z['fullrate_rule'];g=z['deficient_rule']
    z['tables_lsb_first']={str(r):[(r>>i)&1 for i in range(1<<w)] for r in (f,g)}
    z['ring_pair_counts']={str(n):{str(k):{'f':ring_counts(f,w,n,k),'g':ring_counts(g,w,n,k)} for k in range(n)} for n in range(1,2*w+1)}
    z['alias_failures']=[(n,k,v) for n,d in z['ring_pair_counts'].items() if int(n)<w for k,v in d.items() if v['f']!=v['g']]
    assert all(v['f']==v['g'] for n,d in z['ring_pair_counts'].items() if int(n)>=w for v in d.values())
    z['finite_fibers']={str(n):{'f':fiber(f,w,n),'g':fiber(g,w,n)} for n in range(w,min(12,2*w+4)+1)}
    affine=sum(((i.bit_count()&1)<<i) for i in range(1<<w));affine2=affine^((1<<(1<<w))-1)
    out['controls']=[{'constant':0,'actual_support':[]},{'single_coordinate':sum(((i&1)<<i) for i in range(1<<w)),'actual_support':[0]},{'biased_AND':1<<((1<<w)-1),'marginal_ones':1,'witness_marginal_ones':z['signature'][0]},{'affine':affine,'complement':affine2,'all_ring_pairs_equal':all(ring_counts(affine,w,n,k)==ring_counts(affine2,w,n,k) for n in range(w,2*w+1) for k in range(n)),'both_endpoint_permutive':True}]
out['cost']=dict(cost);out['total_counted']=sum(cost.values());out['elapsed_seconds']=time.monotonic()-start
print(json.dumps(out,indent=2))
