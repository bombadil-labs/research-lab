"""Task-bound, one-shot visitor admissions. Trusted CONTROL grants, not command JSON.

A separate scheduler conversation or host-verified fresh subagent is a
cooperative provenance boundary, not a cryptographic identity or a claim of
model-family independence. All review, lease, artifact, and hold gates apply.
"""
import re
from hashlib import sha256
from copy import deepcopy
from machine import require, Rejected

VISITOR = re.compile(r'^VISITOR-[A-Za-z0-9-]{1,70}$')
TASK_NAME = re.compile(r'^/root(?:/[a-z0-9_]+)+$')
COMMIT = re.compile(r'^[0-9a-f]{40}$')
ALLOWED = {'claim', 'speculate', 'heartbeat', 'checkpoint', 'complete', 'fail',
           'interrupt', 'late_evidence'}
BACKLOG_ADMISSION = 'ready-backlog-v1'

def policy(control):
    return control.get('visitor_policy') or {}

def assignments(control):
    return policy(control).get('assignments', {})

def standing_authorized(control):
    return policy(control).get('standing_authorization', {}).get('enabled') is True

def backlog_dispatch_enabled(control):
    """An explicit policy opts new ready reviews into visitor-first dispatch."""
    cfg = policy(control)
    dispatch = cfg.get('review_dispatch')
    return (cfg.get('enabled') is True and isinstance(dispatch, dict)
            and type(dispatch.get('version')) is int and dispatch['version'] == 1
            and dispatch.get('enabled') is True and dispatch.get('mode') == 'visitor-first'
            and isinstance(dispatch.get('decision_ref'), str)
            and bool(dispatch['decision_ref'].strip()))

def _available_review(state, t, *, recovery=False):
    """Check current ownership, dependencies and pins, without authorizing work."""
    if not (isinstance(t, dict) and t.get('kind') == 'review'
            and (not t.get('owner') or recovery and t.get('status') == 'needs_recovery')
            and t.get('winning_attempt_id') is None
            and isinstance(t.get('target_commit'), str)
            and COMMIT.fullmatch(t['target_commit'])):
        return False
    attempts = t.get('attempts_v4', [])
    if not (isinstance(attempts, list) and all(isinstance(a, dict) for a in attempts)):
        return False
    if any(a.get('state') == 'running' for a in attempts):
        return False
    tasks = {x['id']: x for x in state['tasks']}
    dependencies = t.get('depends_on', [])
    if not (isinstance(dependencies, list) and all(isinstance(d, str)
            and tasks.get(d, {}).get('status') == 'completed' for d in dependencies)):
        return False
    if t.get('target_methods'):
        from methods import validate_ref
        refs = t['target_methods']
        if not isinstance(refs, list) or not 1 <= len(refs) <= 64:
            return False
        try:
            for ref in refs:
                validate_ref(ref, method=True)
        except Rejected:
            return False
        return True
    if not isinstance(t.get('target_task'), str):
        return False
    source = tasks.get(t['target_task'], {})
    return (source.get('status') == 'completed'
            and source.get('result', {}).get('commit') == t['target_commit'])

def backlog_ready(state, t):
    """Only an existing, idle, exactly pinned ready review is a new dispatch."""
    return isinstance(t, dict) and t.get('status') == 'ready' and _available_review(state, t)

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
    from standing_reviewers import registry, lane as standing_lane
    for worker in registry(control):
        branch = standing_lane(worker)
        require(branch not in result, 'Duplicate standing reviewer lane')
        result[branch] = worker
    # Retain consumed lanes for immutable receipt replay. Removing a grant is
    # not how a visitor is retired; the reducer retains its historical identity.
    for worker in assignments(control):
        branch = lane(worker)
        require(branch not in result, 'Duplicate visitor command lane')
        result[branch] = worker
    return result

