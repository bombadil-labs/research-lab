"""Task-bound, one-shot visitor admissions. Trusted CONTROL grants, not command JSON.

A separate scheduler conversation or host-verified fresh subagent is a
cooperative provenance boundary, not a cryptographic identity or a claim of
model-family independence. All review, lease, artifact, and hold gates apply.
"""
import re
from copy import deepcopy
from machine import require

VISITOR = re.compile(r'^VISITOR-[A-Za-z0-9-]{1,70}$')
TASK_NAME = re.compile(r'^/root(?:/[a-z0-9_]+)+$')
COMMIT = re.compile(r'^[0-9a-f]{40}$')
ALLOWED = {'claim', 'speculate', 'heartbeat', 'checkpoint', 'complete', 'fail',
           'interrupt', 'late_evidence'}

def policy(control):
    return control.get('visitor_policy') or {}

def assignments(control):
    return policy(control).get('assignments', {})

def standing_authorized(control):
    return policy(control).get('standing_authorization', {}).get('enabled') is True

def provisioner(control, grant):
    """Keep legacy front-desk grants valid; new delegates are explicitly named."""
    actor = grant.get('provisioned_by', 'FRONT_DESK')
    if actor != 'FRONT_DESK':
        authorization = policy(control).get('standing_authorization', {})
        require(standing_authorized(control)
                and actor in authorization.get('delegated_provisioners', [])
                and actor in set(control['workers']) | {'HEALTH', 'CURATOR'},
                'Visitor provisioner lacks standing user authority')
    return actor

def lane(worker):
    require(VISITOR.fullmatch(worker) is not None, 'Invalid visitor identity')
    return 'research/commands-visitor-' + worker[len('VISITOR-'):].lower()

def command_lanes(control, resident_lanes):
    result = dict(resident_lanes)
    # Retain consumed lanes for immutable receipt replay. Removing a grant is
    # not how a visitor is retired; the reducer retains its historical identity.
    for worker in assignments(control):
        branch = lane(worker)
        require(branch not in result, 'Duplicate visitor command lane')
        result[branch] = worker
    return result

def known(old, control, worker):
    return worker in old['workers'] or (
        VISITOR.fullmatch(worker) is not None and worker in assignments(control))

def bound_target(t, record):
    if not (t.get('kind') == 'review' and t.get('id') == record.get('task_id')
            and t.get('target_commit') == record.get('target_commit')):
        return False
    if t.get('target_methods'):
        return t['target_methods'] == record.get('target_methods')
    return (record.get('review_kind') == 'result' and bool(t.get('target_task'))
            and t['target_task'] == record.get('target_task')
            and not record.get('target_methods'))

def runtime_keys(runtime):
    """Provider execution identities stay spent even after visitor retirement."""
    keys = {(name, value) for name in ('automation_id', 'conversation_id', 'task_name')
            if isinstance(value := runtime.get(name), str) and value}
    ref = runtime.get('spawn_ref')
    if isinstance(ref, dict) and all(isinstance(ref.get(k), str)
                                     for k in ('repository', 'commit', 'path')):
        keys.add(('spawn_ref', tuple(ref[k] for k in ('repository', 'commit', 'path'))))
    return keys

def runtime_record(control, grant):
    runtime = grant.get('runtime_ref')
    require(isinstance(runtime, dict) and
            isinstance(grant.get('run_id'), str) and bool(grant['run_id']),
            'Visitor requires a recorded separate execution')
    require(grant.get('provider') == 'openai' and runtime.get('adapter') in
            {'chatgpt-one-shot', 'codex-fresh-subagent'},
            'No verified runtime adapter for this provider')
    resident_contexts = policy(control).get('resident_contexts', {})
    require(set(control['workers']) <= set(resident_contexts)
            and all(resident_contexts.values()), 'Resident contexts must be recorded')
    if runtime['adapter'] == 'chatgpt-one-shot':
        require(all(isinstance(runtime.get(k), str) and runtime[k]
                    for k in ('automation_id', 'conversation_id')),
                'Visitor requires a recorded separate execution')
        require(runtime['automation_id'] not in control['workers'].values()
                and runtime['conversation_id'] not in resident_contexts.values(),
                'Resident automation/conversation cannot serve as visitor')
    else:
        require(isinstance(runtime.get('task_name'), str)
                and TASK_NAME.fullmatch(runtime['task_name']) is not None,
                'Visitor requires the actual canonical subagent task name')
        require(runtime.get('fork_turns') == 'none' and runtime.get('fresh_context') is True,
                'Visitor subagent must explicitly use a fresh context and fork_turns none')
        ref = runtime.get('spawn_ref')
        require(isinstance(ref, dict) and
                all(isinstance(ref.get(k), str) and ref[k] for k in ('repository', 'commit', 'path'))
                and COMMIT.fullmatch(ref['commit']) is not None
                and not ref['path'].startswith('/') and '..' not in ref['path'].split('/'),
                'Visitor subagent requires an immutable host spawn observation')
        require(runtime['task_name'] not in control['workers'].values()
                and runtime['task_name'] not in resident_contexts.values(),
                'Resident execution/context cannot serve as visitor')
    return runtime

