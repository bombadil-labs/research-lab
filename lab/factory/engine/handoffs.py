"""Atomic planner handoffs and recovery of already-admitted, stranded handoffs.

Pure transitions only. No task execution, scheduler-death claim, new approval,
science promotion, or external side-effect replay. The host supplies verified
original-run artifacts; machine.apply supplies the journal/receipt/CAS boundary.
"""
from copy import deepcopy

PLANNERS = frozenset({'plan', 'synthesis'})
PARTIAL_REPORT_POLICY = 'report-without-result-v1'


def _artifact(task, command, facts):
    from machine import require, SHA, ID
    require(task.get('kind') in PLANNERS and task.get('status') == 'running',
            'Only a running plan/synthesis can finalize a handoff')
    owner = task.get('owner') or {}
    require(owner.get('worker_id') and isinstance(owner.get('run_id'), str)
            and ID.fullmatch(owner['run_id']), 'Original planner identity missing')
    artifact = facts.artifact
    require(artifact and artifact.get('ref') == command.get('data', {}).get('artifact')
            and artifact.get('planner_identity_verified') is True,
            'Host-verified original planner artifact required')
    require(artifact.get('task_id') == task['id']
            and artifact.get('question_id') == task['question_id']
            and artifact.get('worker_id') == owner['worker_id']
            and artifact.get('run_id') == owner['run_id'],
            'Planner artifact identity mismatch')
    ref = artifact['ref']
    prefix = 'lab/factory/decisions/' + task['id'] + '/' + owner['run_id'] + '/'
    require(ref.get('branch') == 'research/project-coordination'
            and SHA.fullmatch(ref.get('commit', '')) is not None
            and all(ref.get(k, '').startswith(prefix) for k in ('report_path', 'result_path')),
            'Planner artifact outside original run namespace')
    return owner, artifact


def finish_handoff(state, task, command, principal, facts, *, recovered=False):
    """Finish the original obligation; never credit an operational rescuer as author."""
    from machine import require
    owner, artifact = _artifact(task, command, facts)
    require(state['_engine']['mode'] == 'running' and facts.control.get('enabled') is True,
            'Handoff finalization cannot bypass a lab hold')
    require((state.get('approval_gate') or {}).get('status') not in
            {'paused', 'awaiting_approval', 'ideating'}, 'Approval gate blocks handoff')
    result = deepcopy(artifact['ref'])
    result.update(evidence_class=artifact['evidence_class'],
                  scientific_verdict=artifact['scientific_verdict'],
                  narrative_verdict=artifact.get('narrative_verdict', 'unclear'),
                  no_continuation=artifact.get('no_continuation', False),
                  review_status='not-applicable')
    if owner.get('method_policy_version') in {1, 2}:
        require(artifact.get('methods_validated') is True, 'Verified method artifact required')
    if owner.get('method_policy_version') == 2:
        require(artifact.get('method_cartography_validated') is True, 'Verified cartography disposition required')
    inherited = set()
    if artifact.get('methods_validated'):
        result['methods_validated'] = True
        result['method_assessments_verified'] = artifact.get('method_assessments_verified') is True
        if artifact.get('method_cartography_validated') is True:
            result['method_cartography_validated'] = True
        inherited = set(artifact.get('method_contributors', []))
        result['contributors'] = sorted(inherited | {owner['worker_id']})
    history = deepcopy(owner)
    history['disposition'] = 'handoff-recovered' if recovered else 'handoff-finalized'
    history['finalized_at'] = facts.now
    task.setdefault('attempt_history', []).append(history)
    task.update(status='completed', owner=None, result=result, completed_at=facts.now)
    task['authored_by'] = sorted(set(task.get('authored_by', [])) | {owner['worker_id']} | inherited)
    worker = state['workers'].get(owner['worker_id'])
    if worker and worker.get('current_task') == task['id']:
        worker['current_task'] = None
    response = {'status': 'completed', 'task_id': task['id'], 'artifact': result,
                'recovered': recovered, 'credited_worker': owner['worker_id']}
    if recovered:
        audit = {'source_run_id': owner['run_id'], 'source_generation': owner['generation'],
                 'source_handoff_id': command['data']['source_handoff_id'],
                 'recovered_by': principal.worker, 'recovered_at': facts.now,
                 'scheduler_liveness': 'not asserted; canonical admission rights revoked'}
        task['handoff_recovery'] = audit
        response.update(audit)
    return response



