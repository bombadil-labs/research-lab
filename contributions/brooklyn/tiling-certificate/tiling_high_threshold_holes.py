"""Exact arithmetic for mod46/mod52 completion; no LP or full partition enumeration."""
import json
from collections import Counter
from hashlib import sha256
from math import gcd
from pathlib import Path

def check(ok, label):
    if not ok:
        raise ValueError(label)

def certificate():
    h1,h2,h3,h4=41**3,43**3,47**3,53**3
    d1,d2,d3=10865,1505,77785
    H1,H2,H3=h1-d2,h2-d3,h3-d1
    S=range(d3,d3+42)
    residues={y%1849 for y in S}
    R=[y for y in range(d3) if y%1849 in residues]
    D=[y for y in range(d2,h1) if y%1681>34]
    check(0<d1<41**3-1 and 0<d2<43**3-1 and 0<d3<47**3-1,
          'printed source bounds')
    check(d1<h3 and d2<h1 and d3<h2,'transversal bounds')
    check(d1%41==d2%43==d3%47==d1%53==H1%53==0,'source divisibilities')
    check(len({y%43 for y in S})==42,'S residues')
    check(residues==set(range(127,169)) and len(R)==1764,'R exact')
    check(len(D)==H1-40*35,'D exact')
    by_residue={j:[y for y in range(d3,h2) if y%43==j] for j in range(43)}
    short_zero=[j for j in range(43) if len(by_residue[j])==40 and any(y in S for y in by_residue[j])]
    check(len(short_zero)==40,'Q1 short zero cliques')
    omitted={j:k+1 for k,j in enumerate(short_zero)}
    colors={y:0 for y in S}
    for j,clique in by_residue.items():
        remaining=[y for y in clique if y not in S]
        palette=[k for k in range(1,41) if k!=omitted.get(j)]
        check(len(remaining)==len(palette),'Q1 palette')
        colors.update(zip(remaining,palette))
        check(len({colors[y] for y in clique})==len(clique),'Q1 proper')
    check(set(Counter(colors.values()).values())=={42},'Q1 equitable')
    check(d2==43*35 and d2<1681,'Q2 equitable blocks and target span')
    for j in range(43):
        check(len({y%1849 for y in list(S)+R if y%43==j})<=1,'S/R no valuation1 edge')
    check(gcd(1681,46)==gcd(1681,52)==1,'proper colors')
    check(all((1681*k)%q for q in (46,52) for k in range(1,41)),'lift gaps')
    q3=H1*d3//47; q4=(d2*d3*d1+H1*H2*H3)//53
    check(q3*47==H1*d3 and q4*53==d2*d3*d1+H1*H2*H3,'quotas')
    a3=Counter(y%46 for y in range(d2,h1)); c3=Counter(y%46 for y in D)
    a4=Counter(y%52 for y in range(d2)); b4=Counter(y%52 for y in range(d2,h1)); c4=Counter(y%52 for y in D)
    rows3=[];rows4=[]
    for j in range(46):
        excess=a3[j]*d3-q3; capacity=c3[j]*len(R)
        check(0<=excess<=capacity,'Q3 capacity')
        rows3.append(dict(color=j,excess_per_y4=excess,capacity_per_y4=capacity))
    for j in range(52):
        excess=a4[j]*d3*d1+b4[j]*H2*H3-q4;capacity=c4[j]*42*H3
        check(0<=excess<=capacity,'Q4 capacity')
        rows4.append(dict(color=j,excess=excess,capacity=capacity))
    check(sum(r['excess_per_y4'] for r in rows3)==q3,'Q3 zero quota')
    check(sum(r['excess'] for r in rows4)==q4,'Q4 zero quota')
    check(1425*1764-(1466*d3-q3)==54370,'Q3 analytic margin')
    check(1256*42*H3-(29*d3*d1+1297*H2*H3-q4)==391608916,'Q4 analytic margin')
    return dict(status='PASS',primes=[41,43,47,53],thresholds=[d1,d2,d3],
                q3_per_y4=q3,q3=q3*h4,q4=q4,S=[d3,d3+42],R_size=len(R),D_size=len(D),
                Q3=rows3,Q4=rows4,scope='Exact capacities; no PD or LP assertion',
                source_sha256=sha256(Path(__file__).read_bytes()).hexdigest())

if __name__=='__main__':
    print(json.dumps(certificate(),indent=2))
