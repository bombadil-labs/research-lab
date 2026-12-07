"""Bounded recovery of interrupted proposal drafts, preserving the exhaustion gate.

The host inventories one exact original run at the same coordination head as
POOL. The reducer revokes admission rights; it makes no process-death claim and
does not assess, complete, approve or select a proposal.
"""
from copy import deepcopy

from machine import ID, SHA, PARALLEL_PROPOSALS, digest, dt, require, task

COORD = 'research/project-coordination'
PREFIX = 'lab/factory/proposals/'
SCHEMA = 'lab-partial-ideation-v1'


def _source(state, command):
    data = command.get('data', {})
    require(isinstance(data, dict) and set(data) == {
        'version', 'source_run_id', 'source_generation'}
        and type(data.get('version')) is int and data['version'] == 1,
        'Partial ideation recovery requires a versioned exact source identity')
    require(not any(command.get(k) is not None for k in
                    ('lease_token', 'generation', 'run_id', 'attempt_id')),
            'Partial recovery cannot reuse an expired owner command')
    source = task(state, command.get('task_id'))
    owner = source.get('owner') or {}
    require(source.get('kind') == 'ideate' and source.get('status') == 'running'
            and not source.get('result') and not source.get('attempts_v4')
            and isinstance(source.get('id'), str) and ID.fullmatch(source['id'])
            and isinstance(owner.get('worker_id'), str) and ID.fullmatch(owner['worker_id'])
            and isinstance(owner.get('run_id'), str) and ID.fullmatch(owner['run_id'])
            and data['source_run_id'] == owner['run_id']
            and type(data['source_generation']) is int and data['source_generation'] > 0
            and data['source_generation'] == owner.get('generation') == source.get('generation'),
            'Exact unfinished ideation admission required')
    return source, owner


def _validate_files(observation, source, owner):
    require(isinstance(observation, dict) and observation.get('schema') == SCHEMA
            and observation.get('task_id') == source['id']
            and observation.get('worker_id') == owner['worker_id']
            and observation.get('run_id') == owner['run_id']
            and observation.get('generation') == owner['generation']
            and observation.get('branch') == COORD
            and isinstance(observation.get('observed_commit'), str)
            and SHA.fullmatch(observation['observed_commit']),
            'Host-verified pinned partial ideation inventory required')
    namespace = observation.get('namespace')
    parts = namespace.split('/') if isinstance(namespace, str) else []
    require(len(parts) == 5 and parts[:3] == ['lab', 'factory', 'proposals']
            and ID.fullmatch(parts[3]) and parts[4] == owner['run_id'],
            'One exact original proposal run namespace required')
    artifacts = observation.get('artifacts')
    require(isinstance(artifacts, list) and 0 < len(artifacts) <= 128,
            'Bounded nonempty original proposal inventory required')
    paths = []
    for item in artifacts:
        path = item.get('path') if isinstance(item, dict) else None
        require(isinstance(path, str) and path.startswith(namespace + '/')
                and '\\' not in path and not any(p in {'', '.', '..'} for p in path.split('/'))
                and item.get('mode') == '100644' and item.get('type') == 'blob'
                and isinstance(item.get('sha'), str) and SHA.fullmatch(item['sha'])
                and type(item.get('size')) is int and 0 <= item['size'] < 2_000_000,
                'Partial proposal files must be bounded regular immutable blobs')
        paths.append(path)
    require(paths == sorted(set(paths)), 'Partial proposal inventory must be complete and unique')
    require(not {namespace + '/PROPOSALS.md', namespace + '/PROPOSALS.json'} <= set(paths),
            'Both final proposal files exist; assess complete proposal recovery')
    return artifacts


