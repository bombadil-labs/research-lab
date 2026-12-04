"""Immutable readback for cultivation. Never executes scientific artifacts."""
from copy import deepcopy
from pathlib import PurePosixPath
from urllib.parse import quote
from machine import require, digest, dt, iso, SHA
from repository_identity import same_ref
import cultivation as cv
import methods
import method_host

COORD = 'research/project-coordination'


def verify_empty_namespace(api, state, command, pinned):
    """Bind an empty original namespace to the exact state/CAS branch head.

    This is an operational proof of absence at one immutable commit. It is
    never a scheduler-liveness assertion. The caller must use the same pinned
    commit for the POOL read and expected-head CAS on publication.
    """
    require(isinstance(pinned, str) and SHA.fullmatch(pinned),
            'Exact coordination snapshot required for maintenance fencing')
    current = next((t for t in state['tasks'] if t['id'] == command.get('task_id')), None)
    require(current and current.get('kind') == 'maintenance' and current.get('owner'),
            'Maintenance owner missing')
    owner = current['owner']
    namespace = 'lab/factory/cultivation/runs/' + current['id'] + '/' + owner['run_id']
    observed = api.request('GET', 'contents/' + quote(namespace, safe='/') + '?ref=' + pinned)
    require(observed is None, 'Original maintenance artifacts exist; inspect for recovery')
    return {'state_snapshot_commit': pinned,
            'empty_namespace': {'commit': pinned, 'path': namespace,
                                'run_id': owner['run_id'], 'generation': owner['generation']}}


def current_snapshot(api, state):
    config = state['_engine']['cultivation']['config']
    catalog = method_host.project(api, state, write=False)
    require(catalog is not None, 'Canonical method catalog unavailable')
    return cv.snapshot(catalog, state, config)


def scheduler_phase(observed):
    """Optional provider phase from the bound full cooperative adapter readback.

    Missing or malformed phase data does not invalidate an otherwise valid
    configuration acknowledgement. It supplies no early-admission authority.
    """
    raw = observed.get('adapter_readback')
    if not (isinstance(raw, dict)
            and raw.get('id') == observed['automation_id']
            and raw.get('is_enabled') is observed['enabled']
            and raw.get('schedule') == observed['schedule']
            and raw.get('default_timezone') == observed['timezone']
            and raw.get('timing_mode') == observed['timing_mode']
            and raw.get('updated_at') == observed['updated_at']):
        return {}
    result = {}
    try:
        next_run = dt(raw['next_run_time'])
        if next_run > dt(observed['observed_at']):
            result['next_run_at'] = iso(next_run)
    except (ValueError, TypeError, AttributeError, KeyError, OverflowError):
        pass
    details = raw.get('run_details')
    last = details.get('last_run') if isinstance(details, dict) else None
    own_run = observed.get('own_run_id')
    if isinstance(last, dict) and isinstance(own_run, str) and own_run and last.get('id') == own_run:
        try:
            result['own_run_scheduled_at'] = iso(dt(last['scheduled_for']))
            result['own_run_phase_id'] = own_run
        except (ValueError, TypeError, AttributeError, KeyError, OverflowError):
            pass
    return result


