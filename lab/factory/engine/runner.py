"""GitHub Actions host adapter. Inputs are data; only code from main is executed.
The GitHub account is authenticated by Actions; branch lanes identify workers.
Shared account/repository write access is NOT adversarial worker isolation.
"""
from __future__ import annotations
import base64
import hashlib
from copy import deepcopy
from dataclasses import replace
import json
import os
from pathlib import Path
import secrets
import sys
import time
from urllib.request import Request,urlopen
from urllib.error import HTTPError
from urllib.parse import quote
from datetime import datetime,timezone
from machine import Principal,Facts,Rejected,bootstrap,apply,require,digest,canonical,SHA,ID
from knowledge import validate_bundle,project
from state_store import pack,unpack,archive_paths,PREFIX as STORAGE_PREFIX,MAX_OBJECT_BYTES
from repository_identity import CANONICAL_REPOSITORY,PROVENANCE_REPOSITORY,is_lab_repository,runtime_repository

REPO=CANONICAL_REPOSITORY
COORD='research/project-coordination'
POOL='lab/factory/POOL.json'
INBOX='lab/factory/commands'
LANES={'research/commands-w1':'W1','research/commands-w2':'W2',
       'research/commands-w3':'W3','research/commands-health':'HEALTH',
       'research/commands-curator':'CURATOR'}

class API:
    def __init__(self,token,repository=REPO):
        require(is_lab_repository(repository),'Wrong repository')
        self.token=token
        self.repository=repository
        self._archive_cache={}
    def request(self,method,path,body=None):
        req=Request('https://api.github.com/repos/'+self.repository+'/'+path,
                    data=None if body is None else json.dumps(body).encode(),method=method,
                    headers={'Authorization':'Bearer '+self.token,'Accept':'application/vnd.github+json',
                             'X-GitHub-Api-Version':'2022-11-28','User-Agent':'research-lab-admission-v3'})
        try:
            with urlopen(req,timeout=30) as r:return json.load(r)
        except HTTPError as e:
            if e.code==404:return None
            raise
    def read(self,ref,path):
        immutable=isinstance(ref,str) and SHA.fullmatch(ref) is not None
        cache=getattr(self,'_immutable_reads',None)
        if cache is None: cache=self._immutable_reads={}
        if immutable and (ref,path) in cache:return cache[(ref,path)]
        r=self.request('GET','contents/'+quote(path,safe='/')+'?ref='+quote(ref,safe=''))
        if r is None:return None,None
        require(isinstance(r,dict) and r.get('type')=='file'
                and SHA.fullmatch(r.get('sha','')) is not None,'Expected UTF8 file, not directory/symlink')
        size=r.get('size')
        limit=8_000_000 if path in {POOL,'lab/factory/knowledge/GRAPH.json',
                                   'lab/factory/discovery/BACKLOG.json',
                                   'lab/factory/receipts/INDEX.json'} or path.startswith(STORAGE_PREFIX) else 2_000_000
        require(type(size) is int and 0<=size<limit,'Oversized artifact or invalid size')
        source=r
        # GitHub Contents returns encoding=none and empty content for files >1 MiB.
        # Fetch the exact immutable blob named by that metadata, not a moving ref.
        if r.get('encoding')!='base64' or (size and not r.get('content')):
            source=self.request('GET','git/blobs/'+r['sha'])
            require(isinstance(source,dict) and source.get('sha')==r['sha']
                    and source.get('size')==size,'Blob identity/size mismatch')
        require(source.get('encoding')=='base64' and isinstance(source.get('content'),str),
                'Expected base64 blob content')
        try:
            raw=base64.b64decode(''.join(source['content'].split()),validate=True)
            require(len(raw)==size,'Blob byte length mismatch')
            require(hashlib.sha1(('blob '+str(size)).encode()+bytes([0])+raw).hexdigest()==r['sha'],
                    'Git blob content hash mismatch')
            result=(raw.decode('utf-8'),r['sha'])
            if immutable:cache[(ref,path)]=result
            return result
        except (ValueError,UnicodeError) as exc:
            raise Rejected('Invalid UTF8/base64 blob') from exc
    def head(self,branch):
        result=self.request('GET','git/ref/heads/'+quote(branch,safe='/'))
        head=(result or {}).get('object',{}).get('sha')
        require(isinstance(head,str) and SHA.fullmatch(head),'Branch head unavailable')
        return head
    def raw_pool(self,ref=None):
        pinned=ref or self.head(COORD)
        text,sha=self.read(pinned,POOL)
        return (None if text is None else json.loads(text)),sha,pinned
    def hydrate(self,manifest,pinned):
        # Cache by immutable content-addressed path for this invocation.
        # unpack verifies every object digest and the complete logical state.
        # New tree commits explicitly retain every referenced object.
        cache=getattr(self,'_archive_cache',None)
        if cache is None:
            cache=self._archive_cache={}
        def read_archive(path):
            if path not in cache:
                text,_=self.read(pinned,path)
                require(text is not None,'Referenced archive is missing')
                cache[path]=json.loads(text)
            return cache[path]
        return unpack(manifest,read_archive)
    def json(self,ref,path):
        if path==POOL:
            raw,sha,pinned=self.raw_pool(None if ref==COORD else ref)
            return (None if raw is None else self.hydrate(raw,pinned)),sha
        text,sha=self.read(ref,path)
        return (None if text is None else json.loads(text)),sha
    @staticmethod
    def blob_sha(content):
        raw=content.encode('utf-8')
        return hashlib.sha1(('blob '+str(len(raw))).encode()+bytes([0])+raw).hexdigest()
    def put_pool(self,data,sha,message):
        # Expected-blob CAS against an exact current branch-head snapshot.
        # Non-forced ref update of a child of that head protects against all
        # intervening commits, including other writers of unrelated artifacts.
        old,current_sha,head=self.raw_pool()
        if current_sha!=sha:
            raise HTTPError('POOL',409,'Stale POOL blob',None,None)
        require(old is not None,'Canonical pool missing')
        manifest,objects=pack(data)
        body=canonical(manifest)+'\n'
        encoded_objects={path:canonical(obj)+'\n' for path,obj in objects.items()}
        # Exercise the actual wire representation before publishing any object.
        # In-memory pack/unpack preserves Python tuples; JSON does not. Reject
        # such type loss here, never after an accepted transition is committed.
        require(unpack(json.loads(body),lambda path:json.loads(encoded_objects[path]))==data,
                'Lossless serialized storage preflight failed')
        require(len(body.encode())<MAX_OBJECT_BYTES,'Working snapshot exceeds bounded size')
        prior_paths=archive_paths(old)
        entries=[{'path':POOL,'mode':'100644','type':'blob','content':body}]
        for path,content in sorted(encoded_objects.items()):
            entry={'path':path,'mode':'100644','type':'blob'}
            # Existing objects were content-addressed and emitted canonically.
            # Reassert their blob refs in the new tree, not their full contents.
            # Newly sealed or revised archive objects are immutable additions.
            if path in prior_paths:
                entry['sha']=self.blob_sha(content)
            else:
                entry['content']=content
            entries.append(entry)
        parent=self.request('GET','git/commits/'+head)
        base_tree=(parent or {}).get('tree',{}).get('sha')
        require(isinstance(base_tree,str) and SHA.fullmatch(base_tree),'Commit tree unavailable')
        tree=self.request('POST','git/trees',{'base_tree':base_tree,'tree':entries})
        tree_sha=(tree or {}).get('sha')
        require(isinstance(tree_sha,str) and SHA.fullmatch(tree_sha),'Atomic tree creation failed')
        commit=self.request('POST','git/commits',{'message':message,'tree':tree_sha,'parents':[head]})
        commit_sha=(commit or {}).get('sha')
        require(isinstance(commit_sha,str) and SHA.fullmatch(commit_sha),'Atomic commit creation failed')
        # No force, no direct POOL contents write. New archives + manifest
        # become reachable in a single Git ref transition.
        moved=self.request('PATCH','git/refs/heads/'+quote(COORD,safe='/'),
                           {'sha':commit_sha,'force':False})
        if (moved or {}).get('object',{}).get('sha')!=commit_sha:
            # Publication may be ambiguous: fail operationally, never emit
            # a rejected scientific receipt for a possibly accepted commit.
            raise RuntimeError('Atomic ref update not confirmed')
        try:
            persisted,persisted_sha,pinned=self.raw_pool(commit_sha)
            if persisted!=manifest or persisted_sha!=self.blob_sha(body):
                raise RuntimeError('Committed storage manifest differs from preflight')
            # Use the exact new commit; don't mistake our in-memory objects
            # for readback. Drop the cache for newly written archive files.
            cache=getattr(self,'_archive_cache',{})
            for path in objects:
                if path not in prior_paths:cache.pop(path,None)
            if self.hydrate(persisted,pinned)!=data:
                raise RuntimeError('Committed logical state differs from preflight')
        except Exception as exc:
            raise RuntimeError('Atomic commit published; readback uncertain; recover from embedded receipt') from exc
        return {'commit':{'sha':commit_sha},'content':{'sha':persisted_sha}}
    def put(self,branch,path,data,sha=None,message='lab: admitted state transition'):
        if branch==COORD and path==POOL and '_engine' in data:
            return self.put_pool(data,sha,message)
        body={'branch':branch,'message':message,'content':base64.b64encode(((canonical(data) if branch==COORD and path==POOL else json.dumps(data,indent=2))+'\n').encode()).decode()}
        if sha:body['sha']=sha
        result=self.request('PUT','contents/'+quote(path,safe='/'),body)
        require(result and result.get('commit',{}).get('sha'),'Git write did not return commit receipt')
        return result


