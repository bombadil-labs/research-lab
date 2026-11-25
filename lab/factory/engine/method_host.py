"""Trusted adapter for optional/rollout-required method artifacts.

Reads immutable data only. The admission gateway never runs contributed methods.
"""
from pathlib import PurePosixPath
from machine import require, digest
from repository_identity import same_ref
import methods
import method_routes
import method_cartography

POLICY_PATH = 'lab/factory/knowledge/methods/POLICY.json'


def rollout_source(api, source, command_type):
    if command_type not in {'claim', 'speculate'}:
        return source
    policy, blob = api.json('main', POLICY_PATH)
    if not policy or not policy.get('enabled'):
        return source
    require(policy.get('schema') == 'research-method-policy-v1' and type(policy.get('version')) is int
            and policy['version'] in {1, 2},
            'Unsupported method policy')
    return {**source, 'method_policy_version': policy['version'], 'method_policy_blob': blob}


def policy_version_for(task, result):
    if task.get('kind') not in {'research', 'discovery', 'review', 'plan', 'synthesis', 'maintenance'}:
        return None
    if task.get('attempts_v4'):
        attempt = next((a for a in task['attempts_v4'] if a['id'] == result.get('attempt_id')), {})
        return attempt.get('method_policy_version')
    return (task.get('owner') or {}).get('method_policy_version')


