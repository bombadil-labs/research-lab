import itertools,json
rows=[]
for n in range(1,9):
    def edge(a,b): return tuple(sorted((a,b)))
    def boundary(t): return {edge(a,b) for a,b in itertools.combinations(t,2)}
    ts=[boundary((0,i,i+1)) for i in range(1,n+1)]
    protected={edge(0,i) for i in range(2,n+1)}
    K=ts[0]
    candidates=[]
    for flags in itertools.product([0,1],repeat=n-1):
        delta=set(K)
        for flag,t in zip(flags,ts[1:]):
            if flag: delta^=t
        candidates.append((flags,delta))
    allowed=[(f,d) for f,d in candidates if not d&protected]
    assert len(allowed)==1 and len(allowed[0][1])==n+2
    assert min(len(d) for f,d in candidates)==3
    assert edge(1,2) in K and all(edge(1,2) not in t for t in ts[1:])
    for _,d in candidates:
        assert all(sum(v in e for e in d)%2==0 for v in range(n+2))
    rows.append({'n':n,'candidates':len(candidates),'protected_feasible':len(allowed),'protected_min':len(allowed[0][1]),'unprotected_min':min(len(d) for _,d in candidates),'alternate_lift_min':0})
print(json.dumps({'rows':rows,'assignments':sum(r['candidates'] for r in rows)},indent=2))