def now(): return datetime.now(timezone.utc).isoformat().replace('+00:00','Z')

def verified_artifact(api,ref,task,state=None):
    require(isinstance(ref,dict) and SHA.fullmatch(ref.get('commit','')),'Exact artifact ref required')
    expected={'review':'research/new-project-review'}.get(task['kind'],'research/factory-work' if task['kind'] in {'research','discovery'} else COORD)
    require(ref.get('branch')==expected,'Wrong evidence branch')
    prefix={'review':'lab/factory/reviews/'}.get(task['kind'],'lab/factory/work/' if task['kind'] in {'research','discovery'} else 'lab/factory/')
    for key in ('report_path','result_path'):
        p=ref.get(key,'');require(isinstance(p,str) and p.startswith(prefix) and '..' not in Path(p).parts and '\\' not in p,'Unsafe artifact path')
    # Prove commit is reachable from the allowed branch; arbitrary public SHA is not enough.
    comparison=api.request('GET','compare/'+ref['commit']+'...'+quote(expected,safe=''))
    require(comparison and comparison.get('status') in {'ahead','identical'},'Artifact not on authorized branch')
    report,_=api.read(ref['commit'],ref['report_path']);result,_=api.json(ref['commit'],ref['result_path'])
    require(report and isinstance(result,dict),'Missing report/result')
    if task.get('nonexperimental'):
        require(result.get('experiments_performed') is False and result.get('new_derivations_performed') is False,
                'Existing-evidence task cannot contain experimental validation')
    rid=result.get('task_id',result.get('assignment_id'))
    require(rid==task['id'],'Result belongs to another task')
    out={'ref':ref,'attempt_id':result.get('attempt_id'),'task_id':rid,
         'evidence_class':result.get('evidence_class',result.get('proof_status','reported')),
         'scientific_verdict':result.get('scientific_verdict','unreviewed'),
         'narrative_verdict':result.get('narrative_verdict','unclear'),
         'target_commit':result.get('target_commit'),'no_continuation':result.get('no_continuation') is True}
    if task['kind']=='review':
        leverage=result.get('decision_leverage')
        require(leverage in {None,'meaningful','none'},'Unrecognized reviewer decision leverage')
        out['decision_leverage']=leverage
    if task['kind'] in {'research','discovery'}:
        path=ref.get('bundle_path','');require(path.startswith(prefix) and '..' not in Path(path).parts,'Typed bundle path required')
        bundle,_=api.json(ref['commit'],path);validate_bundle(bundle)
        require(bundle['question_id']==task['question_id'],'Bundle question mismatch')
        # Validate every referenced evidence artifact is actually accessible at pinned commit.
        for claim in bundle['claims']:
            for ev in claim['evidence']:
                text,_=api.read(ev['commit'],ev['path']);require(text is not None,'Missing pinned evidence')
        out['bundle_validated']=True
    from method_host import verify as verify_methods
    out.update(verify_methods(api,ref,task,result,state))
    return out


