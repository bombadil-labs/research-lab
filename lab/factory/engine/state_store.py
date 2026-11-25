"""Lossless storage codec for the existing admission reducer.

POOL is a read-friendly materialized snapshot: full active obligations, terminal
task/effect indexes, a recent journal/receipt tail, and content-addressed archive
references. Full logical state is reconstructed before every admission. No
scientific, lease, receipt or replay semantics are changed by this codec.
"""
from copy import deepcopy
from machine import canonical, digest, require

SCHEMA='lab-pool-storage-v1'
PREFIX='lab/factory/storage/'
JOURNAL_BATCH=16
RECORD_BATCH=16
# Keep individual objects below the large-file reader's bounded limit.
MAX_OBJECT_BYTES=7_500_000
TERMINAL_TASKS={'completed','cancelled','failed'}
TERMINAL_EFFECTS={'verified','superseded','not-required'}
TASK_INDEX_FIELDS=(
    'id','kind','question_id','status','priority','origin','round','unit_number',
    'budget_family','dedupe_key','resource_keys','depends_on','parent_task_ids',
    'parent_result_commits','target_task','target_commit','target_authors',
    'authored_by','attempt','generation','owner','created_at','completed_at',
    'result','winning_attempt_id','packet_ref','proposal_commit','approval_required',
    'program_id','decomposition_requested','failure_kind','cancelled_by_decision',
    'approved_option_id','parent_question_id','due_at','user_decision_ref',
    'method_policy_version',
)
ATTEMPT_INDEX_FIELDS=(
    'id','attempt_id','worker_id','run_id','automation_id','generation','state',
    'status','started_at','claimed_at','progress_at','heartbeat_at',
    'lease_expires_at','completed_at','fenced_at','interrupted_at',
    'speculative','contributors','replaced_attempt_ids',
    'method_policy_version',
)
EFFECT_INDEX_FIELDS=('id','kind','status','resolution_ref')
RESOLUTION_INDEX_FIELDS=('status','delivery_verification','recorded_at',
                         'reconciliation_command','authority','reason')

def pick(obj,keys):
    return {k:deepcopy(obj[k]) for k in keys if k in obj}

def archived_task(task,bucket,index):
    summary=pick(task,TASK_INDEX_FIELDS)
    for key in ('attempts_v4','attempt_history'):
        if key in task:
            # Worker health scans retain every attempt identity and clock.
            # Exact tokens, checkpoints, late evidence, and original inputs
            # are in the referenced full record, not discarded.
            summary[key]=[pick(a,ATTEMPT_INDEX_FIELDS) if isinstance(a,dict)
                          else deepcopy(a) for a in task[key]]
    summary['_archive']={'bucket':bucket,'index':index}
    return summary

def archived_effect(effect,bucket,index):
    summary=pick(effect,EFFECT_INDEX_FIELDS)
    if isinstance(effect.get('resolution'),dict):
        summary['resolution']=pick(effect['resolution'],RESOLUTION_INDEX_FIELDS)
    summary['_archive']={'bucket':bucket,'index':index}
    return summary

def _check_full(state):
    require(isinstance(state,dict) and '_storage' not in state,'Expected hydrated logical state')
    m=state['_engine']; journal=m['journal']; receipts=m['receipts']
    require(isinstance(journal,list) and isinstance(receipts,dict),'Journal/receipt types')
    ids=[e['id'] for e in journal]
    require(len(set(ids))==len(ids) and set(ids)==set(receipts),'Journal/receipt bijection')
    previous=None
    last_rev=None
    for e in journal:
        require(e.get('previous_hash')==previous,'Broken journal hash link')
        require(digest({k:v for k,v in e.items() if k!='hash'})==e.get('hash'),
                'Invalid journal event hash')
        require(last_rev is None or e['revision']==last_rev+1,'Journal revision gap')
        receipt=receipts[e['id']]
        require(receipt.get('id')==e['id'] and receipt.get('status')=='accepted'
                and receipt.get('revision')==e['revision'],'Receipt does not match event')
        require(e['context_hash'] in m['contexts'],'Missing replay context')
        previous=e['hash'];last_rev=e['revision']
    require(not journal or last_rev==state['revision'],'Journal/snapshot revision mismatch')
    require(len({t['id'] for t in state['tasks']})==len(state['tasks']),'Duplicate task IDs')
    require(len({e['id'] for e in m['outbox']})==len(m['outbox']),'Duplicate effect IDs')
    return journal,receipts

