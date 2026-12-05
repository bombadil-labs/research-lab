"""Versioned method memory and guarded, advisory retrieval.

Definitions, independent assessments, and use observations are separate records.
Nothing here executes contributed code, authorizes work, or treats an analogy as
an equivalence. Costs that were not measured stay unknown.
"""
from __future__ import annotations

import argparse
import json
import math
import re
import unicodedata
from pathlib import PurePosixPath, Path

from machine import require, digest, SHA
from repository_identity import PROVENANCE_REPOSITORY, is_lab_repository, identity_ref

# Stable identity namespace for existing derived evidence; not the API locator.
REPO = PROVENANCE_REPOSITORY
BUNDLE_SCHEMA = 'research-method-bundle-v1'
CATALOG_SCHEMA = 'research-method-catalog-v1'
SEED_INDEX = 'lab/factory/knowledge/methods/seed-index.json'
CONCEPT_PATH = 'lab/factory/knowledge/methods/CONCEPTS.json'
CATALOG_PATH = 'lab/factory/knowledge/METHODS.json'
KINDS = {'algorithm', 'proof-technique', 'diagnostic', 'search-heuristic', 'workflow'}
MAPPINGS = {'exact-representation', 'one-way-reduction', 'lossy-summary', 'analogy'}
ANCHORS = {'implements', 'uses', 'related', 'contrast'}
PHASES = ('discovery', 'retrieval', 'adaptation', 'execution', 'validation')
OUTCOMES = {'useful-positive', 'useful-negative', 'no-gain', 'inconclusive', 'inapplicable'}
KEY = re.compile(r'^[A-Za-z0-9][A-Za-z0-9_.:/-]{0,159}$')
# These words alone do not establish lexical relevance. Explicit names,
# concepts and algorithm anchors still use the complete normalized query.
FUNCTION_WORDS = frozenset('''a an the and or but if then than as at by for from in
    into of on onto to up upon with without about after before between through
    is are was were be been being do does did have has had can could may might
    must shall should will would i me my mine we us our ours you your yours he
    him his she her hers it its they them their theirs this that these those
    there here who whom whose what which when where why how not no nor so also
    all any both each either neither every more most other others some such
    just only very too'''.split())


def text(value, label):
    require(isinstance(value, str) and 0 < len(value.strip()) <= 16000, label + ' required')


def strings(value, label, nonempty=False, limit=64):
    require(isinstance(value, list) and len(value) <= limit and
            (value or not nonempty) and all(isinstance(x, str) and x.strip() for x in value), label)
    require(len(set(value)) == len(value), label + ' contains duplicates')


def validate_ref(ref, method=False):
    require(isinstance(ref, dict) and is_lab_repository(ref.get('repository')), 'Private lab evidence required')
    require(isinstance(ref.get('commit'), str) and SHA.fullmatch(ref['commit']), 'Immutable commit required')
    path = ref.get('path', '')
    require(isinstance(path, str) and path.startswith(('lab/', 'runs/')) and
            '..' not in PurePosixPath(path).parts and '\\' not in path and
            not path.endswith('/'), 'Unsafe method evidence path')
    if method:
        text(ref.get('method_id'), 'Method ID')
        require(isinstance(ref.get('method_sha256'), str) and
                re.fullmatch('[0-9a-f]{64}', ref['method_sha256']), 'Exact method content digest required')
    return ref


def refs(value):
    require(isinstance(value, list) and 0 < len(value) <= 64, 'Bounded immutable evidence required')
    for ref in value:
        validate_ref(ref)


