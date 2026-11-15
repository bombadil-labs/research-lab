"""Authenticated admission path: clients cannot supply Principal/Facts/receipts."""
from __future__ import annotations
import hashlib, hmac
from copy import deepcopy
from datetime import datetime, timezone
from .common import Principal, Rejected, Unauthorized, Conflict, canonical, digest, iso, ref, ident
from .engine import reduce
from .storage import UncertainWrite

class Auth:
    def __init__(self,accounts):
        # Each entry: {'token_sha256': ..., 'actor_id': ..., 'role': ...}.
        self.accounts=list(accounts)
        if len({a['token_sha256'] for a in self.accounts})!=len(self.accounts):
            raise Rejected('Duplicate credential across identities')
        for a in self.accounts:
            if len(a.get('token_sha256',''))!=64:raise Rejected('Use SHA256 credential digests')
            Principal(a['actor_id'],a['role'])
    def identify(self,token):
        if not isinstance(token,str) or not token:raise Unauthorized('Missing credential')
        d=hashlib.sha256(token.encode()).hexdigest()
        for a in self.accounts:
            if hmac.compare_digest(d,a['token_sha256']):return Principal(a['actor_id'],a['role'])
        raise Unauthorized('Invalid credential')

class Admission:
    def __init__(self,store,auth,artifacts,decisions,terminal_runs=None,clock=None):
        self.store,self.auth,self.artifacts,self.decisions=store,auth,artifacts,decisions
        self.terminal_runs=terminal_runs or {}
        self.clock=clock or (lambda:datetime.now(timezone.utc))
    def verify(self,cmd,p):
        data=cmd.get('data',{});kind=cmd.get('type');v={}
        if not isinstance(data,dict):raise Rejected('Data must be object')
        if kind in {'CompleteTask','RecordProposals'}:
            v['artifact']=self.artifacts.read(ref(data.get('artifact')))
            if 'bundle' in data:v['bundle']=self.artifacts.read(ref(data['bundle']))
        if kind in {'AuthorizeQuestion','CreateTask','ApproveProposals','PauseLab','ResumeLab','CancelTask'} and p.role=='front_desk':
            v['decision']=self.decisions.read(data.get('decision_id'),p.id)
        if kind=='RequeueFailed':
            key=data.get('terminal_receipt_id')
            if key not in self.terminal_runs:raise Rejected('No host-verified terminal execution receipt')
            v['terminal_run']=deepcopy(self.terminal_runs[key])
        return v
    def state(self,token):
        self.auth.identify(token);doc,_=self.store.load()
        # Public state view omits lease tokens. Owner gets token only via its command.
        state=deepcopy(doc['state'])
        for t in state['tasks'].values():
            if t.get('owner'):t['owner'].pop('token',None)
            for a in t.get('attempt_history',[]):a.pop('token',None)
        return state
    def handle(self,token,cmd):
        p=self.auth.identify(token)
        if not isinstance(cmd,dict) or set(cmd)!={'id','type','expected_revision','data'}:
            raise Rejected('Only id/type/expected_revision/data are accepted; no client authority fields')
        ident(cmd['id'],'command id')
        fingerprint=digest({'command':cmd,'principal':{'id':p.id,'role':p.role}})
        old,version=self.store.load()
        prior=old['processed'].get(cmd['id'])
        if prior:
            if prior['fingerprint']!=fingerprint:raise Rejected('Event id reused with different payload/identity')
            return {'duplicate':True,'event_id':cmd['id'],'accepted_revision':prior['revision']}
        verified=self.verify(cmd,p)
        if cmd['type']=='EffectReceipt':
            if p.role not in {'projector','health','front_desk'}:raise Unauthorized('Effect executor required')
            effect=next((e for e in old['outbox'] if e['id']==cmd['data'].get('effect_id')),None)
            if not effect or effect['status']=='succeeded':raise Rejected('Unknown or already completed effect')
            if effect['attempts']>=3:raise Rejected('Effect retry limit exhausted')
            verified['effect']=deepcopy(effect)
        at=iso(self.clock())
        new,effects=reduce(old['state'],cmd,p,at,verified)
        next_doc=deepcopy(old)
        record={'id':cmd['id'],'command':deepcopy(cmd),'principal':{'id':p.id,'role':p.role},
                'recorded_at':at,'verified':verified,'before':digest(old['state']),
                'after':digest(new),'effects':effects,
                'previous_event':old['events'][-1]['hash'] if old['events'] else None}
        record['hash']=digest(record)
        next_doc['events'].append(record);next_doc['state']=new
        next_doc['processed'][cmd['id']]={'fingerprint':fingerprint,'revision':new['revision']}
        next_doc['outbox'].extend([{**e,'status':'pending','attempts':0} for e in effects])
        if cmd['type']=='EffectReceipt':
            e=next(e for e in next_doc['outbox'] if e['id']==cmd['data']['effect_id'])
            e.update(status=cmd['data']['status'],attempts=e['attempts']+1,receipt=deepcopy(cmd['data']['receipt']))
        try:self.store.cas(version,next_doc)
        except UncertainWrite:
            actual,_=self.store.load();receipt=actual['processed'].get(cmd['id'])
            if receipt and receipt['fingerprint']==fingerprint:
                return {'duplicate':True,'event_id':cmd['id'],'accepted_revision':receipt['revision'],'recovered_after_uncertain_write':True}
            raise
        return {'duplicate':False,'event_id':cmd['id'],'accepted_revision':new['revision'],
                'state_hash':digest(new),'effect_ids':[e['id'] for e in effects]}


