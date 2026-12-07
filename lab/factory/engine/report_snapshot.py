"""Read-only, source-pinned operational reporting; never an admission receipt.

Call capture immediately before reporting current queue status. The supplied
scheduler_run_id must come from this invocation's runtime binding, never from
the most recent scheduler row or an admitted task's original run_id. None is an
honest unavailable value. The helper verifies its canonical read, not the
caller's runtime identity. Historical evidence requires separate pinned reads.

correlate_cultivation_occurrence separately checks a recorded scheduler
occurrence for the existing one-pass deduplication rule. It never supplies a
physical invocation identity or an admission, even when correlation succeeds.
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
OCCURRENCE_START_WINDOW_SECONDS = 60
OCCURRENCE_OBSERVATION_WINDOW_SECONDS = 600
OCCURRENCE_CLOCK_PRECISION_SECONDS = 1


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


def _public_provenance(task, owner):
    provenance=owner.get('admission_provenance') if isinstance(owner,dict) else None
    if not (isinstance(provenance,dict) and provenance.get('schema')=='lab-admission-provenance-v1'
            and provenance.get('task_id')==task['id']
            and provenance.get('worker_id')==owner.get('worker_id')
            and provenance.get('run_id')==owner.get('run_id')
            and provenance.get('generation')==owner.get('generation')):
        return None
    # Explicit allowlist: no owner credentials or future arbitrary fields may
    # leak through provenance, including from a speculative sibling attempt.
    public={key:_text(provenance.get(key)) for key in
            ('schema','command_id','admitted_at','worker_id','task_id',
             'run_id','automation_id','scheduler_binding')}
    call=provenance.get('invocation')
    public['invocation']=({key:_text(call.get(key)) for key in
                          ('schema','id','started_at','execution_kind')}
                         if isinstance(call,dict) else None)
    return public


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
        from machine import v4_task
        uses_attempts=v4_task(state,task) and 'attempts_v4' in task
        if uses_attempts:
            attempts=task['attempts_v4']
            if (not isinstance(attempts,list) or not all(
                    isinstance(a,dict) and isinstance(a.get('state'),str) for a in attempts)):
                raise ValueError('Invalid attempt index')
            owners=[a for a in attempts if a['state']=='running'] if status=='running' else []
            owner=owners[0] if len(owners)==1 else None
        else:
            owner=task.get('owner')
            owners=[owner] if status=='running' and isinstance(owner,dict) else []
        current.append({
            'task_id': task['id'], 'status': status,
            'kind': _text(task.get('kind')),
            'question_id': _text(task.get('question_id')),
            'phase': _text(task.get('phase')),
            'owner_worker_id': _text(owner.get('worker_id')) if isinstance(owner, dict) else None,
        })
        admissions=[]
        for admitted in owners:
            public={'worker_id':_text(admitted.get('worker_id')),
                    'attempt_id':_text(admitted.get('id')) if uses_attempts else None}
            provenance=_public_provenance(task,admitted)
            if provenance is not None:
                public['admission_provenance']=provenance
            admissions.append(public)
        current[-1]['active_admissions']=admissions
        provenance=_public_provenance(task,owner)
        if provenance is not None:
            current[-1]['admission_provenance']=provenance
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


def assess_schedulers(snapshot, configured_automations, observations, *, observed_at):
    """Join fresh canonical status to timestamped *actual* scheduler readbacks.

    observations maps stable actors to {observed_at, automation}; automation is
    the actual peek record, not a prompt-derived expectation. A matching latest
    result is evidence about that recorded attempt only. This helper neither
    binds it to an outstanding admission nor grants recovery or delivery.
    The caller supplies the exact automation registry read from trusted policy.
    """
    now = _time(observed_at)
    output = {'schema': 'lab-scheduler-audit-v1', 'observed_at': observed_at,
              'canonical_head': None, 'canonical_revision': None,
              'verification': 'unverified', 'schedulers': [], 'issues': [],
              'observation_only': True, 'process_liveness': 'unverified'}
    try:
        current = snapshot['current']
        if (snapshot.get('verification') != 'verified' or not isinstance(current, dict)
                or not SHA.fullmatch(snapshot.get('canonical_head') or '')
                or not 0 <= (now - _time(snapshot['observed_at'])).total_seconds() <= 600):
            raise ValueError('Fresh canonical snapshot required')
        if not isinstance(configured_automations, dict) or not configured_automations or not isinstance(observations, dict):
            raise ValueError('Exact registry and observations required')
        if not all(isinstance(w, str) and w and isinstance(a, str) and a
                   for w, a in configured_automations.items()):
            raise ValueError('Invalid automation registry')
        if len(set(configured_automations.values())) != len(configured_automations):
            raise ValueError('Automation registry is ambiguous')
    except (KeyError, TypeError, ValueError, OverflowError):
        output['issues'].append({'code': 'canonical-or-registry-evidence-unverified'})
        return output
    output.update(verification='verified', canonical_head=snapshot['canonical_head'],
                  canonical_revision=snapshot['revision'])
    for worker, automation_id in sorted(configured_automations.items()):
        row = {'worker_id': worker, 'automation_id': automation_id,
               'verification': 'unverified', 'observed_at': None,
               'current_task': current.get('worker_slots', {}).get(worker),
               'admission_runtime_binding': 'unverified', 'process_liveness': 'unverified'}
        output['schedulers'].append(row)
        record = observations.get(worker)
        try:
            raw = record['automation']
            read_at = record['observed_at']
            if (not isinstance(raw, dict) or raw.get('id') != automation_id
                    or type(raw.get('is_enabled')) is not bool
                    or not 0 <= (now - _time(read_at)).total_seconds() <= 600):
                raise ValueError('Exact fresh scheduler observation required')
        except (KeyError, TypeError, ValueError, OverflowError):
            output['issues'].append({'code': 'scheduler-readback-unverified',
                                     'worker_id': worker})
            continue
        association = correlate_scheduler_result(raw)
        row.update(verification='observed', observed_at=read_at,
                   is_enabled=raw['is_enabled'], result_association=association)
        if row['current_task']:
            task = next((task for task in current.get('current_tasks', [])
                         if task.get('task_id') == row['current_task']), {})
            if 'active_admissions' in task:
                matches=[a for a in task['active_admissions'] if a.get('worker_id')==worker]
                provenance=matches[0].get('admission_provenance') if len(matches)==1 else None
            else:
                # Older report snapshots expose one owner only. Never use
                # that owner's provenance for a different worker's slot.
                provenance=(task.get('admission_provenance')
                            if task.get('owner_worker_id')==worker else None)
            from execution_provenance import correlate as correlate_admission
            binding = correlate_admission(provenance, raw, read_at)
            row['runtime_evidence'] = binding
            if binding['binding'] == 'recorded-result-marker':
                row['admission_runtime_binding'] = binding['binding']
            else:
                output['issues'].append({'code': 'admission-runtime-binding-unavailable',
                                         'worker_id': worker, 'task_id': row['current_task'],
                                         'evidence_dependency': binding.get('reason')})
        # A disabled schedule does not cancel an already admitted worker.
        if current.get('mode') == 'running' and raw['is_enabled'] is False:
            output['issues'].append({'code': 'registered-scheduler-disabled',
                                     'worker_id': worker, 'current_task': row['current_task'],
                                     'next_check': 'inspect-authorized-pause-or-pending-effect'})
        if association['correlation'] in {'different-run', 'predates-last-recorded-attempt'}:
            output['issues'].append({'code': 'previous-result-does-not-describe-latest-attempt',
                                     'worker_id': worker})
        details = raw.get('run_details')
        details = details if isinstance(details, dict) else {}
        result = details.get('latest_result')
        result = result if isinstance(result, dict) else {}
        result_failure = (association['correlation'] == 'matches-last-recorded-attempt'
                          and result.get('is_failure_message') is True)
        # A recorded failed attempt can have no published result. Its status
        # remains evidence about that exact row; an older output is not used.
        try:
            recorded_failure = (association['last_run_status'] == 'failed'
                                and bool(association['last_run_id'])
                                and _time(association['last_run_started_at']) <= _time(read_at))
        except (TypeError, ValueError, OverflowError):
            recorded_failure = False
        if result_failure or recorded_failure:
            output['issues'].append({
                'code': 'scheduler-recorded-failure', 'worker_id': worker,
                'current_task': row['current_task'],
                'admission_runtime_binding': row['admission_runtime_binding'],
                'next_check': 'inspect-exact-admission-and-immutable-checkpoints',
            })
    if any(row['verification'] == 'unverified' for row in output['schedulers']):
        output['verification'] = 'partial'
    return output


def correlate_cultivation_occurrence(automation, *, configured_automation_id,
                                    invocation_at, observed_at, execution_kind,
                                    frozen_occurrence=None):
    """Fallback correlation of a recorded occurrence, not caller authentication.

    Direct runtime binding, when actually supplied, retains its existing
    admission contract and does not need this fallback.
    execution_kind and the first invocation clock are caller-supplied context,
    not inferred from the saved prompt or a peek. Freeze the first successful
    occurrence dict and pass it back with fresh readback on later checks; a
    changed row is not a new allowance. The initial observation window does not
    expire the frozen key. The host still checks actual observation freshness
    and decides admission, including consumed run IDs, pending commands,
    ownership, pauses, cadence, effort and recovery gates.
    """
    output = {
        'schema': 'lab-cultivation-occurrence-correlation-v1',
        'correlation': 'unverified', 'occurrence': None,
        'invocation_at': _text(invocation_at), 'observed_at': _text(observed_at),
        'scheduler_run_id': None, 'scheduler_identity_source': 'unavailable',
        'process_liveness': 'unverified', 'observation_only': True,
    }

    def reject(reason):
        output['reason'] = reason
        return output

    if execution_kind != 'scheduled':
        return reject('scheduled-invocation-context-required')
    if (not isinstance(configured_automation_id, str) or not configured_automation_id.strip()
            or not isinstance(automation, dict)
            or automation.get('id') != configured_automation_id):
        return reject('installed-automation-mismatch')
    if (automation.get('is_enabled') is not True
            or automation.get('schedule_status', 'active') != 'active'):
        return reject('automation-not-enabled')
    details = automation.get('run_details')
    run = details.get('last_run') if isinstance(details, dict) else None
    if (not isinstance(run, dict) or not isinstance(run.get('id'), str) or not run['id'].strip()
            or run.get('recorded_status') != 'in_progress'
            or 'completed_at' not in run or run['completed_at'] is not None):
        return reject('current-nonterminal-record-required')
    try:
        invocation = _time(invocation_at)
        observed = _time(observed_at)
        started = _time(run.get('started_at'))
        _time(run.get('scheduled_for'))
    except (ValueError, TypeError, OverflowError):
        return reject('valid-timestamps-required')
    # The runtime clock may expose whole seconds while scheduler timestamps
    # carry microseconds. Same-second truncation is not a future invocation.
    start_delta = (invocation - started).total_seconds()
    if not -OCCURRENCE_CLOCK_PRECISION_SECONDS < start_delta <= OCCURRENCE_START_WINDOW_SECONDS:
        return reject('start-outside-invocation-window')
    first_observed_at = (frozen_occurrence.get('first_observed_at')
                         if isinstance(frozen_occurrence, dict) else observed_at)
    try:
        first_observed = _time(first_observed_at)
    except (ValueError, TypeError, OverflowError):
        return reject('invalid-frozen-occurrence')
    if (not 0 <= (first_observed - invocation).total_seconds() <= OCCURRENCE_OBSERVATION_WINDOW_SECONDS
            or observed < first_observed):
        return reject('observation-outside-invocation-window')

    if 'latest_result' not in details:
        return reject('result-history-unavailable')
    result = details['latest_result']
    if result is not None:
        if (not isinstance(result, dict) or not isinstance(result.get('run_id'), str)
                or not result['run_id'].strip()):
            return reject('result-history-unavailable')
        try:
            created = _time(result.get('created_at'))
        except (ValueError, TypeError, OverflowError):
            return reject('result-history-unavailable')
        if created >= started:
            # Same-ID output conflicts with a new unfinished attempt; different-ID
            # output since this start may be overlap/delayed delivery. Neither is
            # enough to choose a unique occurrence safely in this fallback.
            return reject('result-conflicts-with-current-occurrence')

    occurrence = {
        'automation_id': configured_automation_id, 'run_id': run['id'],
        'started_at': run['started_at'], 'scheduled_for': run['scheduled_for'],
        'invocation_at': invocation_at, 'first_observed_at': first_observed_at,
    }
    if frozen_occurrence is not None and frozen_occurrence != occurrence:
        return reject('frozen-occurrence-changed')
    output.update(correlation='adapter-correlated-occurrence', occurrence=occurrence)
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