def validate_concepts(document):
    require(isinstance(document, dict) and document.get('schema') == 'research-concepts-v1', 'Concept schema')
    concepts = document.get('concepts')
    require(isinstance(concepts, list) and len(concepts) <= 500, 'Bounded concept vocabulary')
    ids = set()
    for c in concepts:
        require(isinstance(c, dict) and isinstance(c.get('id'), str) and KEY.fullmatch(c['id']) and
                c['id'] not in ids, 'Unique concept ID')
        ids.add(c['id'])
        text(c.get('label'), 'Concept label')
        strings(c.get('aliases', []), 'Concept aliases')
        strings(c.get('broader', []), 'Broader concepts')
    require(all(p in ids for c in concepts for p in c.get('broader', [])), 'Unresolved broader concept')
    graph = {c['id']: c.get('broader', []) for c in concepts}
    def visit(cid, stack):
        require(cid not in stack, 'Concept hierarchy cycle')
        for parent in graph[cid]:
            visit(parent, stack | {cid})
    for cid in ids:
        visit(cid, set())
    return document


def validate_method(method):
    require(isinstance(method, dict) and isinstance(method.get('id'), str) and
            KEY.fullmatch(method['id']), 'Stable method ID required')
    for name in ('title', 'purpose', 'scope', 'procedure', 'inputs', 'outputs'):
        text(method.get(name), name)
    require(method.get('kind') in KINDS, 'Method kind')
    for name in ('concepts', 'assumptions', 'limitations', 'failure_modes'):
        strings(method.get(name), name, nonempty=True)
    strings(method.get('aliases', []), 'Method aliases')
    refs(method.get('evidence'))
    if 'revision_of' in method:
        validate_ref(method['revision_of'], method=True)
        require(method.get('revision_relation') in {'qualifies','corrects-summary','candidate-transfer'},
                'Explicit immutable revision relation')
    require(method.get('evidence_level') in {'existing-source-proof', 'written-argument',
            'exact-finite-test', 'numeric-diagnostic', 'literature-synthesis', 'hypothesis', 'operational'},
            'Method evidence classification required')
    guards = method.get('preconditions')
    require(isinstance(guards, list) and 0 < len(guards) <= 32, 'Explicit preconditions required')
    keys = set()
    for guard in guards:
        require(isinstance(guard, dict) and isinstance(guard.get('key'), str) and
                KEY.fullmatch(guard['key']) and guard['key'] not in keys, 'Unique precondition key')
        keys.add(guard['key'])
        require('equals' in guard and type(guard['equals']) in {bool, int, str}, 'Literal guard value required')
        text(guard.get('meaning'), 'Precondition meaning')
    mappings = method.get('mappings', [])
    require(isinstance(mappings, list) and len(mappings) <= 12, 'Bounded mappings')
    for mapping in mappings:
        require(isinstance(mapping, dict) and mapping.get('relation') in MAPPINGS, 'Explicit mapping semantics')
        for key in ('from', 'to', 'meaning'):
            text(mapping.get(key), 'Mapping ' + key)
        for key in ('preserves', 'loses'):
            strings(mapping.get(key), 'Mapping ' + key)
        require(mapping['preserves'] or mapping['loses'] or mapping['relation'] == 'analogy',
                'Mapping must state what it preserves or loses')
    anchors = method.get('algorithm_anchors', [])
    require(isinstance(anchors, list) and len(anchors) <= 16, 'Bounded algorithm anchors')
    for anchor in anchors:
        for key in ('id', 'name', 'note'):
            text(anchor.get(key), 'Algorithm ' + key)
        strings(anchor.get('aliases', []), 'Algorithm aliases')
        require(anchor.get('relationship') in ANCHORS, 'Algorithm relationship must distinguish use from resemblance')
    from method_routes import validate_method as validate_transport_method
    validate_transport_method(method)
    return method


def validate_costs(costs):
    require(isinstance(costs, dict) and set(costs) <= set(PHASES), 'Separate cost phases')
    for phase in costs.values():
        require(isinstance(phase, dict), 'Cost phase must be an object')
        for name, value in phase.items():
            text(name, 'Cost metric name')
            require(value is None or (type(value) in {int, float} and math.isfinite(value) and value >= 0),
                    'Measured nonnegative costs or explicit null required')
    return costs


