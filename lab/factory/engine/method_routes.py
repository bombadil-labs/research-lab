"""Bounded symbolic transport checks, never proof search or code execution.

A state carries an explicit representation and literal facts. Only facts named
by a contract survive a step. A checked route means compatible *declared*
contracts; its mathematical truth and usefulness still need exact review.
"""
from __future__ import annotations

from copy import deepcopy
import json

from machine import require, digest

CONTRACT_SCHEMA = 'research-transport-contract-v1'
ROUTE_SCHEMA = 'research-method-route-v1'
COMPOSITION_SCHEMA = 'research-method-composition-v1'
MAX_STEPS = 12


def literal_map(value, label):
    import methods as m
    require(isinstance(value, dict) and len(value) <= 64, label + ' bounded facts')
    for key, val in value.items():
        require(isinstance(key, str) and m.KEY.fullmatch(key), label + ' fact key')
        require(type(val) in {bool, int, str} and
                (not isinstance(val, str) or 0 < len(val) <= 1000), label + ' literal fact')
    return value


def state(value):
    import methods as m
    require(isinstance(value, dict) and set(value) == {'representation', 'facts'}, 'Explicit transport state')
    m.text(value['representation'], 'State representation')
    literal_map(value['facts'], 'State')
    return value


def contract(value):
    import methods as m
    require(isinstance(value, dict) and value.get('schema') == CONTRACT_SCHEMA, 'Transport contract schema')
    require(set(value) == {'schema', 'id', 'from', 'to', 'relation', 'requires', 'preserves',
                           'produces', 'forgets', 'meaning'}, 'Explicit transport contract fields')
    require(isinstance(value['id'], str) and m.KEY.fullmatch(value['id']), 'Transport ID')
    for key in ('from', 'to', 'meaning'):
        m.text(value[key], 'Transport ' + key)
    require(value['relation'] in m.MAPPINGS, 'Transport relation')
    literal_map(value['requires'], 'Transport requirements')
    literal_map(value['produces'], 'Transport guarantees')
    for key in ('preserves', 'forgets'):
        m.strings(value[key], 'Transport ' + key)
        require(all(m.KEY.fullmatch(k) for k in value[key]), 'Transport fact key')
    kept, made, lost = set(value['preserves']), set(value['produces']), set(value['forgets'])
    require(not (kept & made or kept & lost or made & lost), 'Overlapping transport effects')
    return value


def steps(value):
    import methods as m
    require(isinstance(value, list) and 0 < len(value) <= MAX_STEPS, 'Bounded nonempty route steps')
    for step in value:
        require(isinstance(step, dict) and set(step) == {'method_ref', 'transport_id'}, 'Exact route step')
        m.validate_ref(step['method_ref'], method=True)
        m.text(step['transport_id'], 'Route transport ID')
    return value


def validate_route(route):
    import methods as m
    require(isinstance(route, dict) and route.get('schema') == ROUTE_SCHEMA, 'Method route schema')
    require(set(route) <= {'schema', 'initial', 'goal', 'steps', 'costs'} and
            {'schema', 'initial', 'goal', 'steps'} <= set(route), 'Explicit route fields')
    state(route['initial']); state(route['goal']); steps(route['steps'])
    if 'costs' in route:
        m.validate_costs(route['costs'])
    return route


def validate_method(method):
    values = method.get('transports', [])
    require(isinstance(values, list) and len(values) <= 8, 'Bounded transport contracts')
    for value in values:
        contract(value)
        combined_requirements(method, value)
    require(len({v['id'] for v in values}) == len(values), 'Duplicate transport IDs')
    if 'composition' in method:
        c = method['composition']
        require(isinstance(c, dict) and c.get('schema') == COMPOSITION_SCHEMA and
                set(c) == {'schema', 'initial', 'goal', 'steps'}, 'Composition schema')
        validate_route({**c, 'schema': ROUTE_SCHEMA})
        require(len(values) == 1, 'Composed method has one derived transport contract')
    return method


def mismatch(expected, actual):
    missing = sorted(k for k in expected if k not in actual)
    wrong = sorted(k for k, v in expected.items() if k in actual and
                   (type(v) is not type(actual[k]) or v != actual[k]))
    return missing, wrong


def combined_requirements(method, edge):
    expected = {g['key']: g['equals'] for g in method['preconditions']}
    for k, v in edge['requires'].items():
        require(k not in expected or (type(v) is type(expected[k]) and v == expected[k]),
                'Transport contradicts its method preconditions')
        expected[k] = v
    return expected


