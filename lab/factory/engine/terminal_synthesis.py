"""Recover a frozen terminal synthesis whose decision was never submitted.

This version admits only an existing-evidence stop. It cannot enqueue work,
renew a question, cancel other obligations, replace an admitted handoff, or
establish scheduler death. The Git timestamp is cooperative provenance, not
cryptographic proof of who produced the work.
"""
from copy import deepcopy
import hashlib

from machine import require, Rejected, SHA, ID, dt, digest

COORD = 'research/project-coordination'
SCHEMA = 'lab-terminal-synthesis-recovery-v1'
ACTIVE = {'ready', 'running', 'blocked', 'needs_recovery'}
RECOVERY_POLICY = 'main:lab/factory/engine/RECOVERY_POLICY.md'


def _time(value):
    try:
        return dt(value)
    except (TypeError, ValueError, AttributeError, OverflowError) as error:
        raise Rejected('Verifiable original synthesis timestamps required') from error


def _data(command):
    data = command.get('data', {})
    require(isinstance(data, dict) and set(data) == {
        'version', 'source_run_id', 'source_generation', 'artifact'},
        'Terminal synthesis recovery requires only its exact original identity and artifact')
    require(type(data['version']) is int and data['version'] == 1,
            'Unsupported terminal synthesis recovery version')
    require(type(data['source_generation']) is int and data['source_generation'] > 0,
            'Original synthesis generation required')
    require(not any(command.get(k) is not None for k in
                    ('lease_token', 'generation', 'run_id', 'attempt_id')),
            'Recovery does not reuse an expired owner command')
    return data


def _task(state, command):
    from machine import task
    data = _data(command)
    source = task(state, command.get('task_id'))
    owner = source.get('owner') or {}
    require(source.get('kind') == 'synthesis' and source.get('status') == 'running'
            and not source.get('result') and not source.get('attempts_v4')
            and not source.get('winning_attempt_id'),
            'Only an unfinished original synthesis can recover a terminal decision')
    require(isinstance(source.get('id'), str) and ID.fullmatch(source['id'])
            and isinstance(owner.get('worker_id'), str) and ID.fullmatch(owner['worker_id'])
            and isinstance(owner.get('run_id'), str) and ID.fullmatch(owner['run_id'])
            and data['source_run_id'] == owner['run_id']
            and data['source_generation'] == owner.get('generation') == source.get('generation'),
            'Stale original synthesis identity')
    return source, owner


def _lineage(state, source):
    """Return the exact completed review -> science evidence required by the task."""
    from standing_questions import independent_review
    tasks = {t['id']: t for t in state['tasks']}
    deps = source.get('depends_on')
    require(isinstance(deps, list) and deps and all(isinstance(x, str) for x in deps)
            and len(deps) == len(set(deps)), 'Original completed review dependencies required')
    lineage = {}
    for rid in deps:
        review = tasks.get(rid, {})
        target = tasks.get(review.get('target_task'), {})
        require(review.get('question_id') == source['question_id']
                and target.get('question_id') == source['question_id']
                and independent_review(target, review, state)
                and review.get('result', {}).get('target_commit') == target.get('result', {}).get('commit')
                and target.get('result', {}).get('review_status') == review.get('result', {}).get('scientific_verdict'),
                'Terminal synthesis needs its exact completed independent review and source')
        for entry in (target, review):
            commit = entry.get('result', {}).get('commit')
            require(isinstance(commit, str) and SHA.fullmatch(commit), 'Completed parent commit required')
            lineage[entry['id']] = {'task_id': entry['id'], 'kind': entry['kind'], 'commit': commit}
    return [lineage[key] for key in sorted(lineage)]


