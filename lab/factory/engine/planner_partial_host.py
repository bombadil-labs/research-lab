"""Trusted immutable partial-planner inventory for bounded operational recovery.

Read the same coordination commit used for the current POOL, and require the
publisher to CAS against that exact head. No model claim of scheduler death.
"""
from machine import require, ID, SHA
from handoffs import PARTIAL_REPORT_POLICY

COORD = 'research/project-coordination'
PREFIX = 'lab/factory/decisions/'


def snapshot(api, state, command, pinned):
    require(isinstance(pinned, str) and SHA.fullmatch(pinned),
            'Pinned coordination commit required for partial planner recovery')
    t = next((x for x in state['tasks'] if x['id'] == command.get('task_id')), None)
    require(t is not None and t.get('kind') in {'plan', 'synthesis'}
            and t.get('status') == 'running', 'Original planner missing')
    owner = t.get('owner') or {}
    require(isinstance(t.get('id'), str) and ID.fullmatch(t['id'])
            and isinstance(owner.get('run_id'), str) and ID.fullmatch(owner['run_id'])
            and isinstance(owner.get('worker_id'), str)
            and ID.fullmatch(owner['worker_id']), 'Invalid original planner namespace')
    namespace = PREFIX + t['id'] + '/' + owner['run_id']
    listing = api.request('GET', 'git/trees/' + pinned + '?recursive=1')
    require(isinstance(listing, dict) and listing.get('truncated') is False
            and isinstance(listing.get('tree'), list),
            'Complete pinned coordination tree required')
    contents = []
    seen = set()
    # A report written before RESULT is still unfinished work. Only the
    # operational fence may preserve/requeue it; evidence waits keep their
    # existing source-manifest contract. The host, not command JSON, pins this
    # interpretation into verified inputs so historical replay stays exact.
    allow_report = command.get('type') == 'fence_partial_planner'
    has_report = False
    for entry in listing['tree']:
        require(isinstance(entry, dict) and isinstance(entry.get('path'), str),
                'Invalid coordination tree entry')
        path = entry['path']
        if command.get('type') == 'fence_empty_planner':
            require(path != namespace and not path.startswith(namespace + '/'),
                    'Original planner namespace exists')
            continue
        if path == namespace:
            require(entry.get('type') == 'tree' and entry.get('mode') == '040000',
                    'Partial planner namespace must be a directory')
            continue
        if not path.startswith(namespace + '/'):
            continue
        require(path not in seen, 'Duplicate partial planner tree entry')
        seen.add(path)
        require('..' not in path.split('/') and '\\' not in path,
                'Unsafe planner namespace entry')
        if entry.get('type') == 'tree':
            require(entry.get('mode') == '040000', 'Invalid nested planner directory')
            continue
        require(entry.get('type') == 'blob' and entry.get('mode') == '100644'
                and isinstance(entry.get('sha'), str) and SHA.fullmatch(entry['sha'])
                and type(entry.get('size')) is int and entry['size'] >= 0,
                'Partial files must be regular immutable blobs')
        name = path.rsplit('/', 1)[-1]
        require(name != 'RESULT.json' and (name != 'REPORT.md' or allow_report),
                'Final planner result exists; use completed-handoff reconciliation')
        has_report = has_report or name == 'REPORT.md'
        contents.append({k:entry[k] for k in ('path','sha','size','mode','type')})
    if command.get('type') == 'fence_empty_planner':
        return {'empty_planner_namespace': {'task_id': t['id'], 'run_id': owner['run_id'],
                                            'generation': owner['generation']},
                'observed_commit': pinned}
    contents.sort(key=lambda item:item['path'])
    require(0 < len(contents) <= 128, 'Original partial evidence required')
    return {'task_id':t['id'], 'worker_id':owner['worker_id'],
            'run_id':owner['run_id'], 'generation':owner['generation'],
            'branch':COORD, 'observed_commit':pinned, 'artifacts':contents,
            **({'policy':PARTIAL_REPORT_POLICY} if has_report else {})}
