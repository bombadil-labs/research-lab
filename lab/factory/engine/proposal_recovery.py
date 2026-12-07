"""Recover one original frozen proposal without renewing or replacing its owner.

Version 1 is FRONT_DESK-only and preserves the admitted parallel proposal
policy. Git commit timestamps are cooperative provenance, not proof of physical
scheduler liveness or authorship. Ordinary expired propose remains invalid.
"""
from copy import deepcopy
import hashlib
from pathlib import PurePosixPath

from machine import require, Rejected, ID, SHA, dt, digest, PARALLEL_PROPOSALS

COORD = 'research/project-coordination'
SCHEMA = 'lab-proposal-recovery-v1'


def _time(value):
    try:
        return dt(value)
    except (TypeError, ValueError, AttributeError, OverflowError) as error:
        raise Rejected('Verifiable original proposal timestamps required') from error


def _data(command):
    data = command.get('data', {})
    require(isinstance(data, dict) and set(data) == {
        'version', 'source_run_id', 'source_generation', 'artifact'},
        'Proposal recovery requires only its exact original identity and artifact')
    require(type(data['version']) is int and data['version'] == 1,
            'Unsupported proposal recovery version')
    require(type(data['source_generation']) is int and data['source_generation'] > 0,
            'Original ideation generation required')
    require(not any(command.get(k) is not None for k in
                    ('lease_token', 'generation', 'run_id', 'attempt_id')),
            'Recovery does not reuse an expired owner command')
    return data


def _task(state, command):
    from machine import task
    data = _data(command)
    source = task(state, command.get('task_id'))
    owner = source.get('owner') or {}
    require(source.get('kind') == 'ideate' and source.get('status') == 'running'
            and source.get('proposal_preparation') == PARALLEL_PROPOSALS
            and not source.get('result') and not source.get('attempt_history')
            and not source.get('attempts_v4') and not source.get('winning_attempt_id'),
            'Only an unfinished original parallel ideator can recover its frozen slate')
    require(isinstance(source.get('id'), str) and ID.fullmatch(source['id'])
            and isinstance(owner.get('worker_id'), str) and ID.fullmatch(owner['worker_id'])
            and isinstance(owner.get('run_id'), str) and ID.fullmatch(owner['run_id'])
            and data['source_run_id'] == owner['run_id']
            and data['source_generation'] == owner.get('generation') == source.get('generation')
            and source.get('attempt') == 1,
            'Stale original ideation identity')
    gate = state.get('approval_gate') or {}
    require(gate.get('status') == 'preparing_proposal' and gate.get('scope') == 'new-research'
            and gate.get('task_id') == source['id'] and not gate.get('proposal_commit')
            and sum(t.get('kind') == 'ideate' and t.get('status') in
                    {'ready', 'running', 'blocked', 'needs_recovery'} for t in state['tasks']) == 1,
            'The original singleton proposal preparation gate must remain active')
    require(state['workers'].get(owner['worker_id'], {}).get('current_task') == source['id'],
            'Original ideation worker slot mismatch')
    return source, owner


def _original_ideate(state, source, owner):
    matches = []
    for event in state['_engine']['journal']:
        command = event.get('command', {})
        if (event.get('type') != 'ideate' or event.get('actor') != owner['worker_id']
                or source['id'] != 'ideate:' + str(event.get('id'))
                or command.get('run_id', command.get('id')) != owner['run_id']):
            continue
        receipt = state['_engine']['receipts'].get(event['id'], {})
        admitted = receipt.get('response', {}).get('owner') or {}
        require(event.get('role') == 'worker' and command.get('type') == 'ideate'
                and command.get('id') == event['id']
                and event.get('payload_hash') == digest(command)
                and receipt.get('fingerprint') == digest({
                    'command': command, 'principal': [owner['worker_id'], 'worker']})
                and receipt.get('status') == 'accepted' and receipt.get('type') == 'ideate'
                and receipt.get('id') == event['id'] and receipt.get('worker_id') == owner['worker_id']
                and receipt.get('revision') == event.get('revision')
                and receipt.get('recorded_at') == event.get('recorded_at') == owner.get('claimed_at')
                and receipt.get('response', {}).get('task_id') == source['id']
                and all(admitted.get(k) == owner.get(k) for k in
                        ('worker_id', 'run_id', 'generation', 'token', 'claimed_at')),
                'Original ideation admission receipt mismatch')
        matches.append(event['id'])
    require(len(matches) == 1, 'One exact accepted original ideation admission required')
    return matches[0]


