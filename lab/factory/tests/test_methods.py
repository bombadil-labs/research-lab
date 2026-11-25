"""Method memory: retrieval, provenance, admission compatibility and actual reuse."""
from copy import deepcopy
from dataclasses import replace
import json
from pathlib import Path
import sys
import unittest

sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
from machine import Rejected, digest, apply, replay, Principal
import method_host
import methods
import method_evals
from knowledge import project as project_findings, sqlite_projection
from state_store import pack, unpack

ROOT=Path(__file__).resolve().parents[1]
DIRECTORY=ROOT/'knowledge/methods'
SEEDS=json.loads((DIRECTORY/'seeds/20261125.json').read_text())
VOCAB=json.loads((DIRECTORY/'CONCEPTS.json').read_text())
SEEDREF={'repository':methods.REPO,'commit':'a'*40,'path':'lab/factory/knowledge/methods/seeds/20261125.json'}
M=next(x['method'] for x in SEEDS['records'] if x['method']['id']=='summary-collision')
MREF={**SEEDREF,'method_id':M['id'],'method_sha256':digest(M)}
NEW='b'*40
PREFIX='lab/factory/work/T/run/'
ARTIFACT={'branch':'research/factory-work','commit':NEW,'report_path':PREFIX+'REPORT.md',
          'result_path':PREFIX+'RESULT.json','methods_path':PREFIX+'METHODS.json'}
CATREF={'repository':methods.REPO,'commit':'c'*40,'path':methods.CATALOG_PATH}


def bundle():
    return {'schema':methods.BUNDLE_SCHEMA,'task_id':'T','question_id':'Q',
            'retrieval':{'outcome':'candidates-found','queries':['same summary different answer'],
                         'rationale':'Check a finite summary against its exact target.','catalog_ref':CATREF},
            'methods':[],'uses':[],'assessments':[]}


def use():
    return {'id':'U','method_ref':deepcopy(MREF),'selection':'selected','use_mode':'reference',
            'outcome':'useful-negative','rationale':'An explicit collision decides this finite case.',
            'scope':'the enumerated finite fixture','context':{'finite_domain':True,'exact_target':True},
            'evidence':[{'repository':methods.REPO,'commit':NEW,'path':PREFIX+'evidence.json'}],
            'costs':{'execution':{'summary_probes':8},'discovery':{'summary_probes':None}}}


def task():
    return {'id':'T','kind':'research','question_id':'Q','status':'running',
            'owner':{'worker_id':'W1','method_policy_version':1},
            'attempts_v4':[{'id':'A','worker_id':'W1','method_policy_version':1}]}


class FakeAPI:
    def __init__(self,body=None):
        self.documents={('main',methods.CONCEPT_PATH):deepcopy(VOCAB),
                        ('main',methods.SEED_INDEX):{'schema':'research-method-seed-index-v1','artifacts':[SEEDREF]},
                        ('main',method_host.POLICY_PATH):{'schema':'research-method-policy-v1','enabled':True,'version':1},
                        (SEEDREF['commit'],SEEDREF['path']):deepcopy(SEEDS),
                        (NEW,ARTIFACT['methods_path']):body or bundle(),
                        (CATREF['commit'],CATREF['path']):{'schema':methods.CATALOG_SCHEMA}}
        self.writes=[]
    def json(self,ref,path):return deepcopy(self.documents.get((ref,path))), 'd'*40
    def read(self,ref,path):return 'existing immutable evidence','e'*40
    def put(self,branch,path,body,sha=None,message=None):
        self.documents[(branch,path)]=deepcopy(body);self.writes.append((branch,path))


