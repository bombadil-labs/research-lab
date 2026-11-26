"""Storage regressions: exact round-trip, immutable reuse, ref CAS and crash recovery."""
from copy import deepcopy
import json
import sys
import unittest
from pathlib import Path
from urllib.error import HTTPError
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'engine'))
from machine import bootstrap,apply,Facts,Principal,Rejected,replay,canonical,digest
from state_store import pack,unpack,archive_paths,JOURNAL_BATCH
from runner import API,COORD,POOL

NOW='2026-11-24T20:55:00Z'
CONTROL={'enabled':True,'budgets':{'max_active_questions':4,'max_running_tasks':3,
         'max_concurrent_research_tasks':2,'max_execution_retries':2,'lease_minutes':90}}
P=Principal('W1','worker','test:authenticated')
F=Facts(now=NOW,control=CONTROL,command_ref={'kind':'test'})

def anchor():
    return bootstrap({'schema':'research-worker-pool-v2','revision':9,'status':'ready',
        'workers':{w:{'current_task':None} for w in ('W1','W2','W3','HEALTH')},
        'questions':[],
        'tasks':[],'approval_gate':{'status':'running'}},
        {'branch':COORD,'blob':'a'*40,'imported_at':NOW})

def inspect(state,i):
    c={'schema':'lab-command-v1','id':'inspect-'+str(i),'type':'inspect',
       'expected_revision':state['revision'],'data':{}}
    out,receipt=apply(state,c,P,F)
    return out,c,receipt

def history(n=37):
    s=anchor()
    for i in range(n):s,_,_=inspect(s,i)
    return s

def fixture():
    s=history()
    for i in range(22):
        status='completed' if i%5!=0 else 'ready'
        s['tasks'].append({'id':'task-'+str(i),'status':status,'kind':'research',
          'question_id':'q','dedupe_key':'dedupe-'+str(i),'owner':None,
          'authored_by':['W2'] if status=='completed' else [],
          'task':'bounded experiment '*30,'stop':'stop if falsified',
          'result':{'commit':'a'*40,'review_status':'pending','report_path':'lab/report.md'},
          'attempts_v4':[{'id':'old-attempt-'+str(i),'worker_id':'W2','run_id':'run-'+str(i),
             'state':'completed','progress_at':NOW,'token':'archived-token',
             'checkpoints':[{'contributors':['W1','W2'],'ref':{'commit':'b'*40}}],
             'unmodeled_field':{'preserve':'exactly'}}],
          'future_field':{'unknown':'must survive'}})
    s['tasks'][0]['status']='running'
    s['tasks'][0]['owner']={'worker_id':'W2','token':'live-token','generation':2}
    m=s['_engine']
    for i in range(20):
        m['outbox'].append({'id':'effect-'+str(i),
          'kind':'ProjectFindingBundle' if i<18 else 'ReviewLateEvidence',
          'status':'verified' if i<18 else 'pending',
          'payload':{'artifact':{'commit':'b'*40},'large':'proof '*80},
          'resolution_ref':'GATEWAY/some-command' if i<18 else None,
          'resolution':{'status':'verified','delivery_verification':'not-applicable',
                        'evidence':{'precise':'receipt '+str(i)}} if i<18 else None})
    return s

