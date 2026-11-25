"""Two bounded evals: concept retrieval and reuse on new exact finite fixtures.

The fixtures test an engineering capability, not a new scientific theorem or a
global improvement in lab productivity. Nothing calls a model or network API.
"""
import argparse
from itertools import permutations
import json
from math import gcd
from pathlib import Path
from random import Random

from machine import digest
import methods
from method_tools import summary_collision, lattice_signature

ROOT = Path(__file__).resolve().parents[1]


def local_catalog():
    directory = ROOT/'knowledge/methods'
    seeds = json.loads((directory/'seeds/20261125.json').read_text())
    concepts = json.loads((directory/'CONCEPTS.json').read_text())
    # Local fixtures deliberately use a synthetic ref. It is never published as
    # admitted evidence or used as a live registry entry.
    ref = {'repository': methods.REPO, 'commit': '0'*40,
           'path': 'lab/factory/knowledge/methods/seeds/20261125.json'}
    records = [{'artifact': ref, 'task_id': 'local-eval', 'contributors': ['fixture'],
                'attribution': 'local engineering fixture, not an accepted result',
                'bundle': {'schema': methods.BUNDLE_SCHEMA, 'task_id': 'local-eval',
                           'question_id': 'method-memory', 'methods': [r['method']]}}
               for r in seeds['records']]
    return methods.project(records, concepts)


def ids(rows):
    return {r['definition_ref']['method_id'] for r in rows}


def retrieval_eval():
    catalog = local_catalog()
    checks = []
    def check(name, passed, detail):
        checks.append({'name': name, 'passed': bool(passed), 'detail': detail})
    for query, wanted in [('SNF','transported-lattice-index'),
                          ('Chinese remainder theorem','joint-liftability-quotient'),
                          ('Mobius inversion','operator-change-of-representation'),
                          ('Möbius inversion','operator-change-of-representation'),
                          ('Barker','weighted-aligned-proposal'),
                          ('read-k','weighted-cover-accounting'),
                          ('same summary different answer','summary-collision'),
                          ('Mori Zwanzig','memory-capacity-control'),
                          ('QP','gram-convex-feasibility'),
                          ('WardBin','compatibility-bucket-compression')]:
        rows = methods.search(catalog, query, limit=5)
        check('named-retrieval:'+query, wanted in ids(rows), sorted(ids(rows)))
    forward = methods.search(catalog, source='algebra', target='geometry', limit=50)
    check('algebra-to-geometry', {'gram-versus-index','transported-lattice-index'} <= ids(forward),
          [{'id':r['definition_ref']['method_id'],'relations':[m['relation'] for m in r['mappings']]} for r in forward])
    reverse = methods.search(catalog, source='geometry', target='integer-lattice', limit=50)
    check('no-invented-inverse', not reverse, 'Lossy algebra-to-geometry mappings are not silently inverted.')
    exact = methods.search(catalog, source='algebra', target='geometry', relation='exact-representation', limit=50)
    check('lossy-is-not-isomorphic', not exact, 'No current historical mapping is promoted to exact equivalence.')
    scoped = methods.search(catalog, source='gram-matrix', target='joint-law', relation='exact-representation',
                            context={'bare_wilson_endpoint':True,'coupling_fixed':True})
    check('positive-exact-map-within-response-family', ids(scoped)=={'observable-law-quotient'},
          'The fixed-beta bare endpoint joint-response classification remains an exact scoped representation.')
    generated = methods.search(catalog, source='gram-matrix', target='joint-law', relation='exact-representation',
                               context={'bare_wilson_endpoint':False,'coupling_fixed':True})
    check('exact-map-does-not-transfer-to-generated-law', not generated,
          'The generated-law posterior cannot be omitted.')
    excluded = methods.search(catalog, 'SNF', context={'rank_preserved':False}, limit=50)
    check('failed-guard-excludes', 'transported-lattice-index' not in ids(excluded), sorted(ids(excluded)))
    unknown = methods.search(catalog, 'same summary different answer')
    check('unknown-guards-visible', all(r['preconditions']['state']=='needs-preconditions' for r in unknown),
          'Missing applicability evidence is not treated as true.')
    check('unassessed-not-reviewed', not methods.search(catalog, reviewed_only=True, limit=50),
          'Reviews of historical results do not assess the new extracted method definitions.')
    related = methods.search(catalog, 'Mori Zwanzig')
    anchor = next(a for r in related if r['definition_ref']['method_id']=='memory-capacity-control'
                  for a in r['algorithm_anchors'] if a['id']=='mori-zwanzig')
    check('name-is-a-qualified-anchor', anchor['relationship']=='related', anchor)
    return {'name':'concepts-names-and-directional-scope', 'checks':checks,
            'passed':all(c['passed'] for c in checks)}


def pairwise_baseline(states, summary, answer):
    rows = [(s,summary(s),answer(s)) for s in states]
    pairs = 0
    for i, (s,k,v) in enumerate(rows):
        for t,l,w in rows[i+1:]:
            pairs += 1
            if k == l and v != w:
                return {'adequate':False,'witness':[s,t],'candidate_pairs':pairs}
    return {'adequate':True,'candidate_pairs':pairs}