def check_route(route, resolve, *, reviewed_only=False, _ancestry=(), _budget=None):
    """resolve(ref) returns (exact definition, review state); never executes it."""
    import methods as m
    validate_route(route)
    current = deepcopy(route['initial']); trace = []; reviews = []
    budget = [64] if _budget is None else _budget
    def finish(status, issue=None):
        return {'schema': 'research-route-check-v1', 'status': status, 'authority': 'advisory-only',
                'semantics': 'Compatibility of declared contracts, not a proof or execution receipt.',
                'initial': route['initial'], 'final': current, 'goal': route['goal'], 'trace': trace,
                'issue': issue, 'component_review_states': reviews,
                'cost_totals': m.cost_totals({'costs': route.get('costs', {})}),
                'optimality': 'not established'}
    for number, step in enumerate(route['steps'], 1):
        if budget[0] <= 0 or len(_ancestry) >= 6:
            return finish('unavailable', {'step': number, 'reason': 'composition-expansion-bound'})
        budget[0] -= 1
        identity = m.method_key(step['method_ref'])
        if identity in _ancestry:
            return finish('blocked', {'step': number, 'reason': 'composition-cycle'})
        resolved = resolve(step['method_ref'])
        if resolved is None:
            return finish('unavailable', {'step': number, 'reason': 'unresolved-method', 'ref': step['method_ref']})
        method, review = resolved
        require(digest(method) == step['method_ref']['method_sha256'] and
                method['id'] == step['method_ref']['method_id'], 'Route method digest mismatch')
        m.validate_method(method)
        reviews.append(review)
        if review in {'rejected', 'needs-revision', 'conflicting-assessments'} or (
                reviewed_only and review != 'supported-within-scope'):
            return finish('blocked', {'step': number, 'reason': 'method-review-state', 'state': review})
        if method.get('composition'):
            nested = check_route({**method['composition'], 'schema': ROUTE_SCHEMA}, resolve,
                                 reviewed_only=reviewed_only, _ancestry=_ancestry + (identity,), _budget=budget)
            reviews.extend(nested['component_review_states'])
            if nested['status'] != 'compatible':
                return finish(nested['status'], {'step': number, 'reason': 'composition-component',
                                                'component_issue': nested['issue']})
        matching = [x for x in method.get('transports', []) if x['id'] == step['transport_id']]
        if not matching:
            return finish('unavailable', {'step': number, 'reason': 'unresolved-transport'})
        edge = matching[0]
        if edge['relation'] == 'analogy':
            return finish('heuristic-only', {'step': number, 'reason': 'analogy-is-not-a-transport-guarantee'})
        if current['representation'] != edge['from']:
            return finish('blocked', {'step': number, 'reason': 'representation-mismatch',
                                      'expected': edge['from'], 'actual': current['representation']})
        missing, wrong = mismatch(combined_requirements(method, edge), current['facts'])
        if wrong or missing:
            previously_lost = {k for t in trace for k in t['forgotten_facts']}
            lost_required = sorted(set(missing) & previously_lost)
            return finish('blocked' if wrong or lost_required else 'needs-preconditions',
                          {'step': number, 'reason': 'requirements', 'missing': missing,
                           'mismatched': wrong, 'previously_discarded': lost_required})
        before = deepcopy(current)
        facts = {k: current['facts'][k] for k in edge['preserves'] if k in current['facts']}
        facts.update(edge['produces'])
        current = {'representation': edge['to'], 'facts': facts}
        # Anything not explicitly preserved or re-established becomes unknown.
        forgotten = {k: v for k, v in before['facts'].items() if k not in facts or
                     type(v) is not type(facts[k]) or v != facts[k]}
        trace.append({'step': number, **step, 'relation': edge['relation'], 'before': before,
                      'after': deepcopy(current), 'forgotten_facts': forgotten,
                      'declared_losses': edge['forgets'], 'review_state': review})
    missing, wrong = mismatch(route['goal']['facts'], current['facts'])
    if current['representation'] != route['goal']['representation'] or missing or wrong:
        return finish('goal-not-established', {'missing': missing, 'mismatched': wrong,
                      'representation_matches': current['representation'] == route['goal']['representation']})
    return finish('compatible')


def catalog_resolver(catalog):
    import methods as m
    require(catalog.get('schema') == m.CATALOG_SCHEMA, 'Method catalog schema')
    index = {m.method_key(x['definition_ref']): x for x in catalog['methods']}
    def resolve(ref):
        entry = index.get(m.method_key(ref))
        return (entry['method'], entry['review_state']) if entry else None
    return resolve


