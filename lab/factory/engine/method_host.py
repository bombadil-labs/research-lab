"""Trusted adapter for optional/rollout-required method artifacts.

Reads immutable data only. The admission gateway never runs contributed methods.
"""
from pathlib import PurePosixPath
from machine import require, digest
import methods

POLICY_PATH = 'lab/factory/knowledge/methods/POLICY.json'


def rollout_source(api, source, command_type):
    if command_type not in {'claim', 'speculate'}:
        return source
    policy, blob = api.json('main', POLICY_PATH)
    if not policy or not policy.get('enabled'):
        return source
    require(policy.get('schema') == 'research-method-policy-v1' and policy.get('version') == 1,
            'Unsupported method policy')
    return {**source, 'method_policy_version': 1, 'method_policy_blob': blob}


def required_for(task, result):
    if task.get('kind') not in {'research', 'discovery', 'review', 'plan', 'synthesis'}:
        return False
    if task.get('attempts_v4'):
        attempt = next((a for a in task['attempts_v4'] if a['id'] == result.get('attempt_id')), {})
        return attempt.get('method_policy_version') == 1
    return (task.get('owner') or {}).get('method_policy_version') == 1


def source_method(api, ref, state):
    """Authorship comes from admitted state or the trusted, pinned seed registry."""
    methods.validate_ref(ref, method=True)
    document, _ = api.json(ref['commit'], ref['path'])
    require(isinstance(document, dict), 'Missing method definition')
    definition = methods.resolve_definition(document, ref)
    for task in (state or {}).get('tasks', []):
        result = task.get('result') or {}
        if (task.get('status') == 'completed' and result.get('commit') == ref['commit'] and
                result.get('methods_path') == ref['path']):
            return definition, sorted(set(task.get('authored_by', [])) | set(result.get('contributors', [])))
    index, _ = api.json('main', methods.SEED_INDEX)
    require(isinstance(index, dict) and index.get('schema') == 'research-method-seed-index-v1',
            'Method is not an admitted result or registered historical extraction')
    base = {k: ref[k] for k in ('repository', 'commit', 'path')}
    require(base in index.get('artifacts', []), 'Unregistered method definition')
    matches = [r for r in document.get('records', []) if r['method']['id'] == ref['method_id']]
    require(len(matches) == 1, 'Seed method identity')
    return definition, matches[0]['extracted_by']