def scheduler_observation(api, ref, now, *, expected_id):
    methods.validate_ref(ref)
    require(ref['path'].startswith('lab/factory/cultivation/observations/'), 'Scheduler observation namespace')
    comparison = api.request('GET', 'compare/' + ref['commit'] + '...' + quote(COORD, safe=''))
    require(comparison and comparison.get('status') in {'ahead','identical'}, 'Observation is not on authorized branch')
    observed, _ = api.json(ref['commit'], ref['path'])
    require(isinstance(observed, dict) and observed.get('schema') == 'lab-cultivation-scheduler-observation-v1', 'Scheduler observation schema')
    require(observed.get('automation_id') == expected_id and type(observed.get('enabled')) is bool, 'Exact scheduler identity/state')
    require(isinstance(observed.get('observed_at'), str), 'Scheduler observation timestamp is invalid')
    try:
        age = (dt(now) - dt(observed.get('observed_at',''))).total_seconds()
    except (ValueError, TypeError, OverflowError):
        require(False, 'Scheduler observation timestamp is invalid')
    require(0 <= age <= 600, 'Scheduler observation must be fresh')
    for field in ('schedule','prompt_sha256','timing_mode','timezone','receipt_ref'):
        methods.text(observed.get(field), 'Scheduler ' + field)
    methods.text(observed.get('updated_at'), 'Scheduler update timestamp')
    require(len(observed['prompt_sha256']) == 64 and all(c in '0123456789abcdef' for c in observed['prompt_sha256']), 'Prompt content hash')
    require(observed.get('hours') is None or (type(observed['hours']) is int and observed['hours'] in {1,3,6,12}), 'Allowed maintenance cadence')
    if observed['enabled']:
        require(observed.get('hours') in {1,3,6,12}, 'Enabled scheduler cadence')
    # Canonical RRULE subset prevents an intent labelled 12h being delivered
    # every minute. DTSTART may vary with each acknowledged update.
    lines = observed['schedule'].splitlines()
    rules = [x[6:] for x in lines if x.startswith('RRULE:')]
    require(len(rules) == 1, 'Exactly one scheduler rule')
    pieces=[x.split('=',1) for x in rules[0].split(';')]
    require(all(len(x)==2 for x in pieces) and len({x[0] for x in pieces})==len(pieces), 'Well-formed unique recurrence fields')
    fields = dict(pieces)
    require(set(fields) <= {'FREQ','INTERVAL'} and fields.get('FREQ') == 'HOURLY', 'Only bounded hourly recurrence is supported')
    require(fields.get('INTERVAL','1') in {'1','3','6','12'}, 'Bounded recurrence interval')
    interval = int(fields.get('INTERVAL','1'))
    require(interval in {1,3,6,12} and (not observed['enabled'] or interval == observed['hours']), 'Actual recurrence differs from declared cadence')
    require(isinstance(observed.get('runs',[]),list) and len(observed.get('runs',[]))<=8
            and all(isinstance(r,dict) and r.get('state') in {'terminal','running','unknown'} for r in observed.get('runs',[])), 'Bounded runtime observation records')
    observed = deepcopy(observed)
    # Never accept normalized authority fields merely because the observation
    # author supplied them. Re-derive them from its matching full adapter record.
    for field in ('next_run_at', 'own_run_scheduled_at', 'own_run_phase_id'):
        observed.pop(field, None)
    observed.update(scheduler_phase(observed))
    observed['artifact_ref'] = deepcopy(ref)
    observed['trust'] = 'cooperative adapter snapshot; external runtime not independently authenticated by GitHub'
    return observed


def pending_commands(api, state, current_id):
    """Read all registered lanes, not merely the recent POOL receipt tail."""
    from runner import LANES
    index, _ = api.json(COORD, 'lab/factory/receipts/INDEX.json')
    require(isinstance(index,dict), 'Receipt index unavailable')
    pending = []
    from visitors import command_lanes
    control, _ = api.json('main', 'lab/factory/CONTROL.json')
    for branch, worker in command_lanes(control or {}, LANES).items():
        head = api.request('GET','git/ref/heads/' + quote(branch,safe='/'))
        if not head: continue
        tree = api.request('GET','git/trees/' + head['object']['sha'] + '?recursive=1')
        require(tree and not tree.get('truncated'), 'Command inventory incomplete')
        for item in tree['tree']:
            path = item['path']
            if not path.startswith('lab/factory/commands/') or not path.endswith('.json'): continue
            cid = PurePosixPath(path).stem
            if cid == current_id or cid in state['_engine']['receipts'] or worker + '/' + cid in index.get('commands',{}): continue
            receipt,_ = api.json(COORD,'lab/factory/receipts/' + worker + '/' + cid + '.json')
            if not receipt: pending.append(worker + '/' + cid)
    return sorted(pending)


