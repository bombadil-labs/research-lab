"""Read-only, immutable evidence for superseding obsolete proposal preparation.

The caller pins POOL and this namespace to the same coordination commit and
requires that exact head when publishing the resulting state transition.
"""
from copy import deepcopy

from machine import ID, SHA, digest, require
from ideation_supersession import target

COORD = 'research/project-coordination'
PREFIX = 'lab/factory/proposals/'


def safe_path(path, prefix):
    return (isinstance(path, str) and path.startswith(prefix)
            and '\\' not in path
            and not any(p in {'', '.', '..'} for p in path.split('/')))


def in_namespace(path, run_ids):
    return (safe_path(path, PREFIX)
            and len(path.split('/')) >= 6 and path.split('/')[4] in run_ids)


def exact_sha(value):
    return isinstance(value, str) and SHA.fullmatch(value) is not None


def ancestor(api, commit, pinned, message):
    require(exact_sha(commit), message)
    if commit == pinned:
        return
    result = api.request('GET', 'compare/' + commit + '...' + pinned)
    require(result and result.get('status') in {'ahead', 'identical'}, message)


def proposal_submission(api, command, owner, task_id, pinned, artifacts):
    """Retain a verified rejected submission, without copying its lease token."""
    data = command.get('data', {})
    source = data.get('proposal_submission_ref')
    receipt_ref = data.get('proposal_receipt_ref')
    if source is None and receipt_ref is None:
        return None
    require(isinstance(source, dict) and isinstance(receipt_ref, dict),
            'Both original proposal command and receipt references required')
    require(isinstance(source.get('branch'), str) and source['branch']
            and exact_sha(source.get('commit'))
            and safe_path(source.get('path'), 'lab/factory/commands/'),
            'Exact original proposal command reference required')
    require(receipt_ref.get('branch', COORD) == COORD
            and safe_path(receipt_ref.get('path'), 'lab/factory/receipts/'),
            'Canonical proposal receipt reference required')
    ancestor(api, receipt_ref.get('commit'), pinned,
             'Proposal receipt must be on the pinned coordination history')
    original, command_blob = api.json(source['commit'], source['path'])
    receipt, receipt_blob = api.json(receipt_ref['commit'], receipt_ref['path'])
    require(isinstance(original, dict) and original.get('schema') == 'lab-command-v1'
            and original.get('type') == 'propose'
            and isinstance(original.get('id'), str) and ID.fullmatch(original['id'])
            and original.get('task_id') == task_id
            and original.get('run_id') == owner['run_id']
            and original.get('generation') == owner['generation']
            and original.get('lease_token') == owner['token'],
            'Original proposal does not match the superseded admission')
    require(source['path'].split('/')[-1] == original['id'] + '.json'
            and exact_sha(command_blob) and exact_sha(receipt_blob),
            'Original proposal source identity mismatch')
    frozen_source = {k: source[k] for k in ('branch', 'commit', 'path')}
    frozen_source['blob_sha'] = command_blob
    require(isinstance(receipt, dict)
            and receipt.get('schema') == 'lab-command-receipt-v1'
            and receipt.get('id') == original['id']
            and receipt.get('worker_id') == owner['worker_id']
            and receipt.get('status') == 'rejected'
            and receipt.get('command_hash') == digest(original)
            and all((receipt.get('source') or {}).get(k) == v
                    for k, v in frozen_source.items())
            and receipt_ref['path'] == ('lab/factory/receipts/' + owner['worker_id']
                                       + '/' + original['id'] + '.json'),
            'Original rejected proposal receipt/source mismatch')
    artifact = (original.get('data') or {}).get('artifact')
    require(isinstance(artifact, dict) and artifact.get('branch') == COORD,
            'Original proposal artifact must use the coordination branch')
    ancestor(api, artifact.get('commit'), pinned,
             'Original proposal artifact must be on the pinned coordination history')
    namespace_paths = {item['path'] for item in artifacts}
    blobs = []
    for key in ('report_path', 'result_path'):
        path = artifact.get(key)
        require(in_namespace(path, [owner['run_id']]) and path in namespace_paths,
                'Original proposal artifact outside the preserved run namespace')
        content, sha = api.read(artifact['commit'], path)
        require(isinstance(content, str) and content.strip() and exact_sha(sha),
                'Original immutable proposal artifact unavailable')
        blobs.append({'path': path, 'sha': sha})
    return {
        'id': original['id'], 'command_hash': digest(original),
        'command_ref': frozen_source,
        'receipt_ref': {'branch': COORD, 'commit': receipt_ref['commit'],
                        'path': receipt_ref['path'], 'blob_sha': receipt_blob},
        'receipt_status': 'rejected', 'receipt_reason': receipt.get('reason'),
        'recorded_at': receipt.get('recorded_at'),
        'artifact': {k: artifact[k] for k in ('branch', 'commit', 'report_path', 'result_path')},
        'artifact_blobs': blobs,
    }


