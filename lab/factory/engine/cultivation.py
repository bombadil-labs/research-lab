"""Bounded graph upkeep, separate from experimental science.

Pure admission decisions. Immutable source/scheduler observations are supplied by
the host; scheduler observations remain cooperative adapter attestations, never
claims that GitHub authenticated an external scheduler or isolated credentials.
"""
from copy import deepcopy
from datetime import timedelta
from machine import require, digest, dt, iso, ID, ACTIVE, task, question
from repository_identity import same_ref, identity_ref
import methods

WORKER = 'CURATOR'
PROJECT = 'graph-validation'
CONFIG_PATH = 'lab/factory/engine/CULTIVATION.json'
SCHEMA = 'lab-cultivation-pass-v1'
MODES = {'audit', 'prospect'}
INVENTORY_POLICY_VERSION = 2
DISPATCH_POLICY = 'backlog-first-v1'
ALLOWED = {'inspect', 'cultivation_open', 'claim', 'heartbeat', 'complete', 'fail',
           'cultivation_schedule_prepare', 'cultivation_schedule_ack',
           'cultivation_schedule_ack_matching', 'cultivation_cancel_intent',
           'cultivation_recover', 'cultivation_fence_empty',
           'cultivation_arm_recovery', 'cultivation_recovery_backoff'}
NON_NOOP = {'busy', 'gate-blocked', 'capacity-blocked', 'self-review-ineligible',
           'source-unavailable', 'rate-limited', 'interrupted', 'partial-scan',
           'budget-exhausted', 'pending-command', 'pending-review',
           'liveness-unknown', 'waiting-for-research'}


def identity_gate(state, command, principal):
    if principal.role == 'maintenance':
        require(principal.worker == WORKER and state['_engine'].get('cultivation'),
                'Maintenance identity is not installed')
        require(command.get('type') in ALLOWED, 'Maintenance cannot execute science or control the lab')
        if command.get('type') in {'claim', 'heartbeat', 'complete', 'fail'}:
            require(task(state, command.get('task_id')).get('kind') == 'maintenance',
                    'Maintenance may only execute nonexperimental upkeep')
    elif command.get('type') == 'claim':
        require(task(state, command.get('task_id')).get('kind') != 'maintenance',
                'Maintenance uses its registered identity')


def new_task(tid, kind, **fields):
    return {'id': tid, 'kind': kind, 'question_id': PROJECT, 'status': 'ready',
            'dedupe_key': tid, 'depends_on': [], 'resource_keys': [],
            'attempt': 0, 'generation': 0, 'owner': None, 'authored_by': [], **fields}


def install(state, command, principal, facts):
    require(principal.role == 'front_desk' and principal.authority_ref and facts.user_decision,
            'Explicit front-desk installation required')
    require(facts.control.get('enabled') is True, 'Disabled lab must remain untouched')
    m = state['_engine']; data = command['data']; verified = facts.cultivation or {}
    require(not m.get('cultivation'), 'Cultivation is already installed')
    require(WORKER not in state['workers'], 'Maintenance identity already exists')
    require(m['mode'] in {'running', 'ideating', 'awaiting_approval'}, 'Cannot override a user pause')
    config = verified.get('config')
    require(config and verified.get('config_ref') == data.get('config_ref'), 'Verified installation configuration required')
    require(config.get('worker_id') == WORKER and config.get('project_id') == PROJECT
            and config.get('experiments_allowed') is False, 'Wrong maintenance identity/scope')
    require(config.get('automation_id') == facts.user_decision.get('automation_id'), 'Exact registered automation required')
    require(PROJECT not in {q['id'] for q in state['questions']}, 'Standing project already exists')
    require(sum(q.get('status') not in {'fallow','hold','retired','stopped','cancelled','paused','completed','complete'}
                for q in state['questions']) < facts.control['budgets']['max_active_questions'], 'Active question capacity')
    # Explicit new user intake may supersede the obsolete ideation obligation.
    # Preserve its owner, generation and original run artifacts. This revokes
    # admission rights and says nothing about physical scheduler death.
    if m['mode'] == 'ideating':
        gate = state.get('approval_gate') or {}
        require(gate.get('task_id') == data.get('supersede_ideation_task'), 'Bind the exact live ideation gate')
        old = task(state, gate['task_id'])
        require(old['kind'] == 'ideate' and old['status'] == 'running', 'Exact running ideator required')
        require(verified.get('ideation_namespace') is not None, 'Original proposal namespace must be inspected')
        owner = deepcopy(old.get('owner'))
        old.setdefault('attempt_history', []).append(owner)
        old.update(status='cancelled', owner=None, generation=old['generation'] + 1,
                   cancellation_reason='superseded-by-explicit-user-cultivation-intake',
                   cancelled_at=facts.now, deferred_namespace=verified['ideation_namespace'])
        if owner and state['workers'][owner['worker_id']].get('current_task') == old['id']:
            state['workers'][owner['worker_id']]['current_task'] = None
        gate.update(status='superseded-by-explicit-intake', superseded_by=command['id'])
    elif m['mode'] == 'awaiting_approval':
        (state.get('approval_gate') or {}).update(status='superseded-by-explicit-intake', superseded_by=command['id'])
    m['mode'] = 'running'; state['status'] = 'ready'
    state['workers'][WORKER] = {'current_task': None, 'role': 'maintenance', 'automation_id': config['automation_id']}
    state['questions'].append({'id': PROJECT, 'status': 'ready', 'round': 1, 'research_units_consumed': 0,
                              'domain': config['scope'], 'standing_project': True,
                              'authorization_ref': deepcopy(verified['config_ref'])})
    m['authorizations'].append({'kind': 'explicit-cultivation-installation', 'question_ids': [PROJECT],
                               'decision_ref': facts.user_decision['decision_ref'], 'config_ref': verified['config_ref']})
    m['cultivation'] = {'schema': 'lab-cultivation-state-v1', 'config': deepcopy(config),
                       'config_ref': deepcopy(verified['config_ref']), 'installed_at': facts.now,
                       'next_mode': 'audit', 'dispositions': {}, 'requests': {}, 'passes': [],
                       'semantic_epoch': None, 'evidence_epoch': None, 'epoch_units': 0,
                       'epoch_candidates': 0, 'noop_runs': [], 'effect_generation': 0,
                       'scheduler': {'state': 'registered', 'last_observation': verified.get('scheduler')},
                       'pending_effect': None}
    return {'project_id': PROJECT, 'worker_id': WORKER, 'automation_id': config['automation_id'],
            'superseded_ideation_task': data.get('supersede_ideation_task'), 'experiments_allowed': False}