class CodecTests(unittest.TestCase):
    def test_roundtrip_active_and_terminal_obligations(self):
        s=fixture();before=deepcopy(s)
        m,files=pack(s)
        self.assertEqual(s,before)
        self.assertEqual(unpack(m,files.get),s)
        self.assertEqual(m['revision'],s['revision'])
        self.assertEqual(m['tasks'][0],s['tasks'][0]) # active lease intact
        self.assertEqual(m['_engine']['outbox'][-1],s['_engine']['outbox'][-1])
        self.assertNotIn('task',m['tasks'][1])
        self.assertIn('_archive',m['tasks'][1])
        self.assertEqual(m['tasks'][1]['dedupe_key'],s['tasks'][1]['dedupe_key'])
        self.assertEqual(m['tasks'][1]['result'],s['tasks'][1]['result'])
        self.assertEqual(m['tasks'][1]['attempts_v4'][0]['worker_id'],'W2')
        self.assertEqual(len(m['_engine']['journal']),5)
        self.assertEqual(m['_storage']['journal_count'],37)
        self.assertEqual(len(m['_storage']['receipt_index']),32)
        self.assertLess(len(canonical(m)),len(canonical(s))*.65)
        # Unpacked records must never alias the cache.
        restored=unpack(m,files.get)
        restored['tasks'][1]['future_field']['unknown']='mutated'
        self.assertEqual(unpack(m,files.get),s)
    def test_replay_from_archive_and_idempotency_of_old_command(self):
        s=history();m,files=pack(s);restored=unpack(m,files.get)
        j=restored['_engine']['journal']
        self.assertEqual(replay(anchor(),j,restored['_engine']['contexts']),s)
        old_command=j[0]['command']
        out,r=apply(restored,old_command,P,F)
        self.assertEqual(out,s)
        self.assertEqual(r,s['_engine']['receipts'][old_command['id']])
        changed=deepcopy(old_command);changed['data']={'different':True}
        with self.assertRaises(Rejected):apply(restored,changed,P,F)
    def test_append_reuses_sealed_segments_and_updates_terminal_record(self):
        s=fixture();m,files=pack(s)
        after=unpack(m,files.get);after,_,_=inspect(after,99)
        after['tasks'][1]['result']['review_status']='correct-with-scope'
        after['tasks'][1]['late_evidence']=[{'commit':'c'*40}]
        m2,f2=pack(after)
        self.assertEqual(m['_storage']['journal_segments'],m2['_storage']['journal_segments'])
        self.assertNotEqual(m['_storage']['task_segments']['0'],m2['_storage']['task_segments']['0'])
        self.assertEqual(m['_storage']['task_segments']['1'],m2['_storage']['task_segments']['1'])
        self.assertEqual(unpack(m,files.get),s)
        self.assertEqual(unpack(m2,f2.get),after)
        self.assertEqual(pack(after),(m2,f2))
    def test_corruption_missing_object_tampered_index(self):
        s=fixture();m,files=pack(s)
        one=m['_storage']['journal_segments'][0]['path']
        with self.assertRaises(Rejected):unpack(m,lambda p:None if p==one else files[p])
        broken=deepcopy(files);broken[one]['journal'][0]['type']='tampered'
        with self.assertRaises(Rejected):unpack(m,broken.get)
        bad=deepcopy(m);bad['tasks'][1]['status']='ready'
        with self.assertRaises(Rejected):unpack(bad,files.get)
        bad=deepcopy(m);bad['_storage']['receipt_index'].pop('inspect-0')
        with self.assertRaises(Rejected):unpack(bad,files.get)
        bad=deepcopy(m);bad['status']='tampered'
        with self.assertRaises(Rejected):unpack(bad,files.get)
        bad_state=deepcopy(s);bad_state['_engine']['journal'][1]['previous_hash']='bad'
        with self.assertRaises(Rejected):pack(bad_state)

class FakeGit(API):
    """Model exact commit/tree/object reachability and non-forced ref update."""
    def __init__(self,state):
        super().__init__('fake')
        self.tip='a'*40
        self.trees={'b'*40:{POOL:canonical(state)+'\n','lab/other.txt':'preserve me'}}
        self.commits={self.tip:{'tree':{'sha':'b'*40},'parents':[]}}
        self.blobs={}
        for content in self.trees['b'*40].values():self.blobs[self.blob_sha(content)]=content
        self.calls=[];self.seq=100;self.race=False;self.fail_readback=False;self.fail_on=None
    def new_id(self):
        self.seq+=1
        return format(self.seq,'040x')
    def read(self,ref,path):
        if self.fail_on==ref and path==POOL:
            raise RuntimeError('simulated readback outage')
        ref=self.tip if ref==COORD else ref
        content=self.trees[self.commits[ref]['tree']['sha']].get(path)
        return (content,self.blob_sha(content)) if content is not None else (None,None)
    def request(self,method,path,body=None):
        self.calls.append((method,path,deepcopy(body)))
        if method=='GET' and path.startswith('git/ref/heads/'):
            return {'object':{'sha':self.tip}}
        if method=='GET' and path.startswith('git/commits/'):
            return self.commits[path.rsplit('/',1)[1]]
        if method=='POST' and path=='git/trees':
            tree=deepcopy(self.trees[body['base_tree']])
            for e in body['tree']:
                if 'content' in e:
                    content=e['content'];self.blobs[self.blob_sha(content)]=content
                else:content=self.blobs[e['sha']]
                tree[e['path']]=content
            sha=self.new_id();self.trees[sha]=tree
            return {'sha':sha}
        if method=='POST' and path=='git/commits':
            sha=self.new_id()
            self.commits[sha]={'tree':{'sha':body['tree']},'parents':body['parents']}
            return {'sha':sha}
        if method=='PATCH' and path.startswith('git/refs/heads/'):
            if body.get('force') is not False:raise AssertionError('force update forbidden')
            if self.race:
                # Other writer adds an unrelated artifact before ref movement.
                tree=deepcopy(self.trees[self.commits[self.tip]['tree']['sha']])
                tree['lab/concurrent.txt']='concurrent'
                t=self.new_id();self.trees[t]=tree
                c=self.new_id();self.commits[c]={'tree':{'sha':t},'parents':[self.tip]};self.tip=c
                self.race=False
            proposed=body['sha']
            if self.commits[proposed]['parents']!=[self.tip]:
                raise HTTPError(path,422,'non-fast-forward',None,None)
            self.tip=proposed
            if self.fail_readback:self.fail_on=proposed
            return {'object':{'sha':proposed}}
        raise AssertionError((method,path))

