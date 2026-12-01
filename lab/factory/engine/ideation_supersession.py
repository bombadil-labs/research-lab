"""Defer obsolete ideation when an explicit portfolio replaces its purpose.

Only logical admission is revoked. Original run namespaces and rejected
submissions remain evidence, never accepted proposals or research authority.
The host inventories the namespaces at the same coordination head used by CAS;
the recorded policy and facts make these pure transitions replayable.
"""
from copy import deepcopy

POLICY = 'explicit-portfolio-v1'
COORD = 'research/project-coordination'
DISPOSITION = 'preserved-deferred-unapproved'
CANCELLATION = 'superseded-by-explicit-user-portfolio'


def enabled(control):
    settings = control.get('on_exhaustion')
    return isinstance(settings, dict) and settings.get('ideation_supersession') == POLICY


def target(state):
    """Return the exact preparing ideator; accepted proposal slates are separate."""
    from machine import require, task
    gate = state.get('approval_gate') or {}
    if gate.get('status') not in {'preparing_proposal', 'ideating'}:
        return None
    old = task(state, gate.get('task_id'))
    require(old.get('kind') == 'ideate', 'Preparing gate must identify an ideator')
    return old


def _source(state, principal, facts):
    from machine import require, ID, PARALLEL_PROPOSALS
    require(principal.role == 'front_desk' and principal.authority_ref
            and facts.user_decision, 'Explicit authenticated front-desk approval required')
    require(facts.control.get('enabled') is True and enabled(facts.control),
            'Enabled ideation supersession policy required')
    old = target(state)
    require(old is not None, 'Exact preparing ideation gate required')
    gate = state['approval_gate']
    parallel = old.get('proposal_preparation') == PARALLEL_PROPOSALS
    require(state['_engine']['mode'] == ('running' if parallel else 'ideating')
            and gate.get('status') == ('preparing_proposal' if parallel else 'ideating')
            and (not parallel or gate.get('scope') == 'new-research'),
            'Ideation supersession cannot bypass a user pause or another gate')
    require(not gate.get('approved_ids') and not old.get('result'),
            'Accepted proposal approval/result cannot be superseded as unfinished')
    owner = old.get('owner')
    require(old.get('status') == 'running' and isinstance(owner, dict),
            'Exact running ideator with its original owner required')
    require(type(old.get('generation')) is int and old['generation'] > 0
            and type(owner.get('generation')) is int
            and owner['generation'] == old['generation']
            and isinstance(owner.get('run_id'), str) and ID.fullmatch(owner['run_id']),
            'Original ideator run and generation required')
    worker = state['workers'].get(owner.get('worker_id'))
    require(worker is not None and worker.get('current_task') == old['id'],
            'Original ideator must retain its exact worker slot')
    return old, owner