def inspection_fingerprint(entry, catalog, state, config):
    """Invalidate an inspection only for evidence explicitly linked to its revision.

    Immutable source/component refs, their accepted uses/assessments and exact
    validation/review lineage are dependencies. Shared tags, a new unrelated
    result, catalog bookkeeping and maintenance's own completion are not.
    """
    by_ref = {methods.method_key(e['definition_ref']): e for e in catalog['methods']}
    dependencies = {}; pending = [entry['definition_ref']]
    while pending:
        ref = pending.pop(); key = methods.method_key(ref)
        if key in dependencies: continue
        source = by_ref.get(key)
        dependencies[key] = {'ref': identity_ref(ref), 'resolved': source is not None}
        if source is None: continue
        method = source['method']
        dependencies[key].update(method=method, review_state=source['review_state'])
        if method.get('revision_of'): pending.append(method['revision_of'])
        pending.extend(step['method_ref'] for step in method.get('composition', {}).get('steps', []))

    records = []
    for collection, field in (('uses', 'use'), ('assessments', 'assessment')):
        records.extend(r for r in catalog.get(collection, [])
                       if methods.method_key(r[field]['method_ref']) in dependencies)
    records.sort(key=digest)
    source_commits = {ref['commit'] for dependency in dependencies.values()
                      for ref in dependency.get('method', {}).get('evidence', [])}
    related = {r.get('origin', {}).get('task_id') for r in records}
    related.discard(None)
    candidates = [t for t in state['tasks'] if t['kind'] in {'research', 'discovery', 'review', 'synthesis'}]
    for t in candidates:
        targets = list(t.get('target_methods', [])) + t.get('graph_validation_request', {}).get('targets', [])
        if (any(methods.method_key(ref) in dependencies for ref in targets)
                or t.get('result', {}).get('commit') in source_commits):
            related.add(t['id'])
    # An exact source result's later review/continuation can change the evidence
    # without changing that result's immutable bytes. Follow declared lineage,
    # not merely question membership or a similar method name.
    while True:
        next_related = related | {t['id'] for t in candidates
            if ({t.get('target_task')} | set(t.get('depends_on', []))
                | set(t.get('parent_task_ids', []))) & related}
        if next_related == related: break
        related = next_related
    results = sorted((t['id'], t.get('result', {}).get('commit')) for t in candidates
                     if t['id'] in related and t['status'] == 'completed')
    return digest({'policy': INVENTORY_POLICY_VERSION, 'configured_policy': config['policy_version'],
                   'definitions': dependencies, 'records': records, 'results': results})


def _same_inspection_basis(prior, row, view):
    if not prior: return False
    if view.get('inventory_policy_version', 1) >= INVENTORY_POLICY_VERSION:
        fingerprint = row.get('inspection_fingerprint')
        # Legacy records have no dependency snapshot. Reinspect them once,
        # behind never-inspected entries, rather than guessing a historical one.
        return fingerprint is not None and prior.get('inspection_fingerprint') == fingerprint
    return prior.get('evidence_epoch') == view['evidence_epoch']


def disposed_for(prior, row, view):
    """New admissions use dependency fingerprints; old recorded facts replay as before."""
    return bool(prior and prior.get('status') == 'disposed'
                and _same_inspection_basis(prior, row, view))


def deferred_for(prior, row, view):
    """An unchanged waiting item is a scheduled retry, not productive fast work."""
    return bool(prior and prior.get('status') in {'blocked', 'waiting-for-research', 'pending-review'}
                and _same_inspection_basis(prior, row, view))


def dispatch_enabled(state, control):
    """Explicitly opt this installed identity into productive-backlog dispatch."""
    policy = control.get('cultivation_dispatch')
    config = state.get('_engine', {}).get('cultivation', {}).get('config', {})
    return (isinstance(policy, dict) and type(policy.get('version')) is int
            and policy['version'] == 1 and policy.get('enabled') is True
            and policy.get('mode') == 'backlog-first' and policy.get('worker_id') == WORKER
            and isinstance(config.get('automation_id'), str) and bool(config['automation_id'])
            and policy.get('automation_id') == config['automation_id']
            and isinstance(policy.get('decision_ref'), str) and bool(policy['decision_ref'].strip()))


def eligible_items(view, dispositions=None):
    """Productive inventory excludes unchanged disposed and deferred fingerprints."""
    dispositions = dispositions or {}
    return [row for row in view['items'] if row.get('status') == 'eligible'
            and not disposed_for(dispositions.get(row['id']), row, view)
            and not deferred_for(dispositions.get(row['id']), row, view)]


def _normal_gate(c):
    gate = c.get('next_pass_gate') or {}
    passes = c.get('passes') or []
    return (gate.get('policy') == DISPATCH_POLICY and gate.get('kind') == 'normal'
            and isinstance(gate.get('not_before'), str)
            and gate['not_before'] == c.get('next_pass_not_before')
            and type(gate.get('effect_generation')) is int
            and gate['effect_generation'] == c.get('scheduler', {}).get('generation')
            and bool(passes) and gate.get('task_id') == passes[-1]['task_id'])


def normal_cadence_due(c, now, observation=None):
    """Honor an absolute deadline, with bounded actual-run phase allowance.

    A legacy or recovery-backoff deadline has no early allowance. Optional
    phase facts are derived by the host from the exact immutable readback.
    """
    deadline = c.get('next_pass_not_before')
    if not deadline:
        return True
    try:
        current = dt(now); due = dt(deadline)
        if current >= due:
            return True
        if not _normal_gate(c) or not isinstance(observation, dict):
            return False
        run_id = observation.get('own_run_id')
        if not (isinstance(run_id, str) and run_id
                and observation.get('own_run_phase_id') == run_id):
            return False
        scheduled = dt(observation['own_run_scheduled_at'])
        observed_at = dt(observation['observed_at'])
        return (0 <= (current - observed_at).total_seconds() <= 600
                and scheduled >= due and 0 <= (scheduled - current).total_seconds() <= 300)
    except (ValueError, TypeError, AttributeError, KeyError, OverflowError):
        return False


def _dispatch_scheduler_ready(c, observation):
    scheduler = c.get('scheduler', {}); prior = scheduler.get('last_observation')
    return (scheduler.get('state') in {'registered', 'enabled'}
            and not scheduler.get('reconciliation_required') and prior
            and prior.get('enabled') is True and observation.get('enabled') is True
            and observation.get('automation_id') == c['config']['automation_id']
            and scheduler_fingerprint(prior) == scheduler_fingerprint(observation))