def _ref(source, owner, command):
    ref = command['data']['artifact']
    require(isinstance(ref, dict) and set(ref) == {
                'branch', 'commit', 'report_path', 'result_path'}
            and ref['branch'] == COORD and isinstance(ref['commit'], str) and SHA.fullmatch(ref['commit'])
            and isinstance(ref['report_path'], str) and isinstance(ref['result_path'], str),
            'Exact original proposal artifact required')
    parts = PurePosixPath(ref['report_path']).parts
    require(len(parts) == 6 and parts[:3] == ('lab', 'factory', 'proposals')
            and ID.fullmatch(parts[3]) and parts[4] == owner['run_id']
            and parts[5] == 'PROPOSALS.md',
            'Proposal must remain in its original run namespace')
    prefix = '/'.join(parts[:-1]) + '/'
    require(ref['report_path'] == prefix + 'PROPOSALS.md'
            and ref['result_path'] == prefix + 'PROPOSALS.json',
            'Exact original proposal filenames required')
    return ref, prefix


def _inventory(api, commit, prefix, run_id):
    listing = api.request('GET', 'git/trees/' + commit + '?recursive=1')
    require(isinstance(listing, dict) and listing.get('truncated') is False
            and isinstance(listing.get('tree'), list), 'Complete immutable proposal tree required')
    files, seen, root = [], set(), False
    for item in listing['tree']:
        require(isinstance(item, dict) and isinstance(item.get('path'), str),
                'Invalid proposal tree entry')
        path = item['path']
        if path.startswith('lab/factory/proposals/') and run_id in PurePosixPath(path).parts[3:]:
            require(path == prefix.rstrip('/') or path.startswith(prefix),
                    'Another original-run proposal namespace requires assessment')
        if path == prefix.rstrip('/'):
            require(not root and item.get('type') == 'tree' and item.get('mode') == '040000',
                    'Original proposal namespace must be one directory')
            root = True
        elif path.startswith(prefix):
            require(path not in seen and path[len(prefix):] in {'PROPOSALS.md', 'PROPOSALS.json'}
                    and item.get('type') == 'blob' and item.get('mode') == '100644'
                    and isinstance(item.get('sha'), str) and SHA.fullmatch(item['sha'])
                    and type(item.get('size')) is int and 0 < item['size'] < 2_000_000,
                    'Proposal namespace must contain only its two regular final files')
            seen.add(path)
            files.append({key: item[key] for key in ('path', 'sha', 'size', 'mode', 'type')})
    require(root and seen == {prefix + 'PROPOSALS.md', prefix + 'PROPOSALS.json'},
            'Both original proposal files are required')
    return sorted(files, key=lambda item: item['path'])


def capture(api, state, command, pinned):
    """Verify original frozen files at the same coordination head as state/CAS."""
    from runner import verified_proposal
    source, owner = _task(state, command)
    ref, prefix = _ref(source, owner, command)
    require(isinstance(pinned, str) and SHA.fullmatch(pinned), 'Pinned proposal state required')
    original_id = _original_ideate(state, source, owner)
    comparison = api.request('GET', 'compare/' + ref['commit'] + '...' + pinned)
    require(isinstance(comparison, dict) and comparison.get('status') in {'ahead', 'identical'},
            'Original proposal artifact is not an ancestor of the observed state')
    commit = api.request('GET', 'git/commits/' + ref['commit'])
    require(isinstance(commit, dict) and commit.get('sha') == ref['commit']
            and isinstance(commit.get('author'), dict) and isinstance(commit.get('committer'), dict),
            'Original proposal commit metadata required')
    for who in ('author', 'committer'):
        require(all(isinstance(commit[who].get(k), str) and commit[who][k]
                    for k in ('name', 'email', 'date')), 'Original proposal commit attribution incomplete')
        _time(commit[who]['date'])
    require(_time(owner['claimed_at']) <= _time(commit['committer']['date']) <= _time(owner['lease_expires_at']),
            'Proposal was not committed during its original admission')
    original = _inventory(api, ref['commit'], prefix, owner['run_id'])
    current = _inventory(api, pinned, prefix, owner['run_id'])
    require(original == current, 'Original proposal bytes changed at the current state')
    for item in original:
        text, blob = api.read(ref['commit'], item['path'])
        require(isinstance(text, str), 'Original proposal blob unavailable')
        raw = text.encode('utf-8')
        require(blob == item['sha'] and len(raw) == item['size']
                and hashlib.sha1(('blob ' + str(len(raw))).encode() + b'\0' + raw).hexdigest() == blob,
                'Original proposal blob mismatch')
    proposal = verified_proposal(api, ref, source, state)
    proposal['proposal_recovery'] = {
        'schema': SCHEMA, 'version': 1, 'observed_commit': pinned,
        'task_id': source['id'], 'worker_id': owner['worker_id'],
        'run_id': owner['run_id'], 'generation': owner['generation'],
        'attempt': source['attempt'], 'source_ideate_id': original_id,
        'source_commit': {key: deepcopy(commit[key]) for key in ('sha', 'author', 'committer')},
        'artifacts': original,
    }
    return proposal