def _original_claim(state, source, owner):
    matches = []
    for event in state['_engine']['journal']:
        cmd = event.get('command', {})
        if (event.get('type') != 'claim' or event.get('actor') != owner['worker_id']
                or cmd.get('task_id') != source['id'] or cmd.get('run_id') != owner['run_id']):
            continue
        receipt = state['_engine']['receipts'].get(event['id'], {})
        recorded = receipt.get('response', {}).get('owner') or {}
        if recorded.get('generation') != owner['generation']:
            continue
        require(receipt.get('status') == 'accepted' and receipt.get('type') == 'claim'
                and receipt.get('worker_id') == owner['worker_id']
                and receipt.get('revision') == event.get('revision')
                and event.get('recorded_at') == owner.get('claimed_at')
                and receipt.get('response', {}).get('task_id') == source['id']
                and all(recorded.get(k) == owner.get(k) for k in
                        ('worker_id', 'run_id', 'generation', 'token', 'claimed_at')),
                'Original synthesis claim receipt mismatch')
        matches.append(event['id'])
    require(len(matches) == 1, 'One exact accepted original synthesis claim required')
    return matches[0]


def _inventory(api, commit, prefix):
    listing = api.request('GET', 'git/trees/' + commit + '?recursive=1')
    require(isinstance(listing, dict) and listing.get('truncated') is False
            and isinstance(listing.get('tree'), list), 'Complete immutable synthesis tree required')
    files, seen, root = [], set(), False
    for item in listing['tree']:
        require(isinstance(item, dict) and isinstance(item.get('path'), str), 'Invalid synthesis tree entry')
        path = item['path']
        if path == prefix.rstrip('/'):
            require(not root and item.get('type') == 'tree' and item.get('mode') == '040000',
                    'Original synthesis namespace must be one directory')
            root = True
        elif path.startswith(prefix):
            require(path not in seen and path[len(prefix):] in {'REPORT.md', 'RESULT.json', 'METHODS.json'}
                    and item.get('type') == 'blob' and item.get('mode') == '100644'
                    and isinstance(item.get('sha'), str) and SHA.fullmatch(item['sha'])
                    and type(item.get('size')) is int and 0 < item['size'] < 2_000_000,
                    'Terminal synthesis namespace must contain only its regular final artifacts')
            seen.add(path)
            files.append({key: item[key] for key in ('path', 'sha', 'size', 'mode', 'type')})
    require(root and prefix + 'REPORT.md' in seen and prefix + 'RESULT.json' in seen,
            'Original terminal synthesis files missing')
    return sorted(files, key=lambda item: item['path'])