def verified_planner_artifact(api, ref, task, verified):
    """Bind immutable planning evidence to its original owner, not the rescuer."""
    require(task.get('kind') in {'plan','synthesis'}, 'Unsupported handoff task kind')
    owner=task.get('owner') or {}
    run_id=owner.get('run_id','')
    require(isinstance(run_id,str) and ID.fullmatch(run_id), 'Original planner run missing')
    prefix='lab/factory/decisions/'+task['id']+'/'+run_id+'/'
    require(all(ref.get(k,'').startswith(prefix) for k in ('report_path','result_path')),
            'Planner evidence escapes original run namespace')
    result,_=api.json(ref['commit'],ref['result_path'])
    require(result.get('task_id')==task['id'] and result.get('question_id')==task['question_id']
            and result.get('worker_id')==owner.get('worker_id') and result.get('run_id')==run_id,
            'Original planner RESULT identity mismatch')
    require(all(isinstance(result.get(k),str) and result[k].strip()
                for k in ('evidence_class','scientific_verdict')), 'Planner evidence classification required')
    packets=result.get('frozen_packet_paths',[])
    require(isinstance(packets,list), 'Planner packet list required')
    packets=list(packets)
    if result.get('frozen_packet_path'): packets.append(result['frozen_packet_path'])
    require(len(packets)<=4, 'Planner packet budget')
    for path in packets:
        require(isinstance(path,str) and path.startswith(prefix)
                and '..' not in Path(path).parts and '\\' not in path, 'Unsafe planner packet path')
        text,_=api.read(ref['commit'],path)
        require(isinstance(text,str) and text.strip(), 'Missing frozen planner packet')
    return {**verified, 'question_id':result['question_id'], 'worker_id':result['worker_id'],
            'run_id':run_id, 'packet_paths':sorted(set(packets)), 'planner_identity_verified':True}


def verified_checkpoint(api, ref, task, attempt):
    """Trusted host verification for both new and orphaned immutable checkpoints.

    All provenance fields returned here are derived from pool owner and readback,
    not supplied as authenticated facts by the command author.
    """
    require(isinstance(ref,dict) and SHA.fullmatch(ref.get('commit','')),
            'Exact checkpoint commit required')
    expected={'review':'research/new-project-review'}.get(task['kind'],'research/factory-work')
    require(ref.get('branch')==expected,'Checkpoint wrong branch')
    dirname='reviews' if task['kind']=='review' else 'work'
    run_id=attempt['run_id']
    require(isinstance(run_id,str) and ID.fullmatch(run_id),'Unsafe source run ID')
    prefix=f'lab/factory/{dirname}/{task["id"]}/{run_id}/checkpoints/'
    path=ref.get('path','')
    require(isinstance(path,str) and path.startswith(prefix) and
            path.endswith('.json') and '..' not in Path(path).parts and
            '\\' not in path, 'Checkpoint outside attempt namespace')
    # The immutable commit must be an ancestor of the correct evidence branch.
    comparison=api.request('GET','compare/'+ref['commit']+'...'+quote(expected,safe=''))
    require(comparison and comparison.get('status') in {'ahead','identical'},
            'Checkpoint commit not on expected artifact branch')
    data,_=api.json(ref['commit'],path)
    require(isinstance(data,dict) and data.get('schema')=='lab-checkpoint-v1',
            'Unrecognized checkpoint schema')
    require(data.get('task_id')==task['id'] and
            data.get('attempt_id')==attempt['id'], 'Checkpoint attribution mismatch')
    stage=data.get('stage')
    require(type(stage) is int and 1<=stage<=8,'Checkpoint milestone budget')
    summary=data.get('progress_summary');remaining=data.get('remaining_work')
    require(isinstance(summary,str) and len(summary.strip())>=20 and
            isinstance(remaining,str) and len(remaining.strip())>=10,
            'Checkpoint needs an informative progress/remaining-work manifest')
    evidence=data.get('evidence',[])
    require(isinstance(evidence,list) and len(evidence)<=20,
            'Checkpoint evidence list invalid')
    for item in evidence:
        require(isinstance(item,dict) and SHA.fullmatch(item.get('commit','')) and
                isinstance(item.get('path'),str) and item['path'] and
                '..' not in Path(item['path']).parts and '\\' not in item['path'],
                'Malformed pinned checkpoint evidence')
        content,_=api.read(item['commit'],item['path'])
        require(content is not None,'Pinned checkpoint evidence does not exist')
    # Preserve trusted transitive provenance when source itself reused a prior
    # checkpoint. Do not trust a worker-supplied contributors list.
    contributors={attempt['worker_id']}
    for used in attempt.get('adopted_checkpoints',[]):
        contributors.update(used.get('contributors',[]))
    out={'ref':ref,'branch':expected,'path':path,'commit':ref['commit'],
         'task_id':task['id'],'attempt_id':attempt['id'],'stage':stage,
         'progress_summary':summary,'remaining_work':remaining,
         'contributors':sorted(contributors),
         'evidence':data.get('evidence',[])}
    return out


