"""Read a trusted, immutable observation of an actual fresh-context spawn.

The front desk records the collaboration tool's returned canonical task name.
This is cooperative execution provenance, not cryptographic process identity.
Command data never supplies the observation or grants authority.
"""
from copy import deepcopy
from pathlib import PurePosixPath
from machine import require, dt, SHA
from repository_identity import is_lab_repository
from visitors import assignments, runtime_record, provisioner


def verify_spawn(api, control, worker, now):
    grant = assignments(control).get(worker)
    require(isinstance(grant, dict), 'Missing trusted visitor grant')
    runtime = runtime_record(control, grant)
    require(runtime['adapter'] == 'codex-fresh-subagent', 'Wrong visitor adapter')
    ref = runtime['spawn_ref']
    path = PurePosixPath(ref['path'])
    require(is_lab_repository(ref['repository']) and SHA.fullmatch(ref['commit']) is not None
            and path.parent == PurePosixPath('lab/factory/visitors/spawns')
            and path.suffix == '.json' and '\\' not in ref['path']
            and '..' not in path.parts, 'Invalid immutable visitor spawn reference')
    reachable = api.request('GET', 'compare/' + ref['commit'] + '...main')
    require(isinstance(reachable, dict) and reachable.get('status') in {'ahead', 'identical'},
            'Visitor spawn observation must be committed on trusted main')
    observed, _ = api.json(ref['commit'], ref['path'])
    actor = provisioner(control, grant)
    require(isinstance(observed, dict)
            and observed.get('schema') == 'lab-visitor-spawn-observation-v1'
            and observed.get('provider') == 'openai'
            and observed.get('recorded_by') == actor
            and observed.get('tool') == 'collaboration.spawn_agent',
            'Missing trusted collaboration spawn observation')
    request = observed.get('request') or {}
    response = observed.get('response') or {}
    require(isinstance(request, dict) and isinstance(response, dict),
            'Malformed visitor spawn request/response observation')
    require(observed.get('parent_task') == '/root'
            and isinstance(request.get('task_name'), str)
            and response.get('task_name') == '/root/' + request['task_name']
            and response.get('task_name') == runtime['task_name']
            and request.get('fork_turns') == 'none'
            and observed.get('fresh_context') is True,
            'Spawn observation does not establish the granted fresh context')
    require(observed.get('worker_id') == worker
            and all(observed.get(k) == grant.get(k)
                    for k in ('task_id', 'run_id', 'target_commit')),
            'Spawn observation does not bind the exact visitor assignment')
    recorded_at = observed.get('recorded_at')
    require(isinstance(recorded_at, str), 'Missing spawn observation time')
    try:
        require(dt(recorded_at) <= dt(now), 'Spawn observation is in the future')
    except (ValueError, TypeError):
        require(False, 'Invalid spawn observation time')
    return {'verified': True, 'task_name': runtime['task_name'],
            'fork_turns': 'none', 'fresh_context': True, 'spawn_ref': deepcopy(ref)}