def validate_use(use):
    require(isinstance(use, dict), 'Method use object')
    text(use.get('id'), 'Use ID')
    validate_ref(use.get('method_ref'), method=True)
    require(use.get('selection') in {'selected', 'declined'}, 'Selection disposition')
    require(use.get('use_mode') in {'reference', 'adopted'}, 'Reference or adopted implementation/derivation required')
    require(use.get('outcome') in OUTCOMES, 'Use outcome')
    text(use.get('rationale'), 'Use rationale')
    text(use.get('scope'), 'Use scope')
    require(isinstance(use.get('context'), dict), 'Observed preconditions required')
    refs(use.get('evidence'))
    validate_costs(use.get('costs'))
    if use.get('baseline') is not None:
        baseline = use['baseline']
        require(isinstance(baseline, dict), 'Baseline object')
        validate_ref(baseline.get('artifact'))
        text(baseline.get('comparison_scope'), 'Matched comparison scope')
    return use


def validate_bundle(bundle):
    require(isinstance(bundle, dict) and bundle.get('schema') == BUNDLE_SCHEMA, 'Method bundle schema')
    for key in ('task_id', 'question_id'):
        text(bundle.get(key), key)
    for key in ('methods', 'uses', 'assessments'):
        require(isinstance(bundle.get(key, []), list) and len(bundle.get(key, [])) <= 24, 'Bounded ' + key)
    methods = bundle.get('methods', [])
    require(all(isinstance(m, dict) for m in methods), 'Method entries must be objects')
    require(len({m.get('id') for m in methods}) == len(methods), 'Duplicate method IDs')
    for method in methods:
        validate_method(method)
    uses = bundle.get('uses', [])
    require(all(isinstance(u, dict) for u in uses), 'Use entries must be objects')
    require(len({u.get('id') for u in uses}) == len(uses), 'Duplicate use IDs')
    for use in uses:
        validate_use(use)
    for assessment in bundle.get('assessments', []):
        require(isinstance(assessment, dict), 'Method assessment object')
        validate_ref(assessment.get('method_ref'), method=True)
        require(assessment.get('verdict') in {'supported-within-scope', 'needs-revision', 'rejected'}, 'Method verdict')
        text(assessment.get('scope'), 'Assessment scope')
        text(assessment.get('rationale'), 'Assessment rationale')
        refs(assessment.get('evidence'))
    if 'cartography' in bundle:
        from method_cartography import validate
        validate(bundle['cartography'], uses)
    return bundle


def definitions(document):
    require(isinstance(document, dict), 'Method definition document required')
    if document.get('schema') == BUNDLE_SCHEMA:
        return validate_bundle(document).get('methods', [])
    require(document.get('schema') == 'research-method-seeds-v1', 'Method definition document required')
    records = document.get('records')
    require(isinstance(records, list) and len(records) <= 128, 'Bounded seed records')
    for record in records:
        require(isinstance(record, dict) and 'method' in record, 'Seed record object')
        validate_method(record['method'])
        strings(record.get('extracted_by'), 'Extraction contributors', nonempty=True)
    require(len({r['method']['id'] for r in records}) == len(records), 'Duplicate seed method IDs')
    return [r['method'] for r in records]


def resolve_definition(document, ref):
    validate_ref(ref, method=True)
    matches = [m for m in definitions(document) if m['id'] == ref['method_id']]
    require(len(matches) == 1 and digest(matches[0]) == ref['method_sha256'], 'Method definition/digest mismatch')
    return matches[0]


def preconditions(method, context):
    require(isinstance(context, dict), 'Task context object')
    mismatched, unknown = [], []
    for guard in method['preconditions']:
        key = guard['key']
        if key not in context or context[key] is None:
            unknown.append(key)
        elif type(context[key]) is not type(guard['equals']) or context[key] != guard['equals']:
            mismatched.append(key)
    return {'state': 'inapplicable' if mismatched else 'needs-preconditions' if unknown else 'conditions-satisfied',
            'mismatched': mismatched, 'unknown': unknown}


def cost_totals(use):
    """No unknown phase becomes a free zero; units are never combined."""
    costs = use.get('costs', {})
    metrics = sorted({k for phase in costs.values() for k in phase})
    return {metric: sum(costs[p][metric] for p in PHASES)
            if all(costs.get(p, {}).get(metric) is not None for p in PHASES) else None
            for metric in metrics}