def recover_source(state, command, principal, facts):
    """Validate authority and return the unchanged original owner for finalization."""
    source, owner = _task(state, command)
    data = command['data']
    require((principal.worker, principal.role) == ('FRONT_DESK', 'front_desk')
            and principal.authority_ref and state['_engine'].get('attempt_mode') == 'v4'
            and state['_engine'].get('mode') == 'running'
            and facts.control.get('enabled') is True,
            'Proposal recovery requires active exact front-desk authority')
    approved = facts.user_decision or {}
    require(approved.get('decision_ref') and approved.get('task_id') == source['id']
            and approved.get('source_run_id') == owner['run_id']
            and approved.get('source_generation') == owner['generation']
            and approved.get('recovery_command_hash') == digest(data),
            'Front-desk recovery decision must bind the exact original proposal')
    require(_time(owner['lease_expires_at']) <= _time(facts.now)
            and (_time(facts.now) - _time(owner['heartbeat_at'])).total_seconds() >= 10800,
            'Original ideator must be expired and silent for three hours')
    for event in state['_engine']['journal']:
        original = event.get('command', {})
        require(not (original.get('task_id') == source['id']
                     and event.get('type') in {'propose', 'recover_proposal', 'fence_empty_ideation',
                                              'resume_ideation', 'supersede_ideation'}),
                'An accepted original proposal or replacement requires its existing reconciliation path')
    ref, prefix = _ref(source, owner, command)
    proposal = facts.proposal or {}
    evidence = proposal.get('proposal_recovery') or {}
    commit = evidence.get('source_commit') or {}
    artifacts = evidence.get('artifacts') or []
    require(proposal.get('ref') == ref and evidence.get('schema') == SCHEMA
            and type(evidence.get('version')) is int and evidence['version'] == 1
            and evidence.get('task_id') == source['id'] and evidence.get('worker_id') == owner['worker_id']
            and evidence.get('run_id') == owner['run_id'] and evidence.get('generation') == owner['generation']
            and evidence.get('attempt') == source['attempt']
            and evidence.get('source_ideate_id') == _original_ideate(state, source, owner)
            and isinstance(evidence.get('observed_commit'), str) and SHA.fullmatch(evidence['observed_commit'])
            and commit.get('sha') == ref['commit']
            and isinstance(artifacts, list) and len(artifacts) == 2
            and all(isinstance(item, dict) and isinstance(item.get('path'), str) and item.get('type') == 'blob'
                    and item.get('mode') == '100644' and isinstance(item.get('sha'), str)
                    and SHA.fullmatch(item['sha']) and type(item.get('size')) is int
                    and 0 < item['size'] < 2_000_000 for item in artifacts)
            and {item['path'] for item in artifacts} == {prefix + 'PROPOSALS.md', prefix + 'PROPOSALS.json'},
            'Host-verified unchanged original proposal required')
    require(_time(owner['claimed_at']) <= _time((commit.get('committer') or {}).get('date'))
            <= _time(owner['lease_expires_at']), 'Original proposal commit window mismatch')
    audit = {
        'version': 1, 'source_run_id': owner['run_id'], 'source_generation': owner['generation'],
        'source_ideate_id': evidence['source_ideate_id'], 'source_artifact': deepcopy(ref),
        'source_commit': deepcopy(commit), 'observed_commit': evidence['observed_commit'],
        'artifacts': deepcopy(artifacts), 'recovered_by': principal.worker, 'recovered_at': facts.now,
        'scheduler_liveness': 'not asserted; original canonical proposal finalized',
    }
    return source, audit

