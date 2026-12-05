"""Test A: paraphrase robustness of the lab's method retrieval.

Usage: python3 -I run_test_a.py ENGINE_DIR CATALOG_JSON PROBES_JSON OUT_JSON
Calls the lab's own methods.search unmodified. Read-only.
"""
import json, math, sys, collections

engine, catalog_path, probes_path, out_path = sys.argv[1:5]
sys.path.insert(0, engine)
import methods, operation_cards  # noqa: E402

catalog = json.load(open(catalog_path))
probes = json.load(open(probes_path))

STOP = set("""a an and are as at be been but by can could did do does each else ever every for from get
gets give gives got had has have how i if in into is it its just me might more most must my no nobody
nor not of on once one or other our out over own same she should so some such than that the their them
then there these they this those to too two under up upon us was we were what whatever when where
whether which while who whom why will with within without would you your after before again also any
both all only still yet ones them itself themselves around about it's them""".split())


def toks(text, stop=True):
    out = methods.normalize(text).split()
    return [t for t in out if not (stop and t in STOP)]


def stem(t):
    for suf in ('ations', 'ation', 'ings', 'ing', 'ness', 'ies', 'ed', 'es', 's'):
        if len(t) > len(suf) + 3 and t.endswith(suf):
            return t[:-len(suf)]
    return t


entries = catalog['methods']
ids = [e['method']['id'] for e in entries]
name_text = {i: methods.normalize(' '.join([e['method']['title'], e['method']['purpose'],
                                             *e['method'].get('aliases', [])]))
             for i, e in enumerate(entries)}
card_text = {i: name_text[i] + ' ' + methods.normalize(operation_cards.structural_text(e['method']))
             for i, e in enumerate(entries)}


def engine_rank(query, target, structural, context=None, strip=False):
    q = ' '.join(toks(query)) if strip else query
    rows = methods.search(catalog, q, structural=structural, context=context or {}, limit=50)
    rev2id = {e['revision_id']: e['method']['id'] for e in entries}
    order, scores = [], {}
    for r in rows:
        mid = rev2id[r['revision_id']]
        if mid not in scores:
            order.append(mid); scores[mid] = r['score']
    top = rows[0]['score'] if rows else 0
    rank = order.index(target) + 1 if target in order else None
    # pessimistic rank: count distinct methods scoring >= target's score
    pess = sum(1 for m in order if scores[m] >= scores[target]) if rank else None
    return {'rank': rank, 'rank_pessimistic': pess, 'returned': len(order), 'top_score': top,
            'target_score': scores.get(target), 'top': order[:3]}


# independent ordinary-retrieval control: TF-IDF cosine over the same card text
docs = {i: [stem(t) for t in toks(card_text[i])] for i in card_text}
df = collections.Counter(t for d in docs.values() for t in set(d))
N = len(docs)
idf = {t: math.log((N + 1) / (c + 1)) + 1 for t, c in df.items()}


def vec(tokens):
    tf = collections.Counter(tokens)
    v = {t: (1 + math.log(c)) * idf.get(t, 0) for t, c in tf.items() if t in idf}
    n = math.sqrt(sum(x * x for x in v.values())) or 1
    return {t: x / n for t, x in v.items()}


dvec = {i: vec(d) for i, d in docs.items()}


def tfidf_rank(query, target):
    q = vec([stem(t) for t in toks(query)])
    sims = sorted(((sum(q[t] * dv.get(t, 0) for t in q), ids[i]) for i, dv in dvec.items()), reverse=True)
    order = []
    best = {}
    for s, mid in sims:
        if s > 0 and mid not in best:
            best[mid] = s; order.append(mid)
    return {'rank': order.index(target) + 1 if target in order else None, 'returned': len(order),
            'top_score': round(sims[0][0], 3), 'top': order[:3]}


def overlap(query, target):
    q = set(toks(query))
    tn = set().union(*(set(name_text[i].split()) for i in range(N) if ids[i] == target))
    tc = set().union(*(set(card_text[i].split()) for i in range(N) if ids[i] == target))
    return {'content_tokens': len(q), 'in_name': sorted(q & tn), 'in_card': sorted(q & tc)}


def guard_state(target, context):
    return sorted({methods.preconditions(e['method'], context)['state'] for e in entries
                   if e['method']['id'] == target})


