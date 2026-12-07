"""Resolve an exact scheduler intent from immutable cooperative readback.

No scheduler calls or changes; verification concerns observed configuration,
not causal delivery, notification receipt, or physical process liveness.
"""
from copy import deepcopy
from pathlib import PurePosixPath
from machine import require, digest, dt, SHA

POLICY = 'source-pinned-effects-v1'
KINDS = {'ResumeUserPausedWorkers', 'ResumeGateSuspendedWorkers', 'SuspendRegisteredWorkers'}
PREFIX = 'lab/factory/maintenance/'


def target(state, effect_id):
    engine = state['_engine']
    effects = [e for e in engine['outbox'] if e['id'] == effect_id]
    require(len(effects) == 1 and effects[0]['kind'] in KINDS, 'Exact scheduler effect required')
    effect = effects[0]
    event_id = effect_id.rsplit(':', 1)[0]
    entries = [e for e in engine['journal'] if e['id'] == event_id]
    require(len(entries) == 1 and engine['receipts'].get(event_id, {}).get('status') == 'accepted',
            'Accepted emitting event required')
    event = entries[0]
    context = engine['contexts'].get(event.get('context_hash'))
    require(isinstance(context, dict) and digest(context) == event['context_hash'],
            'Original scheduler target context unavailable')
    original = context['control'].get('workers', {})
    workers = effect['payload'].get('worker_ids')
    if workers is None:
        require(effect['kind'] == 'ResumeUserPausedWorkers' and effect['payload'] == {},
                'Missing scheduler target scope')
        workers = sorted(original)
        scope = 'original-control-workers-legacy-resume'
    else:
        scope = 'explicit-effect-worker-ids'
    require(isinstance(workers, list) and workers
            and all(isinstance(w, str) and isinstance(original.get(w), str) for w in workers)
            and len(workers) == len(set(workers)),
            'Nonempty original registered worker scope required')
    targets = {w: original[w] for w in sorted(workers)}
    require(len(set(targets.values())) == len(targets), 'Ambiguous scheduler targets')
    if 'automation_ids' in effect['payload']:
        require(effect['payload']['automation_ids'] == targets, 'Changed emitting target identities')
    return effect, event, targets, scope


def capture(api, state, command, now):
    data = command.get('data', {})
    require(set(data) == {'version', 'effect_id', 'observation_ref'}
            and type(data.get('version')) is int and data['version'] == 1,
            'Versioned exact effect reconciliation required')
    _, _, targets, _ = target(state, data['effect_id'])
    ref = data.get('observation_ref')
    require(isinstance(ref, dict) and set(ref) == {'branch', 'commit', 'path'}
            and ref.get('branch') == 'main' and isinstance(ref.get('commit'), str)
            and SHA.fullmatch(ref['commit'])
            and isinstance(ref.get('path'), str) and ref['path'].startswith(PREFIX)
            and '..' not in PurePosixPath(ref['path']).parts and '\\' not in ref['path'],
            'Immutable main maintenance observation required')
    comparison = api.request('GET', 'compare/' + ref['commit'] + '...main')
    require(comparison and comparison.get('status') in {'ahead', 'identical'},
            'Scheduler observation is not on trusted main')
    observation, blob = api.json(ref['commit'], ref['path'])
    require(isinstance(blob, str) and SHA.fullmatch(blob), 'Exact observation blob required')
    validate_observation(observation, data['effect_id'], targets, now)
    return {'ref': deepcopy(ref), 'blob_sha': blob, 'content_sha256': digest(observation),
            'observation': deepcopy(observation)}


