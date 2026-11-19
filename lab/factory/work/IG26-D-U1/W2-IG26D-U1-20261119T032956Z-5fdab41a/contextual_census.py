#!/usr/bin/env python3
"""IG26-D-U1: exact, frozen 4-state contextual-adequacy census.

Direct-state enumeration and independent rational stochastic-matrix composition
reconstruct categorical response laws. No randomness, external dependencies or
post-hoc changes to frozen T, o, prior, summaries or horizons.
"""
from fractions import Fraction as F
from collections import defaultdict
from itertools import product
import json

X=('a','b','c','d')
T={'a':'c','b':'d','c':'a','d':'c'}
O={'a':0,'b':0,'c':1,'d':1}
PRIORS={'initial':{'a':F(1,2),'b':F(1,2),'c':F(0),'d':F(0)},
        'uniform':{x:F(1,4) for x in X}}
S={
'S2':{'a':'0','b':'0','c':'1','d':'1'},
'S3':{'a':'A','b':'B','c':'C','d':'C'},
'S4':{x:x for x in X}}
CONTEXTS=('C1','C12')
Y={'C1':[(i,) for i in (0,1)],'C12':list(product((0,1),repeat=2))}

def direct_context(x,c):
    y1=O[T[x]]
    return (y1,) if c=='C1' else (y1,O[T[T[x]]])

def matmul(A,B):
    return [[sum((A[i][k]*B[k][j] for k in range(len(B))),F(0))
             for j in range(len(B[0]))] for i in range(len(A))]

# Independent matrix construction; C12 is joint, not independent marginals.
P=[[F(int(T[x]==z)) for z in X] for x in X]
P2=matmul(P,P)
assert all(sum(row)==1 for row in P+P2)

def matrix_law(x,c):
    i=X.index(x); out=defaultdict(F)
    if c=='C1':
        for j,z in enumerate(X): out[(O[z],)]+=P[i][j]
    else:
        for j,z in enumerate(X):
            for k,w in enumerate(X): out[(O[z],O[w])]+=P[i][j]*P[j][k]
    return {key:out[key] for key in Y[c]}

def fstr(v):return str(v.numerator) if v.denominator==1 else f'{v.numerator}/{v.denominator}'

def entropy_label_cost(mu,sm):
    import math
    weights=defaultdict(F)
    for x in X:weights[sm[x]]+=mu[x]
    return sum(-float(p)*math.log2(float(p)) for p in weights.values() if p)

def evaluate(mu,sm,c):
    # Joint histogram of summary and outcome, all exact rational counts.
    sy=defaultdict(F); mass=defaultdict(F)
    for x in X:
        sy[(sm[x],direct_context(x,c))]+=mu[x]
        mass[sm[x]]+=mu[x]
    law={}
    for s in sorted(set(sm.values())):
        law[s]={y:(sy[(s,y)]/mass[s] if mass[s] else None) for y in Y[c]}
    # Proper Brier Bayes risk and optimal point-label TV decision risk.
    brier=sum((m*(1-sum((law[s][y]**2 for y in Y[c]),F(0)))
               for s,m in mass.items() if m),F(0))
    point_tv=F(1)-sum((max((sy[(s,y)] for y in Y[c]),default=F(0))
                      for s in set(sm.values())),F(0))
    # Exact reconstruction TV, with Brier-optimal posterior predictive decoder.
    mean_post_tv=sum((mu[x]*(F(1)-law[sm[x]][direct_context(x,c)]) for x in X if mu[x]),F(0))
    max_post_tv=max((F(1)-law[sm[x]][direct_context(x,c)] for x in X if mu[x]),default=F(0))
    # Optimized mean reconstruction TV for point-mass conditional kernels equals
    # point-decision TV: the optimal categorical decoder may be deterministic.
    weighted_reconstruction_tv=point_tv
    assert brier>=0 and point_tv>=0 and brier>=point_tv or brier==0
    return {'brier':brier,'point_tv':point_tv,'postmean_tv':mean_post_tv,
            'postworst_tv_on_support':max_post_tv,
            'weighted_reconstruction_tv':weighted_reconstruction_tv,
            'law':law,'joint':sy,'mass':mass}