def _namespace(old, owner, facts):
    from machine import require, ID, SHA
    evidence = (facts.artifact or {}).get('ideation_supersession')
    require(isinstance(evidence, dict), 'Host-inspected proposal namespace required')
    require(evidence.get('task_id') == old['id']
            and evidence.get('worker_id') == owner['worker_id']
            and evidence.get('run_id') == owner['run_id']
            and type(evidence.get('generation')) is int
            and evidence['generation'] == owner['generation'],
            'Proposal namespace must bind the exact original ideator')
    require(evidence.get('branch') == COORD
            and isinstance(evidence.get('observed_commit'), str)
            and SHA.fullmatch(evidence['observed_commit'])
            and evidence.get('disposition') == DISPOSITION,
            'Immutable deferred-unapproved namespace observation required')
    runs = {owner['run_id']}
    for previous in old.get('attempt_history', []):
        require(isinstance(previous, dict) and isinstance(previous.get('run_id'), str)
                and ID.fullmatch(previous['run_id']),
                'Every earlier ideation run must remain addressable')
        runs.add(previous['run_id'])
    require(evidence.get('run_ids') == sorted(runs),
            'Proposal inventory must include exactly all original run identities')
    artifacts = evidence.get('artifacts')
    require(isinstance(artifacts, list), 'Complete proposal namespace inventory required')
    paths = set()
    for artifact in artifacts:
        require(isinstance(artifact, dict) and isinstance(artifact.get('path'), str),
                'Proposal artifact path required')
        path = artifact['path']; parts = path.split('/')
        require(len(parts) >= 6 and parts[:3] == ['lab', 'factory', 'proposals']
                and parts[4] in runs and not any(p in {'', '.', '..'} for p in parts)
                and '\\' not in path and path not in paths,
                'Proposal artifact must belong to an exact original run namespace')
        require(artifact.get('type') == 'blob'
                and artifact.get('mode') == '100644'
                and isinstance(artifact.get('sha'), str) and SHA.fullmatch(artifact['sha'])
                and type(artifact.get('size')) is int and artifact['size'] >= 0,
                'Immutable regular proposal blob metadata required')
        paths.add(path)
    # A known-empty snapshot is valid, but does not assert that the fenced
    # process has died or prevent later files appearing in the preserved runs.
    # Optional host-verified rejected-submission provenance is retained whole.
    return deepcopy(evidence)


def _defer(state, old, owner, evidence, command, facts, authorization_id):
    from machine import require
    engine = state['_engine']; gate = state['approval_gate']
    deferred = engine.setdefault('deferred_proposals', [])
    require(not any(record.get('task_id') == old['id'] for record in deferred),
            'Original ideation has already been deferred')
    prior_gate = deepcopy(gate)
    history = deepcopy(owner)
    history.update(disposition=CANCELLATION, superseded_at=facts.now,
                   superseded_by=command['id'],
                   superseding_authorization_id=authorization_id,
                   scheduler_liveness='not-asserted')
    old.setdefault('attempt_history', []).append(history)
    old.update(status='cancelled', owner=None, generation=old['generation'] + 1,
               cancellation_reason=CANCELLATION, cancelled_at=facts.now,
               superseded_by=command['id'], superseding_authorization_id=authorization_id,
               deferred_namespace=deepcopy(evidence))
    state['workers'][owner['worker_id']]['current_task'] = None
    gate.update(status='superseded-by-explicit-intake', superseded_by=command['id'],
                superseding_authorization_id=authorization_id, deferred_task_id=old['id'])
    engine['mode'] = 'running'; state['status'] = 'ready'
    deferred.append({'status': 'deferred-unapproved', 'task_id': old['id'],
                     'source_worker_id': owner['worker_id'], 'source_run_id': owner['run_id'],
                     'source_generation': owner['generation'], 'namespace': deepcopy(evidence),
                     'superseded_by': command['id'],
                     'superseding_authorization_id': authorization_id,
                     'deferred_at': facts.now, 'prior_gate': prior_gate})
    return {'status': 'cancelled', 'task_id': old['id'],
            'source_worker_id': owner['worker_id'], 'source_run_id': owner['run_id'],
            'source_generation': owner['generation'], 'generation': old['generation'],
            'superseding_authorization_id': authorization_id,
            'proposal_status': 'deferred-unapproved', 'scheduler_liveness': 'not-asserted'}


def supersede_for_portfolio(state, command, principal, facts):
    """Called only within an otherwise valid, atomic authorize_portfolio apply."""
    from machine import require, ACTIVE
    require(enabled(facts.control), 'Enabled ideation supersession policy required')
    if target(state) is None:
        require(state['_engine']['mode'] != 'ideating'
                and not any(t.get('kind') == 'ideate' and t.get('status') in ACTIVE
                            for t in state['tasks']),
                'Unbound active ideation must be reconciled before portfolio intake')
        return None
    old, owner = _source(state, principal, facts)
    evidence = _namespace(old, owner, facts)
    return _defer(state, old, owner, evidence, command, facts, command['id'])