def pack(state):
    """Return compact manifest and immutable archive objects; never mutate input."""
    journal,receipts=_check_full(state)
    snapshot=deepcopy(state);m=snapshot['_engine']
    files={}
    def put(kind,obj):
        key=digest(obj)
        path=PREFIX+kind+'/'+key+'.json'
        require(len((canonical(obj)+'\n').encode())<MAX_OBJECT_BYTES,'Archive object exceeds bounded size')
        require(path not in files or files[path]==obj,'Archive address collision')
        files[path]=obj
        return {'path':path,'sha256':key}
    meta={'schema':SCHEMA,'logical_digest':digest(state),
          'journal_segments':[],'receipt_index':{},'task_segments':{},'outbox_segments':{},
          'journal_count':len(journal),'receipt_count':len(receipts),
          'last_event_hash':journal[-1]['hash'] if journal else None}
    # Stable fixed batches; retain a tail of 1..16 entries, including latest.
    # Also seal a batch if the next record would exceed the byte budget.
    batch=[];batch_bytes=0;chunks=[]
    for e in journal:
        cost=len(canonical(e).encode())+len(canonical(receipts[e['id']]).encode())+128
        if batch and (len(batch)>=JOURNAL_BATCH or batch_bytes+cost>240_000):
            chunks.append(batch);batch=[];batch_bytes=0
        batch.append(e);batch_bytes+=cost
    for seq,entries in enumerate(chunks):
        obj={'schema':'lab-journal-segment-v1','journal':deepcopy(entries),
             'receipts':{e['id']:deepcopy(receipts[e['id']]) for e in entries}}
        ref=put('journal',obj)
        ref.update(first_revision=entries[0]['revision'],last_revision=entries[-1]['revision'],
                   count=len(entries),first_previous_hash=entries[0]['previous_hash'],
                   last_hash=entries[-1]['hash'])
        meta['journal_segments'].append(ref)
        for e in entries:meta['receipt_index'][e['id']]=seq
    m['journal']=deepcopy(batch)
    m['receipts']={e['id']:deepcopy(receipts[e['id']]) for e in batch}
    def archive(records,kind,terminal,make_summary):
        buckets={}
        for i,record in enumerate(records):
            require('_archive' not in record,'Reserved archive field on logical record')
            if record.get('status') in terminal:
                buckets.setdefault(i//RECORD_BATCH,{})[str(i)]=deepcopy(record)
        refs={}
        for bucket,items in sorted(buckets.items()):
            refs[str(bucket)]={**put(kind,{'schema':'lab-'+kind+'-segment-v1',
                                         'bucket':bucket,'records':items}),
                               'count':len(items)}
        summaries=[make_summary(record,i//RECORD_BATCH,i)
                   if record.get('status') in terminal else deepcopy(record)
                   for i,record in enumerate(records)]
        return summaries,refs
    snapshot['tasks'],meta['task_segments']=archive(state['tasks'],'task',
                                                    TERMINAL_TASKS,archived_task)
    m['outbox'],meta['outbox_segments']=archive(state['_engine']['outbox'],'outbox',
                                             TERMINAL_EFFECTS,archived_effect)
    snapshot['_storage']=meta
    return snapshot,files

def unpack(snapshot,read_archive):
    """Load immutable shards, validate exact summary indexes, restore full state.

    read_archive(path) returns a parsed JSON object from the SAME pinned commit.
    Historical monoliths remain readable and are returned unchanged.
    """
    if '_storage' not in snapshot:
        return deepcopy(snapshot)
    meta=snapshot['_storage']
    require(meta.get('schema')==SCHEMA,'Unsupported storage manifest')
    state=deepcopy(snapshot);state.pop('_storage');m=state['_engine']
    def load(kind,ref):
        path=ref.get('path','');key=ref.get('sha256','')
        require(isinstance(key,str) and len(key)==64 and
                all(c in '0123456789abcdef' for c in key) and
                path==PREFIX+kind+'/'+key+'.json','Unsafe archive reference')
        obj=read_archive(path)
        require(isinstance(obj,dict) and digest(obj)==key,'Missing/corrupt archive object')
        # Never expose mutable references to the host's immutable-object cache.
        return deepcopy(obj)
    history=[];receipts={};index={}
    for seq,ref in enumerate(meta['journal_segments']):
        obj=load('journal',ref)
        entries=obj.get('journal',[]);rs=obj.get('receipts',{})
        require(obj.get('schema')=='lab-journal-segment-v1' and entries and
                len(entries)==ref['count'] and entries[0]['revision']==ref['first_revision']
                and entries[-1]['revision']==ref['last_revision']
                and entries[0]['previous_hash']==ref['first_previous_hash']
                and entries[-1]['hash']==ref['last_hash'],'Journal segment metadata mismatch')
        ids=[e['id'] for e in entries]
        require(len(ids)==len(set(ids)) and set(ids)==set(rs) and
                not set(rs)&set(receipts),'Duplicate/missing archived receipt')
        history.extend(entries);receipts.update(rs)
        index.update({eid:seq for eid in ids})
    require(index==meta['receipt_index'],'Receipt index mismatch')
    require(not set(receipts)&set(m['receipts']),'Receipt tail overlaps archive')
    history.extend(m['journal']);receipts.update(m['receipts'])
    require(len(history)==meta['journal_count'] and len(receipts)==meta['receipt_count']
            and (history[-1]['hash'] if history else None)==meta['last_event_hash'],
            'Journal tail/count mismatch')
    m['journal']=history;m['receipts']=receipts
    def restore(records,kind,refs,terminal,make_summary):
        archived={}
        for bucket,ref in refs.items():
            obj=load(kind,ref)
            require(obj.get('schema')=='lab-'+kind+'-segment-v1'
                    and str(obj.get('bucket'))==bucket and
                    len(obj.get('records',{}))==ref['count'],'Archive bucket mismatch')
            for i,record in obj['records'].items():
                require(i.isdigit() and str(int(i))==i and int(i)//RECORD_BATCH==int(bucket)
                        and int(i) not in archived,'Invalid archive record index')
                archived[int(i)]=record
        result=[]
        for i,summary in enumerate(records):
            if '_archive' not in summary:
                require(i not in archived,'Unindexed archived record')
                result.append(summary);continue
            record=archived.pop(i,None)
            require(isinstance(record,dict) and record.get('status') in terminal and
                    summary==make_summary(record,i//RECORD_BATCH,i),'Archive summary mismatch')
            result.append(record)
        require(not archived,'Unreferenced archive records')
        return result
    state['tasks']=restore(state['tasks'],'task',meta['task_segments'],
                           TERMINAL_TASKS,archived_task)
    m['outbox']=restore(m['outbox'],'outbox',meta['outbox_segments'],
                        TERMINAL_EFFECTS,archived_effect)
    _check_full(state)
    require(digest(state)==meta['logical_digest'],'Hydrated state digest mismatch')
    return state

def archive_paths(snapshot):
    """Paths currently referenced by a manifest, for immutable reuse on writes."""
    meta=snapshot.get('_storage')
    if not meta:return set()
    return {r['path'] for r in (meta['journal_segments']+
                                list(meta['task_segments'].values())+
                                list(meta['outbox_segments'].values()))}