def candidate(route, resolve, *, reviewed_only=False):
    """Package a compatible fixed-input route as an UNASSESSED candidate edge."""
    check = check_route(route, resolve, reviewed_only=reviewed_only)
    require(check['status'] == 'compatible', 'Cannot compose an incompatible or heuristic route')
    before, after = route['initial'], check['final']
    kept = sorted(k for k, v in before['facts'].items() if k in after['facts'] and
                  type(v) is type(after['facts'][k]) and v == after['facts'][k])
    # A lossy component remains visible even when the final goal is achieved.
    relations = {t['relation'] for t in check['trace']}
    relation = ('lossy-summary' if 'lossy-summary' in relations else
                'one-way-reduction' if 'one-way-reduction' in relations else 'exact-representation')
    edge = {'schema': CONTRACT_SCHEMA, 'id': 'composed', 'from': before['representation'],
            'to': after['representation'], 'relation': relation, 'requires': deepcopy(before['facts']),
            'preserves': kept, 'produces': {k: v for k, v in after['facts'].items() if k not in kept},
            'forgets': sorted(set(before['facts']) - set(kept)),
            'meaning': 'Composition for exactly the declared input facts; full component path remains attached.'}
    # Changed values are produced, not also declared forgotten (the trace holds old values).
    edge['forgets'] = sorted(set(edge['forgets']) - set(edge['produces']))
    return {'status': 'unassessed-composition-candidate', 'authority': 'none',
            'composition': {k: deepcopy(route[k]) for k in ('initial', 'goal', 'steps')} |
                           {'schema': COMPOSITION_SCHEMA},
            'transport': edge, 'check': check,
            'limitation': 'No speedup, scientific endorsement, new task, or automatic method registration.'}


def verify_composition(method, resolve):
    """Prevent a packaged path from weakening assumptions or inventing effects."""
    c = method['composition']
    route = {**c, 'schema': ROUTE_SCHEMA}
    expected = candidate(route, resolve)['transport']
    actual = method['transports'][0]
    require(digest({k: actual[k] for k in expected if k != 'meaning'}) ==
            digest({k: expected[k] for k in expected if k != 'meaning'}),
            'Composed transport must preserve the exact derived contract')
    guards = {g['key']: g['equals'] for g in method['preconditions']}
    missing, wrong = mismatch(c['initial']['facts'], guards)
    require(not missing and not wrong, 'Composed method cannot weaken its input assumptions')
    return expected


def find_routes(catalog, initial, goal, *, max_steps=4, max_expansions=200, limit=8, reviewed_only=False):
    """Enumerate a bounded frontier, retaining path/state; do not infer inverses."""
    import methods as m
    state(initial); state(goal)
    require(type(max_steps) is int and 1 <= max_steps <= 6, 'Search depth is 1..6')
    require(type(max_expansions) is int and 1 <= max_expansions <= 500, 'Search expansion bound is 1..500')
    require(type(limit) is int and 1 <= limit <= 20, 'Route result bound is 1..20')
    resolve = catalog_resolver(catalog)
    edges = sorted(({'method_ref': entry['definition_ref'], 'transport_id': edge['id']}
                    for entry in catalog['methods'] for edge in entry['method'].get('transports', [])
                    if edge['relation'] != 'analogy'), key=lambda x: json.dumps(x, sort_keys=True))
    missing, wrong = mismatch(goal['facts'], initial['facts'])
    already = initial['representation'] == goal['representation'] and not missing and not wrong
    queue = [] if already else [([], initial, {digest(initial)})]
    found = []; blocked = []; expansions = 0
    while queue and expansions < max_expansions and len(found) < limit:
        path, current, visited = queue.pop(0)
        if len(path) >= max_steps:
            continue
        for edge in edges:
            if expansions >= max_expansions or len(found) >= limit:
                break
            definition, _ = resolve(edge['method_ref'])
            transition = next(x for x in definition['transports'] if x['id'] == edge['transport_id'])
            if transition['from'] != current['representation']:
                continue
            expansions += 1
            route = {'schema': ROUTE_SCHEMA, 'initial': initial, 'goal': goal, 'steps': path + [edge]}
            check = check_route(route, resolve, reviewed_only=reviewed_only)
            if check['status'] == 'compatible':
                found.append({'route': route, 'check': check})
            elif check['status'] == 'goal-not-established':
                marker = digest(check['final'])
                if marker not in visited:
                    queue.append((path + [edge], check['final'], visited | {marker}))
            elif len(blocked) < 20:
                blocked.append({'steps': route['steps'], 'status': check['status'], 'issue': check['issue']})
    return {'schema': 'research-route-search-v1', 'authority': 'advisory-only', 'routes': found,
            'blocked_frontier': blocked, 'expansions': expansions,
            'bounded': True, 'complete': False, 'max_steps': max_steps,
            'initial_goal_satisfied': already,
            'budget_exhausted': expansions >= max_expansions or len(found) >= limit,
            'ordering': 'Deterministic bounded enumeration; neither cost ranking nor global optimality.',
            'empty_meaning': 'No route found within this catalog, input facts, filters and budget; not impossibility.'}