class MethodMemory(unittest.TestCase):
    def test_two_meaningful_evals(self):
        result=method_evals.run()
        self.assertTrue(result['passed'],json.dumps(result))
        self.assertEqual(result['checks'],114)

    def test_projection_is_order_independent_and_idempotent(self):
        rows=[{'artifact':SEEDREF,'task_id':'historical','contributors':['W2'],
               'attribution':'unassessed extraction','bundle':{'schema':methods.BUNDLE_SCHEMA,
               'task_id':'historical','question_id':'methods','methods':[r['method']]}} for r in SEEDS['records']]
        a=methods.project(rows,VOCAB)
        self.assertEqual(a,methods.project(list(reversed(rows)),VOCAB))
        self.assertEqual(a,methods.project(rows+rows,VOCAB))
        self.assertTrue(all(m['review_state']=='unassessed-extraction' for m in a['methods']))

    def test_separate_exact_assessments_preserve_conflict_and_forgery(self):
        base={'artifact':SEEDREF,'task_id':'historical','contributors':['W2'],
              'attribution':'extraction','bundle':{'schema':methods.BUNDLE_SCHEMA,'task_id':'historical',
              'question_id':'Q','methods':[M]}}
        a={'method_ref':MREF,'verdict':'supported-within-scope','scope':M['scope'],
           'rationale':'Checked the exact scope.','evidence':[SEEDREF]}
        record={'artifact':{'repository':methods.REPO,'commit':NEW,'path':PREFIX+'METHODS.json'},
                'task_id':'review','contributors':['W3'],'attribution':'fixture',
                'bundle':{'schema':methods.BUNDLE_SCHEMA,'task_id':'review','question_id':'Q','assessments':[a]}}
        catalog=methods.project([base,record],VOCAB)
        self.assertEqual(catalog['methods'][0]['review_state'],'unassessed-extraction')
        record['assessments_verified']=True
        catalog=methods.project([base,record],VOCAB)
        self.assertEqual(catalog['methods'][0]['review_state'],'supported-within-scope')
        other=deepcopy(record);other['bundle']['assessments'][0]['verdict']='needs-revision'
        catalog=methods.project([base,record,other],VOCAB)
        self.assertEqual(catalog['methods'][0]['review_state'],'conflicting-assessments')
        self.assertFalse(methods.search(catalog,reviewed_only=True))
        other['bundle']['assessments'][0]['scope']='Counterexample within a subset of the declared domain.'
        self.assertEqual(methods.project([base,record,other],VOCAB)['methods'][0]['review_state'],'conflicting-assessments')
        other['bundle']['assessments'][0]['method_ref']['commit']='f'*40
        self.assertEqual(len(methods.project([base,other],VOCAB)['unresolved_references']),1)

    def test_unknown_costs_and_distinct_units(self):
        self.assertEqual(methods.cost_totals(use()),{'summary_probes':None})
        costs={p:{'seconds':1,'oracle_calls':2} for p in methods.PHASES}
        self.assertEqual(methods.cost_totals({'costs':costs}),{'oracle_calls':10,'seconds':5})
        costs['validation']['seconds']=None
        self.assertEqual(methods.cost_totals({'costs':costs}),{'oracle_calls':10,'seconds':None})

    def test_literal_guard_types_and_unknowns(self):
        self.assertEqual(methods.preconditions(M,{})['state'],'needs-preconditions')
        self.assertEqual(methods.preconditions(M,{'finite_domain':1,'exact_target':True})['state'],'inapplicable')
        self.assertEqual(methods.preconditions(M,{'finite_domain':True,'exact_target':True})['state'],'conditions-satisfied')

    def test_malformed_or_mutable_refs_rejected(self):
        for change in [{'commit':'main'},{'path':'lab/../secret'},{'repository':'someone/else'}]:
            with self.assertRaises(Rejected):methods.validate_ref({**SEEDREF,**change})
        for section in ('methods','uses','assessments'):
            b=bundle();b[section]=[None]
            with self.assertRaises(Rejected):methods.validate_bundle(b)
        with self.assertRaises(Rejected):methods.definitions(None)
        with self.assertRaises(Rejected):methods.resolve_definition(SEEDS,{**MREF,'method_sha256':'0'*64})

    def test_cycles_and_unknown_concepts_rejected(self):
        v=deepcopy(VOCAB);v['concepts'][0]['broader']=[v['concepts'][0]['id']]
        with self.assertRaises(Rejected):methods.validate_concepts(v)
        api=FakeAPI();api.documents[(NEW,ARTIFACT['methods_path'])]['methods']=[deepcopy(M)]
        api.documents[(NEW,ARTIFACT['methods_path'])]['methods'][0]['concepts']=['not-registered']
        with self.assertRaisesRegex(Rejected,'Unknown concepts'):method_host.verify(api,ARTIFACT,task(),{'attempt_id':'A'})

    def test_graph_contains_qualified_algorithm_and_mapping_edges(self):
        import tempfile,sqlite3
        graph=methods.extend_graph(project_findings([]),method_evals.local_catalog())
        self.assertTrue(any(n['kind']=='NamedAlgorithm' and n['algorithm_id']=='smith-normal-form' for n in graph['nodes']))
        self.assertTrue(any(a['predicate']=='representation_mapping' and a['mapping']['relation']=='lossy-summary' for a in graph['assertions']))
        self.assertTrue(any(a['predicate']=='algorithm_anchor' and a['relationship']=='related' for a in graph['assertions']))
        self.assertEqual(graph,methods.extend_graph(project_findings([]),method_evals.local_catalog()))
        with tempfile.TemporaryDirectory() as d:
            path=str(Path(d)/'graph.sqlite');sqlite_projection(graph,path)
            with sqlite3.connect(path) as db:
                self.assertEqual(db.execute('select count(*) from nodes').fetchone()[0],len(graph['nodes']))

    def test_seed_projector_only_writes_derived_catalog_and_is_idempotent(self):
        api=FakeAPI();a=method_host.project(api,{'tasks':[]})
        self.assertEqual(len(a['methods']),27)
        self.assertEqual(api.writes,[('research/project-coordination',methods.CATALOG_PATH)])
        self.assertEqual(a,method_host.project(api,{'tasks':[]}))
        self.assertEqual(len(api.writes),1)


