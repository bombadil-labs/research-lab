#!/usr/bin/env python3
"""Equal nominal label-budget predictive control on ECA trajectories.
Choose uniform starting microstate s0. At t=1 compare one present micro-bit
against one earlier coarse bit, on top of the same current coarse state.
"""
from collections import defaultdict,Counter
from fractions import Fraction
import json
from experiment import evolve,parity_blocks

def compute(rule,n):
    N=1<<n
    observations={k:defaultdict(Counter) for k in
                 ('coarse_only','present_micro_bit','past_coarse_bit')}
    for s0 in range(N):
        s1=evolve(s0,n,rule)
        s2=evolve(s1,n,rule)
        s3=evolve(s2,n,rule)
        c1=parity_blocks(s1,n)
        y=(parity_blocks(s2,n),parity_blocks(s3,n))
        vals={'coarse_only':c1,
              'present_micro_bit':(c1,s1&1),
              'past_coarse_bit':(c1,parity_blocks(s0,n)&1)}
        for name,obs in vals.items(): observations[name][obs][y]+=1
    out={}
    for name,counts in observations.items():
        wins=sum(max(row.values()) for row in counts.values())
        out[name]={'bayes_0_1_success_numerator':wins,
                   'denominator':N,'ratio':str(Fraction(wins,N)),
                   'occupied_observation_labels':len(counts),
                   'max_nominal_labels':(1<<(n//2+(0 if name=='coarse_only' else 1)))}
    return {'rule':rule,'n':n,'scores':out}

if __name__=='__main__':
    print(json.dumps({'schema':'finite-lift-memory-control-v1',
       'sample_law':'uniform initial s0; compare observations at t=1 and joint coarse outputs t=2,3',
       'label_budget':'coarse plus one past coarse bit vs coarse plus one present micro bit',
       'cases':[compute(r,n) for n in (8,12) for r in (54,90,110)]},indent=2))