def reuse_eval():
    checks=[]; observations=[]
    def check(name, value, detail):
        checks.append({'name':name,'passed':bool(value),'detail':detail})
    fixtures = [
        ('grid-row-answer',[(i,j) for i in range(8) for j in range(8)],lambda s:s[0],lambda s:s[0]**2),
        ('grid-hidden-column',[(i,j) for i in range(8) for j in range(8)],lambda s:s[0],lambda s:s[1]%2),
        ('residue-to-parity',list(range(256)),lambda s:s%8,lambda s:s%2),
        ('residue-loses-quotient',list(range(128)),lambda s:s%8,lambda s:s//8),
    ]
    def cycle_lengths(p):
        seen=set();sizes=[]
        for i in range(len(p)):
            if i in seen:continue
            j=i;size=0
            while j not in seen:seen.add(j);size+=1;j=p[j]
            sizes.append(size)
        return tuple(sorted(sizes))
    def parity(p):return sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))%2
    fixtures.append(('permutation-cycle-type',list(permutations(range(5))),cycle_lengths,parity))
    for name,states,summary,answer in fixtures:
        fast=summary_collision(states,summary,answer,exhaustive=True)
        slow=pairwise_baseline(states,summary,answer)
        good=fast['outcome']=='adequate-on-declared-finite-domain'
        check(name,good==slow['adequate'], {'outcome':fast['outcome'],'domain_size':len(states)})
        if not good:
            a,b=fast['witness']
            check(name+':witness',summary(a)==summary(b) and answer(a)!=answer(b),'Independent witness validation.')
        observations.append({'fixture':name,'domain_size':len(states),
                             'pairwise_candidate_pairs':slow['candidate_pairs'],
                             'grouped_summary_probes':fast['summary_probes'],
                             'grouped_answer_comparisons':fast['answer_comparisons']})
    sampled=summary_collision([0,2],lambda x:0,lambda x:x%2)
    check('sample-does-not-prove-adequacy',sampled['outcome']=='no-collision-in-sample',sampled['outcome'])
    # Independent 2x2 oracle uses the explicit determinant, not the generic
    # Fraction elimination/minor routine under test.
    rng=Random(20261125)
    for n in range(80):
        a,b,c,d=[rng.randrange(-9,10) for _ in range(4)]
        det=a*d-b*c;g=gcd(gcd(abs(a),abs(b)),gcd(abs(c),abs(d)))
        expected_rank=2 if det else 1 if g else 0
        expected_index=abs(det) if det else g if g else 1
        result=lattice_signature([[a,b],[c,d]])
        check('integer-matrix:'+str(n),result['rank']==expected_rank and result['saturation_index']==expected_index,
              {'matrix':[[a,b],[c,d]],'rank':result['rank'],'index':result['saturation_index']})
    # New simple rank-one equal-Gram fixture (not the source's rank-two pair).
    left=[[5],[0]];right=[[3],[4]]
    l=lattice_signature(left);r=lattice_signature(right)
    check('held-out-equal-gram-different-index',sum(row[0]**2 for row in left)==sum(row[0]**2 for row in right)
          and l['saturation_index']==5 and r['saturation_index']==1,
          {'gram':25,'indices':[l['saturation_index'],r['saturation_index']]})
    for name,matrix in [('zero-rank',[[0,0],[0,0]]),('rectangular',[[2,0,4],[0,3,3]])]:
        z=lattice_signature(matrix)
        check(name,z['rank']==(0 if name=='zero-rank' else 2) and z['saturation_index']==(1 if name=='zero-rank' else 6),z)
    for name,matrix in [('reject-float',[[1.0]]),('reject-bool',[[True]]),('reject-large',[[0]*7]*7)]:
        try:lattice_signature(matrix)
        except (TypeError,ValueError):passed=True
        else:passed=False
        check(name,passed,'Domain guard enforced.')
    unknown_cost=methods.cost_totals({'costs':{'execution':{'logical_operations':256}}})
    check('full-cost-stays-unknown',unknown_cost['logical_operations'] is None,unknown_cost)
    return {'name':'reuse-on-held-out-finite-structures','checks':checks,'passed':all(c['passed'] for c in checks),
            'operation_observations':observations,
            'interpretation':'These are distinct logical operation counters, not wall-clock timings. Hash grouping uses expected dictionary behavior. Both algorithms agree on the finite fixtures; discovery, retrieval, adaptation and validation costs were not benchmarked, so no end-to-end speedup is claimed.'}


def run():
    evaluations=[retrieval_eval(),reuse_eval()]
    payload={'schema':'research-method-evals-v1','scope':'Local deterministic engineering evals; no scientific review or canonical admission.',
             'evaluations':evaluations,'passed':all(e['passed'] for e in evaluations),
             'checks':sum(len(e['checks']) for e in evaluations),
             'input_method_definitions_sha256':digest(json.loads((ROOT/'knowledge/methods/seeds/20261125.json').read_text()))}
    return payload


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--output')
    args=parser.parse_args();result=run()
    if args.output:Path(args.output).write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
    print(json.dumps({'passed':result['passed'],'checks':result['checks'],
                      'evals':[{ 'name':e['name'],'checks':len(e['checks']),'failed':[x['name'] for x in e['checks'] if not x['passed']]} for e in result['evaluations']]},indent=2))
    raise SystemExit(0 if result['passed'] else 1)