class MethodHost(unittest.TestCase):
    def test_rollout_is_new_admission_only(self):
        api=FakeAPI();source={'commit':'f'*40}
        self.assertEqual(method_host.rollout_source(api,source,'recover_complete'),source)
        self.assertEqual(method_host.rollout_source(api,source,'complete'),source)
        self.assertEqual(method_host.rollout_source(api,source,'claim')['method_policy_version'],1)
        self.assertEqual(method_host.rollout_source(api,source,'speculate')['method_policy_version'],1)

    def test_legacy_completion_and_recovery_remain_compatible(self):
        t=task();t['attempts_v4'][0].pop('method_policy_version')
        self.assertEqual(method_host.verify(FakeAPI(),{k:v for k,v in ARTIFACT.items() if k!='methods_path'},t,{'attempt_id':'A'}),{})
        t=task()
        with self.assertRaisesRegex(Rejected,'requires METHODS'):method_host.verify(FakeAPI(),{k:v for k,v in ARTIFACT.items() if k!='methods_path'},t,{'attempt_id':'A'})

    def test_no_applicable_method_is_valid_and_cannot_omit_retrieval(self):
        b=bundle();b['retrieval']['outcome']='no-applicable-method'
        self.assertTrue(method_host.verify(FakeAPI(b),ARTIFACT,task(),{'attempt_id':'A'})['methods_validated'])
        b.pop('retrieval')
        with self.assertRaises(Rejected):method_host.verify(FakeAPI(b),ARTIFACT,task(),{'attempt_id':'A'})

    def test_foreign_namespace_and_forged_identity_rejected(self):
        with self.assertRaises(Rejected):method_host.verify(FakeAPI(),{**ARTIFACT,'methods_path':'lab/other/METHODS.json'},task(),{'attempt_id':'A'})
        b=bundle();b['task_id']='OTHER'
        with self.assertRaises(Rejected):method_host.verify(FakeAPI(b),ARTIFACT,task(),{'attempt_id':'A'})

    def test_reference_does_not_inherit_but_adoption_does(self):
        b=bundle();b['uses']=[use()]
        out=method_host.verify(FakeAPI(b),ARTIFACT,task(),{'attempt_id':'A'})
        self.assertEqual(out['method_contributors'],[])
        b['uses'][0]['use_mode']='adopted'
        self.assertEqual(method_host.verify(FakeAPI(b),ARTIFACT,task(),{'attempt_id':'A'})['method_contributors'],['W2'])

    def test_selected_guard_failure_or_unknown_success_rejected(self):
        for context in ({'finite_domain':False,'exact_target':True},{}):
            b=bundle();b['uses']=[use()];b['uses'][0]['context']=context
            with self.assertRaises(Rejected):method_host.verify(FakeAPI(b),ARTIFACT,task(),{'attempt_id':'A'})
        b['uses'][0]['outcome']='inconclusive'
        self.assertTrue(method_host.verify(FakeAPI(b),ARTIFACT,task(),{'attempt_id':'A'})['methods_validated'])

    def test_unregistered_method_and_missing_evidence_rejected(self):
        b=bundle();b['uses']=[use()];api=FakeAPI(b)
        api.documents[('main',methods.SEED_INDEX)]['artifacts']=[]
        with self.assertRaisesRegex(Rejected,'Unregistered'):method_host.verify(api,ARTIFACT,task(),{'attempt_id':'A'})
        api=FakeAPI(b);api.read=lambda ref,path:(None,None)
        with self.assertRaisesRegex(Rejected,'Missing pinned'):method_host.verify(api,ARTIFACT,task(),{'attempt_id':'A'})

    def test_scoped_independent_review_and_self_review_gate(self):
        b=bundle();b['assessments']=[{'method_ref':MREF,'verdict':'supported-within-scope','scope':M['scope'],
                                    'rationale':'Checked the whole stated finite-domain contract.','evidence':[SEEDREF]}]
        target={'id':'ORIGINAL','status':'completed','authored_by':['W1'],
                'result':{'commit':'e'*40,'methods_path':'lab/factory/work/ORIGINAL/run/METHODS.json'}}
        t=task();t.update(kind='review',target_task='ORIGINAL',target_commit='e'*40,owner={'worker_id':'W3'})
        t['attempts_v4'][0]['worker_id']='W3'
        api=FakeAPI(b);tb=bundle();tb['uses']=[use()]
        api.documents[('e'*40,target['result']['methods_path'])]=tb
        state={'tasks':[target]}
        self.assertTrue(method_host.verify(api,ARTIFACT,t,{'attempt_id':'A'},state)['method_assessments_verified'])
        t['attempts_v4'][0]['worker_id']='W2'
        with self.assertRaisesRegex(Rejected,'self review'):method_host.verify(api,ARTIFACT,t,{'attempt_id':'A'},state)
        t['attempts_v4'][0]['worker_id']='W3';api.documents[(NEW,ARTIFACT['methods_path'])]['assessments'][0]['scope']='a single sample'
        with self.assertRaisesRegex(Rejected,'exact declared scope'):method_host.verify(api,ARTIFACT,t,{'attempt_id':'A'},state)

    def test_review_cannot_adopt_target_contributors_implementation(self):
        b=bundle();b['uses']=[use()];b['uses'][0]['use_mode']='adopted'
        t=task();t.update(kind='review',target_task='ORIGINAL',target_authors=['W2'])
        with self.assertRaisesRegex(Rejected,'target contributor'):
            method_host.verify(FakeAPI(b),ARTIFACT,t,{'attempt_id':'A'},{'tasks':[]})

    def test_new_target_definition_requires_a_disposition(self):
        b=bundle();tb=bundle();tb['methods']=[deepcopy(M)]
        path='lab/factory/work/ORIGINAL/run/METHODS.json'
        target={'id':'ORIGINAL','status':'completed','authored_by':['W1'],
                'result':{'commit':'e'*40,'methods_path':path}}
        t=task();t.update(kind='review',target_task='ORIGINAL',target_commit='e'*40)
        t['attempts_v4'][0]['worker_id']='W3'
        api=FakeAPI(b);api.documents[('e'*40,path)]=tb
        with self.assertRaisesRegex(Rejected,'explicit review disposition'):
            method_host.verify(api,ARTIFACT,t,{'attempt_id':'A'},{'tasks':[target]})
        api.documents[(NEW,ARTIFACT['methods_path'])]['assessments']=[{
            'method_ref':{**MREF,'commit':'e'*40,'path':path},'verdict':'needs-revision',
            'scope':'finite fixture only','rationale':'The evidence does not yet establish the whole claimed scope.',
            'evidence':[SEEDREF]}]
        self.assertTrue(method_host.verify(api,ARTIFACT,t,{'attempt_id':'A'},{'tasks':[target]})['method_assessments_verified'])