def project_outbox(api,state):
    """Rebuild graph deterministically from all accepted bundles; no claims promoted."""
    records=[]
    for effect in state['_engine']['outbox']:
        if effect['kind'] not in {'ProjectFindingBundle','ProjectReview'}:continue
        a=effect['payload']['artifact']
        bundle=None
        if a.get('bundle_path'): bundle,_=api.json(a['commit'],a['bundle_path'])
        if effect['kind']=='ProjectFindingBundle':require(bundle is not None,'Missing committed finding bundle')
        result,_=api.json(a['commit'],a['result_path'])
        if bundle is None:bundle={'schema':'research-finding-bundle-v1','question_id':result.get('question_id','unknown'),'claims':[],'relations':[]}
        record={'artifact':{'repository':PROVENANCE_REPOSITORY,'commit':a['commit'],'path':a.get('bundle_path',a['result_path'])},
                'bundle':bundle,'asserted_by':effect['payload']['worker_id'],
                'contributors':effect['payload'].get('contributors',[effect['payload']['worker_id']]),
                'recorded_at':next(e['recorded_at'] for e in state['_engine']['journal'] if effect['id'].startswith(e['id']+':'))}
        if effect['kind']=='ProjectReview':
            target=effect['payload']['target_ref']
            record['review']={'target':{'repository':PROVENANCE_REPOSITORY,'commit':target['commit'],'path':target['result_path']},
                              'scientific_verdict':result['scientific_verdict'],'narrative_verdict':result['narrative_verdict'],
                              'novelty':result.get('novelty','uncertain')}
        records.append(record)
    # Seed records are explicitly labelled historical/importer attributions, never invented events.
    seed,_=api.json('main','lab/factory/knowledge/seed-records.json')
    records=(seed or [])+records
    graph=project(records)
    from method_host import project as project_methods
    catalog=project_methods(api,state)
    if catalog is not None:
        from methods import extend_graph
        graph=extend_graph(graph,catalog)
    path='lab/factory/knowledge/GRAPH.json';old,sha=api.json(COORD,path)
    if old!=graph:api.put(COORD,path,graph,sha,'knowledge: rebuild attributed finding projection')
    return {'nodes':len(graph['nodes']),'assertions':len(graph['assertions']),'digest':graph['content_sha256']}


def reconcile_projected_outbox(api,state,state_sha,graph):
    """Journal a host-verified reconciliation, never a worker-lane claim.

    If a crash occurs after the POOL CAS but before standalone receipt
    publication, the next invocation reconstructs the exact embedded receipt.
    The graph remains a replaceable projection, and no external delivery is
    inferred from the projection.
    """
    from outbox_reconcile import plan, PROJECT_KINDS, GRAPH_PATH
    def publish_receipts(snapshot):
        for e in snapshot['_engine']['journal']:
            if e.get('role')!='projector' or e.get('type')!='reconcile_outbox':
                continue
            receipt=snapshot['_engine']['receipts'][e['id']]
            path='lab/factory/receipts/GATEWAY/'+e['id']+'.json'
            expected={**receipt,'command_hash':digest(e['command']),
                      'source':e['command_ref']}
            old,sha=api.json(COORD,path)
            if old is None:
                api.put(COORD,path,expected,message='lab: publish exact projector reconciliation receipt')
            else:
                require(old==expected,'Conflicting projector receipt')
    publish_receipts(state)
    control,_=api.json('main','lab/factory/CONTROL.json')
    if not control.get('enabled'):
        return state
    # Read the exact graph back; confirm the computed content digest,
    # including the body, instead of trusting the write acknowledgment.
    persisted,blob=api.json(COORD,GRAPH_PATH)
    require(isinstance(persisted,dict) and persisted.get('content_sha256')==graph['digest']
            and digest({k:v for k,v in persisted.items() if k!='content_sha256'})==graph['digest']
            and SHA.fullmatch(blob or '') is not None,'Graph projection readback mismatch')
    ref={'branch':COORD,'path':GRAPH_PATH,'blob_sha':blob,'content_sha256':graph['digest'],
         'covered_effect_ids':sorted(e['id'] for e in state['_engine']['outbox'] if e['kind'] in PROJECT_KINDS)}
    updates=plan(state,ref)
    if not updates:
        return state
    cid='gateway-reconcile-outbox-r'+str(state['revision'])+'-'+digest(updates)[:16]
    command={'schema':'lab-command-v1','id':cid,'type':'reconcile_outbox',
             'expected_revision':state['revision'],'data':{'graph_ref':ref,'updates':updates}}
    source={'kind':'trusted-projector-readback','graph_blob_sha':blob,'graph_digest':graph['digest']}
    principal=Principal('GATEWAY','projector','trusted-gateway:graph-readback')
    seeds,_=api.json('main','lab/factory/INBOX.json')
    facts=Facts(now=now(),control=control,intake=tuple((seeds or {}).get('seeds',[])),
                artifact={'graph_ref':ref},command_ref=source)
    after,receipt=apply(state,command,principal,facts)
    api.put(COORD,POOL,after,state_sha,'lab: admit read-back outbox reconciliation')
    publish_receipts(after)
    print('Outbox reconciliation:',json.dumps(receipt['response']))
    return after


def refresh_views(api,state):
    """Retry repairable projections from fresh canonical state, never commands."""
    for attempt in range(3):
        try:
            return _refresh_views_once(api,state)
        except HTTPError as exc:
            if exc.code not in {409,422} or attempt == 2:
                raise
            state,_=api.json(COORD,POOL)