def verify_descendants(state, parent, items, artifact):
    """Ensure admitted child obligations consume the exact host-read frozen packet."""
    from machine import require, task as get_task
    require(isinstance(items, list) and 0 < len(items) <= 4, 'Original descendants missing')
    packets = artifact.get('packet_paths', [])
    require(packets, 'Verified frozen packet required for enqueue finalization')
    ref = artifact['ref']
    for raw in items:
        child = get_task(state, raw['id'])
        require(parent['id'] in child.get('depends_on', [])
                and child.get('question_id') == parent['question_id']
                and child.get('status') == 'ready' and child.get('owner') is None
                and child.get('attempt', 0) == 0
                and all(child.get(k) == raw.get(k) for k in
                        ('kind', 'dedupe_key', 'task', 'success', 'stop', 'origin', 'lineage_reason')),
                'Accepted descendant changed or missing')
        structured = raw.get('packet_ref') or {}
        structured_pin = (structured.get('branch') == ref['branch']
                          and structured.get('commit') == ref['commit']
                          and structured.get('path') in packets)
        # Compatibility with the original IG26-A frozen address in task text.
        legacy_pin = any(ref['branch'] + '@' + ref['commit'] + ':' + path
                         in raw.get('task', '') for path in packets)
        require(structured_pin or legacy_pin, 'Finalization commit not pinned by accepted handoff')


def recover_handoff(state, command, principal, facts):
    """Recover a completed plan whose one accepted enqueue/decision outlived its lease.

    This is not speculative re-execution. Multiple/ambiguous handoffs, unknown
    artifacts, unadmitted side effects and mutable publish/ideate jobs still need
    front-desk assessment. Receipt identity + original generation fence races.
    """
    from machine import require, task as get_task, question, admitted_question, dt
    require(state['_engine'].get('attempt_mode') == 'v4'
            and state['_engine']['mode'] == 'running'
            and principal.role in {'worker', 'health'}, 'Handoff recovery not admitted')
    task = get_task(state, command.get('task_id'))
    owner, artifact = _artifact(task, command, facts)
    data = command.get('data', {})
    require(dt(owner['lease_expires_at']) <= dt(facts.now), 'Planner lease still live')
    require(data.get('source_run_id') == owner['run_id']
            and type(data.get('source_generation')) is int
            and data['source_generation'] == owner['generation'], 'Stale source planner generation')
    require(not task.get('attempts_v4') and not task.get('result'),
            'Planner recovery cannot replace existing/competing results')
    handoffs = [e for e in state['_engine']['journal']
                if e.get('type') in {'enqueue', 'decision'}
                and e.get('actor') == owner['worker_id']
                and e.get('command', {}).get('task_id') == task['id']
                and e['command'].get('generation') == owner['generation']
                and e['command'].get('lease_token') == owner['token']]
    require(len(handoffs) == 1 and handoffs[0]['id'] == data.get('source_handoff_id'),
            'One unambiguous accepted original handoff required')
    event = handoffs[0]
    receipt = state['_engine']['receipts'].get(event['id'], {})
    require(receipt.get('status') == 'accepted' and receipt.get('type') == event['type']
            and receipt.get('worker_id') == owner['worker_id']
            and receipt.get('revision') == event['revision'], 'Original handoff receipt mismatch')
    require(dt(owner['claimed_at']) <= dt(event['recorded_at']) <= dt(owner['lease_expires_at']),
            'Handoff outside original ownership window')
    original = event['command']['data']
    ref = artifact['ref']
    if event['type'] == 'enqueue':
        admitted_question(state, task['question_id'], facts)
        verify_descendants(state, task, original.get('tasks', []), artifact)
    else:
        require(original.get('artifact') == ref
                and (event.get('verified_inputs', {}).get('artifact') or {}).get('ref') == ref,
                'Decision recovery must use its already-admitted exact artifact')
        decisions = question(state, task['question_id']).get('decisions', [])
        require(any(d.get('artifact') == ref and d.get('action') == original.get('action')
                    and d.get('at') == event['recorded_at'] for d in decisions),
                'Accepted decision effect missing')
    return finish_handoff(state, task, command, principal, facts, recovered=True)


