"""Durable admission provenance and conservative scheduler-result correlation.

A caller-generated invocation UUID identifies a cooperative invocation, not a
physical scheduler process. Only an exact marker in that invocation's recorded
scheduler result can correlate the two. Neither form authorizes recovery.
"""
from copy import deepcopy
from datetime import timedelta
import re
from uuid import UUID

POLICY = 'admission-provenance-v1'
ADMISSIONS = {'claim', 'speculate', 'ideate', 'resume_ideation'}
MARKER = re.compile(r'^LAB_INVOCATION: ([0-9a-f-]{36})$', re.MULTILINE)


def invocation(command, now):
    from machine import require, dt
    value = command.get('invocation')
    if value is None:
        return None
    require(isinstance(value, dict) and set(value) ==
            {'schema', 'id', 'started_at', 'execution_kind'} and
            value.get('schema') == 'lab-invocation-v1', 'Invalid invocation provenance')
    try:
        identifier = UUID(value['id'], version=4)
        started = dt(value['started_at'])
        age = dt(now) - started
    except (ValueError, TypeError, AttributeError, KeyError, OverflowError):
        require(False, 'Invalid invocation identity or clock')
    require(str(identifier) == value['id'] and identifier.version == 4,
            'Invocation must use its own UUID, never an admission or scheduler ID')
    require(isinstance(value['execution_kind'], str)
            and value['execution_kind'] in {'scheduled', 'manual', 'visitor'}
            and timedelta(0) <= age <= timedelta(days=1), 'Invalid invocation kind or age')
    return deepcopy(value)


def attach(old, state, command, principal, facts, response):
    """Record only newly admitted owners, gated in host facts for exact replay."""
    from machine import require, SHA, live_owners
    if (facts.command_ref.get('admission_provenance_policy') != POLICY
            or command.get('type') not in ADMISSIONS):
        return
    source = facts.command_ref
    require(all(isinstance(source.get(k), str) and source[k] for k in
                ('branch', 'commit', 'path', 'blob_sha'))
            and SHA.fullmatch(source['commit']) and SHA.fullmatch(source['blob_sha']),
            'Admission needs its exact command source')
    call = invocation(command, facts.now)
    if call:
        for event in old['_engine']['journal']:
            previous = event.get('command', {}).get('invocation')
            if isinstance(previous, dict) and previous.get('id') == call['id']:
                require(previous == call and event['actor'] == principal.worker,
                        'Invocation identity was reused with different provenance')
    previous = {(t['id'], o.get('worker_id'), o.get('run_id'), o.get('generation'))
                for t, o in live_owners(old)}
    for task, owner in live_owners(state):
        key = (task['id'], owner.get('worker_id'), owner.get('run_id'), owner.get('generation'))
        if key in previous or owner.get('worker_id') != principal.worker:
            continue
        automation = facts.control.get('workers', {}).get(principal.worker)
        if facts.control.get('standing_reviewers',{}).get('enabled') is True:
            automation = facts.control['standing_reviewers'].get('reviewers',{}).get(principal.worker,{}).get('automation_id',automation)
        if principal.worker == 'CURATOR':
            automation = facts.control.get('cultivation', {}).get('automation_id')
        elif principal.worker == 'HEALTH':
            automation = facts.control.get('reconciler', {}).get('automation_id')
        record = {
            'schema': 'lab-admission-provenance-v1', 'command_id': command['id'],
            'command_ref': {k: source[k] for k in ('branch', 'commit', 'path', 'blob_sha')},
            'admitted_at': facts.now, 'worker_id': principal.worker,
            'task_id': task['id'], 'run_id': owner.get('run_id'),
            'generation': owner.get('generation'), 'automation_id': automation,
            'invocation': call, 'scheduler_run_id': None,
            'scheduler_binding': 'unavailable', 'process_liveness': 'unverified',
        }
        owner['admission_provenance'] = deepcopy(record)
        current = task.get('owner')
        if (isinstance(current, dict) and current.get('worker_id') == owner.get('worker_id')
                and current.get('run_id') == owner.get('run_id')
                and current.get('generation') == owner.get('generation')):
            current['admission_provenance'] = deepcopy(record)
        if response.get('task_id') == task['id']:
            response['admission_provenance'] = deepcopy(record)
            if isinstance(response.get('owner'), dict):
                response['owner']['admission_provenance'] = deepcopy(record)


def correlate(provenance, automation, observed_at):
    """Read-only binding to a recorded result, never guessed from latest rows.

    A terminal scheduler result can still follow an accepted completion or a
    failed adapter. Preserve its status separately from canonical completion.
    Missing marker support is an explicit dependency, not proof of a dead run.
    """
    from machine import dt
    from report_snapshot import correlate_scheduler_result
    out = {'binding': 'unavailable', 'scheduler_run_id': None,
           'process_liveness': 'unverified', 'observation_only': True}
    try:
        if not isinstance(provenance, dict) or provenance.get('schema') != 'lab-admission-provenance-v1':
            return {**out, 'reason': 'admission-provenance-unavailable'}
        call = provenance.get('invocation')
        if not isinstance(call, dict) or call.get('execution_kind') != 'scheduled':
            return {**out, 'reason': 'scheduled-invocation-marker-unavailable'}
        if (not isinstance(automation, dict) or not provenance.get('automation_id')
                or automation.get('id') != provenance['automation_id']):
            return {**out, 'reason': 'registered-automation-mismatch'}
        summary = correlate_scheduler_result(automation)
        if summary['correlation'] != 'matches-last-recorded-attempt':
            return {**out, 'reason': 'scheduler-result-not-current-attempt'}
        details = automation['run_details']; run = details['last_run']; result = details['latest_result']
        if result.get('content_truncated') is not False:
            return {**out, 'reason': 'scheduler-result-incomplete'}
        markers = MARKER.findall(result.get('content_text', ''))
        if markers != [call['id']]:
            return {**out, 'reason': 'exact-invocation-marker-missing-or-ambiguous'}
        if not (dt(run['started_at']) <= dt(call['started_at']) <= dt(provenance['admitted_at'])
                <= dt(result['created_at']) <= dt(observed_at)):
            return {**out, 'reason': 'invocation-timestamps-inconsistent'}
        status = run.get('recorded_status')
        if status not in {'completed', 'failed', 'no_update'} or not (
                dt(result['created_at']) <= dt(run['completed_at']) <= dt(observed_at)):
            return {**out, 'reason': 'recorded-attempt-not-terminal'}
        return {**out, 'binding': 'recorded-result-marker', 'scheduler_run_id': run['id'],
                'recorded_status': status, 'started_at': run['started_at'],
                'completed_at': run['completed_at'], 'result_created_at': result['created_at'],
                'invocation_id': call['id'], 'trust': 'cooperative scheduler result correlation'}
    except (KeyError, ValueError, TypeError, AttributeError, OverflowError):
        return {**out, 'reason': 'runtime-evidence-malformed'}
