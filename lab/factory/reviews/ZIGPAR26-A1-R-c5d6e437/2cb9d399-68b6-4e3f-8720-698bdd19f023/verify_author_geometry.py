from collections import defaultdict, Counter
from itertools import combinations, product
import json

def check(n, graph, anchor_glue=True):
    # Independent implementation of the author's stated geometry, no supplied code.
    ports = defaultdict(list)
    for j,(u,v,w) in enumerate(graph):
        ports[u].append(j); ports[v].append(j)
        if anchor_glue: ports[n].append(j)
    faces=[]; owners=[]; anchor=None
    for p in range(n+1):
        ids=ports[p]; d=len(ids); lab={}
        for i,j in enumerate(ids):
            x=3*i+1
            for k,xy in enumerate(((x,1),(x+1,1),(x+1,2),(x,2))):
                assert xy not in lab
                lab[xy]=('port',j,k)
        def v(x,y): return lab.get((x,y),('private',p,x,y))
        for x in range(3*d+3):
            for y in range(3):
                if y==1 and x in {3*i+1 for i in range(d)}: continue
                a,b,c,e=v(x,y),v(x+1,y),v(x+1,y+1),v(x,y+1)
                for k,tri in enumerate(((a,b,c),(a,c,e))):
                    assert len(set(tri))==3 and any(z[0]=='private' for z in tri)
                    if p==n and x==3*d+1 and y==1 and k==0: anchor=len(faces)
                    faces.append(tuple(sorted(tri))); owners.append(p)
    assert len(set(faces))==len(faces) and anchor is not None
    inc=defaultdict(list)
    for i,f in enumerate(faces):
        for e in combinations(f,2): inc[e].append(i)
    internal=[]; external=[]; shared=[]; adj=defaultdict(set)
    for e,fs in inc.items():
        ps={owners[i] for i in fs}
        if len(ps)>1:
            assert all(v[0]=='port' for v in e) and e[0][1]==e[1][1]
            assert (e[0][2]-e[1][2])%4 in (1,3)
            assert len(fs)==len(ps)==(3 if anchor_glue else 2)
            u,v,_=graph[e[0][1]]; assert ps==({u,v,n} if anchor_glue else {u,v})
            shared.append(e)
        elif len(fs)==2:
            i,j=fs; adj[i].add(j); adj[j].add(i); internal.append(e)
        else:
            assert len(fs)==1; external.append(e)
    assert len(shared)==4*len(graph)
    for p in range(n+1):
        actual={i for i,x in enumerate(owners) if x==p}; seen=set(); todo=[min(actual)]
        while todo:
            i=todo.pop()
            if i not in seen: seen.add(i); todo.extend(adj[i]-seen)
        assert seen==actual and any(owners[inc[e][0]]==p for e in external)
    assert all(e in internal for e in combinations(faces[anchor],2))
    # Independent GF(2) boundary rank verifies injectivity and deletion rank drop.
    row={e:j for j,e in enumerate(inc)}
    cols=[sum(1<<row[e] for e in combinations(f,2)) for f in faces]
    def rank(cs):
        basis={}
        for x in cs:
            while x:
                i=x.bit_length()-1
                if i in basis: x^=basis[i]
                else: basis[i]=x; break
        return len(basis)
    old=rank(cols); new=rank([c for i,c in enumerate(cols) if i!=anchor]); assert old==len(faces) and new==old-1
    weights={tuple(sorted((('port',j,0),('port',j,1)))):w for j,(_,_,w) in enumerate(graph)}
    W=sum(w for _,_,w in graph); pricedmask=sum(1<<row[e] for e in weights); protectionmask=sum(1<<row[e] for e in internal)
    def cost(b):return sum(w for e,w in weights.items() if b>>row[e]&1)
    scores=[]
    for y in product((0,1),repeat=n):
        b=0; post=0
        for i,c in enumerate(cols):
            if owners[i]==n or y[owners[i]]:
                b^=c
                if i!=anchor: post^=c
        assert b==post^cols[anchor] and b&protectionmask==0
        cut=sum(w for u,v,w in graph if y[u]!=y[v]); assert cost(b)==(W-cut if anchor_glue else cut)
        scores.append(cost(b))
    assert cost(cols[anchor])==0 and cols[anchor]&protectionmask
    # Penalty contradicts a naive unprotected reduction; any violated edge costs W+1.
    assert (W+1)*(cols[anchor]&protectionmask).bit_count()>W
    return dict(triangles=len(faces),edges=len(inc),incidence=dict(sorted(Counter(map(len,inc.values())).items())),rank_old=old,rank_new=new,assignments=len(scores),minimum=min(scores),singleton_unprotected_cost=cost(cols[anchor]),singleton_penalty=(W+1)*(cols[anchor]&protectionmask).bit_count())

if __name__=='__main__':
    cases=[('edge',2,[(0,1,1)],True),('path',3,[(0,1,2),(1,2,3)],True),('triangle',3,[(0,1,1),(1,2,1),(0,2,1)],True),('degree_two',3,[(0,1,1),(1,2,1),(0,2,1)],False),('weighted_triangle',3,[(0,1,2),(1,2,3),(0,2,4)],True),('isolated_vertex',1,[],True)]
    print(json.dumps({name:check(n,g,a) for name,n,g,a in cases},indent=2))