class AtomicGitTests(unittest.TestCase):
    def test_non_json_state_is_rejected_before_any_publication(self):
        original = history()
        api = FakeGit(original)
        _, sha = api.json(COORD, POOL)
        changed = deepcopy(original)
        changed['future_field'] = {'non_json_pair': ('reference', ['W2'])}
        old_head = api.tip
        with self.assertRaises(Rejected):
            api.put(COORD, POOL, changed, sha, 'must fail before writing')
        self.assertEqual(api.tip, old_head)
        self.assertEqual(api.json(COORD, POOL)[0], original)
        self.assertFalse(any(method in {'POST', 'PATCH', 'PUT'} for method, _, _ in api.calls))

    def test_one_ref_update_and_lossless_production_codec(self):
        s=fixture();api=FakeGit(s)
        old,sha=api.json(COORD,POOL)
        self.assertEqual(old,s)
        legacy_head=api.tip
        r=api.put(COORD,POOL,old,sha,'storage migration')
        self.assertEqual(r['commit']['sha'],api.tip)
        raw,raw_sha,pinned=api.raw_pool()
        self.assertEqual(raw['revision'],s['revision'])
        self.assertEqual(raw['_storage']['logical_digest'],digest(s))
        self.assertEqual(api.json(COORD,POOL)[0],s)
        self.assertEqual(api.json(legacy_head,POOL)[0],s)
        self.assertEqual(api.read(api.tip,'lab/other.txt')[0],'preserve me')
        self.assertEqual(sum(m=='PATCH' for m,_,_ in api.calls),1)
        self.assertFalse(any(m=='PUT' and p.startswith('contents/') for m,p,_ in api.calls))
        next_state,c,receipt=inspect(s,100)
        api.put(COORD,POOL,next_state,raw_sha,'accept next command')
        self.assertEqual(api.json(COORD,POOL)[0],next_state)
        last_tree=[body for method,path,body in api.calls if method=='POST' and path=='git/trees'][-1]
        self.assertTrue(any('sha' in e for e in last_tree['tree'] if e['path']!=POOL))
        self.assertEqual(api.json(COORD,POOL)[0]['_engine']['receipts'][c['id']],receipt)
    def test_ref_race_and_stale_pool_sha_never_overwrite(self):
        s=fixture();api=FakeGit(s);_,sha=api.json(COORD,POOL)
        api.race=True
        with self.assertRaises(HTTPError):api.put(COORD,POOL,s,sha,'migration')
        self.assertEqual(api.json(COORD,POOL)[0],s)
        self.assertEqual(api.read(api.tip,'lab/concurrent.txt')[0],'concurrent')
        api.put(COORD,POOL,s,sha,'retry after unrelated artifact')
        next_state,_,_=inspect(s,100)
        with self.assertRaises(HTTPError):api.put(COORD,POOL,next_state,sha,'stale physical blob')
        self.assertEqual(api.json(COORD,POOL)[0],s)
    def test_post_publish_readback_failure_preserves_accepted_receipt(self):
        s=history();api=FakeGit(s);_,sha=api.json(COORD,POOL)
        next_state,c,receipt=inspect(s,100)
        api.fail_readback=True
        with self.assertRaises(RuntimeError):api.put(COORD,POOL,next_state,sha,'accept')
        api.fail_readback=False;api.fail_on=None
        live,_=api.json(COORD,POOL)
        self.assertEqual(live,next_state)
        after,again=apply(live,c,P,F)
        self.assertEqual(after,live);self.assertEqual(again,receipt)

if __name__=='__main__':unittest.main()
