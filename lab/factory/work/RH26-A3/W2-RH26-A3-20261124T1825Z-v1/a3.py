import itertools,json,collections
RULES=(54,90,110,150); NS=(6,8,12); HS=('1','l','c','lc')
def coeff(rule):
    a=[(rule>>m)&1 for m in range(8)]
    for bit in (1,2,4):
        for m in range(8):
            if m&bit:a[m]-=a[m^bit]
    return a
def D(s):return tuple(s[(i+1)%len(s)]-s[i] for i in range(len(s)))
def E(s,a):
    return tuple(sum(a[m]*(l if m&4 else 1)*(c if m&2 else 1)*(r if m&1 else 1) for m in range(8)) for i,c in enumerate(s) for l,r in [(s[i-1],s[(i+1)%len(s)])])
def G(s,a):return tuple(x-y for x,y in zip(D(E(s,a)),E(D(s),a)))
def val(g,r):return next((k for k in range(r) if any(x%(2**(k+1)) for x in g)),r)
def mask(g):return sum((v%2)<<i for i,v in enumerate(g))
def span(xs):
    S={0}
    for x in xs:S|={y^x for y in S}
    return S
def unit(m):return [int(i==m) for i in range(8)]
rows=[]; assertions=0
for rule in RULES:
 a=coeff(rule)
 for m in range(8):
    assert E(((m>>2)&1,(m>>1)&1,m&1),a)[1]==(rule>>m)&1;assertions+=1
 for n in NS:
    counts={h:[[0]*(r+1) for r in range(1,5)] for h in ('base',)+HS}; changes={h:[0]*4 for h in HS}; first={}; good=0; obs=collections.Counter(); example={}
    for s in itertools.product((0,1),repeat=n):
        g=G(s,a); ds=D(s)
        def B(x):return tuple((rule>>(4*(x[i-1]%2)+2*(v%2)+x[(i+1)%n]%2))&1 for i,v in enumerate(x))
        assert mask(g)==mask(tuple(x-y for x,y in zip(D(B(s)),B(ds))));assertions+=1
        if mask(g):continue
        good+=1; b=mask([x//2 for x in g]); gens=[mask(G(s,unit(m))) for m in range(8)]; S=span(gens); F=span([gens[0],gens[4],gens[2],gens[6]])
        q=mask([s[i]+s[i-1]*s[(i+1)%n] for i in range(n)])
        assert gens[6]==q and gens[4]==gens[2]==0 and gens[0]==(1<<n)-1;assertions+=1
        obs['declared_nonzero']+=b not in F; obs['all_local_nonzero']+=b not in S; obs['all_local_rank_'+str(len(S).bit_length()-1)]+=1
        if b not in S and 'all_local_nonzero' not in example:example['all_local_nonzero']={'s':s,'g':g,'b':b,'gens':gens}
        for h,m in zip(HS,(0,4,2,6)):
            ap=a.copy();ap[m]+=2; gp=G(s,ap);gh=G(s,unit(m))
            assert all(y-x==2*z for x,y,z in zip(g,gp,gh));assertions+=1
            for r in range(1,5):
                mod=2**r; em=tuple(x%mod for x in E(s,ap)); dm=tuple(x%mod for x in ds)
                assert tuple((x-y)%mod for x,y in zip(D(em),E(dm,ap)))==tuple(x%mod for x in gp);assertions+=1
                v=val(gp,r);counts[h][r-1][v]+=1
                if v!=val(g,r):
                    changes[h][r-1]+=1
                    if h not in first and 0<sum(s)<n:first[h]={'s':s,'g':g,'gp':gp,'r':r}
        for r in range(1,5):
            counts['base'][r-1][val(g,r)]+=1
            mod=2**r;u=3;iv=pow(u,-1,mod);ss=tuple(u*x%mod for x in s)
            def Eu(x):return tuple(u*y%mod for y in E(tuple(iv*z%mod for z in x),a))
            assert tuple((x-y)%mod for x,y in zip(D(Eu(ss)),Eu(D(ss))))==tuple(u*x%mod for x in g);assertions+=1
    rows.append(dict(rule=rule,n=n,coeff=a,conditional=good,counts=counts,changes=changes,witness=first,quotient=dict(obs),quotient_witness=example))
print(json.dumps({'assertions':assertions,'rows':rows},indent=2))