def _refresh_views_once(api,state):
    """Repairable display views; authoritative transitions already committed atomically."""
    from worker_handoff import admission_summary
    control,_=api.json('main','lab/factory/CONTROL.json')
    admissions=admission_summary(state,control)
    def put_changed(branch,path,body):
        old,sha=api.json(branch,path)
        if old!=body:api.put(branch,path,body,sha,'lab: project accepted state; no scientific promotion')
    if state['_engine'].get('cultivation'):
        c=state['_engine']['cultivation']
        body={'schema':'lab-cultivation-view-v1','authority':'projection-only',
              'revision':state['revision'],'project_id':'graph-validation','automation_id':c['config']['automation_id'],
              'scheduler':c['scheduler'],'pending_effect':c.get('pending_effect'),
              'inventory':c.get('inventory'),'recent_passes':c.get('passes',[])[-12:],
              'request_lineage':c.get('requests',{}),'noops':c['noop_runs'],
              'admissions':[x for x in admissions['admissions'] if x['pool']=='maintenance']}
        put_changed(COORD,'lab/factory/knowledge/CULTIVATION.json',body)
    reviews,review_sha=api.json('research/new-project-review','lab/reviews/LATEST.json')
    reviews=reviews or {'schema':'ym-project-review-v1','assessments':{}}
    for q in state['questions']:
        completed=[t for t in state['tasks'] if t.get('question_id')==q['id'] and t['status']=='completed' and t['kind'] in {'research','discovery'} and t.get('result')]
        if not completed:continue
        t=max(completed,key=lambda x:x.get('completed_at',''));r=t['result']
        old,sha=api.json('research/factory-work','lab/projects/'+q['id']+'/LATEST.json')
        if not old or old.get('commit')!=r['commit']:
            body={'schema':'ym-project-handoff-v1','project_id':q['id'],'updated_at':t.get('completed_at'),
                  'status':'complete','headline':t['id']+' completed; see exact evidence',
                  'summary':r.get('scientific_verdict','Reported result; no automatic truth assessment'),
                  'next_gate':'Independent review of this exact artifact; then scoped synthesis.',
                  'evidence':r.get('evidence_class','reported'),
                  'limitations':'Completion and graph ingestion are not theorem verification. Follow the report scope.',
                  'checkpoint_url':'https://github.com/'+REPO+'/blob/'+r['commit']+'/'+r['report_path'],
                  'commit':r['commit'],'findings':[]}
            api.put('research/factory-work','lab/projects/'+q['id']+'/LATEST.json',body,sha,'lab: publish completed artifact pointer')
        rs=[x for x in state['tasks'] if x['kind']=='review' and x['status']=='completed' and x.get('target_commit')==r['commit'] and x.get('result')]
        if rs:
            v=max(rs,key=lambda x:x.get('completed_at',''));vr=v['result'];verdict=vr.get('scientific_verdict','narrow')
            if verdict=='correct-with-scope':verdict='approve-with-scope'
            if verdict not in {'approve-with-scope','narrow','fail','blocked'}:verdict='narrow'
            assessment={'status':verdict,'target_commit':r['commit'],'verdict':vr.get('scientific_verdict','narrow'),
                        'summary':'Independent assistant assessment; inspect exact review for limitations.',
                        'narrative_verdict':vr.get('narrative_verdict','unclear'),'updated_at':v.get('completed_at'),
                        'url':'https://github.com/'+REPO+'/blob/'+vr['commit']+'/'+vr['report_path']}
            if reviews['assessments'].get(q['id'])!=assessment:
                reviews['assessments'][q['id']]=assessment;reviews['updated_at']=v.get('completed_at')
    put_changed('research/new-project-review','lab/reviews/LATEST.json',reviews)
    old,sha=api.json(COORD,'lab/factory/STATE.json')
    mode=state['_engine']['mode'];gate=state.get('approval_gate') or {}
    synth=[t for t in state['tasks'] if t['kind']=='synthesis' and t['status']=='completed' and t.get('result')]
    latest=max(synth,key=lambda t:t.get('completed_at','')) if synth else None
    url=None
    if latest:url='https://github.com/'+REPO+'/blob/'+latest['result']['commit']+'/'+latest['result']['report_path']
    if mode=='awaiting_approval':summary='Research is intentionally held for explicit selection of proposal options: '+', '.join(gate.get('proposed_ids',[]))
    elif mode=='paused':summary='The lab is paused by the user. Existing proposal selections and unfinished obligations remain recorded; work does not continue during the pause.'
    elif mode=='running' and gate.get('scope')=='new-research' and gate.get('status')=='preparing_proposal':
        summary='Preparing one proposal slate for new research; authorized work, cultivation and independent visitors continue.'
    elif mode=='running' and gate.get('scope')=='new-research' and gate.get('status')=='awaiting_selection':
        summary=('New research awaits explicit selection of proposal options: '+', '.join(gate.get('proposed_ids',[]))
                 +'. Authorized work, cultivation and independent visitors continue; no new agenda is activated.')
    else:summary=('Admissions: '+str(admissions['ordinary'])+' ordinary, '+str(admissions['maintenance'])
                  +' maintenance, '+str(admissions['visitor'])+' visitors; '+str(admissions['ready_tasks'])+' ready. '
                  +str(admissions['with_accepted_checkpoints'])+' held admissions have accepted checkpoints. '
                  +'Admission and heartbeat do not establish current execution or scientific progress.')
    if old:
        old['authority']='Display projection only; POOL transitions are admitted by code.'
        old['pool_ref']=COORD+':'+POOL;old['revision']=state['revision'];old['updated_at']=state['updated_at']
        old['active_assignment']=None;old['questions']=state['questions'];old['status']=mode
        old['summary']=summary
        old['admission_summary']=admissions
        if gate.get('scope')=='new-research':
            old['proposal_gate']={k:deepcopy(gate[k]) for k in
                ('status','scope','task_id','proposal_commit','proposed_ids','background_obligations') if k in gate}
        else:
            old.pop('proposal_gate',None)
        old['weekly_review_due_at']=state.get('weekly_review_due_at')
        old['last_daily_scan']=state.get('last_daily_scan')
        old['latest_synthesis_url']=url
        old['outbox_status_counts']={k:sum(e.get('status')==k for e in state['_engine']['outbox'])
                                    for k in sorted({e.get('status','pending') for e in state['_engine']['outbox']})}
        # Preserve legacy review-history fields as historical, not as current evidence.
        old['legacy_pointer_note']='assignment_history, dashboard_projects and last_review_consumed are legacy historical fields; current questions and latest_synthesis_url are projected from POOL.'
        put_changed(COORD,'lab/factory/STATE.json',old)
    put_changed(COORD,'lab/projects/COORDINATION.json',{'schema':'ym-coordination-v1','updated_at':state['updated_at'],
                'verdict':mode.upper(),'summary':summary,'next_priority':'Use the current admitted queue; preserve review and approval gates.','synthesis_url':url})


