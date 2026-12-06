"""Read-only state-machine/liveness audit over canonical hydrated queue.

Running admission != running process. Only accepted receipts / immutable host
evidence can authorize repair; this module never writes state, makes a
scientific decision, contacts the scheduler, or assumes process death.
"""
from collections import defaultdict
from datetime import datetime, timezone


def _dt(value):
    if not isinstance(value,str):
        return None
    try:
        parsed=datetime.fromisoformat(value.replace('Z','+00:00'))
        return parsed.astimezone(timezone.utc) if parsed.tzinfo else None
    except (ValueError, OverflowError):
        return None


def inspect(state, observed_at, control=None):
    """List precise anomalies and candidate follow-ups; no authority transfer."""
    timestamp=_dt(observed_at)
    tasks=state.get('tasks',[])
    if isinstance(tasks,dict):
        tasks=list(tasks.values())
    workers=state.get('workers',{})
    active=[t for t in tasks if t.get('status')=='running']
    waiting=[t for t in tasks if t.get('status')=='ready']
    evidence_waiting=[t for t in tasks if t.get('status')=='blocked'
                      and t.get('phase')=='waiting_for_evidence']
    from machine import resources
    issues=[]
    def note(code,task_id=None,**extra):
        record={'code':code}
        if task_id is not None:
            record['task_id']=task_id
        record.update(extra)
        issues.append(record)
    held=defaultdict(list)
    for t in active:
        tid=t.get('id')
        owner=t.get('owner')
        if not isinstance(owner,dict) or not owner.get('worker_id'):
            note('running-without-owner',tid)
            continue
        wid=owner['worker_id']
        if workers.get(wid,{}).get('current_task')!=tid:
            note('worker-task-mismatch',tid,worker_id=wid)
        for key in resources(t):
            held[key].append(tid)
        end=_dt(owner.get('lease_expires_at'))
        heartbeat=_dt(owner.get('heartbeat_at'))
        if end is None or heartbeat is None:
            note('unverifiable-admission-clock',tid,worker_id=wid)
        elif timestamp and timestamp>=end:
            age=int((timestamp-heartbeat).total_seconds())
            recovery=(
                'inspect-terminal-synthesis-or-accepted-handoff'
                if t.get('kind') == 'synthesis' else
                'inspect-partial-namespace-and-accepted-handoffs'
                if t.get('kind') in {'plan','synthesis','ideate'}
                else 'verify-result-and-original-attempt-before-recovery')
            note('expired-admission',tid,worker_id=wid,
                 kind=t.get('kind'),silent_seconds=age,
                 recovery_candidate=(age>=10800),
                 next_check=recovery)
            if t.get('kind') == 'synthesis' and age >= 10800:
                # This is a route to inspect, not evidence that final files
                # exist or permission to recover without trusted readback.
                issues[-1]['terminal_recovery_candidate'] = 'recover_terminal_synthesis'
    for wid,record in workers.items():
        cur=record.get('current_task')
        if cur is None:
            continue
        matches=[t for t in active if t.get('id')==cur
                 and (t.get('owner') or {}).get('worker_id')==wid]
        if len(matches)!=1:
            note('slot-without-matching-running-owner',cur,worker_id=wid)
    for key,owners in held.items():
        if len(owners)>1:
            note('overlapping-exclusive-resource',resource=key,
                 holders=sorted(owners))
    for t in waiting:
        conflicts=sorted(set(
            owner for key in resources(t,control)
            for owner in held.get(key,[])
            if owner!=t.get('id')))
        if conflicts:
            note('ready-task-resource-blocked',t.get('id'),
                 blocked_by=conflicts,resource_keys=sorted(resources(t,control)))
    for t in evidence_waiting:
        record=t.get('evidence_wait') or {}
        due=_dt(record.get('check_after'))
        if t.get('owner') is not None or any(w.get('current_task')==t.get('id') for w in workers.values()):
            note('evidence-wait-retains-owner',t.get('id'))
        if not due or not record.get('missing_sources'):
            note('invalid-evidence-wait',t.get('id'))
        elif timestamp and timestamp>=due:
            note('evidence-wait-check-due',t.get('id'),
                 missing_source_count=len(record['missing_sources']),
                 next_check='inspect-exact-source-cache-without-admission')
    gate=state.get('approval_gate') or {}
    if gate.get('status')=='preparing_proposal':
        tid=gate.get('task_id')
        if not any(t.get('id')==tid and t.get('status')=='running'
                   and t.get('kind')=='ideate' for t in active):
            note('proposal-gate-without-running-ideator',tid)
    # Never include owner tokens, payloads, scheduler credentials, or verbatim
    # arbitrary artifacts. This is only a coarse operational classification.
    return {'schema':'lab-state-audit-v1',
            'revision':state.get('revision'),
            'observed_at':observed_at,
            'mode':(state.get('_engine') or {}).get('mode'),
            'running_admissions':len(active),
            'ready_tasks':len(waiting),
            'waiting_for_evidence':len(evidence_waiting),
            'issue_count':len(issues),
            'issues':issues[:64],
            'truncated':len(issues)>64,
            'observation_only':True}