def capture(api, state, command, pinned):
    """Read unchanged original bytes at the same head used for POOL and its CAS."""
    from runner import verified_artifact, verified_planner_artifact
    source, owner = _task(state, command)
    data = command['data']
    ref = data['artifact']
    require(isinstance(pinned, str) and SHA.fullmatch(pinned), 'Pinned synthesis state required')
    prefix = 'lab/factory/decisions/' + source['id'] + '/' + owner['run_id'] + '/'
    require(isinstance(ref, dict) and set(ref) <= {'branch', 'commit', 'report_path', 'result_path', 'methods_path'}
            and ref.get('branch') == COORD and isinstance(ref.get('commit'), str) and SHA.fullmatch(ref['commit'])
            and ref.get('report_path') == prefix + 'REPORT.md'
            and ref.get('result_path') == prefix + 'RESULT.json'
            and (ref.get('methods_path') is None or ref['methods_path'] == prefix + 'METHODS.json'),
            'Exact original terminal synthesis artifact required')
    comparison = api.request('GET', 'compare/' + ref['commit'] + '...' + pinned)
    require(isinstance(comparison, dict) and comparison.get('status') in {'ahead', 'identical'},
            'Original synthesis artifact is not an ancestor of the observed state')
    commit = api.request('GET', 'git/commits/' + ref['commit'])
    require(isinstance(commit, dict) and commit.get('sha') == ref['commit']
            and isinstance(commit.get('author'), dict) and isinstance(commit.get('committer'), dict),
            'Original synthesis commit metadata required')
    for who in ('author', 'committer'):
        require(all(isinstance(commit[who].get(k), str) and commit[who][k]
                    for k in ('name', 'email', 'date')), 'Original synthesis commit attribution incomplete')
        _time(commit[who]['date'])
    require(_time(owner['claimed_at']) <= _time(commit['committer']['date']) <= _time(owner['lease_expires_at']),
            'Terminal synthesis was not committed during its original admission')
    original = _inventory(api, ref['commit'], prefix)
    current = _inventory(api, pinned, prefix)
    require(original == current, 'Original terminal synthesis bytes changed at the current state')
    require({x['path'] for x in original} == {ref[k] for k in ('report_path', 'result_path', 'methods_path') if ref.get(k)},
            'Artifact reference must include every original terminal sidecar')
    for item in original:
        text, blob = api.read(ref['commit'], item['path'])
        require(isinstance(text, str), 'Original terminal synthesis blob unavailable')
        raw = text.encode('utf-8')
        require(blob == item['sha'] and len(raw) == item['size']
                and hashlib.sha1(('blob ' + str(len(raw))).encode() + b'\0' + raw).hexdigest() == blob,
                'Original terminal synthesis blob mismatch')
    verified = verified_planner_artifact(api, ref, source, verified_artifact(api, ref, source, state))
    result, _ = api.json(ref['commit'], ref['result_path'])
    decision = result.get('decision')
    require(isinstance(decision, dict) and decision.get('action') == 'stop'
            and decision.get('scope') == source['question_id']
            and type(decision.get('new_science_tasks')) is int and decision['new_science_tasks'] == 0
            and result.get('no_continuation') is True and result.get('new_research_agenda') is False
            and result.get('experiments_performed') is False and result.get('new_derivations_performed') is False,
            'Only a frozen existing-evidence terminal stop is recoverable')
    lineage = _lineage(state, source)
    ids, commits = result.get('parent_task_ids'), result.get('parent_result_commits')
    require(isinstance(ids, list) and isinstance(commits, list)
            and len(ids) == len(commits) == len(lineage)
            and all(isinstance(x, str) for x in ids + commits)
            and len(set(ids)) == len(ids)
            and dict(zip(ids, commits)) == {x['task_id']: x['commit'] for x in lineage},
            'Frozen synthesis parent identities and commits must match pairwise')
    verified['terminal_synthesis_recovery'] = {
        'schema': SCHEMA, 'observed_commit': pinned, 'version': 1,
        'task_id': source['id'], 'worker_id': owner['worker_id'],
        'run_id': owner['run_id'], 'generation': owner['generation'],
        'source_claim_id': _original_claim(state, source, owner),
        'source_commit': {key: deepcopy(commit[key]) for key in ('sha', 'author', 'committer')},
        'artifacts': original, 'lineage': lineage, 'decision': deepcopy(decision),
        'no_continuation': True, 'existing_evidence_only': True,
    }
    return verified