def _align_normal_gate(c, effect, observation, now):
    """Align only a new normal gate to a fresh post-delivery provider tick."""
    if not (_normal_gate(c) and effect.get('enabled') is True
            and effect['generation'] == c['next_pass_gate']['effect_generation']):
        return
    try:
        next_run = dt(observation['next_run_at'])
        observed_at = dt(observation['observed_at']); current = dt(now)
        after = dt(effect.get('prepared_at') or effect['created_at'])
        if not (0 <= (current - observed_at).total_seconds() <= 600
                and observed_at >= after and next_run > current):
            return
    except (ValueError, TypeError, AttributeError, KeyError, OverflowError):
        return
    c['next_pass_not_before'] = iso(next_run)
    c['next_pass_gate'].update(not_before=iso(next_run), phase_observed_at=observation['observed_at'],
                              phase_source=deepcopy(observation.get('artifact_ref')))


def snapshot(catalog, state, config):
    """Finite revision inventory. Degree counts explicit transports, never tags."""
    evidence = sorted((t['id'], t.get('result', {}).get('commit')) for t in state['tasks']
                      if t['status'] == 'completed' and t['kind'] in {'research', 'discovery', 'review'}
                      and not t.get('target_methods'))
    epoch = digest({'catalog': catalog['content_sha256'], 'evidence': evidence,
                    'policy': config['policy_version'], 'inventory_policy_version': INVENTORY_POLICY_VERSION})
    effort_epoch = digest({'evidence': evidence, 'seed_revision': config['seed_epoch']})
    rows = []; existing = state['_engine'].get('cultivation', {})
    dispositions = existing.get('dispositions', {})
    # A maintenance task's targets are its own inventory, not review debt.
    # Completion snapshots are read before that maintenance task is marked done.
    pending_refs = [r for t in state['tasks'] if t['status'] in ACTIVE and t['kind'] == 'review'
                    for r in t.get('target_methods', [])]
    for entry in catalog['methods']:
        ref = entry['definition_ref']; method = entry['method']; rev = entry['revision_id']
        fingerprint = inspection_fingerprint(entry, catalog, state, config)
        for mode in ('audit', 'prospect'):
            item_id = mode + ':' + rev
            prior = dispositions.get(item_id)
            if disposed_for(prior, {'inspection_fingerprint': fingerprint},
                            {'inventory_policy_version': INVENTORY_POLICY_VERSION}):
                continue
            if mode == 'audit' and entry['review_state'] != 'unassessed-extraction' and entry['review_state'] != 'conflicting-assessments':
                continue
            pending = any(same_ref(ref, p) for p in pending_refs)
            used = sum(same_ref(ref, x['use']['method_ref']) for x in catalog.get('uses', []))
            rows.append({'id': item_id, 'mode': mode, 'method_ref': ref, 'scope': method['scope'],
                         'review_state': entry['review_state'], 'contributors': entry['origin']['contributors'],
                         'evidence': method['evidence'], 'priority': 10 * used + len(method.get('transports', [])),
                         'inspection_fingerprint': fingerprint, 'previously_inspected': prior is not None,
                         'status': 'pending-review' if pending else 'eligible',
                         'falsifier': 'Contrary existing evidence or an unstated guard invalidates the stated scope.',
                         'stop': 'No trials. New evidence needed -> bounded Graph Validation request.'})
    rows.sort(key=lambda r: (r['previously_inspected'], -r['priority'], r['id']))
    obligations = [t['id'] for t in state['tasks'] if t['status'] in ACTIVE and t['kind'] != 'maintenance']
    return {'inventory_policy_version': INVENTORY_POLICY_VERSION,
            'epoch': epoch, 'evidence_epoch': effort_epoch, 'catalog_digest': catalog['content_sha256'],
            'items': rows, 'research_obligations': obligations,
            'unresolved_references': len(catalog.get('unresolved_references', []))}


def open_pass(state, command, principal, facts):
    require(principal.role == 'maintenance' and state['_engine']['mode'] == 'running', 'Maintenance requires running mode')
    c = state['_engine']['cultivation']; view = (facts.cultivation or {}).get('snapshot')
    require(view, 'Host-derived inventory required')
    observation = (facts.cultivation or {}).get('scheduler')
    run_id = command['data'].get('scheduler_run_id')
    require(isinstance(run_id,str) and run_id and observation and observation.get('own_run_id') == run_id
            and observation.get('enabled') is True, 'Fresh enabled scheduler run identity required')
    require(not any(t.get('scheduler_run_id') == run_id for t in state['tasks']), 'One maintenance unit per recorded scheduler run')
    require(not any(t['kind'] == 'maintenance' and t['status'] in ACTIVE for t in state['tasks']),
            'Unfinished maintenance: inspect original artifacts before repeating')
    require(not c.get('pending_effect'), 'Reconcile the prior scheduler intent before a new pass')
    require(not c.get('recovery_blocker'), 'Repeated interrupted maintenance requires decomposition')
    require(not any(t.get('recovery_wake', {}).get('phase') not in {None, 'restored'}
                    for t in state['tasks'] if t.get('kind') == 'maintenance'),
            'Reconcile the original recovery schedule before opening another pass')
    dispatch = dispatch_enabled(state, facts.control)
    if dispatch:
        require(_dispatch_scheduler_ready(c, observation),
                'Reconcile the exact enabled scheduler before backlog dispatch')
        due = normal_cadence_due(c, facts.now, observation)
        backlog = bool(eligible_items(view, c['dispositions']))
        require(due or (_normal_gate(c) and backlog),
                'Normal maintenance cadence is not due; this wake grants no new unit')
    else:
        require(not c.get('next_pass_not_before') or dt(facts.now) >= dt(c['next_pass_not_before']),
                'Normal maintenance cadence is not due; this wake grants no new unit')
    if view['evidence_epoch'] != c.get('evidence_epoch'):
        c.update(evidence_epoch=view['evidence_epoch'], epoch_units=0, epoch_candidates=0, low_yield_expansions=0)
    require(c['epoch_units'] < c['config']['max_units_per_evidence_epoch'], 'Maintenance effort exhausted; report blocker')
    if c.get('semantic_epoch') != view['epoch']:
        c['noop_runs'] = []
    c['semantic_epoch'] = view['epoch']
    inventory = [i for i in view['items'] if i['status'] == 'eligible']
    if dispatch:
        # Productive rows take priority. If only unchanged waiting work remains,
        # a normally due pass can still retry it at the established slow cadence.
        inventory = eligible_items(view, c['dispositions']) or [i for i in inventory
            if not disposed_for(c['dispositions'].get(i['id']), i, view)]
    mode = c['next_mode']; eligible = [i for i in inventory if i['mode'] == mode]
    if not eligible and view.get('inventory_policy_version', 1) >= INVENTORY_POLICY_VERSION:
        other = 'prospect' if mode == 'audit' else 'audit'
        alternatives = [i for i in inventory if i['mode'] == other]
        if alternatives: mode, eligible = other, alternatives
    batch = eligible[:c['config']['batch_size']]
    tid = 'maint:' + command['id']
    require(ID.fullmatch(tid), 'Maintenance task ID too long')
    state['tasks'].append(new_task(tid, 'maintenance', priority=40, resource_keys=['cultivation'],
        nonexperimental=True, mode=mode, inventory=deepcopy(batch),
        scheduler_run_id=run_id,
        target_methods=[i['method_ref'] for i in batch], snapshot=deepcopy(view),
        task='Inspect the exact bounded inventory using existing evidence only. No experimental or new-derivation validation.',
        success='Immutable REPORT, RESULT, METHODS and CULTIVATION dispositions; all uncertainty and contrary evidence retained.',
        stop='Missing evidence, new experiment, incomplete scan or permission issue is not a no-op.'))
    c['inventory'] = deepcopy(view)
    if dispatch:
        # This new admission consumes the previous success's fast-path authority.
        # Keep its absolute deadline if the new pass fails without recovery wakes;
        # only a new accepted completion may create another normal gate.
        c.pop('next_pass_gate', None)
    if recovery_policy(state, facts):
        _arm_recovery(state, task(state, tid), facts)
    return {'task_id': tid, 'mode': mode, 'items': batch, 'epoch': view['epoch']}