def known(old, control, worker):
    from standing_reviewers import registry
    return worker in registry(control) or worker in old['workers'] or (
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
        # Preserve prior exclusions across scheduler migrations. Never publish
        # new private conversation IDs. A non-match grants no authority.
        exclusions = policy(control).get('additional_exclusion_sha256', [])
        require(isinstance(exclusions, list) and all(
            isinstance(h, str) and re.fullmatch('[0-9a-f]{64}', h) for h in exclusions),
            'Malformed visitor exclusions')
        context = runtime['conversation_id'].strip().lower()
        digest = sha256(('research-visitor-exclusion-v1:' + context).encode()).hexdigest()
        require(digest not in exclusions, 'Resident automation/conversation cannot serve as visitor')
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

def backlog_candidates(state, control):
    """Advisory oldest-first dispatches, bounded by active and pending slots.

    A usable unconsumed grant reserves a slot and its exact target. This is a
    structural check, not proof that a spawned process is live or independent;
    the host must verify the immutable observation on actual admission. Resolve
    an abandoned pending execution through recorded recovery or resident fallback.
    This function creates no grant, admission, command or scientific task.
    """
    if not (backlog_dispatch_enabled(control) and control.get('enabled') is True
            and state.get('_engine', {}).get('mode') == 'running'):
        return []
    cfg = policy(control)
    maximum = cfg.get('max_concurrent')
    if type(maximum) is not int or not 1 <= maximum <= 3:
        return []
    from machine import live_owners, dt
    active = sum(w.get('role') == 'visitor' and bool(w.get('current_task'))
                 for w in state['workers'].values())
    available = maximum - active
    budget = control.get('budgets', {})
    occupants = live_owners(state)
    if 'max_running_visitor_tasks' in budget:
        limit = budget['max_running_visitor_tasks']
        if type(limit) is not int or not 1 <= limit <= 3:
            return []
        used = sum(state['workers'].get(a.get('worker_id'), {}).get('role') == 'visitor'
                   for _, a in occupants)
    else:
        limit = budget.get('max_running_tasks')
        if type(limit) is not int or limit < 1:
            return []
        used = sum(t.get('kind') != 'maintenance' for t, _ in occupants) \
            if 'max_running_maintenance_tasks' in budget else len(occupants)
    available = min(available, limit - used)
    if available <= 0:
        return []
    tasks = {t['id']: t for t in state['tasks']}
    grants = assignments(control)
    pending_targets = set()
    pending_count = 0
    for worker, grant in grants.items():
        if worker in state['workers'] or not VISITOR.fullmatch(worker) or not isinstance(grant, dict):
            continue
        t = tasks.get(grant.get('task_id'), {})
        recovering = t.get('status') == 'needs_recovery'
        if not bound_target(t, grant) or not _available_review(state, t, recovery=recovering):
            continue
        if t.get('status') != 'ready':
            if state.get('_engine', {}).get('attempt_mode') != 'v4' or 'attempts_v4' not in t:
                continue
            excluded = cfg.get('review_exclusions', {}).get(t.get('id'), {})
            blocker = cfg.get('review_blocks', {}).get(t.get('id'), excluded)
            deadlock = (bound_target(t, excluded)
                        and set(control['workers']) <= set(excluded.get('excluded_residents', []))
                        and bool(excluded.get('evidence_ref')))
            blocked = (standing_authorized(control) and bound_target(t, blocker)
                       and blocker.get('reason') in {'interrupted-review', 'reviewer-unavailable'}
                       and bool(blocker.get('evidence_ref')))
            if t.get('status') != 'needs_recovery' or not (deadlock or blocked):
                continue
            if not deadlock and blocker.get('reason') == 'interrupted-review' \
                    and not any(a.get('state') in {'interrupted', 'fenced'}
                                for a in t.get('attempts_v4', [])):
                continue
        source = tasks.get(t.get('target_task'), {}) if not t.get('target_methods') else {}
        if worker in set(t.get('target_authors', [])) | set(source.get('authored_by', [])):
            continue
        try:
            runtime = runtime_record(control, grant)
            provisioner(control, grant)
        except Rejected:
            continue
        usable = True
        for other, other_grant in grants.items():
            if other == worker:
                continue
            if not isinstance(other_grant, dict) or not isinstance(other_grant.get('runtime_ref') or {}, dict):
                usable = False
                break
            if (runtime_keys(runtime) & runtime_keys(other_grant.get('runtime_ref') or {})
                    or grant['run_id'] == other_grant.get('run_id')):
                usable = False
                break
        if usable:
            pending_targets.add(t['id'])
            pending_count += 1
    available -= pending_count
    if available <= 0:
        return []
    candidates = [(index, t) for index, t in enumerate(state['tasks'])
                  if t['id'] not in pending_targets and backlog_ready(state, t)]
    def oldest(item):
        index, t = item
        created = t.get('created_at') or tasks.get(t.get('target_task'), {}).get('completed_at')
        try:
            return dt(created).timestamp(), index
        except (Rejected, ValueError, TypeError, AttributeError):
            # Older rows need not record a creation time. Canonical append order
            # keeps those rows deterministic without inventing an event time.
            return float('-inf'), index
    return [deepcopy(t) for _, t in sorted(candidates, key=oldest)[:available]]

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
    existing = old['workers'].get(worker)
    new_backlog = (not existing and typ == 'claim'
                   and backlog_dispatch_enabled(facts.control) and backlog_ready(old, t))
    retained_backlog = (isinstance(existing, dict)
                        and existing.get('admission_basis') == BACKLOG_ADMISSION)
    require(new_backlog or retained_backlog or independence_deadlock or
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
    if existing:
        require(existing.get('role') == 'visitor' and existing.get('grant') == grant,
                'Visitor grant cannot be changed after registration')
        if typ != 'late_evidence':
            require(not existing.get('retired_at'), 'Visitor already retired')
        require(typ not in {'claim', 'speculate'}, 'Visitor has only one admission')
        return None
    require(typ in {'claim', 'speculate'}, 'Visitor must first receive admission')
    provisioner(facts.control, grant)
    require(bool(t.get('target_methods')) or standing_authorized(facts.control) or new_backlog,
            'Result-review visitors require standing user authorization')
    if not independence_deadlock and not new_backlog:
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
    if new_backlog:
        registration['admission_basis'] = BACKLOG_ADMISSION
    identity_key = 'automation_id' if runtime['adapter'] == 'chatgpt-one-shot' else 'task_name'
    registration[identity_key] = runtime[identity_key]
    return registration

def retire(state, now):
    """Keep identities forever; revoke further admissions after task ownership ends."""
    for record in state['workers'].values():
        if record.get('role') == 'visitor' and not record.get('current_task'):
            record.setdefault('retired_at', now)
