from copy import deepcopy
from datetime import datetime,timezone
import hashlib
from lab_runtime.engine import fresh_state
from lab_runtime.storage import document,MemoryCAS
from lab_runtime.service import Auth,Admission
from lab_runtime.artifacts import FixtureArtifacts,Decisions

NOW=datetime(2026,11,15,3,45,tzinfo=timezone.utc)
REPO='bombadil-labs/ym-frontier-lab'
TOKENS={'W1':'test-only-token-W1-01234567890123456789','W2':'test-only-token-W2-01234567890123456789',
 'W3':'test-only-token-W3-01234567890123456789','F':'test-only-front-01234567890123456789','H':'test-only-health-01234567890123456789'}

def reference(n,path='lab/factory/work/test/RESULT.json'):
    return {'repository':REPO,'commit':f'{n:040x}','path':path}

def task(tid='a',kind='research',qid='q',deps=None,resources=None):
    return {'id':tid,'kind':kind,'question_id':qid,'status':'ready','origin':'user',
       'authorization_ref':'initial-user-request','question':'A test question','success':'Measured outcome',
       'stop':'No new information','depends_on':deps or [],'resource_keys':resources or [],
       'attempt':0,'generation':0,'owner':None,'authored_by':[],'attempt_history':[],'result':None}

def seed():
    s=fresh_state();s['questions']['q']={'id':'q','scope':'bounded test research','status':'active',
       'authorization_ref':'initial-user-request','units_started':0,'round_limit':6,'round':1,'no_leverage_streak':0}
    s['tasks']={i:task(i) for i in ['a','b','c']}
    s['tasks']['s']=task('s','synthesis',resources=['publication'])
    s['tasks']['p']=task('p','publish',resources=['publication'])
    return s

def bundle(producer='W1',artifact=None,bid='bundle:test',record_id='claim:test'):
    artifact=artifact or reference(1)
    return {'schema':'lab-finding-bundle-v1','bundle_id':bid,'producer':producer,
      'recorded_at':NOW.isoformat(),'source_refs':[artifact],
      'records':[{'id':record_id,'kind':'ClaimRevision','asserted_by':producer,
        'origin':'synthetic_test','recorded_at':NOW.isoformat(),'source_refs':[artifact],
        'scope':{'test':'synthetic software fixture'},'limitations':['Not a scientific result'],
        'statement':'This is a synthetic claim used only to test plumbing.',
        'assumption_ids':[],'artifact':artifact,'evidence_class':'exact-finite'}]}

class Harness:
    def __init__(self,s=None,store=None):
        self.time=NOW
        self.store=store or MemoryCAS(document(s or seed()))
        self.artifacts=FixtureArtifacts();self.decisions=Decisions();self.runs={}
        auth=Auth([{'token_sha256':hashlib.sha256(token.encode()).hexdigest(),'actor_id':who,
                    'role':'front_desk' if who=='F' else 'health' if who=='H' else 'worker'} for who,token in TOKENS.items()])
        self.service=Admission(self.store,auth,self.artifacts,self.decisions,self.runs,lambda:self.time)
        # Retain host-owned registries (Admission copies only the empty dict default).
        self.service.terminal_runs=self.runs
        self.serial=0
    def state(self):return self.store.load()[0]['state']
    def send(self,typ,data,who='W1',eid=None,rev=None):
        self.serial+=1
        cmd={'id':eid or 'event-'+str(self.serial),'type':typ,
             'expected_revision':self.state()['revision'] if rev is None else rev,'data':data}
        return self.service.handle(TOKENS[who],cmd)
    def claim(self,tid='a',who='W1'):
        self.send('ClaimTask',{'task_id':tid,'run_id':'run-'+tid,'token':'lease-token-for-'+tid+'-0123456789012345'},who)
        return self.state()['tasks'][tid]['owner']
    def finish(self,tid='a',who='W1',n=1,review=None,**doc_extra):
        t=self.state()['tasks'][tid];o=t['owner'];r=reference(n);br=reference(n+100,'lab/factory/work/test/FINDINGS.json')
        doc={'schema':'lab-task-result-v1','task_id':tid,'run_id':o['run_id'],'summary':'Synthetic test completion',
             'outcome':'narrow',**doc_extra}
        data={'task_id':tid,'token':o['token'],'generation':o['generation'],'artifact':r}
        if t['kind'] in {'research','discovery','review'}:
            b=bundle(who,r,bid='bundle:'+str(n),record_id='claim:'+str(n))
            if t['kind']=='review':
                doc['target_artifact']=t['target_artifact'];b['records'][0]={'id':'review:'+str(n),'kind':'Review',
                  'asserted_by':who,'origin':'synthetic_test','recorded_at':NOW.isoformat(),'source_refs':[r],
                  'scope':{'test':'only synthetic test'},'limitations':['Not human peer review'],
                  'target_artifact':t['target_artifact'],'target_claim_ids':['claim:1'],
                  'reviewer_identity':who,'scientific_verdict':review or 'narrow','narrative_verdict':'faithful','novelty':'uncertain'}
            self.artifacts.add(br,b);data['bundle']=br
        self.artifacts.add(r,doc)
        return self.send('CompleteTask',data,who)