def host_facts(api,command,state,control,source):
    seeds,_=api.json('main','lab/factory/INBOX.json')
    from method_host import rollout_source
    source=rollout_source(api,source,command.get('type'))
    f=Facts(now=now(),control=control,intake=tuple((seeds or {}).get('seeds',[])),
            lease_token=secrets.token_hex(20),command_ref=source)
    kind=command.get('type');data=command.get('data',{})
    if kind in {'claim','speculate'}:
        from visitors import command_lanes,assignments
        worker=command_lanes(control,LANES).get(source.get('branch'))
        grant=assignments(control).get(worker) or {}
        if (worker not in state['workers']
                and (grant.get('runtime_ref') or {}).get('adapter')=='codex-fresh-subagent'):
            from visitor_host import verify_spawn
            f=replace(f,visitor_runtime=verify_spawn(api,control,worker,f.now))
    if kind in {'ideate','select_proposal'}:
        from standing_questions import capture_context
        f=replace(f,ideation_context=capture_context(api,control))
    if (kind in {'complete','fail','decision','late_evidence','recover_complete','recover_handoff','cultivation_recover'}
            or (kind=='enqueue' and data.get('finalize') is True)):
        t=next((x for x in state['tasks'] if x['id']==command.get('task_id')),None)
        require(t,'Task missing')
        verified=verified_artifact(api,data.get('artifact'),t,state)
        if kind=='recover_handoff' or (kind in {'enqueue','decision'} and data.get('finalize') is True):
            verified=verified_planner_artifact(api,data.get('artifact'),t,verified)
        # For v4, every new attempt's result resides in that exact run's
        # namespace. Legacy migrated v3 results retain v3 compatibility.
        if state.get('_engine',{}).get('attempt_mode')=='v4' and t.get('kind') in {'research','discovery','review'}:
            source_id=data.get('source_attempt_id') if kind=='recover_complete' else command.get('attempt_id')
            if not source_id:
                source_id=next((a['id'] for a in t.get('attempts_v4',[])
                    if a['token']==command.get('lease_token') and
                    a['generation']==command.get('generation')),None)
            source_attempt=next((a for a in t.get('attempts_v4',[])
                                 if a['id']==source_id),None)
            require(source_attempt,'Unknown source attempt for result')
            expected_prefix=('lab/factory/reviews/' if t['kind']=='review' else 'lab/factory/work/')+t['id']+'/'+source_attempt['run_id']+'/'
            is_legacy=source_attempt.get('migrated_from_v3') is True and not command.get('attempt_id')
            ref=data.get('artifact',{})
            task_prefix=('lab/factory/reviews/' if t['kind']=='review' else 'lab/factory/work/')+t['id']+'/'
            require(ref.get('result_path','').startswith(task_prefix) and
                    ref.get('report_path','').startswith(task_prefix),
                    'Result escapes task namespace')
            if not is_legacy:
                require(ref.get('result_path','').startswith(expected_prefix) and
                        ref.get('report_path','').startswith(expected_prefix),
                        'Result escapes original attempt namespace')
            require(verified.get('attempt_id')==source_id or
                    (is_legacy and verified.get('attempt_id') is None),
                    'RESULT attempt_id does not match its source')
        f=replace(f,artifact=verified)
    elif kind=='fence_empty_ideation':
        # Never infer missing proposals from the queue alone. Search every
        # exhaustion-epoch directory at the pinned coordination commit.
        t=next((x for x in state['tasks'] if x['id']==command.get('task_id')),None)
        require(t and t.get('kind')=='ideate','Ideation task missing')
        o=t.get('owner') or {}
        require(ID.fullmatch(t['id']) and ID.fullmatch(o.get('run_id','')),
                'Invalid original ideation namespace')
        pinned=api.head(COORD)
        root=api.request('GET','contents/lab/factory/proposals?ref='+quote(pinned,safe=''))
        require(isinstance(root,list),'Cannot attest proposal namespace absence')
        for epoch in root:
            require(isinstance(epoch,dict) and epoch.get('type') in {'dir','file'},
                    'Unexpected proposal root entry')
            if epoch.get('type')=='file':
                require(o['run_id'] not in epoch.get('path',''),
                        'Original proposal evidence exists outside a run directory')
                continue
            path=epoch['path'].rstrip('/')+'/'+o['run_id']
            observed=api.request('GET','contents/'+quote(path,safe='/')+
                                 '?ref='+quote(pinned,safe=''))
            require(observed is None,'Original ideator has proposal or partial evidence; assess it before fencing')
        f=replace(f,artifact={'empty_ideation_namespace':{
            'task_id':t['id'],'run_id':o['run_id'],'generation':o['generation']},
            'observed_commit':pinned})
    elif kind=='fence_empty_planner':
        t=next((x for x in state['tasks'] if x['id']==command.get('task_id')),None)
        require(t and t.get('kind') in {'plan','synthesis'},'Planner missing')
        o=t.get('owner') or {}
        require(ID.fullmatch(t['id']) and ID.fullmatch(o.get('run_id','')),'Invalid planner namespace')
        pinned=api.head(COORD)
        path='lab/factory/decisions/'+t['id']+'/'+o['run_id']
        observed=api.request('GET','contents/'+quote(path,safe='/')+'?ref='+quote(pinned,safe=''))
        require(observed is None,'Original planner namespace exists; inspect for recovery')
        f=replace(f,artifact={'empty_planner_namespace':{'task_id':t['id'],'run_id':o['run_id'],'generation':o['generation']},'observed_commit':pinned})
    elif kind in {'checkpoint','adopt_checkpoint'}:
        t=next((x for x in state['tasks'] if x['id']==command.get('task_id')),None)
        require(t and t.get('kind') in {'research','discovery','review'},
                'Checkpoint task missing or unsupported')
        aid=command.get('attempt_id') if kind=='checkpoint' else data.get('source_attempt_id')
        # A legacy v3 claimant may omit the new attempt ID; match its existing
        # token to the migrated owner instead.
        if not aid and kind=='checkpoint':
            aid=next((a['id'] for a in t.get('attempts_v4',[])
                      if a['worker_id']==source.get('worker') and
                      a['token']==command.get('lease_token')),None)
        matching=[a for a in t.get('attempts_v4',[]) if a['id']==aid]
        require(len(matching)==1,'Unknown checkpoint source attempt')
        f=replace(f,checkpoint=verified_checkpoint(api,data.get('artifact'),t,matching[0]))
    elif kind=='propose':
        ref=data.get('artifact');require(isinstance(ref,dict) and ref.get('branch')==COORD and SHA.fullmatch(ref.get('commit','')),'Invalid proposal ref')
        for key in ('report_path','result_path'):
            require(ref.get(key,'').startswith('lab/factory/proposals/') and '..' not in Path(ref[key]).parts,'Proposal path invalid')
        text,_=api.read(ref['commit'],ref['report_path']);result,_=api.json(ref['commit'],ref['result_path'])
        require(text and isinstance(result,dict),'Missing proposal files')
        options=result.get('options',[])
        require(isinstance(options,list) and all(isinstance(o,dict) and o.get('id') and o.get('question_id') and o.get('question') and o.get('first_test') and o.get('stop') for o in options),'Frozen proposal options required')
        from standing_questions import verify_proposal
        ideator=next((x for x in state['tasks'] if x['id']==command.get('task_id')),None)
        require(ideator and ideator.get('kind')=='ideate','Ideation task missing')
        verified=verify_proposal(api,result,ideator,state)
        f=replace(f,proposal={'ref':ref,'option_ids':[o['id'] for o in options],'options':options,**verified})
    if kind in {'complete','cultivation_recover'} and t.get('kind')=='maintenance':
        from cultivation_host import verify_pass
        result,_=api.json(data['artifact']['commit'],data['artifact']['result_path'])
        f=replace(f,cultivation=verify_pass(api,data['artifact'],t,result,state,f.now,recovery=kind=='cultivation_recover'))
        f.cultivation['contributors']=f.artifact.get('method_contributors',[])
        if f.cultivation.get('scheduler'):
            from cultivation_host import pending_commands
            f.cultivation['scheduler']['pending_commands']=pending_commands(api,state,command['id'])
    elif kind=='cultivation_open':
        from cultivation_host import current_snapshot,scheduler_observation
        require(state['_engine'].get('cultivation'),'Cultivation is not installed')
        observed=scheduler_observation(api,data.get('scheduler_ref'),f.now,
                  expected_id=state['_engine']['cultivation']['config']['automation_id'])
        f=replace(f,cultivation={'snapshot':current_snapshot(api,state),'scheduler':observed})
    elif kind=='cultivation_fence_empty':
        from cultivation import recoverable
        # Pure transition verifies the actor and elapsed time. The host only
        # proves this exact namespace has no artifacts; an existing checkpoint
        # or partial result is a blocker, never permission to repeat it.
        t=next((x for x in state['tasks'] if x['id']==command.get('task_id')),None)
        require(t and t.get('kind')=='maintenance' and t.get('owner'),'Maintenance owner missing')
        owner=t['owner']; pinned=api.head(COORD)
        path='lab/factory/cultivation/runs/'+t['id']+'/'+owner['run_id']
        observed=api.request('GET','contents/'+quote(path,safe='/')+'?ref='+pinned)
        require(observed is None,'Original maintenance artifacts exist; inspect for recovery')
        f=replace(f,cultivation={'empty_namespace':{'commit':pinned,'path':path,'run_id':owner['run_id'],'generation':owner['generation']}})
    elif kind in {'cultivation_schedule_prepare','cultivation_schedule_ack','cultivation_schedule_ack_matching','cultivation_rearm','cultivation_cancel_intent'}:
        from cultivation_host import current_snapshot,scheduler_observation,pending_commands
        require(state['_engine'].get('cultivation'),'Cultivation is not installed')
        observed=scheduler_observation(api,data.get('scheduler_ref'),f.now,
                  expected_id=state['_engine']['cultivation']['config']['automation_id'])
        observed['pending_commands']=pending_commands(api,state,command['id'])
        f=replace(f,cultivation={'snapshot':current_snapshot(api,state),'scheduler':observed})
    return f