def recovery_policy(state, facts):
    policy = facts.control.get('cultivation_recovery_wakes', {})
    if policy.get('enabled') is not True:
        return False
    c = state['_engine']['cultivation']
    require(policy.get('policy') == 'bounded-hourly-v1' and policy.get('worker_id') == WORKER
            and policy.get('automation_id') == c['config']['automation_id']
            and policy.get('hours') == 1 and policy.get('max_window_hours') == 3,
            'Exact bounded maintenance recovery policy required')
    require(facts.control['budgets']['lease_minutes'] > 60,
            'Hourly recovery requires a lease longer than one hour')
    return True


def _arm_recovery(state, current, facts):
    c = state['_engine']['cultivation']; prior = current.get('recovery_wake') or {}
    observed = c['scheduler'].get('last_observation') or {}
    require(current['kind'] == 'maintenance' and current['status'] == 'ready' and not current.get('owner'),
            'Recovery scheduling arms only an unclaimed ready maintenance task')
    require(not c.get('pending_effect') and not c['scheduler'].get('reconciliation_required')
            and c['scheduler'].get('state') in {'registered', 'enabled'}
            and observed.get('enabled') is True and observed.get('hours') in {1, 3, 6, 12},
            'Reconcile the enabled scheduler before recovery arming')
    require(prior.get('phase') not in {'arming', 'armed', 'restoring'},
            'Reconcile the existing recovery handshake instead of replacing it')
    return_hours = prior.get('return_hours', observed['hours'])
    schedule_intent(state, 1, 'unfinished-pass-recovery', c['semantic_epoch'], facts.now)
    effect = c['pending_effect']
    effect.update(recovery_action='arm', recovery_task_id=current['id'])
    current['recovery_wake'] = {'policy': 'bounded-hourly-v1', 'phase': 'arming',
        'return_hours': return_hours, 'started_at': facts.now,
        'deadline_at': iso(dt(facts.now) + timedelta(hours=3)),
        'task_generation': current['generation'], 'arm_generation': effect['generation']}


def arm_recovery(state, command, principal, facts):
    require(principal.role == 'maintenance' and state['_engine']['mode'] == 'running',
            'Only the registered maintenance owner may arm recovery wakes')
    require(recovery_policy(state, facts), 'Recovery wake policy is not enabled')
    current = task(state, command.get('task_id'))
    require(command['data'].get('source_generation') == current['generation'],
            'Exact ready-task generation required')
    _arm_recovery(state, current, facts)
    return deepcopy(state['_engine']['cultivation']['pending_effect'])


def claim_ready(state, current, facts):
    marker = current.get('recovery_wake')
    if marker is None: return  # Preserve historical admissions and replay.
    c = state['_engine']['cultivation']; scheduler = c['scheduler']
    observed = scheduler.get('last_observation') or {}
    require(marker['phase'] == 'armed' and marker['task_generation'] == current['generation']
            and scheduler.get('generation') == marker['arm_generation']
            and not c.get('pending_effect') and not scheduler.get('reconciliation_required')
            and scheduler.get('state') == 'enabled' and observed.get('enabled') is True
            and observed.get('hours') == 1 and dt(facts.now) < dt(marker['deadline_at'])
            and facts.control['budgets']['lease_minutes'] > 60,
            'Acknowledge this exact task recovery wake before starting its lease')


def recovery_effect(state, effect):
    if not effect.get('recovery_action'): return None
    current = task(state, effect.get('recovery_task_id'))
    marker = current.get('recovery_wake') or {}
    arming = effect['recovery_action'] == 'arm'
    require(marker.get('phase') == ('arming' if arming else 'restoring')
            and marker.get('arm_generation' if arming else 'restore_generation') == effect['generation'],
            'Recovery schedule no longer matches its exact task')
    if arming:
        require(current['status'] == 'ready' and not current.get('owner')
                and marker['task_generation'] == current['generation'] and effect['hours'] == 1,
                'Recovery arming target changed')
    return marker


def acknowledge_recovery(state, effect, now):
    marker = recovery_effect(state, effect)
    if marker is not None:
        marker['phase'] = 'armed' if effect['recovery_action'] == 'arm' else 'restored'
        if effect['recovery_action'] == 'arm':
            marker.update(armed_at=now, deadline_at=iso(dt(now) + timedelta(hours=3)))


def finish_interrupted_schedule(state, current, facts):
    marker = current.get('recovery_wake')
    if not marker or marker.get('phase') in {'restored', 'restoring'}: return
    c = state['_engine']['cultivation']
    require(not c.get('pending_effect'), 'Reconcile the pending recovery effect before restoring cadence')
    hours = marker['return_hours']
    schedule_intent(state, hours, 'interrupted-pass-recovery-backoff', c['semantic_epoch'], facts.now)
    effect = c['pending_effect']
    effect.update(recovery_action='restore', recovery_task_id=current['id'])
    marker.update(phase='restoring', restore_generation=effect['generation'])
    c['next_pass_not_before'] = iso(dt(facts.now) + timedelta(hours=hours))
    if dispatch_enabled(state, facts.control):
        c['next_pass_gate'] = {'policy': DISPATCH_POLICY, 'kind': 'recovery-backoff',
            'task_id': current['id'], 'effect_generation': effect['generation'],
            'not_before': c['next_pass_not_before']}
    else:
        c.pop('next_pass_gate', None)


