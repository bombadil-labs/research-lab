"""Read-only, source-pinned operational reporting; never an admission receipt.

Call capture immediately before reporting current queue status. The supplied
scheduler_run_id must come from this invocation's runtime binding, never from
the most recent scheduler row or an admitted task's original run_id. None is an
honest unavailable value. The helper verifies its canonical read, not the
caller's runtime identity. Historical evidence requires separate pinned reads.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timezone
import json
import os
import re

COORD = 'research/project-coordination'
SHA = re.compile(r'^[0-9a-f]{40}$')
ACTIVE = {'ready', 'running', 'blocked', 'needs_recovery'}
TERMINAL = {'completed', 'cancelled', 'failed'}


def _time(value):
    if not isinstance(value, str):
        raise ValueError('Timestamp must be a string')
    parsed = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if parsed.tzinfo is None:
        raise ValueError('Timestamp must include a timezone')
    return parsed.astimezone(timezone.utc)


def _now():
    return datetime.now(timezone.utc).isoformat().replace('+00:00', 'Z')


def _text(value):
    return value if isinstance(value, str) else None


def _summary(state):
    if not isinstance(state, dict) or state.get('schema') != 'research-worker-pool-v2':
        raise ValueError('Unsupported queue snapshot')
    if type(state.get('revision')) is not int or state['revision'] < 0:
        raise ValueError('Invalid canonical revision')
    _time(state.get('updated_at'))
    tasks, workers, engine = state.get('tasks'), state.get('workers'), state.get('_engine')
    if not isinstance(tasks, list) or not isinstance(workers, dict) or not isinstance(engine, dict):
        raise ValueError('Incomplete canonical snapshot')
    if not isinstance(engine.get('mode'), str):
        raise ValueError('Missing canonical mode')
    if state.get('_storage', {}).get('schema', 'lab-pool-storage-v1') != 'lab-pool-storage-v1':
        raise ValueError('Unsupported storage manifest')
    seen, counts, current = set(), Counter(), []
    for task in tasks:
        if (not isinstance(task, dict) or not isinstance(task.get('id'), str)
                or not task['id'] or task['id'] in seen
                or task.get('status') not in ACTIVE | TERMINAL):
            raise ValueError('Invalid task index')
        seen.add(task['id'])
        status = task['status']
        counts[status] += 1
        if status not in ACTIVE:
            continue
        # The storage codec keeps full active obligations. Never use old
        # attempts, journal entries or a terminal task's recovery history to
        # decide whether it is blocked now.
        if '_archive' in task:
            raise ValueError('Active task unexpectedly archived')
        owner = task.get('owner')
        current.append({
            'task_id': task['id'], 'status': status,
            'kind': _text(task.get('kind')),
            'question_id': _text(task.get('question_id')),
            'phase': _text(task.get('phase')),
            'owner_worker_id': _text(owner.get('worker_id')) if isinstance(owner, dict) else None,
        })
    slots = {}
    for worker, record in workers.items():
        if not isinstance(record, dict) or 'current_task' not in record:
            raise ValueError('Incomplete worker slot')
        task_id = record['current_task']
        if task_id is not None and not isinstance(task_id, str):
            raise ValueError('Invalid worker slot')
        slots[worker] = task_id
    return {
        'mode': engine['mode'],
        'task_counts': {status: counts[status] for status in sorted(ACTIVE | TERMINAL)},
        'current_tasks': current,
        'needs_recovery_task_ids': [t['task_id'] for t in current if t['status'] == 'needs_recovery'],
        'blocked_task_ids': [t['task_id'] for t in current if t['status'] == 'blocked'],
        'worker_slots': slots,
    }


def _historical_metadata(snapshot):
    """Carry an earlier successful observation's metadata, never its claims."""
    if not isinstance(snapshot, dict) or snapshot.get('verification') != 'verified':
        return None
    if not SHA.fullmatch(_text(snapshot.get('canonical_head')) or ''):
        return None
    if type(snapshot.get('revision')) is not int or snapshot['revision'] < 0:
        return None
    try:
        _time(snapshot.get('observed_at'))
        _time(snapshot.get('state_updated_at'))
    except (ValueError, TypeError, OverflowError):
        return None
    return {'verification': 'historical', **{
        key: snapshot[key] for key in
        ('canonical_head', 'revision', 'observed_at', 'state_updated_at')
    }}