def method_key(ref):
    return 'method:' + digest(identity_ref(ref))


def project(records, concepts, *, include_operation_cards=True):
    records = list(records)
    validate_concepts(concepts)
    methods, uses, assessments = {}, {}, {}
    concept_ids = {c['id'] for c in concepts['concepts']}
    for record in records:
        bundle = validate_bundle(record['bundle'])
        artifact = validate_ref(record['artifact'])
        origin = {k: record[k] for k in ('artifact', 'task_id', 'contributors', 'attribution') if k in record}
        for method in bundle.get('methods', []):
            require(set(method['concepts']) <= concept_ids, 'Unknown method concepts')
            require(all(m['from'] in concept_ids and m['to'] in concept_ids for m in method.get('mappings', [])),
                    'Unknown mapping endpoint concept')
            require(all(t['from'] in concept_ids and t['to'] in concept_ids for t in method.get('transports', [])),
                    'Unknown transport endpoint concept')
            ref = {**artifact, 'method_id': method['id'], 'method_sha256': digest(method)}
            key = method_key(ref)
            entry = {'revision_id': key, 'definition_ref': ref, 'method': method, 'origin': origin,
                     'review_state': 'unassessed-extraction', 'assessments': []}
            require(key not in methods or methods[key] == entry, 'Conflicting provenance for one exact method definition')
            methods[key] = entry
        for use in bundle.get('uses', []):
            entry = {'use': use, 'origin': origin, 'cost_totals': cost_totals(use)}
            uses['use:' + digest(entry)] = entry
        # Host checks independence and exact target; a worker-supplied verdict alone is inert.
        for assessment in bundle.get('assessments', []):
            entry = {'assessment': assessment, 'origin': origin,
                     'independence_verified': record.get('assessments_verified') is True}
            assessments['assessment:' + digest(entry)] = entry
    unresolved = []
    for key, entry in sorted(assessments.items()):
        target = methods.get(method_key(entry['assessment']['method_ref']))
        if target is None:
            unresolved.append({'id': key, 'kind': 'assessment-target', 'ref': entry['assessment']['method_ref']})
        else:
            target['assessments'].append({'id': key, **entry})
    for method in methods.values():
        verdicts = {a['assessment']['verdict'] for a in method['assessments']
                    if a['independence_verified'] and
                    (a['assessment']['verdict'] != 'supported-within-scope' or
                     a['assessment']['scope'] == method['method']['scope'])}
        method['review_state'] = ('conflicting-assessments' if len(verdicts) > 1 else
                                  next(iter(verdicts)) if verdicts else 'unassessed-extraction')
    for key, entry in sorted(uses.items()):
        target = methods.get(method_key(entry['use']['method_ref']))
        if target is None:
            unresolved.append({'id': key, 'kind': 'use-target', 'ref': entry['use']['method_ref']})
        else:
            entry['precondition_check'] = preconditions(target['method'], entry['use']['context'])
    for method in methods.values():
        for step in method['method'].get('composition', {}).get('steps', []):
            if method_key(step['method_ref']) not in methods:
                unresolved.append({'id': method['revision_id'], 'kind': 'composition-component',
                                   'ref': step['method_ref']})
    from method_cartography import project as project_cartography
    result = {'schema': CATALOG_SCHEMA, 'authority': 'none', 'inference': 'none',
              'concepts': concepts['concepts'], 'methods': [methods[k] for k in sorted(methods)],
              'uses': [{'id': k, **uses[k]} for k in sorted(uses)],
              'assessments': [{'id': k, **assessments[k]} for k in sorted(assessments)],
              'unresolved_references': unresolved,
              'cartography': project_cartography(records),
              'cost_warning': 'Historical unmeasured costs are unknown. No aggregate improvement is inferred.'}
    if include_operation_cards:
        from operation_cards import project as project_operations
        result['operation_repertoire'] = project_operations(result)
    result['content_sha256'] = digest(result)
    return result