def installation(api, command, state, now):
    data = command['data']; ref = data.get('config_ref')
    methods.validate_ref(ref)
    require(ref['path'] == cv.CONFIG_PATH, 'Exact cultivation configuration path')
    comparison = api.request('GET', 'compare/' + ref['commit'] + '...main')
    require(comparison and comparison.get('status') in {'ahead','identical'}, 'Installation must be on trusted main')
    config, _ = api.json(ref['commit'], ref['path'])
    require(config and config.get('schema') == 'lab-cultivation-config-v1' and config.get('enabled') is True, 'Enabled cultivation configuration required')
    require(config.get('worker_id') == cv.WORKER and config.get('command_branch') == 'research/commands-curator', 'Registered maintenance lane')
    require(config.get('experiments_allowed') is False and config.get('project_id') == cv.PROJECT, 'Nonexperimental maintenance policy')
    require(type(config.get('batch_size')) is int and 1 <= config['batch_size'] <= 4, 'Small bounded inventory batch')
    require(type(config.get('max_units_per_evidence_epoch')) is int and 1 <= config['max_units_per_evidence_epoch'] <= 64, 'Finite maintenance effort')
    require(type(config.get('max_candidates_per_evidence_epoch')) is int and 1 <= config['max_candidates_per_evidence_epoch'] <= 16, 'Finite candidate budget')
    require(config.get('policy_version') == 1 and config.get('health_rearm') == 'acknowledged-idle-only', 'Installed policy version')
    for field in ('automation_id','scope','seed_epoch'):
        methods.text(config.get(field), 'Installed ' + field)
    out = {'config': config, 'config_ref': ref,
           'scheduler': scheduler_observation(api, data['scheduler_ref'], now, expected_id=config['automation_id'])}
    if state['_engine']['mode'] == 'ideating':
        t = next((t for t in state['tasks'] if t['id'] == data.get('supersede_ideation_task')), None)
        require(t and t['kind'] == 'ideate', 'Exact original ideation task')
        owner = t.get('owner') or {}; require(owner.get('run_id'), 'Original ideation run')
        pinned = api.head(COORD)
        tree = api.request('GET', 'git/trees/' + pinned + '?recursive=1')
        require(tree and not tree.get('truncated'), 'Complete proposal namespace inspection required')
        run_ids = {owner['run_id']} | {a['run_id'] for a in t.get('attempt_history',[]) if a.get('run_id')}
        paths = [i for i in tree['tree'] if i['path'].startswith('lab/factory/proposals/')
                 and (any(run in i['path'] for run in run_ids) or t['id'].removeprefix('ideate:') in i['path'])]
        out['ideation_namespace'] = {'commit': pinned, 'run_id': owner['run_id'], 'run_ids': sorted(run_ids), 'artifacts': paths,
                                    'disposition': 'preserved-deferred; no scheduler-death claim'}
    return out


