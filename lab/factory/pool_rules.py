"""Pure queue transition checks. Git expected-SHA update/readback is STILL required.
No credentials, API calls, scheduler, or automatic lease theft are implemented.
"""
from copy import deepcopy
from datetime import datetime, timedelta, timezone

class Rejected(ValueError):
    pass

def stamp(value):
    return datetime.fromisoformat(value.replace('Z', '+00:00'))

def iso(value):
    return value.astimezone(timezone.utc).isoformat().replace('+00:00', 'Z')

def task_at(board, task_id):
    found = [t for t in board['tasks'] if t['id'] == task_id]
    if len(found) != 1:
        raise Rejected('Missing or duplicate task id')
    return found[0]

def begin(board, revision):
    if board['revision'] != revision:
        raise Rejected('Stale queue revision; re-read, never overwrite')
    return deepcopy(board)

def bump(board, worker, now):
    board['revision'] += 1
    board['last_writer'] = worker
    board['updated_at'] = iso(now)
    return board

def claim(board, revision, task_id, worker, run_id, token, now,
          max_running=3, max_research=2, lease_minutes=90):
    out = begin(board, revision)
    task = task_at(out, task_id)
    if worker not in out['workers']:
        raise Rejected('Unknown worker')
    if not run_id or not token or task['status'] != 'ready':
        raise Rejected('Task not ready or claim identity missing')
    active = [t for t in out['tasks'] if t['status'] == 'running']
    # Expired running tasks still occupy capacity: reconciliation, not theft.
    if len(active) >= max_running:
        raise Rejected('Pool at capacity')
    if any((t.get('owner') or {}).get('worker_id') == worker for t in active):
        raise Rejected('Worker already owns unfinished work')
    if task['kind'] in ('research', 'discovery') and sum(
            t['kind'] in ('research', 'discovery') for t in active) >= max_research:
        raise Rejected('Research capacity reserved for review/synthesis')
    resources = set(task.get('resource_keys', []))
    if any(resources.intersection(t.get('resource_keys', [])) for t in active):
        raise Rejected('Shared resource already leased')
    for dep in task.get('depends_on', []):
        if task_at(out, dep)['status'] != 'completed':
            raise Rejected('Dependency is not completed')
    if task['kind'] == 'review':
        target = task_at(out, task['target_task'])
        authors = set(target.get('authored_by', [])) | set(task.get('target_authors', []))
        if worker in authors:
            raise Rejected('Self-review forbidden')
        if (target.get('result') or {}).get('commit') != task.get('target_commit'):
            raise Rejected('Review points to a different artifact')
    task['attempt'] = task.get('attempt', 0) + 1
    task['generation'] = task.get('generation', 0) + 1
    task['status'] = 'running'
    task['owner'] = {'worker_id': worker, 'run_id': run_id, 'token': token,
                     'generation': task['generation'], 'claimed_at': iso(now),
                     'heartbeat_at': iso(now),
                     'lease_expires_at': iso(now + timedelta(minutes=lease_minutes))}
    out['workers'][worker]['current_task'] = task_id
    return bump(out, worker, now)

def owned(board, task_id, worker, token, generation, now):
    task = task_at(board, task_id)
    owner = task.get('owner') or {}
    if task['status'] != 'running' or owner.get('worker_id') != worker or \
       owner.get('token') != token or owner.get('generation') != generation:
        raise Rejected('Lost lease/fence; do not publish canonical completion')
    if stamp(owner['lease_expires_at']) <= now:
        raise Rejected('Lease expired; requires reconciled resumption')
    return task

def heartbeat(board, revision, task_id, worker, token, generation, now):
    out = begin(board, revision)
    task = owned(out, task_id, worker, token, generation, now)
    task['owner']['heartbeat_at'] = iso(now)
    task['owner']['lease_expires_at'] = iso(now + timedelta(minutes=90))
    return bump(out, worker, now)

def finish(board, revision, task_id, worker, token, generation, now, artifact):
    out = begin(board, revision)
    task = owned(out, task_id, worker, token, generation, now)
    commit = artifact.get('commit', '')
    if len(commit) != 40 or any(c not in '0123456789abcdef' for c in commit):
        raise Rejected('Actual immutable artifact commit required')
    if not artifact.get('report_path'):
        raise Rejected('Missing report')
    task['result'] = deepcopy(artifact)
    task['authored_by'] = sorted(set(task.get('authored_by', [])) | {worker})
    task['completed_at'] = iso(now)
    task['status'] = 'completed'
    task.setdefault('attempt_history', []).append(deepcopy(task['owner']))
    task['owner'] = None
    out['workers'][worker]['current_task'] = None
    if task['kind'] in ('research', 'discovery'):
        task['result']['review_status'] = 'pending'
        key = 'review:' + commit
        if not any(t.get('dedupe_key') == key for t in out['tasks']):
            out['tasks'].append({
                'id': task_id + '-R-' + commit[:8], 'kind': 'review',
                'question_id': task['question_id'], 'status': 'ready',
                'priority': 20, 'depends_on': [task_id], 'dedupe_key': key,
                'target_task': task_id, 'target_commit': commit,
                'target_authors': task['authored_by'],
                'resource_keys': ['review:' + task_id],
                'attempt': 0, 'generation': 0, 'owner': None,
                'authored_by': []})
    return bump(out, worker, now)