def capture(api, *, actor, invocation_at, execution_kind, scheduler_run_id=None,
            main_commit=None, last_verified=None, clock=_now):
    """Resolve a fresh head and read its exact POOL via runner.API-compatible I/O.

    The manifest has all current task statuses and active obligations. This
    bounded report does not hydrate archives, authenticate historical results,
    validate every reducer invariant, or establish physical process liveness.
    The source head is resolved between observation_started_at and observed_at;
    the branch may advance while it is read. Re-run after further work before
    reporting.
    """
    if not isinstance(actor, str) or not actor.strip():
        raise ValueError('Actor must identify the actual caller')
    _time(invocation_at)
    if execution_kind not in {'scheduled', 'manual', 'visitor'}:
        raise ValueError('Unknown execution kind')
    if scheduler_run_id is not None and (not isinstance(scheduler_run_id, str) or not scheduler_run_id):
        raise ValueError('Invalid scheduler run ID')
    if main_commit is not None and not SHA.fullmatch(main_commit):
        raise ValueError('Invalid policy commit')
    started = clock()
    _time(started)
    output = {
        'schema': 'lab-worker-report-snapshot-v1',
        'actor': actor, 'invocation_at': invocation_at, 'execution_kind': execution_kind,
        'scheduler_run_id': scheduler_run_id,
        'scheduler_identity_source': ('caller-runtime-binding' if scheduler_run_id
                                      else 'not-applicable' if execution_kind == 'manual'
                                      else 'unavailable'),
        'main_commit': main_commit,
        'observation_started_at': started, 'observed_at': None,
        'canonical_branch': COORD, 'canonical_head': None,
        'revision': None, 'state_updated_at': None,
        'verification': 'unverified', 'current': None,
        'observation_only': True, 'process_liveness': 'unverified',
    }
    stage = 'resolve_head'
    try:
        head = api.head(COORD)
        if not isinstance(head, str) or not SHA.fullmatch(head):
            raise ValueError('Invalid canonical head')
        stage = 'read_pool'
        state, blob_sha, pinned = api.raw_pool(head)
        if pinned != head or not isinstance(blob_sha, str) or not SHA.fullmatch(blob_sha):
            raise ValueError('Canonical read pin mismatch')
        stage = 'validate_pool'
        summary = _summary(state)
        finished = clock()
        if _time(finished) < _time(started):
            raise ValueError('Observation clock moved backwards')
        output.update(verification='verified', observed_at=finished,
                      canonical_head=head, revision=state['revision'],
                      state_updated_at=state['updated_at'], current=summary)
    except Exception:
        # Exception strings may contain credentials, URLs or source payloads.
        # No read failure may silently promote a previous snapshot to current.
        output['observed_at'] = clock()
        output['failure'] = {'code': 'current-state-unverified', 'stage': stage}
        historical = _historical_metadata(last_verified)
        if historical is not None:
            output['last_verified'] = historical
    return output


def correlate_scheduler_result(automation):
    """Compare recorded output with the latest recorded attempt, not this caller.

    Retries can reuse a run ID. Matching IDs alone cannot make an older output
    the new attempt's result. This comparison does not attest process liveness
    or bind either recorded attempt to the currently executing assistant.
    """
    details = automation.get('run_details') if isinstance(automation, dict) else None
    details = details if isinstance(details, dict) else {}
    run, result = details.get('last_run'), details.get('latest_result')
    run = run if isinstance(run, dict) else {}
    result = result if isinstance(result, dict) else {}
    output = {
        'last_run_id': _text(run.get('id')),
        'last_run_status': _text(run.get('recorded_status')),
        'last_run_started_at': _text(run.get('started_at')),
        'result_run_id': _text(result.get('run_id')),
        'result_created_at': _text(result.get('created_at')),
        'correlation': 'unverified', 'process_liveness': 'unverified',
    }
    if 'latest_result' in details and details['latest_result'] is None:
        output['correlation'] = 'no-result'
    elif output['last_run_id'] and output['result_run_id']:
        if output['last_run_id'] != output['result_run_id']:
            output['correlation'] = 'different-run'
        else:
            try:
                started = _time(output['last_run_started_at'])
                created = _time(output['result_created_at'])
                output['correlation'] = ('matches-last-recorded-attempt' if created >= started
                                         else 'predates-last-recorded-attempt')
            except (ValueError, TypeError, OverflowError):
                pass
    return output


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--actor', required=True, help='Actual caller identity; this grants no role or admission')
    parser.add_argument('--invocation-at', required=True, help='Actual invocation timestamp with timezone')
    parser.add_argument('--execution-kind', required=True, choices=('scheduled', 'manual', 'visitor'))
    parser.add_argument('--scheduler-run-id', help='Actual runtime-bound ID; omit when unavailable')
    parser.add_argument('--main-commit', help='Exact policy commit read earlier in this invocation')
    args = parser.parse_args()
    token = os.environ.get('GITHUB_TOKEN') or os.environ.get('GH_TOKEN')
    if not token:
        parser.error('GITHUB_TOKEN or GH_TOKEN is required for the live canonical read')
    from runner import API
    snapshot = capture(API(token), **vars(args))
    print(json.dumps(snapshot, indent=2, sort_keys=True))
    return 0 if snapshot['verification'] == 'verified' else 1


if __name__ == '__main__':
    raise SystemExit(main())
