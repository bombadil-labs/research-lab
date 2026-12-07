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


def ideation_routes(state, observed_at, control=None):
    """Name a bounded route or its missing evidence for every unfinished ideator.

    This function has no artifact/scheduler adapter. Conditional namespace
    routes are explicitly unverified; callers must inspect a pinned tree and
    use the corresponding gateway command, never treat this list as admission.
    """
    timestamp = _dt(observed_at)
    tasks = state.get('tasks', [])
    if isinstance(tasks, dict):
        tasks = list(tasks.values())
    engine, gate = state.get('_engine') or {}, state.get('approval_gate') or {}
    maximum = (control or {}).get('budgets', {}).get('max_execution_retries')
    routes = []
    for t in tasks:
        if t.get('kind') != 'ideate' or t.get('status') not in {
                'ready', 'running', 'blocked', 'needs_recovery'}:
            continue
        owner = t.get('owner') or {}
        record = {'task_id': t.get('id'), 'status': t.get('status'),
                  'run_id': owner.get('run_id'), 'generation': t.get('generation'),
                  'process_liveness': 'unverified', 'namespace_verification': 'not-observed'}
        if (engine.get('mode') not in {'running', 'ideating'}
                or (control is not None and control.get('enabled') is not True)):
            record.update(route='hold', evidence_dependency='applicable-accepted-resume-authorization')
        elif gate.get('task_id') != t.get('id') or gate.get('status') not in {'ideating', 'preparing_proposal'}:
            record.update(route='assess-gate-mismatch', evidence_dependency='original-admission-and-gate-history')
        elif t.get('status') == 'ready':
            history = t.get('attempt_history') or []
            if (not owner and history and history[-1].get('disposition') in
                    {'empty-ideation-fenced', 'partial-ideation-fenced'}):
                record.update(route='resume_ideation', same_exhaustion_epoch=True,
                              evidence_dependency='accepted-fencing-receipt-and-preserved-drafts')
            else:
                record.update(route='assess-ready-admission', evidence_dependency='accepted-fencing-history')
        elif t.get('status') != 'running':
            record.update(route='assess-nonrunning-admission', evidence_dependency='exact-interruption-and-recovery-history')
        else:
            expiry, heartbeat = _dt(owner.get('lease_expires_at')), _dt(owner.get('heartbeat_at'))
            if not timestamp or not expiry or not heartbeat:
                record.update(route='verify-admission-clock', evidence_dependency='accepted-owner-clock-and-current-observation')
            elif timestamp < expiry:
                record.update(route='continue-original-admission', evidence_dependency='original-owner-or-verified-interruption')
            elif (timestamp - heartbeat).total_seconds() < 10800:
                record.update(route='wait-for-recovery-window', evidence_dependency='expired-lease-and-180-minute-heartbeat-gap')
            else:
                complete = ('recover_proposal' if t.get('proposal_preparation') == 'parallel-maintenance-v1'
                            and t.get('attempt') == 1 and not t.get('attempt_history')
                            else 'front-desk-assess-complete-retry-or-legacy-proposal')
                record.update(route='inspect-pinned-proposal-namespace', same_exhaustion_epoch=True,
                              evidence_dependency='complete-immutable-tree-and-original-admission-receipt',
                              conditional_routes={
                                  'empty': 'fence_empty_ideation',
                                  'partial': 'fence_partial_ideation',
                                  'complete': complete,
                                  'ambiguous-or-unavailable': 'preserve-and-obtain-exact-source-evidence',
                              })
        if (type(maximum) is int and type(t.get('attempt')) is int
                and t['attempt'] > maximum and record['route'] in
                {'resume_ideation', 'inspect-pinned-proposal-namespace'}):
            if record['route'] == 'resume_ideation':
                record.update(route='assess-exhausted-retry-budget',
                              evidence_dependency='front-desk-bounded-decomposition-or-stop-decision')
            else:
                for shape in ('empty', 'partial'):
                    record['conditional_routes'][shape] = 'front-desk-assess-exhausted-retry-budget'
        routes.append(record)
    return routes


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
    from machine import resources, v4_task
    from attempts import diagnose, eligible, SUSPECT_SECONDS, SPECULATION_SECONDS
    issues=[]
    def note(code,task_id=None,**extra):
        record={'code':code}
        if task_id is not None:
            record['task_id']=task_id
        record.update(extra)
        issues.append(record)
    held=defaultdict(set)
    admitted=[]
    attempt_diagnostics=[]
    for t in active:
        tid=t.get('id')
        # Exclusive resources belong to a task, even when two separately
        # admitted attempts work on it. Count the task once, not each owner.
        for key in resources(t):
            held[key].add(tid)
        uses_attempts=v4_task(state,t) and 'attempts_v4' in t
        if uses_attempts:
            records=t.get('attempts_v4')
            if (not isinstance(records,list) or
                    not all(isinstance(a,dict) and isinstance(a.get('state'),str) for a in records)):
                note('invalid-attempt-index',tid)
                continue
            owners=[a for a in records if a['state']=='running']
            if not owners:
                note('running-without-active-attempt',tid)
                continue
            try:
                diagnostic={'task_id':tid,**diagnose(t),'attempts':[],
                            'speculation_eligible':None,'process_liveness':'unverified'}
                if timestamp and all(_dt(a.get('progress_at')) is not None for a in owners):
                    diagnostic['speculation_eligible']=eligible(t,observed_at)
                attempt_diagnostics.append(diagnostic)
            except (KeyError,TypeError,ValueError,OverflowError):
                note('unverifiable-attempt-history',tid)
                diagnostic={'task_id':tid,'attempts':[],
                            'speculation_eligible':None,'process_liveness':'unverified'}
                attempt_diagnostics.append(diagnostic)
        else:
            owner=t.get('owner')
            owners=[owner] if isinstance(owner,dict) else []
        if not owners:
            note('running-without-owner',tid)
            continue
        for owner in owners:
            wid=owner.get('worker_id')
            if not isinstance(wid,str) or not wid:
                note('running-without-owner',tid,attempt_id=owner.get('id') if uses_attempts else None)
                continue
            admitted.append((tid,wid))
            if workers.get(wid,{}).get('current_task')!=tid:
                note('worker-task-mismatch',tid,worker_id=wid)
            heartbeat=_dt(owner.get('heartbeat_at'))
            if uses_attempts:
                progress=_dt(owner.get('progress_at'))
                observation={'attempt_id':owner.get('id'),'worker_id':wid,
                             'heartbeat_at':owner.get('heartbeat_at') if isinstance(owner.get('heartbeat_at'),str) else None,
                             'progress_at':owner.get('progress_at') if isinstance(owner.get('progress_at'),str) else None,
                             'heartbeat_age_seconds':int((timestamp-heartbeat).total_seconds())
                                if timestamp and heartbeat else None,
                             'progress_age_seconds':int((timestamp-progress).total_seconds())
                                if timestamp and progress else None}
                diagnostic['attempts'].append(observation)
                if heartbeat is None or progress is None or (timestamp and (heartbeat>timestamp or progress>timestamp)):
                    note('unverifiable-admission-clock',tid,worker_id=wid,attempt_id=owner.get('id'))
                elif timestamp and (timestamp-progress).total_seconds()>=SUSPECT_SECONDS:
                    age=int((timestamp-progress).total_seconds())
                    note('attempt-progress-stalled' if age>=SPECULATION_SECONDS else 'attempt-progress-suspect',
                         tid,worker_id=wid,attempt_id=owner.get('id'),
                         progress_age_seconds=age,
                         heartbeat_age_seconds=observation['heartbeat_age_seconds'],
                         recovery_candidate=diagnostic['speculation_eligible'] is True,
                         next_check='inspect-original-attempt-checkpoints-and-speculation-gates')
                # v4 admission uses its active attempt/fencing state and
                # durable progress; a compatibility lease is not a deadline.
                continue
            end=_dt(owner.get('lease_expires_at'))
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
                    issues[-1]['terminal_recovery_candidate'] = 'recover_terminal_synthesis'
    for wid,record in workers.items():
        cur=record.get('current_task')
        if cur is None:
            continue
        matches=[(tid,owner) for tid,owner in admitted if tid==cur and owner==wid]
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
        # Accepted fencing deliberately releases the worker while keeping the
        # original exhaustion gate ready to resume. That is not a missing
        # ideator; diagnosing it as one encourages duplicate epoch creation.
        valid = [t for t in tasks if t.get('id') == tid and t.get('kind') == 'ideate'
                 and (t.get('status') == 'running' or
                      (t.get('status') == 'ready' and not t.get('owner')
                       and (t.get('attempt_history') or [{}])[-1].get('disposition') in
                       {'empty-ideation-fenced', 'partial-ideation-fenced'}))]
        if len(valid) != 1:
            note('proposal-gate-without-running-ideator',tid)
    from effect_audit import inspect as inspect_effects
    external = inspect_effects(state, observed_at)
    canonical_issue_count = len(issues)
    issues.extend(external['issues'])
    # Never include owner tokens, payloads, scheduler credentials, or verbatim
    # arbitrary artifacts. This is only a coarse operational classification.
    return {'schema':'lab-state-audit-v1',
            'revision':state.get('revision'),
            'observed_at':observed_at,
            'mode':(state.get('_engine') or {}).get('mode'),
            'running_admissions':len(admitted),
            'running_tasks':len(active),
            'attempt_diagnostics':attempt_diagnostics,
            'ready_tasks':len(waiting),
            'waiting_for_evidence':len(evidence_waiting),
            'ideation_recovery':ideation_routes(state, observed_at, control),
            'canonical_issue_count':canonical_issue_count,
            'external_effects':{k:v for k,v in external.items() if k!='issues'},
            'issue_count':canonical_issue_count+external['issue_count'],
            'issues':issues[:64],
            'truncated':len(issues)>64 or external['truncated'],
            'observation_only':True}
