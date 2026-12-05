"""Run the retrieval regression fixtures against an engine and a catalog.

Usage: python3 -I run_fixtures.py ENGINE_DIR METHODS_JSON fixtures.json OUT_JSON
Calls methods.search as it stands in ENGINE_DIR. Read-only. Exit code is always 0;
read the summary. A failing case under the unrepaired scorer is expected for some groups.
"""
import json, sys

engine, catalog_path, fixtures_path, out_path = sys.argv[1:5]
sys.path.insert(0, engine)
import methods  # noqa: E402

catalog = json.load(open(catalog_path))
F = json.load(open(fixtures_path))
rev2id = {e['revision_id']: e['method']['id'] for e in catalog['methods']}


def run(case):
    args = dict(case.get('args', {}))
    rows = methods.search(catalog, case['query'], structural=args.pop('structural', True), limit=50, **args)
    order, first = [], {}
    for r in rows:
        mid = rev2id[r['revision_id']]
        if mid not in first:
            first[mid] = r; order.append(mid)
    exp = case['expect']; t = exp['type']
    if t == 'empty':
        ok = not rows
    elif t == 'top_k':
        ok = all(i in order[:exp['k']] for i in exp['ids'])
    elif t == 'set_equals':
        ok = set(order) == set(exp['ids'])
    elif t == 'absent':
        ok = exp['id'] not in order
    elif t == 'guard':
        r = first.get(exp['id'])
        ok = bool(r) and r['preconditions']['state'] == exp['state'] and \
            ('unknown' not in exp or sorted(r['preconditions']['unknown']) == sorted(exp['unknown']))
    elif t == 'report_only':
        ok = None
    else:
        raise SystemExit('unknown expectation type ' + t)
    ranks = {i: (order.index(i) + 1 if i in order else None) for i in exp.get('ids', [exp['id']] if 'id' in exp else [])}
    return {'id': case['id'], 'group': case['group'], 'pass': ok, 'rows': len(rows), 'distinct_methods': len(order),
            'target_ranks': ranks, 'first_three': order[:3]}


results = [run(c) for c in F['cases']]
groups = {}
for r in results:
    g = groups.setdefault(r['group'], {'pass': 0, 'fail': 0, 'report_only': 0})
    g['report_only' if r['pass'] is None else 'pass' if r['pass'] else 'fail'] += 1
summary = {'cases': len(results), 'pass': sum(r['pass'] is True for r in results), 'fail': sum(r['pass'] is False for r in results),
           'report_only': sum(r['pass'] is None for r in results), 'by_group': groups,
           'failing': [r['id'] for r in results if r['pass'] is False]}
json.dump({'catalog_content_sha256': catalog.get('content_sha256'), 'summary': summary, 'results': results}, open(out_path, 'w'), indent=1)
print(json.dumps(summary, indent=1))
for r in results:
    print(f"{r['id']:3s} {'PASS' if r['pass'] else 'n/a ' if r['pass'] is None else 'FAIL'} rows={r['rows']:2d} ranks={r['target_ranks']} first={r['first_three']}")