def normalize(value):
    value = unicodedata.normalize('NFKD', value.casefold())
    return ' '.join(re.findall(r'[a-z0-9]+', ''.join(c for c in value if not unicodedata.combining(c))))


def search(catalog, query='', *, context=None, concepts=(), source=None, target=None,
           relation=None, reviewed_only=False, include_inapplicable=False, limit=5,
           structural=False):
    require(catalog.get('schema') == CATALOG_SCHEMA, 'Method catalog schema')
    require(type(limit) is int and 1 <= limit <= 50, 'Bounded result limit')
    require(relation is None or relation in MAPPINGS, 'Unknown mapping relation')
    context = context or {}
    vocabulary = {c['id']: c for c in catalog['concepts']}
    aliases = {}
    for cid, concept in vocabulary.items():
        for term in [cid, concept['label'], *concept.get('aliases', [])]:
            aliases.setdefault(normalize(term), set()).add(cid)
    def resolve(term):
        return aliases.get(normalize(term), set())
    def ancestors(cid, visited=None):
        visited = set() if visited is None else visited
        if cid in visited:
            return visited
        visited.add(cid)
        for p in vocabulary.get(cid, {}).get('broader', []):
            ancestors(p, visited)
        return visited
    required = [resolve(term) for term in concepts]
    if any(not c for c in required) or (source and not resolve(source)) or (target and not resolve(target)):
        return []
    q = normalize(query); words = set(q.split())
    query_concepts = {cid for term, ids in aliases.items() if term and set(term.split()) <= words for cid in ids}
    output = []
    for entry in catalog['methods']:
        method = entry['method']; check = preconditions(method, context)
        if check['state'] == 'inapplicable' and not include_inapplicable:
            continue
        if reviewed_only and entry['review_state'] != 'supported-within-scope':
            continue
        expanded = set().union(*(ancestors(c) for c in method['concepts']))
        if any(not expanded.intersection(ids) for ids in required):
            continue
        mappings = [m for m in method.get('mappings', []) if
                    (not source or ancestors(m['from']).intersection(resolve(source))) and
                    (not target or ancestors(m['to']).intersection(resolve(target))) and
                    (not relation or m['relation'] == relation)]
        if (source or target or relation) and not mappings:
            continue
        hay = normalize(' '.join([method['title'], method['purpose'], *method.get('aliases', [])]))
        if structural:
            from operation_cards import structural_text
            hay += ' ' + normalize(structural_text(method))
        lexical_matches = words.intersection(hay.split())
        matching_concepts = query_concepts.intersection(expanded)
        score = len(lexical_matches) + 4 * len(matching_concepts)
        matched_anchors = []
        for anchor in method.get('algorithm_anchors', []):
            if any(normalize(term) and set(normalize(term).split()) <= words
                   for term in [anchor['name'], *anchor.get('aliases', [])]):
                matched_anchors.append(anchor)
                score += 12 if anchor['relationship'] in {'implements', 'uses'} else 3
        exact_name = q and any(q == normalize(name) for name in
                               [method['title'], *method.get('aliases', [])])
        # Keep queryless browsing distinct from a supplied, uninformative query.
        # Retain the existing score/tie order among candidates with evidence;
        # a raw score floor would discard useful short queries such as hashable.
        if query and not (lexical_matches - FUNCTION_WORDS or matching_concepts or
                          matched_anchors or exact_name):
            continue
        output.append({'revision_id': entry['revision_id'], 'definition_ref': entry['definition_ref'],
                       'title': method['title'], 'score': score, 'review_state': entry['review_state'],
                       'preconditions': check, 'matching_concepts': sorted(matching_concepts),
                       'unknown_preconditions': [
                           {k: guard[k] for k in ('key', 'equals', 'meaning')}
                           for guard in method['preconditions'] if guard['key'] in check['unknown']],
                       'algorithm_anchors': matched_anchors, 'mappings': mappings if source or target or relation else method.get('mappings', []),
                       'authority': 'advisory-only', 'limitations': method['limitations']})
        output[-1]['transports'] = method.get('transports', [])
        output[-1]['composition'] = method.get('composition')
    return sorted(output, key=lambda x: (-x['score'], x['title'], x['revision_id']))[:limit]