def replay(doc):
    """Rebuild from anchored genesis and accepted receipt-bearing events; NO I/O."""
    state=deepcopy(doc['initial_state']);previous=None;out=[];processed={}
    for rec in doc['events']:
        body={k:v for k,v in rec.items() if k!='hash'}
        if digest(body)!=rec['hash'] or rec['previous_event']!=previous or rec['before']!=digest(state):
            raise Rejected('Journal chain or initial state mismatch')
        p=Principal(**rec['principal'])
        state,effects=reduce(state,rec['command'],p,rec['recorded_at'],rec['verified'])
        if digest(state)!=rec['after'] or effects!=rec['effects']:raise Rejected('Replay diverged')
        fingerprint=digest({'command':rec['command'],'principal':rec['principal']})
        if rec['id'] in processed:raise Rejected('Duplicate accepted event in journal')
        processed[rec['id']]={'fingerprint':fingerprint,'revision':state['revision']}
        out.extend([{**e,'status':'pending','attempts':0} for e in effects])
        if rec['command']['type']=='EffectReceipt':
            d=rec['command']['data'];e=next(e for e in out if e['id']==d['effect_id'])
            e.update(status=d['status'],attempts=e['attempts']+1,receipt=deepcopy(d['receipt']))
        previous=rec['hash']
    if state!=doc['state'] or processed!=doc['processed']:raise Rejected('Snapshot/index drift from journal')
    if doc['outbox']!=out:
        raise Rejected('Outbox differs from accepted effect intents')
    return {'state':state,'effects':out,'event_count':len(doc['events']),'state_hash':digest(state)}


def project_pending(service, graph, projector_token):
    """Only local graph effects are implemented. No notification/scheduler actions.
    A crash after ingestion but before receipt is safe to replay: ingestion dedupes.
    """
    actor=service.auth.identify(projector_token)
    if actor.role!='projector':raise Unauthorized('Projector capability required')
    completed=[]
    snapshot,_=service.store.load()
    for e in snapshot['outbox']:
        if e['kind']!='ProjectKnowledgeBundle' or e['status']=='succeeded':continue
        receipt=service.artifacts.read(e['payload']['reference'])
        if receipt['sha256']!=e['payload']['sha256']:raise Rejected('Bundle bytes changed')
        imported=graph.ingest(receipt['document'],e['payload']['producer'])
        current,_=service.store.load()
        intent=next(x for x in current['outbox'] if x['id']==e['id'])
        if intent['status']=='succeeded':continue
        cmd={'id':e['id']+':receipt:'+str(current['state']['revision']),
             'type':'EffectReceipt','expected_revision':current['state']['revision'],
             'data':{'effect_id':e['id'],'status':'succeeded','receipt':imported}}
        service.handle(projector_token,cmd);completed.append(e['id'])
    return completed