def process(api,command,worker,source,config):
    from machine import ID
    require(ID.fullmatch(command.get('id','')) is not None,'Invalid command ID')
    role='health' if worker=='HEALTH' else 'maintenance' if worker=='CURATOR' else 'worker'
    p=Principal(worker,role,source['commit']+':'+source['path'])
    receipt_path='lab/factory/receipts/'+worker+'/'+command['id']+'.json'
    previous,_=api.json(COORD,receipt_path)
    if previous:
        require(previous.get('command_hash')==digest(command),'Changed command under used ID')
        return previous
    for attempt in range(3):
        control,_=api.json('main','lab/factory/CONTROL.json')
        s,sha=api.json(COORD,POOL);require(s is not None,'Queue unavailable')
        try:
            require(config.get('enabled') is True,'Gateway not enabled')
            require('_engine' in s,'Migration not installed')
            # A POOL commit may have succeeded before its standalone receipt.
            # Replay its embedded receipt BEFORE reopening now-terminal owners
            # or re-reading artifacts; apply verifies command/principal identity.
            if command['id'] in s['_engine']['receipts']:
                f=Facts(now=now(),control=control)
            else:
                f=host_facts(api,command,s,control,source)
            next_state,receipt=apply(s,command,p,f)
            if next_state!=s: api.put(COORD,POOL,next_state,sha)
            receipt={**receipt,'command_hash':digest(command),'source':source}
        except Rejected as e:
            receipt={'schema':'lab-command-receipt-v1','id':command['id'],'command_hash':digest(command),
                     'status':'rejected','reason':str(e),'worker_id':worker,'source':source,'recorded_at':now()}
        except HTTPError as e:
            if e.code in {409,422} and attempt<2:continue
            raise
        old,rsha=api.json(COORD,receipt_path)
        if old is None:api.put(COORD,receipt_path,receipt,message='lab: record admission receipt')
        elif old.get('command_hash')!=digest(command):raise Rejected('Conflicting receipt')
        return receipt
    raise RuntimeError('State contention; do not start work without accepted receipt')