class AdmissionIntegration(unittest.TestCase):
    def test_new_claim_gate_contributors_replay_and_archive(self):
        import test_admission_v4 as v
        start=v.migrate(v.initial());c=v.cmd(start,'claim','claim-method',attempt_id='A',run_id='run-A')
        f=v.facts(token='secret-A',command_ref={'method_policy_version':1,'method_policy_blob':'f'*40})
        s,_=apply(start,c,v.principal('W1'),f)
        self.assertEqual(s['tasks'][0]['attempts_v4'][0]['method_policy_version'],1)
        finish=v.cmd(s,'complete','finish-method',attempt_id='A',generation=1,lease_token='secret-A',data={'artifact':v.result('A')})
        with self.assertRaisesRegex(Rejected,'Verified method artifact'):apply(s,finish,v.principal('W1'),v.facts(artifact=v.artifact('A')))
        a=v.artifact('A');a.update(methods_validated=True,method_assessments_verified=False,method_contributors=['W2'])
        out,_=apply(s,finish,v.principal('W1'),v.facts(artifact=a))
        self.assertEqual(out['tasks'][0]['authored_by'],['W1','W2'])
        self.assertEqual(out['tasks'][1]['target_authors'],['W1','W2'])
        self.assertEqual(replay(v.initial(),out['_engine']['journal'],out['_engine']['contexts']),out)
        compact,objects=pack(out)
        self.assertEqual(unpack(compact,lambda path:objects[path]),out)

    def test_new_speculation_gets_gate_but_original_recovery_does_not(self):
        import test_admission_v4 as v
        s=v.migrate(v.initial());s,_=v.claim(s)
        c=v.cmd(s,'speculate','spec-method',attempt_id='B',worker='W2',run_id='run-B')
        out,_=apply(s,c,v.principal('W2'),v.facts(v.T3,token='secret-B',command_ref={'method_policy_version':1}))
        self.assertNotIn('method_policy_version',out['tasks'][0]['attempts_v4'][0])
        self.assertEqual(out['tasks'][0]['attempts_v4'][1]['method_policy_version'],1)

    def test_planner_handoff_retains_method_metadata(self):
        import test_planner_handoffs as p
        s=p.initial();c=p.command(s,'claim',run_id=p.RUN)
        s,_=apply(s,c,p.W2,p.facts(lease_token='fixture-token',command_ref={'method_policy_version':1}))
        c=p.owned_command(s,'enqueue');c['data']={'tasks':[deepcopy(p.CHILD)],'finalize':True,'artifact':p.REF}
        with self.assertRaisesRegex(Rejected,'Verified method artifact'):apply(s,c,p.W2,p.facts(artifact=deepcopy(p.ARTIFACT)))
        a=deepcopy(p.ARTIFACT);a.update(methods_validated=True,method_assessments_verified=False,method_contributors=['W1'])
        out,_=apply(s,c,p.W2,p.facts(artifact=a))
        self.assertEqual(out['tasks'][0]['authored_by'],['W1','W2'])
        self.assertTrue(out['tasks'][0]['result']['methods_validated'])