def verify_pass(api, artifact, task, result, state, now, *, recovery=False):
    prefix = 'lab/factory/cultivation/runs/' + task['id'] + '/' + (task.get('owner') or {}).get('run_id','') + '/'
    require(all(artifact.get(k,'').startswith(prefix) for k in ('report_path','result_path','methods_path','cultivation_path')),
            'Maintenance artifact escapes admitted run namespace')
    require(result.get('worker_id') == (task.get('owner') or {}).get('worker_id')
            and result.get('run_id') == (task.get('owner') or {}).get('run_id'), 'Original maintenance RESULT identity required')
    body, _ = api.json(artifact['commit'], artifact['cultivation_path'])
    require(isinstance(body, dict) and body.get('schema') == cv.SCHEMA and body.get('task_id') == task['id'], 'Maintenance pass identity')
    require(body.get('mode') == task['mode'] and body.get('epoch') == task['snapshot']['epoch'], 'Admitted mode and epoch required')
    require(body.get('experiments_performed') is False and body.get('new_derivations_performed') is False,
            'Maintenance cannot conduct trials or new derivations')
    require(body.get('basis') == 'existing-evidence-only' and result.get('evidence_class') == 'existing-evidence-audit', 'Existing-evidence maintenance only')
    require(body.get('coverage') in {'complete','partial'} and body.get('outcome') in cv.NON_NOOP | {'progress','no-op','inspected'}, 'Explicit pass coverage/outcome')
    rows = body.get('dispositions'); require(isinstance(rows,list) and len(rows) <= 4, 'Bounded dispositions')
    targets = {i['id']: i for i in task['inventory']}
    for row in rows:
        require(isinstance(row,dict) and row.get('item_id') in targets and row.get('status') in {'disposed','blocked','waiting-for-research','pending-review'}, 'Disposition identity/status')
        methods.text(row.get('reason'), 'Disposition rationale')
    requests = body.get('experiment_requests', []); require(isinstance(requests,list) and len(requests) <= 2, 'At most two bounded experiment requests per pass')
    review_requests = body.get('review_requests', []); require(isinstance(review_requests,list) and len(review_requests) <= 4, 'Bounded review requests')
    methods_bundle, _ = api.json(artifact['commit'], artifact['methods_path'])
    methods.validate_bundle(methods_bundle)
    require(not methods_bundle.get('uses'), 'Maintenance must not report experimental method executions or measured costs')
    cartography = methods_bundle.get('cartography') or {}
    require(not any(t.get('kind') == 'application' for t in cartography.get('transitions', [])), 'Maintenance cannot report experimental applications')
    new_methods = methods_bundle.get('methods', [])
    require(len(new_methods) <= 2, 'Bounded candidate/amendment count')
    amendments = body.get('amendments', [])
    require(isinstance(amendments,list) and all(isinstance(a,dict) for a in amendments)
            and len(amendments) == len(new_methods), 'Every new definition needs explicit source-grounded amendment provenance')
    amendment_ids = set()
    for change in amendments:
        require(change.get('method_id') in {m['id'] for m in new_methods} and change['method_id'] not in amendment_ids, 'Amendment identity')
        amendment_ids.add(change['method_id'])
        require(change.get('basis') == 'existing-evidence-only' and change.get('validation_status') == 'unassessed', 'Amendments never self-approve')
        methods.text(change.get('reason'), 'Source-supported amendment rationale')
        parent = change.get('target'); method_host.source_method(api, parent, state)
        require(any(same_ref(parent,t) for t in task['target_methods']), 'Amendment must derive from an inspected exact revision')
        definition = next(m for m in new_methods if m['id'] == change['method_id'])
        require(definition.get('revision_of') and same_ref(definition['revision_of'],parent),
                'Replacement must preserve its original definition in projected provenance')
        require(change.get('relation') == definition.get('revision_relation'), 'Projected amendment relation must match its source packet')
    for request in requests:
        cv.validate_request(request)
        require(any(any(same_ref(ref,t) for t in task['target_methods']) for ref in request['targets']), 'Experiment is not derived from the admitted graph inspection')
        for ref in request['targets']: method_host.source_method(api,ref,state)
        for ref in request['evidence']:
            text, _ = api.read(ref['commit'],ref['path']); require(text and text.strip(), 'Missing experiment motivation evidence')
    reviews = []
    for ref in review_requests:
        methods.validate_ref(ref,method=True)
        require(any(same_ref(ref,t) for t in task['target_methods']), 'Review request escapes admitted inventory')
        # These verified facts enter the durable journal. Keep JSON arrays,
        # not tuples that change type only after the atomic commit is published.
        _, authors = method_host.source_method(api,ref,state); reviews.append([ref,authors])
    assessments = methods_bundle.get('assessments', [])
    for row in rows:
        ref = targets[row['item_id']]['method_ref']
        if task['mode'] == 'audit' and row['status'] == 'disposed':
            require(any(same_ref(ref,a['method_ref']) for a in assessments), 'An unresolved audit cannot be disposed without an exact independent assessment')
    scheduler = None
    if body.get('scheduler_ref') and not recovery:
        scheduler = scheduler_observation(api, body['scheduler_ref'], now, expected_id=state['_engine']['cultivation']['config']['automation_id'])
    # Record the exact sidecar's semantic disposition for later resident
    # rebasing. Validation alone does not imply no graph change: even an empty
    # method extraction can carry new constraints, reframings or frontiers.
    inspection_only = (body['outcome'] == 'inspected'
                       and not any((requests, review_requests, amendments, new_methods, assessments))
                       and not methods_bundle.get('uses')
                       and (not cartography or cartography.get('disposition') == 'no-change'))
    return {'pass': body, 'pass_ref': artifact, 'pass_path': artifact['cultivation_path'],
            'snapshot': current_snapshot(api,state), 'scheduler': scheduler,
            'inspection_only': inspection_only,
            'assessments': assessments, 'review_requests': reviews, 'amendments': amendments,
            'new_methods': [{'repository': methods.REPO, 'commit': artifact['commit'], 'path': artifact['methods_path'],
                             'method_id': m['id'], 'method_sha256': digest(m)} for m in new_methods]}

