"""Build expected common endpoints from square boundaries, with no author move trace."""
import json
from itertools import pairwise
from pathlib import Path

def r(i): return (1,0,i)
def t(j): return (0,1,j)
def vertices(word):
    i=j=0
    path=[(i,j)]
    for letter in word:
        i += letter=='R'
        j += letter=='T'
        path.append((i,j))
    return path

def encode(cone):
    return ';'.join(sorted(','.join(map(str,v)) for v in cone))

def det(u,v,w):
    return sum(u[i]*(v[(i+1)%3]*w[(i+2)%3]-w[(i+1)%3]*v[(i+2)%3]) for i in range(3))

def run(record):
    p,q=map(vertices,record['paths'])
    cuts=[v for v in p if v in q]
    s=(0,0,1)
    n,m=p[-1]
    cones=[(r(n),t(m),s)]
    forced=[]
    for (i,j),(u,v) in pairwise(cuts):
        if u-i+v-j==1:
            cones.append((r(i),t(j),r(u) if i!=u else t(v)))
        else:
            assert (u-i,v-j)==(1,1)
            center=(1,1,i+j+1)
            rim=(r(i),r(u),t(v),t(j),r(i))
            cones.extend((a,b,center) for a,b in pairwise(rim))
            forced.append(center)
    assert sorted(map(encode,cones))==record['finalMaximalCones']
    for a,b,c in cones:
        assert abs(det(a,b,c))==1
        assert max(map(abs,(det(s,b,c),det(a,s,c),det(a,b,s))))<=1
    for face in record['protected']:
        assert any(set(map(tuple,face))<=set(c) for c in cones)
    print(record['name'],len(cones),forced)
if __name__=='__main__':
    for record in json.loads(Path('CONTROL-RESULTS.json').read_text())['cases']:
        run(record)