def fence_empty_planner(state, command, principal, facts):
    """Requeue an expired, silent planner without asserting scheduler death."""
    from machine import require, task as get_task, admitted_question, dt, SHA
    require(state['_engine'].get('attempt_mode') == 'v4'
            and state['_engine']['mode'] == 'running'
            and facts.control.get('enabled') is True
            and principal.role in {'health', 'front_desk'}, 'Active recovery authority required')
    if principal.role == 'front_desk':
        decision = facts.user_decision or {}
        data = command.get('data', {})
        require((facts.command_ref or {}).get('branch') == 'main'
                and decision.get('decision_ref')
                and decision.get('task_id') == command.get('task_id')
                and decision.get('source_run_id') == data.get('source_run_id')
                and decision.get('source_generation') == data.get('source_generation'),
                'Exact main-branch recovery decision required')
    require((state.get('approval_gate') or {}).get('status') not in
            {'paused', 'awaiting_approval', 'ideating'}, 'Approval gate blocks fencing')
    t = get_task(state, command.get('task_id'))
    o = t.get('owner') or {}
    d = command.get('data', {})
    require(t['kind'] in PLANNERS and t['status'] == 'running'
            and not t.get('result') and not t.get('attempts_v4'), 'Not an empty running planner')
    require(o.get('run_id') and d.get('source_run_id') == o['run_id']
            and type(d.get('source_generation')) is int
            and d['source_generation'] == o.get('generation') == t.get('generation'),
            'Stale planner identity')
    require(dt(o['lease_expires_at']) <= dt(facts.now)
            and (dt(facts.now)-dt(o['heartbeat_at'])).total_seconds() >= 10800,
            'Planner not expired and silent for three hours')
    admitted_question(state, t['question_id'], facts)
    require(not any(e.get('command', {}).get('task_id') == t['id']
                    and e.get('command', {}).get('generation') == o['generation']
                    and e.get('type') in {'enqueue','decision','complete','fail'}
                    for e in state['_engine']['journal']), 'Accepted handoff/result requires recovery')
    require(not any(t['id'] in x.get('depends_on', []) for x in state['tasks']),
            'Existing descendant requires assessment')
    a = facts.artifact or {}
    require(a.get('empty_planner_namespace') == {
        'task_id':t['id'], 'run_id':o['run_id'], 'generation':o['generation']}
        and SHA.fullmatch(a.get('observed_commit','')) is not None,
        'Trusted pinned namespace absence required')
    require(t.get('attempt',0) <= facts.control['budgets']['max_execution_retries'],
            'Planner retry budget exhausted; needs assessment')
    worker = state['workers'].get(o['worker_id'])
    require(worker is not None and worker.get('current_task') == t['id'],
            'Original worker slot mismatch')
    history = deepcopy(o)
    history.update(disposition='empty-planner-fenced', fenced_at=facts.now,
                   fenced_by=principal.worker, observed_commit=a['observed_commit'],
                   scheduler_liveness='not asserted')
    t.setdefault('attempt_history', []).append(history)
    t.update(status='ready', owner=None, generation=t['generation']+1)
    t.pop('method_policy_version', None)
    worker['current_task'] = None
    return {'task_id':t['id'], 'status':'ready', 'source_generation':o['generation'],
            'generation':t['generation'], 'source_run_id':o['run_id']}