def extend_graph(graph, catalog):
    """Keep existing claim projection semantics; add attributed method/concept nodes."""
    graph = json.loads(json.dumps(graph))
    nodes = {n['id']: n for n in graph['nodes']}
    assertions = {a['id']: a for a in graph['assertions']}
    for c in catalog['concepts']:
        nodes['concept:' + c['id']] = {'id': 'concept:' + c['id'], 'kind': 'Concept', **c, 'concept_id': c['id']}
        nodes['concept:' + c['id']]['id'] = 'concept:' + c['id']
        for parent in c.get('broader', []):
            a = {'predicate': 'broader_concept', 'roles': {'narrower': ['concept:' + c['id']],
                 'broader': ['concept:' + parent]}, 'scope': 'Retrieval vocabulary hierarchy'}
            aid = 'assertion:' + digest(a); assertions[aid] = {'id': aid, **a}
    for entry in catalog['methods']:
        mid = entry['revision_id']; method = entry['method']
        nodes[mid] = {'id': mid, 'kind': 'MethodRevision', **entry}
        if method.get('revision_of'):
            prior=method_key(method['revision_of'])
            nodes.setdefault(prior,{'id':prior,'kind':'UnresolvedMethod','ref':method['revision_of']})
            a={'predicate':'method_revision_relation','roles':{'revision':[mid],'prior':[prior]},
               'relationship':method['revision_relation'],'scope':method['scope'],
               'evidence':[entry['definition_ref']],
               'authority':'attributed revision relation; no automatic replacement or support'}
            aid='assertion:'+digest(a);assertions[aid]={'id':aid,**a}
        for cid in method['concepts']:
            a = {'predicate': 'indexed_by', 'roles': {'method': [mid], 'concept': ['concept:' + cid]},
                 'scope': 'Retrieval index, not mathematical equivalence', 'evidence': [entry['definition_ref']]}
            aid = 'assertion:' + digest(a); assertions[aid] = {'id': aid, **a}
        for mapping in method.get('mappings', []):
            a = {'predicate': 'representation_mapping', 'roles': {'method': [mid],
                 'from': ['concept:' + mapping['from']], 'to': ['concept:' + mapping['to']]},
                 'scope': method['scope'], 'mapping': mapping, 'evidence': [entry['definition_ref']]}
            aid = 'assertion:' + digest(a); assertions[aid] = {'id': aid, **a}
        for transport in method.get('transports', []):
            a = {'predicate': 'transport_contract', 'roles': {'method': [mid],
                 'from': ['concept:' + transport['from']], 'to': ['concept:' + transport['to']]},
                 'scope': method['scope'], 'transport': transport, 'evidence': [entry['definition_ref']],
                 'authority': 'advisory-only'}
            aid = 'assertion:' + digest(a); assertions[aid] = {'id': aid, **a}
        for i, step in enumerate(method.get('composition', {}).get('steps', [])):
            target = method_key(step['method_ref'])
            nodes.setdefault(target, {'id': target, 'kind': 'UnresolvedMethod', 'ref': step['method_ref']})
            a = {'predicate': 'composed_from', 'roles': {'method': [mid], 'component': [target]},
                 'step': i + 1, 'transport_id': step['transport_id'], 'scope': method['scope'],
                 'evidence': [entry['definition_ref']], 'authority': 'none'}
            aid = 'assertion:' + digest(a); assertions[aid] = {'id': aid, **a}
        for anchor in method.get('algorithm_anchors', []):
            algid = 'algorithm:' + anchor['id']
            existing = nodes.get(algid, {})
            nodes[algid] = {'id': algid, 'kind': 'NamedAlgorithm', 'algorithm_id': anchor['id'],
                            'names': sorted(set(existing.get('names', [])) | {anchor['name']}),
                            'aliases': sorted(set(existing.get('aliases', [])) | set(anchor.get('aliases', [])))}
            a = {'predicate': 'algorithm_anchor', 'roles': {'method': [mid], 'algorithm': [algid]},
                 'relationship': anchor['relationship'], 'scope': method['scope'], 'note': anchor['note'],
                 'evidence': [entry['definition_ref']]}
            aid = 'assertion:' + digest(a); assertions[aid] = {'id': aid, **a}
    for entry in catalog['uses']:
        nodes[entry['id']] = {'kind': 'MethodUse', **entry}
    for entry in catalog['assessments']:
        nodes[entry['id']] = {'kind': 'MethodAssessment', **entry}
    for collection, field, predicate in ((catalog['uses'], 'use', 'used_method'),
                                         (catalog['assessments'], 'assessment', 'assessed_method')):
        for entry in collection:
            target = method_key(entry[field]['method_ref'])
            if target not in nodes:
                nodes[target] = {'id': target, 'kind': 'UnresolvedMethod', 'ref': entry[field]['method_ref']}
            a = {'predicate': predicate, 'roles': {'record': [entry['id']], 'method': [target]},
                 'scope': entry[field]['scope'], 'evidence': entry[field]['evidence']}
            aid = 'assertion:' + digest(a); assertions[aid] = {'id': aid, **a}
    from method_cartography import extend_graph as extend_cartography
    extend_cartography(nodes, assertions, catalog)
    if 'operation_repertoire' in catalog:
        from operation_cards import extend_graph as extend_operations
        extend_operations(nodes, assertions, catalog)
    graph.update(nodes=[nodes[k] for k in sorted(nodes)], assertions=[assertions[k] for k in sorted(assertions)],
                 methods_digest=catalog['content_sha256'])
    graph.pop('content_sha256', None)
    graph['content_sha256'] = digest(graph)
    return graph


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('catalog'); parser.add_argument('--query', default='')
    parser.add_argument('--concept', action='append', default=[])
    parser.add_argument('--from', dest='source'); parser.add_argument('--to', dest='target')
    parser.add_argument('--relation', choices=sorted(MAPPINGS))
    parser.add_argument('--context', default='{}', help='JSON observed applicability facts')
    parser.add_argument('--reviewed-only', action='store_true'); parser.add_argument('--limit', type=int, default=5)
    actions = parser.add_mutually_exclusive_group()
    actions.add_argument('--check-route', help='JSON file with an explicit pinned route')
    actions.add_argument('--compose-route', help='Return an unregistered candidate with its full expansion')
    actions.add_argument('--find-routes', help='JSON file with initial/goal states and optional bounded budgets')
    actions.add_argument('--interchanges', help='State-sensitive interchange hints with a separate sparse-route lane')
    actions.add_argument('--operation-cards', action='store_true',
                         help='Optional structural views of exact methods, with their original conditions and evidence')
    args = parser.parse_args()
    catalog = json.loads(Path(args.catalog).read_text())
    if args.check_route or args.compose_route or args.find_routes or args.interchanges:
        import method_routes as routes
        request = json.loads(Path(args.check_route or args.compose_route or args.find_routes or args.interchanges).read_text())
        if args.find_routes or args.interchanges:
            action = routes.interchanges if args.interchanges else routes.find_routes
            output = action(catalog, **request, reviewed_only=args.reviewed_only)
        else:
            action = routes.candidate if args.compose_route else routes.check_route
            output = action(request, routes.catalog_resolver(catalog), reviewed_only=args.reviewed_only)
    elif args.operation_cards:
        import operation_cards
        output = operation_cards.search(catalog, args.query, context=json.loads(args.context),
                                        concepts=args.concept, source=args.source, target=args.target,
                                        relation=args.relation, reviewed_only=args.reviewed_only, limit=args.limit)
    else:
        output = search(catalog, args.query, context=json.loads(args.context), concepts=args.concept,
                        source=args.source, target=args.target, relation=args.relation,
                        reviewed_only=args.reviewed_only, limit=args.limit)
    print(json.dumps(output, indent=2))
