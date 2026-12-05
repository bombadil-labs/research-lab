"""Optional structural views of exact methods, with no new scientific assertions.

A card makes a declared capacity retrievable without an owning domain. It is a
view of one method revision, not proof of a universal operation or an executable
constructor. All applications, boundaries and components retain their sources.
"""
from copy import deepcopy
import json

from machine import digest, require
import methods

SCHEMA = 'research-operation-repertoire-v1'


def card_id(ref):
    """Use the existing repository-alias-aware exact method identity."""
    return 'operation-card:' + methods.method_key(ref).split(':', 1)[1]


def structural_text(method):
    """Index declared structure, including information loss; never infer a type."""
    fields = ('scope', 'inputs', 'outputs', 'procedure', 'preconditions', 'assumptions',
              'limitations', 'failure_modes', 'mappings', 'transports')
    return json.dumps({k: method[k] for k in fields if k in method},
                      ensure_ascii=False, sort_keys=True)


def project(catalog):
    require(catalog.get('schema') == methods.CATALOG_SCHEMA, 'Method catalog schema')
    use_ids = {}
    for entry in catalog.get('uses', []):
        use_ids.setdefault(methods.method_key(entry['use']['method_ref']), []).append(entry['id'])
    cards = []
    for entry in catalog['methods']:
        method = entry['method']
        card = {
            'id': card_id(entry['definition_ref']),
            'method_revision_id': entry['revision_id'],
            'definition_ref': entry['definition_ref'],
            'title': method['title'],
            'method_kind': method['kind'],
            'purpose': method['purpose'],
            'scope': method['scope'],
            'inputs': method['inputs'],
            'outputs': method['outputs'],
            'procedure': method['procedure'],
            'preconditions': method['preconditions'],
            'assumptions': method['assumptions'],
            'limitations': method['limitations'],
            'failure_modes': method['failure_modes'],
            'context_concepts': sorted(method['concepts']),
            'mappings': method.get('mappings', []),
            'transports': method.get('transports', []),
            'composition': method.get('composition'),
            'revision_of': method.get('revision_of'),
            'revision_relation': method.get('revision_relation'),
            'method_review_state': entry['review_state'],
            'evidence_level': method['evidence_level'],
            'evidence': method['evidence'],
            'origin': entry['origin'],
            'assessment_ids': sorted(a['id'] for a in entry.get('assessments', [])),
            'use_ids': sorted(use_ids.get(entry['revision_id'], [])),
            'projection': 'exact-method-view',
            'authority': 'advisory-only',
        }
        cards.append(deepcopy(card))
    result = {
        'schema': SCHEMA,
        'authority': 'none',
        'inference': 'none',
        'membership': 'non-exclusive; declared concepts aid retrieval, not applicability',
        'identity': 'one card per exact method revision; similar cards are not merged',
        'cards': sorted(cards, key=lambda c: c['id']),
    }
    result['content_sha256'] = digest(result)
    return result


def search(catalog, query='', **kwargs):
    """Use the existing guards/review filters with an expanded structural index."""
    matches = methods.search(catalog, query, structural=True, **kwargs)
    cards = {card['method_revision_id']: card for card in project(catalog)['cards']}
    return [{**cards[row['revision_id']],
             'retrieval': {'score': row['score'], 'applicability': row['preconditions'],
                           'unknown_preconditions': row['unknown_preconditions'],
                           'matching_concepts': row['matching_concepts'],
                           'algorithm_anchors': row['algorithm_anchors'],
                           'meaning': 'lexical relevance, not validated transfer or construction'}}
            for row in matches]


def extend_graph(nodes, assertions, catalog):
    """Add views and source-backed links; retain all existing graph objects."""
    repertoire = project(catalog)
    cards = {c['method_revision_id']: c for c in repertoire['cards']}

    def add(predicate, roles, card, **fields):
        assertion = {'predicate': predicate, 'roles': roles, 'scope': card['scope'],
                     'evidence': [card['definition_ref']], 'authority': 'advisory-only', **fields}
        aid = 'assertion:' + digest(assertion)
        assertions[aid] = {'id': aid, **assertion}

    def component(ref):
        key = card_id(ref)
        nodes.setdefault(key, {'id': key, 'kind': 'UnresolvedOperationCard',
                               'definition_ref': deepcopy(ref),
                               'status': 'source method absent; no inferred support'})
        return key

    for card in repertoire['cards']:
        nodes[card['id']] = {'kind': 'OperationCard', **deepcopy(card)}
    for card in repertoire['cards']:
        add('operation_view_of', {'card': [card['id']], 'method': [card['method_revision_id']]},
            card, relationship='source projection; no new generalization')
        for cid in card['context_concepts']:
            add('operation_context', {'card': [card['id']], 'concept': ['concept:' + cid]},
                card, membership='non-exclusive retrieval context; no domain ownership or applicability claim')
        for index, step in enumerate((card['composition'] or {}).get('steps', [])):
            add('operation_component', {'card': [card['id']], 'component': [component(step['method_ref'])]},
                card, step=index + 1, transport_id=step['transport_id'],
                relationship='declared ordered component; no inherited composition assessment')
        if card['revision_of']:
            add('operation_revision_relation',
                {'card': [card['id']], 'prior': [component(card['revision_of'])]}, card,
                relationship=card['revision_relation'])
    for entry in catalog.get('uses', []):
        use = entry['use']; card = cards.get(methods.method_key(use['method_ref']))
        if card is None:
            continue  # The existing graph retains this unresolved method-use reference.
        add('operation_use_record', {'card': [card['id']], 'record': [entry['id']]}, card,
            selection=use['selection'], outcome=use['outcome'], scope=use['scope'],
            evidence=deepcopy(use['evidence']),
            relationship='recorded disposition; a declined candidate is not an application')