def validate_observation(observation, effect_id, targets, now):
    require(isinstance(observation, dict)
            and observation.get('schema') == 'lab-scheduler-effect-observation-v1'
            and observation.get('effect_id') == effect_id
            and observation.get('source') == 'automations.peek', 'Scheduler observation identity')
    try:
        age = (dt(now) - dt(observation['observed_at'])).total_seconds()
    except (ValueError, TypeError, KeyError, AttributeError, OverflowError):
        require(False, 'Scheduler observation timestamp')
    require(0 <= age <= 1800, 'Scheduler observation must be fresh')
    rows = observation.get('automations')
    require(isinstance(rows, list) and len(rows) == len(targets)
            and all(isinstance(row, dict) for row in rows), 'Complete exact scheduler target readback required')
    require(all(isinstance(row.get('id'), str) for row in rows)
            and {row['id'] for row in rows} == set(targets.values()), 'Scheduler target IDs differ')
    for row in rows:
        require(type(row.get('is_enabled')) is bool and isinstance(row.get('schedule'), str)
                and row['schedule'] and isinstance(row.get('updated_at'), str), 'Incomplete scheduler configuration')
        try:
            require(dt(row['updated_at']) <= dt(observation['observed_at']), 'Scheduler readback predates configuration')
        except (ValueError, TypeError, AttributeError, OverflowError):
            require(False, 'Malformed scheduler update time')
        prompt_hash = row.get('prompt_sha256')
        require(isinstance(prompt_hash, str) and len(prompt_hash) == 64
                and all(ch in '0123456789abcdef' for ch in prompt_hash), 'Exact saved prompt hash required')


def reconcile(state, command, principal, facts):
    from outbox_reconcile import TERMINAL
    require(principal.role == 'front_desk' and facts.user_decision
            and facts.user_decision.get('effect_reconciliation_hash') == digest(command['data']),
            'Exact front-desk effect authorization required')
    require(facts.control.get('external_effect_policy') == POLICY, 'Effect readback policy is not enabled')
    data = command['data']; effect, event, targets, scope = target(state, data.get('effect_id'))
    require(effect.get('status') not in TERMINAL, 'Effect already resolved')
    observed = (facts.artifact or {}).get('external_effect_observation')
    require(isinstance(observed, dict) and observed.get('ref') == data.get('observation_ref')
            and isinstance(observed.get('observation'), dict)
            and observed.get('content_sha256') == digest(observed['observation']),
            'Host-read exact scheduler observation required')
    snapshot = observed['observation']
    validate_observation(snapshot, effect['id'], targets, facts.now)
    require(dt(snapshot['observed_at']) >= dt(event['recorded_at']), 'Readback predates the intended effect')
    require(all(facts.control.get('workers', {}).get(w) == aid for w, aid in targets.items()),
            'Scheduler registration changed since emitting event')
    wanted = effect['kind'] != 'SuspendRegisteredWorkers'
    require(all(row['is_enabled'] is wanted for row in snapshot['automations']), 'Intended scheduler configuration not observed')
    later = [entry for entry in state['_engine']['journal'] if entry['revision'] > event['revision']]
    require(not any((entry.get('type') == 'pause' if wanted else entry.get('type') == 'resume')
                    for entry in later), 'A later opposite mode transition superseded this effect')
    require((state['_engine']['mode'] == 'running') if wanted else
            state['_engine']['mode'] in {'paused', 'awaiting_approval'}, 'Current mode conflicts with scheduler intent')
    if not wanted and state['_engine']['mode'] == 'awaiting_approval':
        # A lost suspension acknowledgment must not strand the later resume.
        # Bind this to the current exact proposal, not another historical hold.
        gate = state.get('approval_gate') or {}
        proposal = (event.get('verified_inputs') or {}).get('proposal') or {}
        require(event.get('to') == 'awaiting_approval'
                and (proposal.get('ref') or {}).get('commit') == gate.get('proposal_commit')
                and gate.get('status') == 'awaiting_approval',
                'Suspension is not for the exact current proposal gate')
        gate['suspended_worker_ids'] = sorted(set(gate.get('suspended_worker_ids', [])) | set(targets))
    effect['status'] = 'verified'
    effect['resolution_ref'] = 'FRONT_DESK/' + command['id']
    effect['resolution'] = {
        'effect_id': effect['id'], 'status': 'verified', 'kind': 'observed-satisfied',
        'delivery_verification': 'unknown', 'process_liveness': 'unverified',
        'reason': 'Exact registered scheduler configuration observed; causal delivery not asserted',
        'scope': scope, 'automation_ids': targets, 'observed_at': snapshot['observed_at'],
        'evidence': {key: deepcopy(observed[key]) for key in ('ref', 'blob_sha', 'content_sha256')},
        'recorded_at': facts.now, 'reconciliation_command': command['id'],
        'trust': 'cooperative adapter snapshot; scheduler not authenticated independently by GitHub',
    }
    return {'effect_id': effect['id'], 'resolution': deepcopy(effect['resolution'])}