out = {'catalog_sha256': catalog.get('content_sha256'), 'distinct_methods': len(set(ids)),
       'revisions': N, 'paraphrase': [], 'lure': [], 'control': []}
for p in probes['paraphrase']:
    t, q = p['target'], p['q']
    out['paraphrase'].append({'target': t, 'overlap': overlap(q, t),
                              'name': engine_rank(q, t, False), 'cards': engine_rank(q, t, True),
                              'cards_nostop': engine_rank(q, t, True, strip=True),
                              'tfidf': tfidf_rank(q, t)})
for p in probes['lure']:
    t, q, c = p['target'], p['q'], p['context']
    out['lure'].append({'target': t, 'no_context': engine_rank(q, t, True),
                        'state_no_context': guard_state(t, {}),
                        'with_context': engine_rank(q, t, True, context=c),
                        'state_with_context': guard_state(t, c)})
for p in probes['control']:
    q = p['q']
    out['control'].append({'q': q, 'name': engine_rank(q, '', False), 'cards': engine_rank(q, '', True),
                           'cards_nostop': engine_rank(q, '', True, strip=True),
                           'tfidf': tfidf_rank(q, '')})


def summarize(rows, key, field='rank'):
    ranks = [r[key][field] for r in rows]
    n = len(ranks)
    hit = lambda k: sum(1 for x in ranks if x and x <= k)
    return {'n': n, 'top1': hit(1), 'top3': hit(3), 'top5': hit(5),
            'not_returned': sum(1 for x in ranks if not x),
            'mrr': round(sum(1 / x for x in ranks if x) / n, 3)}


out['summary'] = {
    'paraphrase': {k: summarize(out['paraphrase'], k) for k in ('name', 'cards', 'cards_nostop', 'tfidf')},
    'paraphrase_cards_pessimistic': summarize(out['paraphrase'], 'cards', 'rank_pessimistic'),
    'paraphrase_cards_nostop_pessimistic': summarize(out['paraphrase'], 'cards_nostop', 'rank_pessimistic'),
    'paraphrase_mean_overlap': {
        'content_tokens': round(sum(r['overlap']['content_tokens'] for r in out['paraphrase']) / len(out['paraphrase']), 1),
        'in_name': round(sum(len(r['overlap']['in_name']) for r in out['paraphrase']) / len(out['paraphrase']), 2),
        'in_card': round(sum(len(r['overlap']['in_card']) for r in out['paraphrase']) / len(out['paraphrase']), 2)},
    'lure_no_context': summarize(out['lure'], 'no_context'),
    'lure_excluded_with_context': sum(1 for r in out['lure'] if r['with_context']['rank'] is None),
    'control_any_result': {k: sum(1 for r in out['control'] if r[k]['returned'] > 0)
                           for k in ('name', 'cards', 'cards_nostop', 'tfidf')},
    'control_mean_returned': {k: round(sum(r[k]['returned'] for r in out['control']) / len(out['control']), 1)
                              for k in ('name', 'cards', 'cards_nostop', 'tfidf')},
    'control_max_top_score': {k: max(r[k]['top_score'] for r in out['control'])
                              for k in ('name', 'cards', 'cards_nostop', 'tfidf')},
    'paraphrase_cards_top_scores': [r['cards']['top_score'] for r in out['paraphrase']],
}
json.dump(out, open(out_path, 'w'), indent=1)
print(json.dumps(out['summary'], indent=1))
for r in out['paraphrase']:
    print(f"{r['target']:36s} name={r['name']['rank']} cards={r['cards']['rank']}/{r['cards']['rank_pessimistic']} "
          f"nostop={r['cards_nostop']['rank']}/{r['cards_nostop']['rank_pessimistic']} tfidf={r['tfidf']['rank']} "
          f"ret={r['cards']['returned']} ovl={r['overlap']['in_card']}")
for r in out['lure']:
    print(f"LURE {r['target']:32s} noctx={r['no_context']['rank']} {r['state_no_context']} "
          f"ctx={r['with_context']['rank']} {r['state_with_context']}")
for r in out['control']:
    print(f"CTRL cards_ret={r['cards']['returned']} top={r['cards']['top_score']} "
          f"nostop_ret={r['cards_nostop']['returned']} top={r['cards_nostop']['top_score']} "
          f"tfidf={r['tfidf']['top_score']} | {r['q'][:40]}")