def recovery_backoff(state, command, principal, facts):
    require(principal.role == 'maintenance' and state['_engine']['mode'] == 'running',
            'Only maintenance may back off its recovery schedule')
    current = task(state, command.get('task_id')); marker = current.get('recovery_wake')
    require(current.get('kind') == 'maintenance' and marker
            and command['data'].get('source_generation') == current['generation'],
            'Exact protected maintenance task required')
    terminal = current['status'] in {'completed', 'cancelled', 'blocked'}
    expired = current['status'] == 'ready' or (current.get('owner')
              and dt(current['owner']['lease_expires_at']) <= dt(facts.now))
    require(terminal or (expired and dt(facts.now) >= dt(marker['deadline_at'])),
            'Recovery opportunity remains active; do not back off a live admission')
    finish_interrupted_schedule(state, current, facts)
    return {'task_id': current['id'], 'ownership_unchanged': True,
            'pending_effect': deepcopy(state['_engine']['cultivation'].get('pending_effect'))}


def validate_request(request):
    require(isinstance(request, dict) and request.get('schema') == 'lab-graph-experiment-request-v1', 'Experiment request schema')
    for field in ('id', 'dedupe_key'):
        require(isinstance(request.get(field), str) and ID.fullmatch(request[field]), 'Bounded request ' + field)
    for field in ('question', 'hypotheses', 'procedure', 'domain', 'controls', 'falsifier', 'stop', 'measurements', 'lineage_reason'):
        methods.text(request.get(field), 'Request ' + field)
    require(request.get('scope') == 'graph-validation' and request.get('reopens_stopped_question') is False,
            'Graph request cannot authorize an unrelated or stopped research agenda')
    require(type(request.get('effort_minutes')) is int and 1 <= request['effort_minutes'] <= 90, 'One bounded research unit')
    require(isinstance(request.get('targets'), list) and 1 <= len(request['targets']) <= 4, 'Exact graph targets required')
    for ref in request['targets']: methods.validate_ref(ref, method=True)
    require(isinstance(request.get('evidence'), list) and 1 <= len(request['evidence']) <= 16, 'Request evidence required')
    for ref in request['evidence']: methods.validate_ref(ref)
    require(isinstance(request.get('graph_dispositions'),dict)
            and set(request['graph_dispositions']) == {'positive', 'negative', 'inconclusive'}, 'All outcome dispositions required')
    for value in request['graph_dispositions'].values(): methods.text(value, 'Outcome disposition')
    methods.strings(request.get('contributors'), 'Request contributors', limit=16)
    methods.strings(request.get('depends_on'), 'Request dependencies', limit=16)


def add_review(state, ref, authors, origin, now):
    tid = 'method-review:' + methods.method_key(ref).removeprefix('method:')[:24]
    old = next((t for t in state['tasks'] if t['id'] == tid), None)
    if old:
        return old['id']
    state['tasks'].append(new_task(tid, 'review', target_methods=[deepcopy(ref)],
        target_commit=ref['commit'], target_authors=sorted(set(authors)),
        priority=20, nonexperimental=True, resource_keys=['review:' + tid],
        origin='cultivation-exact-method-review', request_ref=deepcopy(origin), created_at=now,
        task='Independently assess this exact method revision against original evidence. No experimental reproduction; unknown boundaries need a Graph Validation request.',
        success='Exact method assessment with scope, contrary evidence and faithful narrative; no automatic support for replacements.',
        stop='Missing original evidence or required experiment -> blocked/needs-revision, never manufacture support.'))
    return tid


def quiet(state, observation, control, *, exclude=None):
    if any(t['status'] in ACTIVE and t['id'] != exclude for t in state['tasks']): return False
    if state['_engine'].get('health') == 'needs_attention': return False
    if any(e.get('kind') in {'ReviewLateEvidence', 'DecompositionNeeded'} and not e.get('resolution_ref')
           for e in state['_engine'].get('outbox', [])): return False
    if not observation or observation.get('pending_commands') != []: return False
    ids = set(control['workers'].values())
    reconciler = control.get('reconciler', {}).get('automation_id')
    if reconciler: ids.add(reconciler)
    runs = observation.get('runs', [])
    if len(runs) != len(ids) or {r.get('automation_id') for r in runs} != ids: return False
    return all(r.get('state') == 'terminal' and r.get('run_id') and r.get('receipt_ref') for r in runs)


def cadence(eligible, useful, quiet_now, noops):
    if eligible >= 6: return 1 if useful else 3
    if eligible >= 2: return 3
    if eligible == 1: return 6
    if quiet_now and noops >= 2: return None
    return 6 if quiet_now else 12


def schedule_intent(state, hours, reason, epoch, now):
    c = state['_engine']['cultivation']
    require(not c.get('pending_effect'), 'Unacknowledged schedule effect')
    c['effect_generation'] += 1
    c['pending_effect'] = {'generation': c['effect_generation'], 'automation_id': c['config']['automation_id'],
        'epoch': epoch, 'hours': hours, 'enabled': hours is not None, 'reason': reason,
        'created_at': now, 'status': 'intent', 'trust': 'intent-only-not-scheduler-delivery'}