def gate(old, command, principal, facts):
    """Return a trusted registration record on first admission, otherwise None."""
    worker = principal.worker
    typ = command.get('type')
    cfg = policy(facts.control)
    tid = command.get('task_id')
    if not VISITOR.fullmatch(worker):
        excluded = cfg.get('review_exclusions', {}).get(tid)
        if typ in {'claim', 'speculate'} and excluded:
            t = next((x for x in old['tasks'] if x['id'] == tid), {})
            require(not bound_target(t, excluded) or
                    worker not in excluded.get('excluded_residents', []),
                    'Exact review has a recorded resident independence conflict')
        return None
    require(principal.role == 'worker' and cfg.get('enabled') is True,
            'Visitor admission disabled')
    grant = assignments(facts.control).get(worker)
    require(isinstance(grant, dict), 'No trusted visitor grant')
    require(typ in ALLOWED, 'Visitor cannot perform this operation')
    t = next((x for x in old['tasks'] if x['id'] == tid), {})
    require(bound_target(t, grant), 'Visitor assignment/immutable review target mismatch')
    excluded = cfg.get('review_exclusions', {}).get(tid, {})
    blocker = cfg.get('review_blocks', {}).get(tid, excluded)
    independence_deadlock = (bound_target(t, excluded) and
            set(facts.control['workers']) <= set(excluded.get('excluded_residents', []))
            and bool(excluded.get('evidence_ref')))
    require(independence_deadlock or
            (standing_authorized(facts.control) and bound_target(t, blocker)
             and blocker.get('reason') in {'interrupted-review', 'reviewer-unavailable'}
             and bool(blocker.get('evidence_ref'))),
            'Resident independence deadlock or exact review blocker has not been recorded')
    runtime = runtime_record(facts.control, grant)
    for registered, record in old['workers'].items():
        if record.get('role') == 'visitor':
            require(assignments(facts.control).get(registered) == record.get('grant'),
                    'Registered visitor grants must be retained unchanged')
    for other, g in assignments(facts.control).items():
        if other != worker:
            require(isinstance(g, dict), 'Invalid trusted visitor grant')
            r = g.get('runtime_ref') or {}
            require(isinstance(r, dict), 'Invalid trusted visitor runtime')
            require(not (runtime_keys(runtime) & runtime_keys(r))
                    and grant['run_id'] != g.get('run_id'),
                    'Visitor execution identity cannot be reused')
    existing = old['workers'].get(worker)
    if existing:
        require(existing.get('role') == 'visitor' and existing.get('grant') == grant,
                'Visitor grant cannot be changed after registration')
        if typ != 'late_evidence':
            require(not existing.get('retired_at'), 'Visitor already retired')
        require(typ not in {'claim', 'speculate'}, 'Visitor has only one admission')
        return None
    require(typ in {'claim', 'speculate'}, 'Visitor must first receive admission')
    provisioner(facts.control, grant)
    require(bool(t.get('target_methods')) or standing_authorized(facts.control),
            'Result-review visitors require standing user authorization')
    if not independence_deadlock:
        require(t.get('status') in {'ready', 'needs_recovery'}
                and not any(a.get('state') == 'running' for a in t.get('attempts_v4', []))
                and not (t.get('status') == 'running' and t.get('owner')),
                'Visitor recovery cannot replace a live review')
        if blocker.get('reason') == 'interrupted-review':
            require(t.get('status') == 'needs_recovery'
                    and any(a.get('state') in {'interrupted', 'fenced'}
                            for a in t.get('attempts_v4', [])),
                    'Interrupted-review visitor requires accepted recovery evidence')
    require(command.get('run_id') == grant['run_id'], 'Visitor run identity mismatch')
    require(old['_engine']['mode'] == 'running', 'Visitor cannot override hold')
    maximum = cfg.get('max_concurrent')
    require(type(maximum) is int and 1 <= maximum <= 3,
            'Only one to three concurrent visitors are authorized')
    require(sum(w.get('role') == 'visitor' and bool(w.get('current_task'))
                for w in old['workers'].values()) < maximum, 'Visitor capacity occupied')
    if runtime['adapter'] == 'codex-fresh-subagent':
        observed = getattr(facts, 'visitor_runtime', None)
        require(isinstance(observed, dict) and observed.get('verified') is True
                and all(observed.get(k) == runtime[k]
                        for k in ('task_name', 'fork_turns', 'fresh_context', 'spawn_ref'))
                and observed.get('fresh_context') is True,
                'Visitor subagent requires matching host-verified fresh-context spawn facts')
    if typ == 'speculate':
        require(t.get('status') == 'needs_recovery' and
                not any(a.get('state') == 'running' for a in t.get('attempts_v4', [])),
                'Visitor may only replace an interrupted review, not a live attempt')
    registration = {'role': 'visitor', 'current_task': None, 'grant': deepcopy(grant),
                    'registered_at': facts.now}
    identity_key = 'automation_id' if runtime['adapter'] == 'chatgpt-one-shot' else 'task_name'
    registration[identity_key] = runtime[identity_key]
    return registration

def retire(state, now):
    """Keep identities forever; revoke further admissions after task ownership ends."""
    for record in state['workers'].values():
        if record.get('role') == 'visitor' and not record.get('current_task'):
            record.setdefault('retired_at', now)