def recover(state, command, principal, facts):
    """Publish the already-written stop and complete its original owner atomically."""
    from machine import admitted_question, question, planner_finalization
    from handoffs import _artifact, finish_handoff
    source, owner = _task(state, command)
    data = command['data']
    original_resident = (principal.role == 'worker'
                        and principal.worker in {'W1', 'W2', 'W3'}
                        and principal.worker in facts.control.get('workers', {})
                        and principal.worker == owner['worker_id'])
    require(state['_engine'].get('attempt_mode') == 'v4' and state['_engine'].get('mode') == 'running'
            and facts.control.get('enabled') is True
            and ((principal.worker, principal.role) in {('HEALTH', 'health'), ('FRONT_DESK', 'front_desk')}
                 or original_resident),
            'Terminal synthesis recovery requires active operational authority')
    require((state.get('approval_gate') or {}).get('status') not in {'paused', 'awaiting_approval', 'ideating'},
            'Manual or approval hold blocks terminal synthesis recovery')
    if principal.role == 'front_desk':
        approved = facts.user_decision or {}
        require(approved.get('task_id') == source['id']
                and approved.get('source_run_id') == owner['run_id']
                and approved.get('source_generation') == owner['generation']
                and approved.get('recovery_command_hash') == digest(data),
                'Front-desk recovery decision must bind the exact original terminal artifact')
    else:
        standing = facts.control.get('operational_recovery') or {}
        require(standing.get('enabled') is True and standing.get('policy') == RECOVERY_POLICY,
                'Standing operational recovery is not enabled')
    require(_time(owner['lease_expires_at']) <= _time(facts.now)
            and (_time(facts.now) - _time(owner['heartbeat_at'])).total_seconds() >= 10800,
            'Original synthesis must be expired and silent for three hours')
    admitted_question(state, source['question_id'], facts)
    require(state['workers'].get(owner['worker_id'], {}).get('current_task') == source['id'],
            'Original synthesis worker slot mismatch')
    require(not any(x['id'] != source['id'] and x.get('question_id') == source['question_id']
                    and x.get('status') in ACTIVE for x in state['tasks']),
            'Other unfinished question work prevents recovery of an old terminal stop')
    require(not any(source['id'] in x.get('depends_on', []) for x in state['tasks']),
            'Existing synthesis descendants require handoff assessment')
    q = question(state, source['question_id'])
    require(not any(_time(d.get('at')) >= _time(owner['claimed_at']) for d in q.get('decisions', [])),
            'A newer question decision prevents recovery of the frozen stop')
    for event in state['_engine']['journal']:
        original = event.get('command', {})
        generation = original.get('generation', original.get('data', {}).get('source_generation'))
        require(not (original.get('task_id') == source['id'] and generation == owner['generation']
                     and event.get('type') in {'enqueue', 'decision', 'complete', 'fail',
                                                'recover_handoff', 'recover_terminal_synthesis'}),
                'Accepted original handoff or result requires its existing reconciliation path')
    _, artifact = _artifact(source, command, facts)
    evidence = artifact.get('terminal_synthesis_recovery') or {}
    require(evidence.get('schema') == SCHEMA and type(evidence.get('version')) is int and evidence['version'] == 1
            and evidence.get('task_id') == source['id'] and evidence.get('worker_id') == owner['worker_id']
            and evidence.get('run_id') == owner['run_id'] and evidence.get('generation') == owner['generation']
            and evidence.get('source_claim_id') == _original_claim(state, source, owner)
            and evidence.get('lineage') == _lineage(state, source)
            and isinstance(evidence.get('observed_commit'), str) and SHA.fullmatch(evidence['observed_commit'])
            and evidence.get('no_continuation') is True and artifact.get('no_continuation') is True
            and evidence.get('existing_evidence_only') is True
            and evidence.get('decision', {}).get('action') == 'stop'
            and evidence.get('decision', {}).get('scope') == source['question_id'],
            'Host-verified unchanged original terminal synthesis required')
    # This trusted operation is intrinsically atomic. It must retain the same
    # legacy-publication exclusion as an ordinary split-planner finalization.
    planner_finalization(state, source, {'finalize': True}, handoff=True)
    audit = {'version': 1, 'source_run_id': owner['run_id'], 'source_generation': owner['generation'],
             'source_claim_id': evidence['source_claim_id'], 'source_artifact': deepcopy(artifact['ref']),
             'source_commit': deepcopy(evidence['source_commit']),
             'observed_commit': evidence['observed_commit'], 'artifacts': deepcopy(evidence['artifacts']),
             'recovered_by': principal.worker, 'recovered_at': facts.now,
             'scheduler_liveness': 'not asserted; original canonical admission finalized'}
    q['status'] = 'stopped'
    q.setdefault('decisions', []).append({'action': 'stop', 'artifact': deepcopy(artifact['ref']),
                                         'at': facts.now, 'recovered_from': evidence['source_claim_id']})
    response = finish_handoff(state, source, command, principal, facts)
    source['attempt_history'][-1]['disposition'] = 'terminal-synthesis-recovered'
    source['terminal_synthesis_recovery'] = audit
    response.update(recovered=True, action='stop', recovery=deepcopy(audit))
    return response