def main():
    repository=runtime_repository(os.environ)
    api=API(os.environ['GH_TOKEN'],repository=repository)
    config,_=api.json('main','lab/factory/ADMISSION.json');require(config,'Admission config missing')
    event_name=os.environ.get('GITHUB_EVENT_NAME');event=json.loads(Path(os.environ['GITHUB_EVENT_PATH']).read_text())
    require(os.environ.get('GITHUB_ACTOR') in config['allowed_github_actors'],'Untrusted GitHub invocation')
    if event_name=='workflow_dispatch':
        inputs=event.get('inputs',{});op=inputs.get('operation','inspect')
        state,sha=api.json(COORD,POOL)
        if op=='bootstrap':
            require(config.get('migration_authorized') is True,'Migration not authorized')
            if '_engine' not in state:
                require(not any(t['status']=='running' for t in state['tasks']),'Drain live workers first')
                state=bootstrap(state,{'branch':COORD,'blob':sha,'imported_at':now()})
                api.put(COORD,POOL,state,sha,'lab: adopt guarded state machine; preserve prior work')
        elif op in {'approve','pause','resume'}:
            raise Rejected('Privileged control requires an immutable main-branch front-desk authorization record; workflow_dispatch alone is not a user decision')
        elif op!='inspect':raise Rejected('Unknown manual operation')
        print(json.dumps({'mode':state.get('_engine',{}).get('mode'),'revision':state['revision'],'tasks':len(state['tasks'])}))
    if config.get('enabled') and config.get('migration_authorized'):
        live,lsha=api.json(COORD,POOL)
        if '_engine' not in live:
            live=bootstrap(live,{'branch':COORD,'blob':lsha,'imported_at':now()})
            api.put(COORD,POOL,live,lsha,'lab: guarded migration of drained pool; no research replay')
    if config.get('enabled'):
        # User-authorized storage-only migration. No new command, lease,
        # revision, scientific status, or approval transition. Preflight and
        # exact commit readback are performed by the same atomic writer.
        raw,raw_sha,pinned=api.raw_pool()
        control,_=api.json('main','lab/factory/CONTROL.json')
        if (control.get('enabled') and raw and '_engine' in raw and '_storage' not in raw
                and raw['_engine']['mode'] in {'running','awaiting_approval'}):
            api.put(COORD,POOL,raw,raw_sha,
                    'lab: migrate revision '+str(raw['revision'])+' to lossless segmented storage')
            print('Storage migration verified at logical revision',raw['revision'])
        from frontdesk import run as apply_frontdesk_authorizations
        admin_receipts=apply_frontdesk_authorizations(api)
        if admin_receipts:print('Front-desk receipts:',json.dumps(admin_receipts))
    # Every wake scans the durable inbox, so coalesced workflow triggers don't lose commands.
    receipts=[]
    index,index_sha=api.json(COORD,'lab/factory/receipts/INDEX.json')
    index=index or {'schema':'lab-receipt-index-v1','commands':{}}
    original_index=deepcopy(index)
    if config.get('enabled'):
        from visitors import command_lanes
        control,_=api.json('main','lab/factory/CONTROL.json')
        for branch,worker in command_lanes(control, LANES).items():
            head=api.request('GET','git/ref/heads/'+quote(branch,safe='/'))
            if not head:continue
            commit=head['object']['sha']
            tree=api.request('GET','git/trees/'+commit+'?recursive=1')
            require(tree and not tree.get('truncated'),'Command tree truncated; reconcile before continuing')
            items=[i for i in tree['tree'] if i.get('type')=='blob' and i['path'].startswith(INBOX+'/') and i['path'].endswith('.json')]
            for item in sorted(items,key=lambda i:i['path']):
                require(item.get('mode')=='100644','Command must be a regular text file')
                command_id=Path(item['path']).stem;index_key=worker+'/'+command_id
                seen=index['commands'].get(index_key)
                if seen:
                    require(seen['blob_sha']==item['sha'],'Previously consumed command was modified')
                    continue
                cmd,_=api.json(commit,item['path'])
                require(isinstance(cmd,dict) and cmd.get('id')==command_id,'Command filename/ID mismatch')
                require(len(canonical(cmd))<100_000,'Oversized command')
                source={'branch':branch,'commit':commit,'path':item['path'],'blob_sha':item['sha'],'github_actor':os.environ['GITHUB_ACTOR']}
                r=process(api,cmd,worker,source,config)
                index['commands'][index_key]={'blob_sha':item['sha'],'status':r['status'],'source':source}
                receipts.append({'worker':worker,'id':cmd['id'],'status':r['status']})
        if index!=original_index:api.put(COORD,'lab/factory/receipts/INDEX.json',index,index_sha,'lab: index consumed immutable commands')
        s,ssha=api.json(COORD,POOL)
        if '_engine' in s:
            graph=project_outbox(api,s)
            s=reconcile_projected_outbox(api,s,ssha,graph)
            refresh_views(api,s);print('Graph projection:',json.dumps(graph))
            # Discovery is a separately authorized, proposal-only feed. It
            # cannot consume scientific slots or mutate POOL. A broken feed
            # must not stop the ordinary gateway from admitting useful work.
            try:
                from discovery_host import run as ingest_discovery
                discovery_control,_=api.json('main','lab/factory/CONTROL.json')
                print('Discovery:',json.dumps(ingest_discovery(api,s,discovery_control,config,now())))
            except Exception as error:
                print('Discovery operational blocker:',type(error).__name__,str(error))
    print(json.dumps({'receipts':receipts}))

if __name__=='__main__':main()