def fence_partial_planner(state, command, principal, facts, *, wait_for_evidence=False):
    """Fence a silent expired planner while retaining its immutable partial files.

    This is a recovery of *admission*, not a completed planning result.
    No research packet is enqueued; a new owner must inspect the saved
    evidence and finish the same frozen original planning obligation.
    """
    from machine import require, task as get_task, admitted_question, dt, SHA, ID
    m = state['_engine']
    require(m.get('attempt_mode') == 'v4' and m.get('mode') == 'running'
            and facts.control.get('enabled') is True
            and (principal.role in {'health', 'front_desk'} or
                 (wait_for_evidence and principal.role == 'worker'
                  and principal.worker in facts.control.get('workers', {}))),
            'Partial planner recovery requires operational authority')
    require((state.get('approval_gate') or {}).get('status') not in
            {'paused', 'awaiting_approval', 'ideating'},
            'Manual or approval hold blocks planner recovery')
    t = get_task(state, command.get('task_id'))
    owner = t.get('owner') or {}
    d = command.get('data', {})
    require(t.get('kind') in PLANNERS and t.get('status') == 'running'
            and not t.get('result') and not t.get('attempts_v4'),
            'Not an unfinished original planner')
    require(isinstance(owner.get('run_id'), str)
            and ID.fullmatch(owner['run_id']) is not None
            and d.get('source_run_id') == owner['run_id']
            and type(d.get('source_generation')) is int
            and d['source_generation'] == owner.get('generation') == t.get('generation'),
            'Stale original planner generation')
    if principal.role == 'front_desk':
        decision = facts.user_decision or {}
        require(decision.get('task_id') == t['id']
                and decision.get('source_run_id') == owner['run_id']
                and decision.get('source_generation') == owner['generation'],
                'Front-desk recovery decision must bind exact original admission')
    if wait_for_evidence and principal.role == 'worker':
        from machine import owned
        require(owned(state,command,principal,facts)['id']==t['id'],
                'Only the exact live owner can voluntarily yield')
    else:
        require(dt(owner['lease_expires_at']) <= dt(facts.now)
                and (dt(facts.now) - dt(owner['heartbeat_at'])).total_seconds() >= 10800,
                'Original planner not expired and silent for three hours')
    if wait_for_evidence:
        from evidence_wait import verified_wait
        evidence_wait=verified_wait(t,command,principal,facts)
    admitted_question(state, t['question_id'], facts)
    require(not any(e.get('command', {}).get('task_id') == t['id']
                    and e.get('command', {}).get('generation') == owner['generation']
                    and e.get('type') in {'enqueue', 'decision', 'complete', 'fail', 'recover_handoff'}
                    for e in m['journal']), 'Accepted original handoff/result requires reconciliation')
    require(not any(t['id'] in x.get('depends_on', []) for x in state['tasks']),
            'Existing child task requires planner handoff assessment')
    if not wait_for_evidence:
        require(t.get('attempt', 0) <= facts.control['budgets']['max_execution_retries'],
                'Planner recovery retry budget exhausted')
    observation = (facts.artifact or {}).get('partial_planner_namespace') or {}
    partial_policy = observation.get('policy')
    require(partial_policy in {None, PARTIAL_REPORT_POLICY},
            'Unknown partial planner recovery policy')
    require(not wait_for_evidence or partial_policy is None,
            'Report-only recovery cannot replace evidence-wait verification')
    prefix = 'lab/factory/decisions/' + t['id'] + '/' + owner['run_id'] + '/'
    artifacts = observation.get('artifacts')
    require(observation.get('task_id') == t['id']
            and observation.get('worker_id') == owner['worker_id']
            and observation.get('run_id') == owner['run_id']
            and observation.get('generation') == owner['generation']
            and observation.get('branch') == 'research/project-coordination'
            and isinstance(observation.get('observed_commit'), str)
            and SHA.fullmatch(observation['observed_commit']) is not None
            and isinstance(artifacts, list) and 0 < len(artifacts) <= 128,
            'Host-verified original partial namespace required')
    paths = []
    for item in artifacts:
        require(isinstance(item, dict) and isinstance(item.get('path'), str)
                and item['path'].startswith(prefix)
                and '..' not in item['path'].split('/')
                and item.get('mode') == '100644' and item.get('type') == 'blob'
                and isinstance(item.get('sha'), str) and SHA.fullmatch(item['sha'])
                and type(item.get('size')) is int and item['size'] >= 0,
                'Invalid immutable partial planner artifact')
        name = item['path'].split('/')[-1]
        require(name != 'RESULT.json' and
                (name != 'REPORT.md' or partial_policy == PARTIAL_REPORT_POLICY),
                'Final planner artifact exists; use handoff recovery')
        paths.append(item['path'])
    require(paths == sorted(set(paths)), 'Partial namespace must be complete and unique')
    if partial_policy == PARTIAL_REPORT_POLICY:
        require(any(path.split('/')[-1] == 'REPORT.md' for path in paths),
                'Report-only recovery needs its preserved report')
    worker = state['workers'].get(owner['worker_id'])
    require(worker is not None and worker.get('current_task') == t['id'],
            'Original planner ownership mismatch')
    original = deepcopy(owner)
    original.update(disposition=('waiting-for-evidence' if wait_for_evidence else 'partial-planner-fenced'),
                    fenced_at=facts.now, fenced_by=principal.worker,
                    observed_commit=observation['observed_commit'],
                    scheduler_liveness='not asserted')
    t.setdefault('attempt_history', []).append(original)
    t.setdefault('partial_planner_recoveries', []).append(deepcopy(observation))
    if partial_policy == PARTIAL_REPORT_POLICY:
        # This report is unfinished work, not a completed result. Keep its
        # original contributor when another owner resumes the same obligation.
        # Unversioned historical recoveries retain their recorded effects.
        t['authored_by'] = sorted(set(t.get('authored_by', [])) | {owner['worker_id']})
    t.update(status='ready', owner=None, generation=t['generation'] + 1)
    t.pop('method_policy_version', None)
    worker['current_task'] = None
    if wait_for_evidence:
        # Keep the longstanding nonterminal blocked status for all historical
        # exhaustion, dependency, scheduling and storage readers. The explicit
        # substate distinguishes missing evidence from an execution failure.
        t.update(status='blocked', failure_kind='evidence',
                 phase='waiting_for_evidence', evidence_wait=evidence_wait)
    result={'task_id': t['id'], 'status': t['status'],
            'source_run_id': owner['run_id'],
            'source_generation': owner['generation'],
            'generation': t['generation'],
            'saved_artifact_count': len(artifacts),
            'observed_commit': observation['observed_commit'],
            'scheduler_liveness': 'not asserted'}
    if wait_for_evidence:
        result.update(phase='waiting_for_evidence',
                      missing_source_count=len(evidence_wait['missing_sources']),
                      check_after=evidence_wait['check_after'])
    return result