def run():
    for x in X:
        for c in CONTEXTS:
            d={y:F(int(y==direct_context(x,c))) for y in Y[c]}
            assert matrix_law(x,c)==d,(x,c,matrix_law(x,c),d)
    assert P2 == [[F(int(T[T[x]]==y)) for y in X] for x in X]
    output={}
    for pn,mu in PRIORS.items():
        assert sum(mu.values())==1
        output[pn]={}
        for sn,sm in S.items():
            assert len(set(sm.values()))==int(sn[1:])
            output[pn][sn]={'cardinality_global':len(set(sm.values())),
                'cardinality_occupied':len({sm[x] for x in X if mu[x]}),
                'entropy_bits':entropy_label_cost(mu,sm)}
            for ctx in CONTEXTS:output[pn][sn][ctx]=evaluate(mu,sm,ctx)
        for ctx in CONTEXTS:
            baseline=output[pn]['S4'][ctx]['brier']
            for sn in S:
                r=output[pn][sn][ctx]
                r['delta_brier_vs_full']=r['brier']-baseline
                assert r['delta_brier_vs_full']>=0
    assert output['initial']['S2']['C1']['delta_brier_vs_full']==0
    assert output['initial']['S2']['C12']['delta_brier_vs_full']==F(1,2)
    assert output['initial']['S2']['C12']['point_tv']==F(1,2)
    assert output['initial']['S3']['C12']['delta_brier_vs_full']==0
    assert output['uniform']['S2']['C1']['delta_brier_vs_full']>0
    # Same S2=0 and same C1 output, yet different C12 joint output.
    assert S['S2']['a']==S['S2']['b'] and direct_context('a','C1')==direct_context('b','C1')
    assert direct_context('a','C12')!=(direct_context('b','C12'))
    # Same S2=1 after one transition, distinct future observed values.
    assert S['S2'][T['a']]==S['S2'][T['b']]
    assert O[T[T['a']]]!=O[T[T['b']]]
    def serial(obj):
        if isinstance(obj,F):return fstr(obj)
        if isinstance(obj,dict):return {str(k):serial(v) for k,v in obj.items()}
        if isinstance(obj,(list,tuple)):return [serial(x) for x in obj]
        return obj
    flat={}
    for pn in PRIORS:
        flat[pn]={}
        for sn in S:
            z=output[pn][sn]
            flat[pn][sn]={'cost_global_states':z['cardinality_global'],
                 'cost_occupied_states':z['cardinality_occupied'],
                 'entropy_bits':z['entropy_bits'],
                 'contexts':{ctx:{'brier':fstr(z[ctx]['brier']),
                  'delta_brier':fstr(z[ctx]['delta_brier_vs_full']),
                  'optimal_point_tv':fstr(z[ctx]['point_tv']),
                  'postmean_tv':fstr(z[ctx]['postmean_tv']),
                  'postworst_tv_on_support':fstr(z[ctx]['postworst_tv_on_support']),
                  'optimized_weighted_kernel_tv':fstr(z[ctx]['weighted_reconstruction_tv']),
                  'decoder':{str(s):{str(k):fstr(v) if v is not None else None for k,v in law.items()}
                             for s,law in z[ctx]['law'].items()}}
                  for ctx in CONTEXTS}}
    return {'schema':'ig26-d-contextual-census-v1', 'state_order':list(X),
      'transition':T,'observation':O,'initial_prior':{k:fstr(v) for k,v in PRIORS['initial'].items()},
      'uniform_prior':{k:fstr(v) for k,v in PRIORS['uniform'].items()},'summaries':S,
      'context_outputs':{x:{c:direct_context(x,c) for c in CONTEXTS} for x in X},
      'witness':{'states':['a','b'],'same_S2':'0','same_C1':'(1,)',
                 'different_C12':['(1, 0)','(1, 1)'],
                 'reachable_one_step_states':['c','d'],'same_observation':1,
                 'distinct_next_observations':[0,1]},
      'result':flat,'checks':{'direct_equals_matrix_for_all_4_states_and_both_contexts':True,
          'transition_row_normalization':True,'matrix_power_verified':True,
          'all_fractional_calculations_exact':True,
          'source_prior_one_step_zero_gap_but_two_step_nonzero':True,
          'not_lumpable_on_reachable_intermediate_states':True}}

if __name__=='__main__':
    print(json.dumps(run(),indent=2,sort_keys=True))