def complete_pass(state, command, principal, facts, current):
    verified = facts.cultivation or {}; c = state['_engine']['cultivation']
    dispatch = dispatch_enabled(state, facts.control)
    data = verified.get('pass'); view = verified.get('snapshot')
    require(data and view and verified.get('pass_ref') == command['data'].get('artifact'), 'Verified maintenance pass required')
    require(principal.role == 'maintenance' and current['kind'] == 'maintenance', 'Maintenance owner required')
    require(data['epoch'] == current['snapshot']['epoch'], 'Pass must bind its admitted snapshot')
    records = data['dispositions']; covered = {i['id'] for i in current['inventory']}
    require({r['item_id'] for r in records} <= covered and len({r['item_id'] for r in records}) == len(records), 'Disposition escapes admitted inventory')
    full = {r['item_id'] for r in records} == covered and data['coverage'] == 'complete'
    corrections = [a for a in verified.get('amendments', []) if a.get('relation') in {'qualifies','corrects-summary'}]
    useful = bool(verified.get('assessments')) or bool(corrections)
    expansions = [a for a in verified.get('amendments', []) if a.get('relation') == 'candidate-transfer']
    require(not expansions or c.get('low_yield_expansions',0) < 2, 'Repeated low-yield expansion: wait for new research evidence')
    review_tasks = []; experiment_tasks = []
    for ref, authors in verified.get('review_requests', []):
        review_tasks.append(add_review(state, ref, authors, verified['pass_ref'], facts.now))
    for ref in verified.get('new_methods', []):
        review_tasks.append(add_review(state, ref, [principal.worker] + verified.get('contributors', []), verified['pass_ref'], facts.now))
    require(c['epoch_candidates'] + len(verified.get('new_methods', [])) <= c['config']['max_candidates_per_evidence_epoch'], 'Candidate budget exhausted')
    for request in data.get('experiment_requests', []):
        validate_request(request)
        q = question(state, PROJECT)
        require(q['status'] not in {'paused','stopped','cancelled','fallow','hold'}, 'Graph Validation stop gate')
        require(q.get('consecutive_no_leverage', 0) < facts.control['budgets']['pause_after_consecutive_no_leverage_units'], 'Graph Validation no-leverage gate')
        existing = c['requests'].get(request['dedupe_key'])
        if existing:
            require(existing['request_digest'] == digest(request), 'Changed experiment under a used dedupe key')
            continue
        for dep in request['depends_on']: task(state, dep)
        tid = 'gv:' + request['id']
        require(ID.fullmatch(tid) and all(t['id'] != tid for t in state['tasks']), 'Experiment identity collision')
        ref = {'branch': verified['pass_ref']['branch'], 'commit': verified['pass_ref']['commit'],
               'path': verified['pass_path'], 'request_id': request['id']}
        state['tasks'].append(new_task(tid, 'research', priority=35, round=q.get('round',1),
            task=request['question'], success=request['measurements'], stop=request['stop'],
            graph_validation_request=deepcopy(request), packet_ref=ref,
            origin='authorized-graph-validation-request', parent_task_ids=[current['id']],
            parent_result_commits=[verified['pass_ref']['commit']], lineage_reason=request['lineage_reason'],
            depends_on=sorted(set(request['depends_on']) | {current['id']}),
            contributor_exclusions=sorted(set(request['contributors']) | {principal.worker})))
        c['requests'][request['dedupe_key']] = {'request_digest': digest(request), 'task_id': tid, 'request_ref': ref}
        experiment_tasks.append(tid); useful = True
    for record in records:
        c['dispositions'][record['item_id']] = {**deepcopy(record), 'evidence_epoch': current['snapshot']['evidence_epoch'],
                                               'artifact': verified['pass_ref'], 'at': facts.now}
        if current['snapshot'].get('inventory_policy_version', 1) >= INVENTORY_POLICY_VERSION:
            admitted = next(i for i in current['inventory'] if i['id'] == record['item_id'])
            c['dispositions'][record['item_id']]['inspection_fingerprint'] = admitted['inspection_fingerprint']
    # A partial, blocked, waiting, stale or unreadable pass never increments no-ops.
    remaining = [i for i in view['items'] if i['status'] == 'eligible'
                 and not disposed_for(c['dispositions'].get(i['id']), i, view)]
    productive = eligible_items(view, c['dispositions']) if dispatch else remaining
    pending = bool(view['unresolved_references'] or any(i['status'] != 'eligible' for i in view['items']))
    blocked = any(r['status'] != 'disposed' for r in records)
    quiet_now = quiet(state, verified.get('scheduler'), facts.control, exclude=current['id'])
    unchanged = view['epoch'] == current['snapshot']['epoch']
    noop = (full and not covered and not remaining and not pending and not blocked and quiet_now
            and unchanged and data['outcome'] == 'no-op' and not useful and not review_tasks and not experiment_tasks)
    if c.get('semantic_epoch') != view['epoch'] or not noop: c['noop_runs'] = []
    if noop:
        c['noop_runs'].append({'task_id': current['id'], 'mode': current['mode'], 'epoch': view['epoch'],
                              'scheduler_run_id':current['scheduler_run_id']})
        c['noop_runs'] = c['noop_runs'][-2:]
    modes = {r['mode'] for r in c['noop_runs']}
    hours = 1 if dispatch and productive else cadence(
        len(remaining), useful, noop, len(c['noop_runs']) if modes == MODES else 0)
    # Hysteresis only for a nonempty eligible backlog. Waiting and quiet states
    # slow immediately; an hourly loop is never retained just to poll science.
    previous_hours = c.get('passes',[])[-1].get('hours') if c.get('passes') else None
    candidate_count = c.get('cadence_candidate_count',0) + 1 if c.get('cadence_candidate') == hours else 1
    c.update(cadence_candidate=hours,cadence_candidate_count=candidate_count)
    if productive and previous_hours and hours and hours > previous_hours and candidate_count < 2:
        hours = previous_hours
    outcome = ('progress' if useful else 'no-op' if noop else 'waiting-for-research' if experiment_tasks or view['research_obligations']
               else 'partial-scan' if not full else 'blocked' if blocked or pending else 'inspected')
    c['epoch_units'] += 1; c['epoch_candidates'] += len(verified.get('new_methods', []))
    c['empty_failures'] = 0
    if expansions:
        c['low_yield_expansions'] = 0 if useful else c.get('low_yield_expansions',0) + 1
    c['next_mode'] = 'prospect' if current['mode'] == 'audit' else 'audit'
    c['semantic_epoch'] = view['epoch']; c['inventory'] = deepcopy(view)
    if dispatch:
        c['inventory']['items'] = [i for i in c['inventory']['items']
                                  if not disposed_for(c['dispositions'].get(i['id']), i, view)]
    c['passes'].append({'task_id': current['id'], 'artifact': verified['pass_ref'], 'mode': current['mode'],
                       'epoch': view['epoch'], 'outcome': outcome, 'useful': useful,
                       'coverage_complete': full, 'remaining_eligible': len(remaining), 'hours': hours,
                       'experiment_tasks': experiment_tasks, 'review_tasks': review_tasks})
    # Effect is delivered separately, with fresh preflight and exact external acknowledgement.
    schedule_intent(state, hours, 'idle-exhausted' if hours is None else outcome, view['epoch'], facts.now)
    if current.get('recovery_wake'):
        effect = c['pending_effect']
        effect.update(recovery_action='restore', recovery_task_id=current['id'])
        current['recovery_wake'].update(phase='restoring', restore_generation=effect['generation'])
    if dispatch or current.get('recovery_wake'):
        c['next_pass_not_before'] = None if hours is None else iso(dt(facts.now) + timedelta(hours=hours))
        if dispatch:
            c['next_pass_gate'] = {'policy': DISPATCH_POLICY, 'kind': 'normal',
                'task_id': current['id'], 'effect_generation': c['pending_effect']['generation'],
                'not_before': c['next_pass_not_before']}
        else:
            c.pop('next_pass_gate', None)
    return c['passes'][-1]