def required_for(task, result):
    return policy_version_for(task, result) in {1, 2}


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
    require(any(same_ref(base, registered) for registered in index.get('artifacts', [])), 'Unregistered method definition')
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
                for x in method.get('mappings', []) + method.get('transports', [])),
                'Unknown concepts: request a vocabulary change rather than silently merging names')
    for section in ('methods', 'uses', 'assessments'):
        for entry in bundle.get(section, []):
            for ref in entry['evidence']:
                content, _ = api.read(ref['commit'], ref['path'])
                require(isinstance(content, str) and content.strip(), 'Missing pinned method evidence')
    adopted = set()
    derived_contributors = set()
    definitions = {}
    assessment_cache = None
    def review_state(ref, definition):
        nonlocal assessment_cache
        if assessment_cache is None:
            assessment_cache = []
            for reviewed in (state or {}).get('tasks', []):
                accepted = reviewed.get('result') or {}
                if (reviewed.get('status') == 'completed' and reviewed.get('kind') in {'review','maintenance'} and
                        accepted.get('method_assessments_verified') is True and accepted.get('methods_path')):
                    assessed_bundle, _ = api.json(accepted['commit'], accepted['methods_path'])
                    methods.validate_bundle(assessed_bundle)
                    assessment_cache.extend(assessed_bundle.get('assessments', []))
        verdicts = {a['verdict'] for a in assessment_cache if same_ref(a['method_ref'], ref) and
                    (a['verdict'] != 'supported-within-scope' or a['scope'] == definition['scope'])}
        return ('conflicting-assessments' if len(verdicts) > 1 else
                next(iter(verdicts)) if verdicts else 'unassessed-extraction')
    def resolve(ref):
        key = methods.method_key(ref)
        if key not in definitions:
            definitions[key] = source_method(api, ref, state)
        return definitions[key]
    for method in bundle.get('methods', []):
        for transport in method.get('transports', []):
            method_routes.combined_requirements(method, transport)
        if method.get('revision_of'):
            _, authors = resolve(method['revision_of'])
            derived_contributors.update(authors)
        if method.get('composition'):
            def resolve_component(ref):
                definition, authors = resolve(ref)
                adopted.update(authors)
                return definition, review_state(ref, definition)
            method_routes.verify_composition(method, resolve_component)
    for use in bundle.get('uses', []):
        definition, authors = resolve(use['method_ref'])
        check = methods.preconditions(definition, use['context'])
        if use['selection'] == 'selected':
            require(check['state'] != 'inapplicable', 'Selected method violates a declared precondition')
            require(check['state'] == 'conditions-satisfied' or use['outcome'] == 'inconclusive',
                    'Unknown preconditions cannot support a successful method-use claim')
            if use['use_mode'] == 'adopted':
                adopted.update(authors)
    cartography = bundle.get('cartography')
    if policy_version_for(task, result) == 2:
        require(cartography is not None, 'This new run requires an explicit cartography disposition; no-change is valid')
    if cartography is not None:
        for ref in method_cartography.evidence(cartography):
            content, _ = api.read(ref['commit'], ref['path'])
            require(isinstance(content, str) and content.strip(), 'Missing pinned cartographic evidence')
        uses = {u['id']: u for u in bundle.get('uses', [])}
        for transition in cartography['transitions']:
            require(transition['before']['representation'] in ids and
                    ('after' not in transition or transition['after']['representation'] in ids),
                    'Unknown cartographic representation')
            if transition['kind'] != 'application':
                continue
            use = uses[transition['use_id']]
            definition, _ = resolve(use['method_ref'])
            tid = transition.get('transport_id')
            if tid is not None or definition.get('transports'):
                require(any(t['id'] == tid for t in definition.get('transports', [])),
                        'Application must name its exact declared transport')
                # This validates a claimed compatible application, not the truth of
                # the observations. A counterexample is a blocked application with
                # an immutable receipt and a revealed constraint.
                if transition['status'] == 'observed':
                    facts = transition['before']['facts']
                    for key in set(facts) & set(use['context']):
                        require(type(facts[key]) is type(use['context'][key]) and facts[key] == use['context'][key],
                                'Application contradicts its method-use context')
                    route = {'schema': method_routes.ROUTE_SCHEMA, 'initial': transition['before'],
                             'goal': transition['after'], 'steps': [{'method_ref': use['method_ref'], 'transport_id': tid}]}
                    checked = method_routes.check_route(route, lambda _: (definition, 'unassessed-extraction'))
                    require(checked['status'] == 'compatible' and digest(checked['final']) == digest(transition['after']),
                            'Reported application contradicts declared transport; retain a breakdown and constraint')
    exact_refs = task.get('target_methods')
    is_audit = task['kind'] == 'maintenance' and task.get('mode') == 'audit'
    target = next((t for t in (state or {}).get('tasks', []) if t['id'] == task.get('target_task')), None)
    target_authors = set((target or {}).get('authored_by', [])) | set(task.get('target_authors', []))
    if exact_refs:
        for ref in exact_refs:
            _, authors = source_method(api, ref, state)
            target_authors.update(authors)
    if (task['kind'] == 'review' or is_audit) and adopted:
        require(not adopted.intersection(target_authors),
                'Independent review cannot adopt implementation/derivation from a target contributor')
    assessments = bundle.get('assessments', [])
    defined = []; used = []
    if exact_refs:
        defined = exact_refs
    elif task['kind'] == 'review' and (required_for(task, result) or assessments):
        require(state and target and target.get('result', {}).get('commit') == task['target_commit'],
                'Exact review target required')
        target_result = target['result']
        if target_result.get('methods_path'):
            target_bundle, _ = api.json(task['target_commit'], target_result['methods_path'])
            methods.validate_bundle(target_bundle)
            defined = [{'repository': methods.REPO, 'commit': task['target_commit'],
                        'path': target_result['methods_path'], 'method_id': m['id'],
                        'method_sha256': digest(m)} for m in target_bundle.get('methods', [])]
            used = [u['method_ref'] for u in target_bundle.get('uses', []) if u['selection'] == 'selected']
    if task['kind'] == 'review' and (required_for(task, result) or exact_refs):
        require(all(any(same_ref(ref, a['method_ref']) for a in assessments) for ref in defined),
                'Every new target method needs an explicit review disposition; needs-revision is valid')
    if assessments:
        require((task['kind'] == 'review' or is_audit) and state,
                'Only an admitted exact review or existing-evidence audit may assess a method')
        # Recovery uses the actual original attempt, not the operational rescuer.
        reviewer = (task.get('owner') or {}).get('worker_id')
        if result.get('attempt_id'):
            reviewer = next((a['worker_id'] for a in task.get('attempts_v4', [])
                             if a['id'] == result['attempt_id']), reviewer)
        require(reviewer, 'Reviewer identity unavailable')
        for assessment in assessments:
            ref = assessment['method_ref']
            require(any(same_ref(ref, allowed) for allowed in defined + used),
                    'Assessment escapes the exact reviewed artifact and its used methods')
            definition, authors = source_method(api, ref, state)
            require(reviewer not in authors and reviewer not in task.get('target_authors', []),
                    'Independent method assessment cannot be self review')
            if assessment['verdict'] == 'supported-within-scope':
                require(assessment['scope'] == definition['scope'],
                        'Support must explicitly cover the exact declared scope; narrow the method in a new version')
    verified = {'methods_validated': True, 'method_assessments_verified': bool(assessments),
                'method_contributors': sorted(adopted | derived_contributors)}
    if cartography is not None:
        verified['method_cartography_validated'] = True
    return verified


def project(api, state, *, write=True):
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
        if bundle.get('cartography') is not None:
            require(result.get('method_cartography_validated') is True,
                    'Unverified cartography in accepted state')
        records.append({'artifact': {'repository': methods.REPO, 'commit': result['commit'], 'path': result['methods_path']},
                        'task_id': task['id'], 'contributors': task.get('authored_by', []),
                        'attribution': 'accepted task artifact; assessment remains a separate scoped assertion',
                        'assessments_verified': result.get('method_assessments_verified') is True, 'bundle': bundle})
    catalog = methods.project(records, vocabulary)
    old, sha = api.json('research/project-coordination', methods.CATALOG_PATH)
    if write and old != catalog:
        api.put('research/project-coordination', methods.CATALOG_PATH, catalog, sha,
                'knowledge: project methods, concepts and attributed use evidence')
    return catalog
