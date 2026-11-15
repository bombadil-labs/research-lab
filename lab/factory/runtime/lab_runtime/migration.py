"""Offline, explicit checkpoint import. No live writes and no invented prior events."""
from copy import deepcopy
from .common import Rejected, digest, ref
from .engine import fresh_state
from .storage import document

def import_pool(pool,control,anchor):
    """Import a QUIESCENT v2 queue. Caller must freeze legacy writers at cutover.
    This is a checkpoint, not reconstruction of historical accepted events.
    Unknown task states fail closed. No running lease is copied or cleared.
    """
    if pool.get('schema')!='research-worker-pool-v2' or control.get('schema')!='research-factory-control-v2':
        raise Rejected('Only known v2 schema is importable')
    ref(anchor)
    tasks=pool.get('tasks',[])
    if any(t.get('status')=='running' or t.get('owner') for t in tasks):
        raise Rejected('Live/uncertain leases present; no hot migration')
    if len({t['id'] for t in tasks})!=len(tasks):raise Rejected('Duplicate task ids')
    if any(t.get('status') not in {'ready','completed','failed','blocked','cancelled','stopped','proposed'} for t in tasks):
        raise Rejected('Unknown task status')
    workers=list(control.get('workers',{}))
    if not workers:raise Rejected('Registered workers required')
    s=fresh_state(workers)
    b=control['budgets'];s['limits']={
        'running':b['max_running_tasks'],'research':b['max_concurrent_research_tasks'],
        'active_questions':b['max_active_questions'],'lease_minutes':b['lease_minutes'],
        'retries':b['max_execution_retries'],'round_units':b['research_units_per_checkpoint_round']}
    gate=pool.get('approval_gate') or {};mode=gate.get('status')
    if mode in {'ideating','awaiting_approval'} or pool.get('status') in {'ideating','awaiting_approval'}:
        raise Rejected('Approval/ideation gate needs explicit reviewed migration, never silently clear it')
    s['enabled']=bool(control['enabled'])
    if not s['enabled'] or pool.get('status')=='paused':
        s['mode']='paused';s['paused_from']='running';s['enabled']=False
    s['source_checkpoint']={'anchor':anchor,'pool_sha256':digest(pool),'control_sha256':digest(control),'legacy_revision':pool['revision']}
    for q in pool.get('questions',[]):
        status=q.get('status','hold')
        s['questions'][q['id']]={'id':q['id'],'scope':q.get('domain','legacy scoped question'),
            'status':status if status in {'fallow','hold','paused','retired','stopped'} else 'active',
            'authorization_ref':q.get('original_seed') or 'imported-checkpoint:'+digest(q),
            'units_started':q.get('research_units_consumed',0),'round_limit':q.get('round_limit',s['limits']['round_units']),
            'round':q.get('round',1),'no_leverage_streak':q.get('consecutive_no_leverage',0),
            'legacy':deepcopy(q)}
    for old in tasks:
        t=deepcopy(old);t['legacy']=deepcopy(old)
        t['question']=old.get('task','Imported historical task')
        t['authorization_ref']=s['questions'].get(t.get('question_id'),{}).get('authorization_ref','legacy-maintenance')
        t.setdefault('attempt_history',[]);t.setdefault('authored_by',[]);t.setdefault('generation',0)
        t.setdefault('attempt',0);t.setdefault('depends_on',[]);t.setdefault('resource_keys',[])
        t.setdefault('owner',None);t.setdefault('result',None)
        if t.get('result') and 'commit' in t['result']:
            r=t['result'];r['artifact']={'repository':anchor['repository'],'commit':r['commit'],
                'path':r.get('result_path') or r['report_path']}
            r.setdefault('review_status','legacy-reported')
        s['tasks'][t['id']]=t
    for t in s['tasks'].values():
        if t['kind']=='review':
            target_id=t.get('target_task')
            if not target_id:
                candidates=[i for i in t['depends_on'] if s['tasks'][i]['kind'] in {'research','discovery'}]
                if len(candidates)!=1:raise Rejected('Ambiguous legacy review target')
                target_id=candidates[0];t['target_task']=target_id
            target=s['tasks'][target_id]
            if not target.get('result'):raise Rejected('Review target has no artifact')
            t['target_artifact']=target['result']['artifact']
            if t.get('target_commit') and t['target_commit']!=t['target_artifact']['commit']:
                raise Rejected('Legacy review target commit mismatch')
    return document(s)
