"""Task-bound, one-shot visitor admissions. Trusted CONTROL grants, not command JSON.

A separate scheduler conversation is a cooperative provenance boundary, not a
cryptographic identity or a claim of model-family independence. The ordinary
pool and all existing review, lease, artifact, and hold gates still apply.
"""
import re
from copy import deepcopy
from machine import require

VISITOR = re.compile(r'^VISITOR-[A-Za-z0-9-]{1,70}$')
ALLOWED = {'claim', 'speculate', 'heartbeat', 'checkpoint', 'complete', 'fail',
           'interrupt', 'late_evidence'}

def policy(control):
    return control.get('visitor_policy') or {}

def assignments(control):
    return policy(control).get('assignments', {})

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
    return (t.get('kind') == 'review' and bool(t.get('target_methods'))
            and t.get('id') == record.get('task_id')
            and t.get('target_commit') == record.get('target_commit')
            and t.get('target_methods') == record.get('target_methods'))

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
    require(bound_target(t, excluded) and
            set(facts.control['workers']) <= set(excluded.get('excluded_residents', []))
            and bool(excluded.get('evidence_ref')),
            'Resident independence deadlock has not been recorded')
    runtime = grant.get('runtime_ref') or {}
    require(grant.get('provider') and runtime.get('automation_id') and
            runtime.get('conversation_id') and grant.get('run_id'),
            'Visitor requires a recorded separate execution')
    require(grant.get('provider') == 'openai' and runtime.get('adapter') == 'chatgpt-one-shot',
            'No verified runtime adapter for this provider')
    resident_contexts = cfg.get('resident_contexts', {})
    require(set(facts.control['workers']) <= set(resident_contexts)
            and all(resident_contexts.values()), 'Resident contexts must be recorded')
    require(runtime['automation_id'] not in facts.control['workers'].values()
            and runtime['conversation_id'] not in resident_contexts.values(),
            'Resident automation/conversation cannot serve as visitor')
    for other, g in assignments(facts.control).items():
        if other != worker:
            r = g.get('runtime_ref') or {}
            require(runtime['automation_id'] != r.get('automation_id') and
                    runtime['conversation_id'] != r.get('conversation_id'),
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
    require(command.get('run_id') == grant['run_id'], 'Visitor run identity mismatch')
    require(old['_engine']['mode'] == 'running', 'Visitor cannot override hold')
    require(cfg.get('max_concurrent') == 1, 'Only one visitor slot authorized')
    require(not any(w.get('role') == 'visitor' and w.get('current_task')
                    for w in old['workers'].values()), 'Visitor capacity occupied')
    if typ == 'speculate':
        require(t.get('status') == 'needs_recovery' and
                not any(a.get('state') == 'running' for a in t.get('attempts_v4', [])),
                'Visitor may only replace an interrupted review, not a live attempt')
    return {'role': 'visitor', 'current_task': None, 'grant': deepcopy(grant),
            'registered_at': facts.now, 'automation_id': runtime['automation_id']}

def retire(state, now):
    """Keep identities forever; revoke further admissions after task ownership ends."""
    for record in state['workers'].values():
        if record.get('role') == 'visitor' and not record.get('current_task'):
            record.setdefault('retired_at', now)