class HistoricalCoverage(unittest.TestCase):
    def test_every_inventory_item_has_a_synthesis_disposition(self):
        c=json.loads((DIRECTORY/'COVERAGE.json').read_text())
        files={(f['commit'],f['path']) for f in c['source_files']}
        assigned={tuple(k) for u in c['units'] for k in u['artifact_keys']}
        self.assertEqual(files,assigned)
        self.assertEqual(len({u['id'] for u in c['units']}),len(c['units']))
        self.assertEqual(sum('task_id' in u for u in c['units']),c['counts']['factory_tasks'])
        self.assertTrue(all(u['summary'] and u['evidence'] for u in c['units']))
        self.assertEqual(c['counts']['fenced_attempts'],2)
        self.assertTrue(all(a['disposition']=='fenced-no-artifact-found' for a in c['attempts'] if a['state']=='fenced'))
        method_ids={r['method']['id'] for r in SEEDS['records']}
        self.assertEqual(method_ids,{m for u in c['units'] for m in u['method_ids']})
        for method in [r['method'] for r in SEEDS['records']]:
            self.assertTrue(method['evidence'])
        def keys(x):
            if isinstance(x,dict):return set(x)|set().union(*(keys(v) for v in x.values()))
            if isinstance(x,list):return set().union(*(keys(v) for v in x))
            return set()
        self.assertFalse({'token','lease_token','contexts','receipts'} & keys({'units':c['units'],'attempts':c['attempts']}))


if __name__=='__main__':unittest.main()