def scheduler_fingerprint(observation):
    # updated_at is deliberately excluded: the scheduler updates it when a run
    # starts. External changes of configuration are checked on their values.
    body = {k: observation.get(k) for k in ('automation_id','enabled','schedule','prompt_sha256','timing_mode','timezone')}
    if observation.get('enabled') is False:
        # A dormant job has no scheduled starts. Any update to an already paused
        # job has unknown/manual ownership and must not be silently undone.
        body['updated_at'] = observation.get('updated_at')
    return digest(body)


def cancel_intent(state, command, principal, facts):
    require(principal.role in {'maintenance','health'}, 'Narrow scheduler actor required')
    c = state['_engine']['cultivation']; effect = c.get('pending_effect')
    view = (facts.cultivation or {}).get('snapshot')
    require(effect and effect['status'] == 'intent' and effect['generation'] == command['data'].get('generation'),
            'Only an unprepared intent can be cancelled without external reconciliation')
    require(not effect.get('recovery_action'),
            'Recovery scheduling requires exact reconciliation; unrelated work cannot cancel it')
    require(view and (view['epoch'] != effect['epoch'] or state['_engine']['mode'] != 'running'
                     or not quiet(state,(facts.cultivation or {}).get('scheduler'),facts.control)), 'Intent is not stale')
    c.setdefault('schedule_history', []).append({**effect,'status':'superseded-before-delivery','at':facts.now})
    c['pending_effect'] = None; c['noop_runs'] = []
    return {'superseded_generation': effect['generation'], 'external_delivery': False}


def schedule_prepare(state, command, principal, facts):
    require(principal.role in {'maintenance','health'}, 'Narrow scheduler actor required')
    require(state['_engine']['mode'] == 'running', 'Lab hold overrides maintenance scheduling')
    c = state['_engine']['cultivation']; v = facts.cultivation or {}; observed = v.get('scheduler')
    effect = c.get('pending_effect'); view = v.get('snapshot')
    require(effect and observed and view, 'Scheduler effect and fresh readback required')
    recovery_effect(state, effect)
    require(effect['generation'] == command['data'].get('generation'), 'Stale scheduler generation')
    require(observed['automation_id'] == c['config']['automation_id'], 'Wrong automation')
    prior = c['scheduler'].get('last_observation')
    require(prior and scheduler_fingerprint(prior) == scheduler_fingerprint(observed), 'Scheduler configuration changed: front-desk reconciliation required')
    require(observed['enabled'] is True or (principal.role == 'health' and c['scheduler'].get('state') == 'idle-exhausted'),
            'Manual, fault or unknown pause cannot be overridden')
    if effect['hours'] is None:
        require(effect['epoch'] == view['epoch'] and quiet(state, observed, facts.control), 'Quiet decision is stale')
        require(len(c['noop_runs']) == 2 and {r['mode'] for r in c['noop_runs']} == MODES, 'Two covered no-ops required')
    effect.update(status='prepared', prepared_at=facts.now, before=deepcopy(observed), prepared_revision=state['revision'] + 1)
    return deepcopy(effect)


def schedule_ack(state, command, principal, facts):
    require(principal.role in {'maintenance','health'}, 'Scheduler acknowledgement actor required')
    c = state['_engine']['cultivation']; v = facts.cultivation or {}; observed = v.get('scheduler')
    effect = c.get('pending_effect'); view = v.get('snapshot')
    require(effect and effect['status'] == 'prepared' and effect['generation'] == command['data'].get('generation'), 'Wrong or unprepared schedule effect')
    recovery_effect(state, effect)
    require(observed and observed.get('receipt_ref') and observed['automation_id'] == effect['automation_id'], 'Exact scheduler acknowledgement required')
    require(observed['enabled'] == effect['enabled'] and observed.get('hours') == effect['hours'], 'Scheduler result differs from intent')
    require(observed['prompt_sha256'] == effect['before']['prompt_sha256']
            and observed['timezone'] == effect['before']['timezone']
            and observed['timing_mode'] == effect['before']['timing_mode'], 'Scheduler update changed unrelated configuration')
    stale = state['_engine']['mode'] != 'running' or (effect['hours'] is None and
            (view['epoch'] != effect['epoch'] or not quiet(state, observed, facts.control)))
    ack = {**deepcopy(effect), 'status': 'adapter-acknowledged', 'observation': observed,
           'acknowledged_at': facts.now, 'stale': stale,
           'trust': 'immutable cooperative adapter receipt; GitHub does not authenticate the scheduler'}
    c.setdefault('schedule_history', []).append(ack)
    acknowledge_recovery(state, effect, facts.now)
    c['scheduler'] = {'state': 'idle-exhausted' if effect['hours'] is None else 'enabled',
                      'last_observation': observed, 'generation': effect['generation'],
                      'dormant_epoch': effect['epoch'] if effect['hours'] is None else None,
                      'reconciliation_required': stale}
    if not stale:
        _align_normal_gate(c, effect, observed, facts.now)
    c['pending_effect'] = None
    return {'acknowledged': True, 'generation': effect['generation'], 'stale': stale,
            'reconciliation_required': stale}


