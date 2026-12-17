import itertools,json

def words(n): return itertools.product((0,1),repeat=n)
def db(n):
    a=[0]*(2*n+1); seq=[]
    def rec(t,p):
        if t>n:
            if n%p==0: seq.extend(a[1:p+1])
        else:
            a[t]=a[t-p];rec(t+1,p)
            for j in range(a[t-p]+1,2): a[t]=j;rec(t+1,t)
    rec(1,1);return tuple(seq)
def sign(x): return (x>0)-(x<0)
def dag(edges,vertices):
    adj={v:set() for v in vertices}; indeg={v:0 for v in vertices}
    for a,b in edges:
        if b not in adj[a]:adj[a].add(b);indeg[b]+=1
    q=[v for v in vertices if indeg[v]==0];d={v:0 for v in vertices};order=[]
    while q:
        a=q.pop();order.append(a)
        for b in adj[a]:
            d[b]=max(d[b],d[a]+1);indeg[b]-=1
            if indeg[b]==0:q.append(b)
    if len(order)==len(vertices):return max(d.values()),d,None
    active=set(vertices)-set(order); color={};stack=[]
    def dfs(a):
        color[a]=1;stack.append(a)
        for b in adj[a]&active:
            if color.get(b)==1:return stack[stack.index(b):]+[b]
            if not color.get(b):
                out=dfs(b)
                if out:return out
        stack.pop();color[a]=2
    for a in active:
        if not color.get(a):
            out=dfs(a)
            if out:return None,None,out
    raise AssertionError('cycle missing')
def run_bound(g,l,r):
    m=max(-l,r); G=lambda s:g(s[m+l:m+r+1]); vs=[(u,z) for u in words(2*m) for z in (-1,1)]
    edges=[]
    for u in words(2*m+1):
        z=G(u);edges.append(((u[:-1],z),(u[1:],-z)))
    B,_,cycle=dag(edges,vs);return B,cycle

def fixed(g,l,r,k,a):
    L=min(l,a-1);R=max(r,a+k-1);vs=[(u,z) for u in words(k) for z in (-1,1)];es=[];evidence={}
    for u in words(R-L+1):
        v=u[a-1-L:a-1-L+k];w=u[a-L:a-L+k];z=g(u[l-L:r-L+1])
        for e in [((v,-z),(w,z)),((w,-z),(v,z))]:es.append(e);evidence[e]=''.join(map(str,u))
    _,d,cyc=dag(es,vs)
    if cyc:
        return {'k':k,'a':a,'feasible':False,'cycle':[{'from':v,'to':w,'word':evidence[v,w]} for v,w in zip(cyc,cyc[1:])]}
    x={u:d[u,1]-d[u,-1] for u in words(k)}
    for u in words(R-L+1):
        assert g(u[l-L:r-L+1])*(x[u[a-1-L:a-1-L+k]]+x[u[a-L:a-L+k]])>=2
    return {'k':k,'a':a,'feasible':True,'margin_at_least':2,'max_abs':max(map(abs,x.values()))}

def family(w):
    p=db(w);N=len(p);xx={tuple(p[(j+t)%N] for t in range(w)):(-1)**j*(j+1) for j in range(N)};assert len(xx)==N
    def g(u):return sign(xx[u[:-1]]+xx[u[1:]])
    local=list(words(w+1));margins=[g(u)*(xx[u[:-1]]+xx[u[1:]]) for u in local];assert min(margins)>0
    essential=[i-1 for i in range(w+1) if any(g(u)!=g(u[:i]+(1-u[i],)+u[i+1:]) for u in local)]
    B,cycle=run_bound(g,-1,w-1);assert B is not None and N-1<=B<=2*N
    tests=[fixed(g,-1,w-1,k,a) for k in range(2,w+1) for a in range(2-k,1)]
    kmin=min(t['k'] for t in tests if t['feasible']);assert kmin>=w-1
    return {'w':w,'period':''.join(map(str,p)),'local_words':len(local),'B':B,'essential':essential,'margin':min(margins),'max_abs':N,'table_entries':N,'kmin':kmin,'tests':tests}

def simple(name,g,l,r):
    B,cyc=run_bound(g,l,r);return {'name':name,'B':B,'cycle':cyc,'width2':fixed(g,l,r,2,0)}
if __name__=='__main__':
    out={'families':[family(w) for w in range(2,6)],'controls':[simple('constant',lambda u:1,0,0),simple('isolated event x= -1 on 11, +3 otherwise',lambda u:sign((-1 if u[:2]==(1,1) else 3)+(-1 if u[1:]==(1,1) else 3)),-1,1),simple('pure alternating on alternating input',lambda u:1 if u[0] else -1,0,0)]}
    print(json.dumps(out,indent=2))