def fence_empty_ideation(state, command, principal, facts):
    """Fence only a silent ideation attempt with a host-verified empty proposal namespace.

    This revokes the old publication token without asserting scheduler death.
    A partial or completed proposal blocks automatic fencing: its contents must
    be assessed rather than silently thrown away.
    """
    from machine import require, task as get_task, dt, SHA, PARALLEL_PROPOSALS, proposal_background
    m = state['_engine']
    t = get_task(state, command.get('task_id'))
    parallel = t.get('proposal_preparation') == PARALLEL_PROPOSALS
    require(m.get('attempt_mode') == 'v4'
            and m.get('mode') == ('running' if parallel else 'ideating')
            and facts.control.get('enabled') is True
            and principal.role in {'worker', 'health'}, 'Ideation recovery requires an active worker or HEALTH')
    gate = state.get('approval_gate') or {}
    require(t.get('kind') == 'ideate' and t.get('status') == 'running'
            and gate.get('status') == ('preparing_proposal' if parallel else 'ideating')
            and gate.get('task_id') == t['id']
            and (not parallel or gate.get('scope') == 'new-research')
            and not t.get('result'), 'Not the sole unfinished ideation task')
    o = t.get('owner') or {}
    d = command.get('data', {})
    require(o.get('run_id') and d.get('source_run_id') == o['run_id']
            and type(d.get('source_generation')) is int
            and d['source_generation'] == o.get('generation') == t.get('generation'),
            'Stale ideation owner identity')
    require(dt(o['lease_expires_at']) <= dt(facts.now)
            and (dt(facts.now) - dt(o['heartbeat_at'])).total_seconds() >= 10800,
            'Ideation must be expired and silent for three hours')
    require(not any(e.get('type') == 'propose'
                    and e.get('command', {}).get('task_id') == t['id']
                    for e in m['journal']), 'Accepted proposal already exists')
    require(not any(e.get('kind') in {'NotifyProposal', 'SuspendRegisteredWorkers'}
                    and not e.get('resolution_ref') for e in m.get('outbox', [])),
            'Unresolved proposal effects require assessment')
    require(not any(x['id'] != t['id'] and x['status'] in {'ready', 'running', 'blocked', 'needs_recovery'}
                    and not (parallel and proposal_background(state, x))
                    for x in state['tasks']), 'New work requires assessing the ideation gate')
    evidence = facts.artifact or {}
    observed = evidence.get('empty_ideation_namespace')
    require(observed == {'task_id': t['id'], 'run_id': o['run_id'],
                         'generation': o['generation']}
            and SHA.fullmatch(evidence.get('observed_commit', '')) is not None,
            'Trusted pinned absence of all original proposal files required')
    require(t.get('attempt', 0) <= facts.control['budgets']['max_execution_retries'],
            'Ideation retries exhausted; assess or divide the task')
    worker = state['workers'].get(o['worker_id'])
    require(worker is not None and worker.get('current_task') == t['id'],
            'Original ideator worker slot mismatch')
    old = deepcopy(o)
    old.update(disposition='empty-ideation-fenced', fenced_at=facts.now,
               fenced_by=principal.worker, observed_commit=evidence['observed_commit'],
               scheduler_liveness='not asserted')
    t.setdefault('attempt_history', []).append(old)
    t.update(status='ready', owner=None, generation=t['generation'] + 1)
    worker['current_task'] = None
    return {'task_id': t['id'], 'status': 'ready', 'source_run_id': o['run_id'],
            'source_generation': o['generation'], 'generation': t['generation'],
            'prior_findings': 'none found at pinned proposal namespace'}