def snapshot(api, state, command, pinned):
    source, owner = _source(state, command)
    require(isinstance(pinned, str) and SHA.fullmatch(pinned),
            'Pinned coordination head required for partial ideation recovery')
    listing = api.request('GET', 'git/trees/' + pinned + '?recursive=1')
    require(isinstance(listing, dict) and listing.get('truncated') is False
            and isinstance(listing.get('tree'), list), 'Complete pinned proposal tree required')
    artifacts, roots, seen = [], set(), set()
    for item in listing['tree']:
        require(isinstance(item, dict) and isinstance(item.get('path'), str),
                'Invalid proposal tree entry')
        path = item['path']
        require(path not in seen, 'Duplicate proposal tree entry')
        seen.add(path)
        parts = path.split('/')
        if not path.startswith(PREFIX) or owner['run_id'] not in parts[3:]:
            continue
        require('\\' not in path and not any(p in {'', '.', '..'} for p in parts)
                and len(parts) >= 5 and ID.fullmatch(parts[3])
                and parts[4] == owner['run_id'], 'Ambiguous original proposal namespace')
        namespace = '/'.join(parts[:5])
        if len(parts) == 5:
            require(item.get('type') == 'tree' and item.get('mode') == '040000',
                    'Original proposal namespace must be a directory')
            roots.add(namespace)
        elif item.get('type') == 'tree':
            require(item.get('mode') == '040000', 'Invalid nested proposal directory')
        else:
            artifacts.append({k: item.get(k) for k in ('path', 'sha', 'size', 'mode', 'type')})
    require(len(roots) == 1, 'One complete original proposal namespace required')
    observation = {
        'schema': SCHEMA, 'task_id': source['id'], 'worker_id': owner['worker_id'],
        'run_id': owner['run_id'], 'generation': owner['generation'], 'branch': COORD,
        'observed_commit': pinned, 'namespace': next(iter(roots)),
        'artifacts': sorted(artifacts, key=lambda item: item['path']),
    }
    _validate_files(observation, source, owner)
    return observation


def fence(state, command, principal, facts):
    from machine import proposal_background
    source, owner = _source(state, command)
    engine = state['_engine']
    parallel = source.get('proposal_preparation') == PARALLEL_PROPOSALS
    require(engine.get('attempt_mode') == 'v4'
            and engine.get('mode') == ('running' if parallel else 'ideating')
            and facts.control.get('enabled') is True
            and principal.role in {'health', 'front_desk'},
            'Partial ideation recovery requires active operational authority')
    if principal.role == 'front_desk':
        decision = facts.user_decision or {}
        require(principal.worker == 'FRONT_DESK' and principal.authority_ref
                and decision.get('decision_ref')
                and decision.get('task_id') == source['id']
                and decision.get('source_run_id') == owner['run_id']
                and decision.get('source_generation') == owner['generation']
                and decision.get('recovery_command_hash') == digest(command['data']),
                'Front-desk decision must bind the exact partial ideation admission')
    gate = state.get('approval_gate') or {}
    require(gate.get('status') == ('preparing_proposal' if parallel else 'ideating')
            and gate.get('task_id') == source['id'] and not gate.get('proposal_commit')
            and (not parallel or gate.get('scope') == 'new-research'),
            'Original singleton proposal preparation gate required')
    require(dt(owner['lease_expires_at']) <= dt(facts.now)
            and (dt(facts.now) - dt(owner['heartbeat_at'])).total_seconds() >= 10800,
            'Ideation must be expired and silent for three hours')
    require(not any(e.get('type') in {'propose', 'recover_proposal', 'supersede_ideation'}
                    and e.get('command', {}).get('task_id') == source['id']
                    for e in engine['journal']), 'Accepted proposal or supersession requires reconciliation')
    require(not any(e.get('kind') in {'NotifyProposal', 'SuspendRegisteredWorkers'}
                    and not e.get('resolution_ref') for e in engine.get('outbox', [])),
            'Unresolved proposal effects require assessment')
    require(not any(t['id'] != source['id'] and t['status'] in
                    {'ready', 'running', 'blocked', 'needs_recovery'}
                    and not (parallel and proposal_background(state, t)) for t in state['tasks']),
            'New authorized work requires assessing the ideation gate')
    require(source.get('attempt', 0) <= facts.control['budgets']['max_execution_retries'],
            'Ideation retries exhausted; assess or divide the task')
    observation = (facts.artifact or {}).get('partial_ideation_namespace')
    artifacts = _validate_files(observation, source, owner)
    worker = state['workers'].get(owner['worker_id'])
    require(worker is not None and worker.get('current_task') == source['id'],
            'Original ideator worker slot mismatch')
    old = deepcopy(owner)
    old.update(disposition='partial-ideation-fenced', fenced_at=facts.now,
               fenced_by=principal.worker, observed_commit=observation['observed_commit'],
               scheduler_liveness='not asserted')
    source.setdefault('attempt_history', []).append(old)
    source.setdefault('partial_ideation_recoveries', []).append(deepcopy(observation))
    source['authored_by'] = sorted(set(source.get('authored_by', [])) | {owner['worker_id']})
    source.update(status='ready', owner=None, generation=source['generation'] + 1)
    worker['current_task'] = None
    return {'task_id': source['id'], 'status': 'ready', 'source_run_id': owner['run_id'],
            'source_generation': owner['generation'], 'generation': source['generation'],
            'same_exhaustion_epoch': True, 'saved_artifact_count': len(artifacts),
            'observed_commit': observation['observed_commit'], 'scheduler_liveness': 'not asserted'}
