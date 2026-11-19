#!/usr/bin/env python3
"""Independent exact review for IG26-D-U1, frozen model W1 packet e4706a49.
Brier risk is computed by ordered discordant pairs within summary fibres,
not the W2 author's posterior-histogram implementation.
"""
from fractions import Fraction as F
from itertools import product
import json
states=('a','b','c','d')
transition={'a':'c','b':'d','c':'a','d':'c'}
observation={'a':0,'b':0,'c':1,'d':1}
summaries={'S2':{'a':0,'b':0,'c':1,'d':1},
           'S3':{'a':'A','b':'B','c':'C','d':'C'},
           'S4':{x:x for x in states}}
priors={'initial':{'a':F(1,2),'b':F(1,2),'c':F(0),'d':F(0)},
        'uniform':{x:F(1,4) for x in states}}
def path(x,h):
    out=[]
    for _ in range(h):
        x=transition[x]
        out.append(observation[x])
    return tuple(out)
def risks(mu,summary,h):
    f={x:path(x,h) for x in states}
    brier=point=F(0)
    for label in set(summary.values()):
        group=[x for x in states if summary[x]==label]
        m=sum((mu[x] for x in group),F(0))
        if not m: continue
        # Posterior squared-probability Brier identity:
        # m*(1-sum_y p(y|group)^2) = (1/m)*sum_{x,x':future(x)!=future(x')} mu_x*mu_x'
        brier+=sum((mu[x]*mu[y] for x,y in product(group,repeat=2) if f[x]!=f[y]),F(0))/m
        point+=m-max((sum((mu[x] for x in group if f[x]==out),F(0))
                        for out in set(f.values())),default=F(0))
    return str(brier),str(point)
rows={}
for pn,mu in priors.items():
    rows[pn]={}
    for sn,summary in summaries.items():
        rows[pn][sn]={f'C{h}':dict(zip(('Brier','point_TV'),risks(mu,summary,h))) for h in (1,2)}
        rows[pn][sn]['global_labels']=len(set(summary.values()))
        rows[pn][sn]['occupied_labels']=len({summary[x] for x in states if mu[x]})
expected={
  'initial':{'S2':(('0','0'),('1/2','1/2')),
             'S3':(('0','0'),('0','0')),'S4':(('0','0'),('0','0'))},
  'uniform':{'S2':(('1/4','1/4'),('1/2','1/2')),
             'S3':(('1/4','1/4'),('1/4','1/4')),
             'S4':(('0','0'),('0','0'))}
}
for p,group in expected.items():
    for s,(c1,c2) in group.items():
        assert (rows[p][s]['C1']['Brier'],rows[p][s]['C1']['point_TV'])==c1
        assert (rows[p][s]['C2']['Brier'],rows[p][s]['C2']['point_TV'])==c2
assert path('a',1)==path('b',1)==(1,)
assert path('a',2)==(1,0) and path('b',2)==(1,1)
assert observation[transition['a']]==observation[transition['b']]==1
assert path('c',1)==(0,) and path('d',1)==(1,)
print(json.dumps({'verification':'PASS',
'method':'independent exact ordered-pair discordance Brier and modal point-TV fibre risk',
'rows':rows,'collision':{'a':path('a',2),'b':path('b',2)},
'limitation':'restricted prior, no structural lumpability or novel general theorem'},indent=2))