def verify(api, artifact, task, result, state=None):
    path = artifact.get('methods_path')
    if not path:
        require(not required_for(task, result), 'This new run requires METHODS.json (empty extraction is valid)')
        return {}
    require(isinstance(path, str) and PurePosixPath(path).parent == PurePosixPath(artifact['result_path']).parent
            and '..' not in PurePosixPath(path).parts and '\\' not in path, 'Method artifact must stay in the exact result directory')
    bundle, _ = api.json(artifact['commit'], path)
    methods.validate_bundle(bundle)
    require(bundle['task_id'] == task['id'] and bundle['question_id'] == task['question_id'],
            'Method artifact identity mismatch')
    retrieval = bundle.get('retrieval')
    if required_for(task, result):
        require(isinstance(retrieval, dict) and retrieval.get('outcome') in
                {'candidates-found', 'no-applicable-method', 'unavailable'}, 'Explicit retrieval disposition required')
        methods.strings(retrieval.get('queries'), 'Retrieval queries', nonempty=True, limit=8)
        methods.text(retrieval.get('rationale'), 'Retrieval rationale')
        if retrieval['outcome'] != 'unavailable':
            methods.validate_ref(retrieval.get('catalog_ref'))
            catalog, _ = api.json(retrieval['catalog_ref']['commit'], retrieval['catalog_ref']['path'])
            require(isinstance(catalog, dict) and catalog.get('schema') == methods.CATALOG_SCHEMA,
                    'Missing pinned method catalog')
    vocabulary, _ = api.json('main', methods.CONCEPT_PATH)
    methods.validate_concepts(vocabulary)
    ids = {c['id'] for c in vocabulary['concepts']}
    for method in bundle.get('methods', []):
        require(set(method['concepts']) <= ids and all(x['from'] in ids and x['to'] in ids
                for x in method.get('mappings', [])), 'Unknown concepts: request a vocabulary change rather than silently merging names')
    for section in ('methods', 'uses', 'assessments'):
        for entry in bundle.get(section, []):
            for ref in entry['evidence']:
                content, _ = api.read(ref['commit'], ref['path'])
                require(isinstance(content, str) and content.strip(), 'Missing pinned method evidence')
    adopted = set()
    for use in bundle.get('uses', []):
        definition, authors = source_method(api, use['method_ref'], state)
        check = methods.preconditions(definition, use['context'])
        if use['selection'] == 'selected':
            require(check['state'] != 'inapplicable', 'Selected method violates a declared precondition')
            require(check['state'] == 'conditions-satisfied' or use['outcome'] == 'inconclusive',
                    'Unknown preconditions cannot support a successful method-use claim')
            if use['use_mode'] == 'adopted':
                adopted.update(authors)
    if task['kind'] == 'review' and adopted:
        target = next((t for t in (state or {}).get('tasks', []) if t['id'] == task['target_task']), {})
        target_authors = set(target.get('authored_by', [])) | set(task.get('target_authors', []))
        require(not adopted.intersection(target_authors),
                'Independent review cannot adopt implementation/derivation from a target contributor')
    assessments = bundle.get('assessments', [])
    if task['kind'] == 'review' and required_for(task, result):
        require(state, 'Review target state required')
        target = next((t for t in state['tasks'] if t['id'] == task['target_task']), None)
        require(target and target.get('result', {}).get('commit') == task['target_commit'],
                'Exact review target required')
        target_result = target['result']
        if target_result.get('methods_path'):
            target_bundle, _ = api.json(task['target_commit'], target_result['methods_path'])
            methods.validate_bundle(target_bundle)
            expected = [{'repository': methods.REPO, 'commit': task['target_commit'],
                         'path': target_result['methods_path'], 'method_id': m['id'],
                         'method_sha256': digest(m)} for m in target_bundle.get('methods', [])]
            require(all(ref in [a['method_ref'] for a in assessments] for ref in expected),
                    'Every new target method needs an explicit review disposition; needs-revision is valid')
    if assessments:
        require(task['kind'] == 'review' and state, 'Only an admitted review may assess a method')
        target = next((t for t in state['tasks'] if t['id'] == task['target_task']), None)
        require(target and target['result']['commit'] == task['target_commit'], 'Exact review target required')
        target_result = target['result']
        require(target_result.get('methods_path'), 'Reviewed result contains no method artifact')
        target_bundle, _ = api.json(task['target_commit'], target_result['methods_path'])
        methods.validate_bundle(target_bundle)
        defined = [{ 'repository': methods.REPO, 'commit': task['target_commit'],
                    'path': target_result['methods_path'], 'method_id': m['id'], 'method_sha256': digest(m)}
                   for m in target_bundle.get('methods', [])]
        used = [u['method_ref'] for u in target_bundle.get('uses', []) if u['selection'] == 'selected']
        # Recovery uses the actual original attempt, not the worker claiming recovery.
        reviewer = (task.get('owner') or {}).get('worker_id')
        if result.get('attempt_id'):
            reviewer = next((a['worker_id'] for a in task.get('attempts_v4', [])
                             if a['id'] == result['attempt_id']), reviewer)
        require(reviewer, 'Reviewer identity unavailable')
        for assessment in assessments:
            ref = assessment['method_ref']
            require(ref in defined + used, 'Assessment escapes the exact reviewed artifact and its used methods')
            definition, authors = source_method(api, ref, state)
            require(reviewer not in authors, 'Independent method assessment cannot be self review')
            if assessment['verdict'] == 'supported-within-scope':
                require(assessment['scope'] == definition['scope'], 'Support must explicitly cover the exact declared scope; narrow the method in a new version')
    return {'methods_validated': True, 'method_assessments_verified': bool(assessments),
            'method_contributors': sorted(adopted)}


def project(api, state):
    index, _ = api.json('main', methods.SEED_INDEX)
    if not index:
        return None
    require(index.get('schema') == 'research-method-seed-index-v1', 'Seed index schema')
    vocabulary, _ = api.json('main', methods.CONCEPT_PATH)
    records = []
    for ref in index.get('artifacts', []):
        methods.validate_ref(ref)
        document, _ = api.json(ref['commit'], ref['path'])
        methods.definitions(document)
        for entry in document['records']:
            records.append({'artifact': ref, 'task_id': 'retrospective:prior-runs',
                            'contributors': entry['extracted_by'],
                            'attribution': 'historical extraction; original-result reviews do not assess this method definition',
                            'bundle': {'schema': methods.BUNDLE_SCHEMA, 'task_id': 'retrospective:prior-runs',
                                       'question_id': 'method-memory', 'methods': [entry['method']]}})
    for task in state['tasks']:
        result = task.get('result') or {}
        if task.get('status') != 'completed' or not result.get('methods_path'):
            continue
        require(result.get('methods_validated') is True, 'Unverified method sidecar in accepted state')
        bundle, _ = api.json(result['commit'], result['methods_path'])
        records.append({'artifact': {'repository': methods.REPO, 'commit': result['commit'], 'path': result['methods_path']},
                        'task_id': task['id'], 'contributors': task.get('authored_by', []),
                        'attribution': 'accepted task artifact; assessment remains a separate scoped assertion',
                        'assessments_verified': result.get('method_assessments_verified') is True, 'bundle': bundle})
    catalog = methods.project(records, vocabulary)
    old, sha = api.json('research/project-coordination', methods.CATALOG_PATH)
    if old != catalog:
        api.put('research/project-coordination', methods.CATALOG_PATH, catalog, sha,
                'knowledge: project methods, concepts and attributed use evidence')
    return catalog
