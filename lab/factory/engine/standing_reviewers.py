"""Versioned standing reviewer capacity, separate from resident work.

The shared GitHub account is a cooperative principal boundary, not separate
credentials or a guarantee of a fresh model context. Historical controls replay
without this opt-in. No visitor grant or spawn is fabricated.
"""
from machine import require, task
from copy import deepcopy

IDS = {'V1', 'V2', 'V3'}
ALLOWED = {'claim','speculate','heartbeat','checkpoint','complete','fail',
           'interrupt','late_evidence','fence_stalled','recover_complete'}

def registry(control):
    policy = control.get('standing_reviewers') or {}
    if policy.get('enabled') is not True:
        return {}
    require(policy.get('version') == 1 and policy.get('max_concurrent') == 3,
            'Invalid standing reviewer policy')
    records = policy.get('reviewers')
    require(isinstance(records, dict) and set(records) <= IDS,
            'Standing reviewer identities must be explicitly registered')
    automation_ids = []
    for key, record in records.items():
        require(isinstance(record, dict) and isinstance(record.get('automation_id'), str)
                and bool(record['automation_id'])
                and isinstance(record.get('legacy_aliases'), list)
                and all(isinstance(x,str) and x for x in record['legacy_aliases']),
                'Malformed standing reviewer registration')
        automation_ids.append(record['automation_id'])
    require(len(set(automation_ids)) == len(automation_ids)
            and not (set(automation_ids) & set(control.get('workers',{}).values())),
            'Standing reviewer scheduler cannot also be a resident')
    return records

def lane(worker):
    require(worker in IDS, 'Invalid reviewer identity')
    return 'research/commands-' + worker.lower()

def gate(state, command, principal, facts):
    records = registry(facts.control)
    worker = principal.worker
    existing = state.get('workers',{}).get(worker)
    typ = command.get('type')
    if worker not in records:
        if existing and existing.get('role') == 'standing-reviewer':
            require(False, 'Standing reviewer not enabled')
        if records and worker in facts.control.get('workers',{}) and typ in {'claim','speculate'}:
            t = task(state,command.get('task_id'))
            if t['kind'] == 'review':
                policy = facts.control['standing_reviewers']
                fallback = command.get('data',{}).get('review_fallback') or {}
                require(policy.get('allow_resident_fallback') is True
                        and fallback.get('reason') and fallback.get('evidence_ref'),
                        'Dedicated standing reviewer pool owns new reviews')
        return None
    require(principal.role == 'worker' and typ in ALLOWED,
            'Standing reviewer cannot perform non-review operations')
    require(facts.command_ref.get('branch') == lane(worker),
            'Standing reviewer requires its registered command lane')
    t = task(state, command.get('task_id'))
    require(t.get('kind') == 'review', 'Standing reviewer is review-only')
    record = records[worker]
    if typ in {'claim','speculate'}:
        source = {} if t.get('target_methods') else task(state,t.get('target_task'))
        exclusions = set(t.get('target_authors',[])) | set(t.get('authored_by',[]))
        for k in ('authored_by','design_contributors','contributor_exclusions'):
            exclusions |= set(source.get(k,[]))
        exclusions |= set(source.get('result',{}).get('contributors',[]))
        exact = facts.control.get('visitor_policy',{}).get('review_exclusions',{}).get(t['id'],{})
        from visitors import bound_target
        if bound_target(t,exact):
            exclusions |= set(exact.get('excluded_residents',[]))
        aliases = {worker} | set(record['legacy_aliases'])
        require(not aliases & exclusions, 'Standing reviewer contributor conflict')
        statement = command.get('data',{}).get('independence') or {}
        require(statement.get('target_commit') == t.get('target_commit')
                and statement.get('checked') is True
                and isinstance(statement.get('basis'), str)
                and 20 <= len(statement['basis']) <= 2000,
                'Exact claim-specific independence statement required')
        if typ == 'speculate':
            require(t.get('status') == 'needs_recovery'
                    and not any(a.get('state')=='running' for a in t.get('attempts_v4',[])),
                    'Reviewer may recover interrupted work, not duplicate a live review')
    if existing:
        require(existing.get('role')=='standing-reviewer'
                and existing.get('automation_id')==record['automation_id']
                and existing.get('legacy_aliases')==record['legacy_aliases'],
                'Standing reviewer registration changed; director reconciliation required')
        return None
    require(typ in {'claim','speculate'}, 'Standing reviewer must first be admitted')
    return {'role':'standing-reviewer','current_task':None,
            'automation_id':record['automation_id'],
            'legacy_aliases':deepcopy(record['legacy_aliases']),
            'registered_at':facts.now}

def is_member(state, control, worker):
    return (worker in registry(control) and
            state.get('workers',{}).get(worker,{}).get('role')=='standing-reviewer')