def interchanges(catalog, initial, goal, *, max_steps=3, max_expansions=200, limit=8, reviewed_only=False):
    """State-sensitive interchange hints plus an untouched sparse-route lane.

    Inspect declared contracts only. An unknown measured cost stays unknown.
    A non-dominated step/fan-out vector is not a cheapest mathematical route.
    """
    state(initial); state(goal)
    require(type(max_expansions) is int and 2 <= max_expansions <= 500, 'Combined expansion budget is 2..500')
    require(type(max_steps) is int and 1 <= max_steps <= 6, 'Search depth is 1..6')
    require(type(limit) is int and 1 <= limit <= 20, 'Bounded interchange results')
    resolve = catalog_resolver(catalog)
    # Keep the same ordinary bounded search even when no dense interchange exists.
    sparse = find_routes(catalog,initial,goal,max_steps=max_steps,
                         max_expansions=max_expansions//2,limit=limit,reviewed_only=reviewed_only)
    edges = []
    for entry in catalog['methods']:
        for edge in entry['method'].get('transports',[]):
            if edge['relation'] != 'analogy':
                edges.append((entry,edge))
    edges.sort(key=lambda x:digest([x[0]['definition_ref'],x[1]]))
    queue = [([],initial,{digest(initial)})]; hints = []; expansions = 0
    budget = max_expansions - max_expansions//2
    while queue and expansions < budget:
        path,current,visited = queue.pop(0)
        usable=[]; blocked=[]
        for entry,edge in edges:
            if edge['from'] != current['representation']: continue
            if expansions >= budget: break
            expansions += 1
            step={'method_ref':entry['definition_ref'],'transport_id':edge['id']}
            route={'schema':ROUTE_SCHEMA,'initial':initial,'goal':goal,'steps':path+[step]}
            checked=check_route(route,resolve,reviewed_only=reviewed_only)
            if checked['status'] in {'compatible','goal-not-established'}:
                signature=digest({'guards':combined_requirements(entry['method'],edge),
                                  **{k:edge[k] for k in ('from','to','relation','preserves','produces','forgets')}})
                usable.append((signature,step,checked,edge['to']))
            else:
                blocked.append({'step':step,'status':checked['status'],'issue':checked.get('issue')})
        unique={sig for sig,_,_,_ in usable}; families={to for _,_,_,to in usable}
        if path:
            hints.append({'state':current,'arrival_steps':path,'conversion_steps':len(path),
                          'distinct_usable_contracts':len(unique),'destination_families':sorted(families),
                          'onward_steps':[u[1] for u in usable], 'blocked_onward':blocked[:8],
                          'total_measured_cost':None,'cost_status':'unknown; inspect phase-specific use evidence'})
        if len(path)<max_steps:
            for _,step,checked,_ in usable:
                final=checked['final']; marker=digest(final)
                if marker not in visited:queue.append((path+[step],final,visited|{marker}))
    def dominates(a,b):
        av=(a['conversion_steps'],len(a['destination_families']))
        bv=(b['conversion_steps'],len(b['destination_families']))
        return av[0]<=bv[0] and av[1]>=bv[1] and av!=bv
    for hint in hints:hint['nondominated']=not any(dominates(other,hint) for other in hints)
    hints.sort(key=lambda h:(not h['nondominated'],h['conversion_steps'],-len(h['destination_families']),digest(h['state'])))
    return {'schema':'research-interchange-query-v1','authority':'advisory-only',
            'interchanges':hints[:limit],'sparse_routes':sparse,
            'expansions':expansions+sparse['expansions'],'complete':False,
            'ranking':'Non-dominated step-count/destination-diversity hints; no cost optimum or scientific support inferred.',
            'scope':'Explicit directed transports at the exact carried state; concept and provenance degree excluded.'}