def _accepted_event(engine, command_id, kind):
    from machine import require, digest
    events = [event for event in engine['journal'] if event.get('id') == command_id]
    require(len(events) == 1 and events[0].get('type') == kind,
            'Exact accepted canonical ' + kind + ' event required')
    event = events[0]; command = event.get('command'); receipt = engine['receipts'].get(command_id)
    require(isinstance(command, dict) and command.get('id') == command_id
            and command.get('type') == kind and isinstance(receipt, dict)
            and receipt.get('id') == command_id and receipt.get('type') == kind
            and receipt.get('status') == 'accepted'
            and type(event.get('revision')) is int
            and receipt.get('revision') == event['revision']
            and receipt.get('worker_id') == event.get('actor')
            and receipt.get('fingerprint') == digest({
                'command': command, 'principal': [event.get('actor'), event.get('role')]}),
            'Canonical authorization/admission receipt must match its event')
    return event


def _superseding_authorization(state, old, owner, authorization_id):
    from machine import require
    engine = state['_engine']
    event = _accepted_event(engine, authorization_id, 'authorize_portfolio')
    require(event.get('role') == 'front_desk' and event.get('authority_ref'),
            'Superseding portfolio must have explicit front-desk authority')
    data = event['command'].get('data') or {}
    decision = (event.get('verified_inputs') or {}).get('user_decision') or {}
    questions = [q.get('question_id') for q in data.get('questions', []) if isinstance(q, dict)]
    require(questions and decision.get('question_ids') == questions
            and decision.get('decision_ref')
            and any(a.get('kind') == 'explicit-portfolio'
                    and a.get('question_ids') == questions
                    and a.get('decision_ref') == decision['decision_ref']
                    and all(a.get(k) == data.get(k)
                            for k in ('program_id', 'packet_ref', 'target_hours'))
                    for a in engine.get('authorizations', [])),
            'Superseding event must match a retained explicit portfolio authorization')
    admissions = []
    for candidate in engine['journal']:
        kind = candidate.get('type'); command = candidate.get('command') or {}
        if candidate.get('role') != 'worker' or candidate.get('actor') != owner['worker_id']:
            continue
        initial = kind == 'ideate' and 'ideate:' + candidate['id'] == old['id']
        resumed = kind == 'resume_ideation' and command.get('task_id') == old['id']
        if not (initial or resumed) or command.get('run_id', command.get('id')) != owner['run_id']:
            continue
        admission = _accepted_event(engine, candidate['id'], kind)
        response = engine['receipts'][candidate['id']].get('response') or {}
        admitted_owner = response.get('owner') or {}
        if (response.get('task_id') == old['id']
            and all(admitted_owner.get(k) == owner[k]
                    for k in ('worker_id', 'run_id', 'generation'))):
            admissions.append(admission)
    require(len(admissions) == 1 and admissions[0]['revision'] < event['revision'],
            'Explicit portfolio authorization must follow the exact current ideation admission')


def recover(state, command, principal, facts):
    """Repair one previously stranded owner using an already accepted portfolio."""
    from machine import require, ID
    old, owner = _source(state, principal, facts)
    data = command['data']; decision = facts.user_decision
    authorization_id = data.get('superseding_authorization_id')
    require(command.get('task_id') == old['id']
            and data.get('source_run_id') == owner['run_id']
            and type(data.get('source_generation')) is int
            and data['source_generation'] == owner['generation'],
            'Recovery must bind the exact original ideation task, run and generation')
    require(isinstance(authorization_id, str) and ID.fullmatch(authorization_id)
            and decision.get('task_id') == old['id']
            and decision.get('superseding_authorization_id') == authorization_id,
            'User recovery decision must bind the task and accepted superseding authorization')
    _superseding_authorization(state, old, owner, authorization_id)
    evidence = _namespace(old, owner, facts)
    return _defer(state, old, owner, evidence, command, facts, authorization_id)