def snapshot(api, pool, command, pinned):
    """Capture every regular proposal blob for the exact obsolete run identities."""
    require(exact_sha(pinned), 'Exact coordination snapshot required')
    ideator = target(pool)
    require(ideator is not None, 'No preparing ideation admission to supersede')
    owner = ideator.get('owner') or {}
    require(ideator.get('status') == 'running'
            and isinstance(owner.get('run_id'), str) and ID.fullmatch(owner['run_id'])
            and isinstance(owner.get('worker_id'), str) and ID.fullmatch(owner['worker_id'])
            and type(owner.get('generation')) is int and owner['generation'] > 0
            and isinstance(owner.get('token'), str) and owner['token'],
            'Exact running ideation owner required')
    run_ids = {owner['run_id']}
    for old in ideator.get('attempt_history', []):
        require(isinstance(old, dict) and isinstance(old.get('run_id'), str)
                and ID.fullmatch(old['run_id']), 'Invalid prior ideation run identity')
        run_ids.add(old['run_id'])
    tree = api.request('GET', 'git/trees/' + pinned + '?recursive=1')
    require(isinstance(tree, dict) and tree.get('truncated') is False
            and isinstance(tree.get('tree'), list),
            'Complete pinned proposal tree required')
    artifacts, seen = [], set()
    for item in tree['tree']:
        require(isinstance(item, dict) and isinstance(item.get('path'), str),
                'Invalid proposal tree entry')
        path = item['path']
        require(path not in seen, 'Duplicate proposal tree path')
        seen.add(path)
        if path.startswith(PREFIX) and bool(set(path.split('/')[3:]) & run_ids):
            require(safe_path(path, PREFIX), 'Unsafe proposal namespace path')
        parts = path.split('/')
        if path.startswith(PREFIX) and len(parts) == 5 and parts[4] in run_ids:
            require(item.get('type') == 'tree' and item.get('mode') == '040000',
                    'Proposal run namespace root must be a directory')
            continue
        if not in_namespace(path, run_ids):
            continue
        if item.get('type') == 'tree':
            require(item.get('mode') == '040000', 'Invalid proposal directory')
            continue
        require(item.get('type') == 'blob' and item.get('mode') == '100644'
                and exact_sha(item.get('sha'))
                and type(item.get('size')) is int and item['size'] >= 0,
                'Preserved proposal artifact must be a regular immutable blob')
        artifacts.append({k: item[k] for k in ('path', 'sha', 'mode', 'type', 'size')})
    artifacts.sort(key=lambda item: item['path'])
    observed = {
        'task_id': ideator['id'], 'worker_id': owner['worker_id'],
        'run_id': owner['run_id'], 'generation': owner['generation'],
        'branch': COORD, 'observed_commit': pinned, 'run_ids': sorted(run_ids),
        'artifacts': artifacts, 'disposition': 'preserved-deferred-unapproved',
    }
    submission = proposal_submission(api, command, owner, ideator['id'], pinned, artifacts)
    if submission is not None:
        observed['proposal_submission'] = submission
    return deepcopy(observed)