def schedule_ack_matching(state, command, principal, facts):
    """Acknowledge an unchanged enabled schedule from one fresh real readback.

    This grants no external mutation. Disabling, re-arming and configuration
    changes still need the existing prepare/update/readback/ack protocol. The
    immutable observation remains evidence of state, not a claimed update call.
    """
    require(principal.role in {'maintenance','health'}, 'Scheduler acknowledgement actor required')
    require(state['_engine']['mode'] == 'running', 'Lab hold overrides maintenance scheduling')
    c = state['_engine']['cultivation']; v = facts.cultivation or {}
    effect = c.get('pending_effect'); observed = v.get('scheduler'); view = v.get('snapshot')
    require(effect and effect.get('status') in {'intent','prepared'}
            and type(command['data'].get('generation')) is int
            and effect['generation'] == command['data']['generation'] == c['effect_generation'],
            'Wrong or stale schedule effect')
    recovery_effect(state, effect)
    require(observed and view and observed.get('receipt_ref'), 'Fresh exact scheduler observation required')
    source = command['data'].get('scheduler_ref')
    methods.validate_ref(source)
    require(observed.get('artifact_ref') and same_ref(observed['artifact_ref'], source),
            'Scheduler observation must bind the exact immutable command source')
    require(effect['automation_id'] == observed.get('automation_id') == c['config']['automation_id'],
            'Wrong automation')
    require(effect.get('enabled') is True and effect.get('hours') in {1,3,6,12}
            and observed.get('enabled') is True and observed.get('hours') == effect['hours'],
            'Only an already matching enabled cadence can be observed without an update')
    require(c['scheduler'].get('state') in {'registered','enabled'}
            and not c['scheduler'].get('reconciliation_required'),
            'Manual, dormant or unknown scheduler state requires reconciliation')
    prior = c['scheduler'].get('last_observation')
    require(prior and prior.get('enabled') is True
            and scheduler_fingerprint(prior) == scheduler_fingerprint(observed),
            'Scheduler configuration changed: front-desk reconciliation required')
    if effect['status'] == 'prepared':
        require(effect.get('before')
                and scheduler_fingerprint(effect['before']) == scheduler_fingerprint(observed),
                'Scheduler configuration differs from the prepared observation')
    require(isinstance(observed.get('observed_at'), str), 'Scheduler observation timestamp is invalid')
    try:
        observed_at = dt(observed.get('observed_at',''))
        age = (dt(facts.now) - observed_at).total_seconds()
        after_intent = observed_at >= dt(effect['created_at'])
        after_preparation = effect['status'] != 'prepared' or observed_at >= dt(effect.get('prepared_at',''))
    except (ValueError, TypeError, OverflowError):
        require(False, 'Scheduler observation timestamp is invalid')
    require(0 <= age <= 600 and after_intent and after_preparation,
            'Matching scheduler observation must be fresh and follow the intent or preparation')
    observed = deepcopy(observed)
    ack = {**deepcopy(effect), 'status': 'adapter-observed-matching', 'observation': observed,
           'acknowledged_at': facts.now, 'observed_epoch': view['epoch'], 'stale': False,
           'external_mutation': False,
           'trust': 'immutable cooperative adapter observation; no scheduler mutation; GitHub does not authenticate the scheduler'}
    c.setdefault('schedule_history', []).append(ack)
    acknowledge_recovery(state, effect, facts.now)
    c['scheduler'] = {'state': 'enabled', 'last_observation': observed,
                      'generation': effect['generation'], 'dormant_epoch': None,
                      'reconciliation_required': False}
    _align_normal_gate(c, effect, observed, facts.now)
    c['pending_effect'] = None
    return {'acknowledged': True, 'generation': effect['generation'], 'already_matching': True,
            'external_mutation': False, 'stale': False, 'reconciliation_required': False}


def rearm(state, command, principal, facts):
    require(principal.role == 'health' and state['_engine']['mode'] == 'running', 'Only HEALTH may re-arm in running mode')
    c = state['_engine']['cultivation']; v = facts.cultivation or {}; observed = v.get('scheduler'); view = v.get('snapshot')
    require(c['scheduler'].get('state') == 'idle-exhausted' and observed and observed.get('enabled') is False,
            'Only acknowledged maintenance-owned idle dormancy may be re-armed')
    require(view and view['epoch'] != c['scheduler'].get('dormant_epoch'), 'No new accepted semantic evidence')
    require(scheduler_fingerprint(observed) == scheduler_fingerprint(c['scheduler']['last_observation']),
            'Manual or unknown scheduler change requires front desk')
    c['noop_runs'] = []
    schedule_intent(state, 1, 'new-accepted-semantic-evidence', view['epoch'], facts.now)
    return deepcopy(c['pending_effect'])


def recoverable(state, command, principal, facts):
    require(principal.role in {'maintenance','health'} and state['_engine']['mode'] == 'running', 'Maintenance recovery actor/mode')
    t=task(state,command.get('task_id'));owner=t.get('owner') or {}
    require(t.get('kind') == 'maintenance' and t['status'] == 'running'
            and owner.get('worker_id') == WORKER, 'Original maintenance owner required')
    require(command['data'].get('source_generation') == owner.get('generation'), 'Stale maintenance source generation')
    require((dt(facts.now)-dt(owner['claimed_at'])).total_seconds() >= 180*60
            and dt(owner['lease_expires_at']) <= dt(facts.now), 'Do not recover a live maintenance admission')
    return t


def fence_empty(state, command, principal, facts):
    t=recoverable(state,command,principal,facts)
    observed=(facts.cultivation or {}).get('empty_namespace')
    require(observed and observed.get('run_id') == t['owner']['run_id']
            and observed.get('generation') == t['owner']['generation'], 'Host-verified original empty namespace required')
    owner=deepcopy(t['owner']);t.setdefault('attempt_history',[]).append(owner)
    t.update(status='cancelled',owner=None,generation=t['generation']+1,
             cancellation_reason='expired-empty-maintenance-admission',empty_namespace=observed,cancelled_at=facts.now)
    state['workers'][WORKER]['current_task']=None
    # Empty interruption is an operational failure, never an inventory no-op.
    state['_engine']['cultivation']['noop_runs']=[]
    state['_engine']['cultivation']['epoch_units']+=1
    c=state['_engine']['cultivation'];c['empty_failures']=c.get('empty_failures',0)+1
    if c['empty_failures']>=2:c['recovery_blocker']='Two empty interrupted admissions; bounded operational decomposition required.'
    finish_interrupted_schedule(state, t, facts)
    return {'task_id':t['id'],'status':'cancelled','scheduler_liveness':'not asserted'}


def register_scheduler(state, command, principal, facts):
    require(principal.role == 'front_desk' and principal.authority_ref and facts.user_decision,
            'Explicit front-desk scheduler reconciliation required')
    c=state['_engine'].get('cultivation');observed=(facts.cultivation or {}).get('scheduler')
    require(c and observed and observed['automation_id']==c['config']['automation_id']
            and facts.user_decision.get('automation_id')==observed['automation_id'], 'Exact installed scheduler identity')
    prior_observation = c['scheduler'].get('last_observation') or {}
    if c.get('pending_effect'):
        c.setdefault('schedule_history',[]).append({**c['pending_effect'], 'status':'superseded-by-user-reconciliation',
                                                  'decision_ref':facts.user_decision['decision_ref']})
    c['pending_effect']=None;c['noop_runs']=[];c['effect_generation']+=1
    c['scheduler']={'state':'enabled' if observed['enabled'] else 'manual-user-pause',
                    'last_observation':observed,'generation':c['effect_generation'],
                    'decision_ref':facts.user_decision['decision_ref'],'reconciliation_required':False}
    # A user configuration reconciliation is not the task's recovery acknowledgement.
    # Ready tasks explicitly re-arm; terminal/expired tasks explicitly restore.
    for current in state['tasks']:
        marker = current.get('recovery_wake')
        if marker and marker.get('phase') != 'restored':
            marker['phase'] = 'reconciliation-required'
            if observed['enabled'] and observed['schedule'] != prior_observation.get('schedule'):
                marker['return_hours'] = observed['hours']
    return {'registered':True,'automation_id':observed['automation_id'],'mode_unchanged':state['_engine']['mode']}

