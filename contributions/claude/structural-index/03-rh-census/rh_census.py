"""What kinds of lookup does a real proof need? A pass over the Askianakis census.

Usage: python3 -I rh_census.py ATLAS_DATA_DIR LABELS_CSV OUT_JSON
Reads the atlas tables as data only; runs none of its code.
Parts 1 and 4 use my own labels (one annotator, not blind). Parts 2, 3 and 5 use no labels.
"""
import csv, json, math, re, sys, collections, statistics
csv.field_size_limit(10 ** 9)
data, labels_path, out_path = sys.argv[1:4]
rd = lambda f: list(csv.DictReader(open(f'{data}/{f}', encoding='utf-8')))

ops = [o for o in rd('operations.csv') if o['route'] == 'original' and 'subsequent' not in o['historical_status']]
ids = [o['id'] for o in ops]
whole = {o['id']: o['historical_status'].startswith('whole') for o in ops}
status = {o['id']: o['reconstruction_status'] for o in ops}
name = {o['id']: o['name'] for o in ops}
lab = {r['id']: r for r in csv.DictReader(open(labels_path, encoding='utf-8'))}
assert set(lab) == set(ids) and len(ids) == 58

# 1. my labels, crossed with the audit's own historical status
cats = ['REP', 'KER', 'SIG', 'COST', 'GRD', 'CASE', 'CON', 'MEAS']
tab = {c: {'n': 0, 'no_whole_precedent': [], 'open': []} for c in cats}
for i in ids:
    c = lab[i]['primary']; tab[c]['n'] += 1
    if not whole[i]: tab[c]['no_whole_precedent'].append(i)
    if status[i] == 'open': tab[c]['open'].append(i)

# 2. label-free cross-check: wording of the audit's own operation names
def bucket(pattern):
    hit = [i for i in ids if re.search(pattern, name[i], re.I)]
    rest = [i for i in ids if i not in hit]
    f = lambda xs: {'n': len(xs), 'no_whole_precedent': sum(1 for i in xs if not whole[i])}
    return {'matched': f(hit), 'others': f(rest), 'ids': hit}
wording = {
    'keep_preserve_retain_while': bucket(r'\b(keep|keeps|preserv\w*|retain\w*|while)\b'),
    'one_same_common_both_together_single_simultaneous': bucket(r'\b(one|same|common|both|together|single|simultaneous)\b'),
}

# 3. label-free: where do the audit's junctions (compositions) fail?
J = rd('junctions.csv')
shared = re.compile(r'\b(same|common|simultaneous\w*|single|joint\w*|both)\b', re.I)
openJ = [j for j in J if j['first_missing_implication'].strip()]
junction = {
    'junctions': len(J), 'open': len(openJ),
    'open_whose_missing_implication_asks_for_a_shared_object': sum(1 for j in openJ if shared.search(j['first_missing_implication'])),
    'open_ids': [j['id'] for j in openJ],
    'ops_per_open_junction': [len(json.loads(j['operation_ids_json'])) for j in openJ],
    'mean_ops_per_derived_junction': round(statistics.mean(len(json.loads(j['operation_ids_json'])) for j in J if j not in openJ), 2),
    'mean_ops_per_open_junction': round(statistics.mean(len(json.loads(j['operation_ids_json'])) for j in openJ), 2),
}
# which label types sit inside open junctions, compared with all junction memberships
mem_open = collections.Counter(lab[i]['primary'] for j in openJ for i in json.loads(j['operation_ids_json']) if i in lab)
mem_all = collections.Counter(lab[i]['primary'] for j in J for i in json.loads(j['operation_ids_json']) if i in lab)
junction['label_share_in_open_junctions'] = {c: f"{mem_open[c]}/{mem_all[c]}" for c in cats}

# 4. precedent age
ev = [e for e in rd('historical-evidence.csv') if e['operation'] in set(ids)]
year = lambda e: int(re.search(r'(1[5-9]\d\d|20\d\d)', e['date']).group(1))
newest = {i: max(year(e) for e in ev if e['operation'] == i) for i in ids}
oldest = {i: min(year(e) for e in ev if e['operation'] == i) for i in ids}
age = {'evidence_rows': len(ev), 'oldest_precedent_year': min(oldest.values()),
       'median_year_of_newest_precedent': statistics.median(newest.values()),
       'ops_whose_newest_precedent_is_before_2000': sum(1 for v in newest.values() if v < 2000),
       'ops_whose_newest_precedent_is_2015_or_later': sum(1 for v in newest.values() if v >= 2015),
       'median_newest_by_label': {c: statistics.median(newest[i] for i in ids if lab[i]['primary'] == c) for c in cats}}

# 5. label-free: can words find the precedent? two brackets around the truth
STOP = set('a an and the of to in on at by for with its it is are as be from that this or into over under one each every their own after before even when while'.split())
tok = lambda s: [w for w in re.findall(r'[a-z0-9]+', s.lower()) if w not in STOP and len(w) > 1]
def retrieval(field):
    docs = [tok(e[field]) for e in ev]
    df = collections.Counter(t for d in docs for t in set(d)); N = len(docs)
    idf = lambda t: math.log((N + 1) / (df[t] + 1)) + 1
    def vec(ts):
        tf = collections.Counter(ts); v = {t: (1 + math.log(c)) * idf(t) for t, c in tf.items() if t in df}
        n = math.sqrt(sum(x * x for x in v.values())) or 1
        return {t: x / n for t, x in v.items()}
    dv = [vec(d) for d in docs]
    ranks = []
    for i in ids:
        q = vec(tok(name[i]))
        order = sorted(range(N), key=lambda k: -sum(q[t] * dv[k].get(t, 0) for t in q))
        seen, rank = [], None
        for k in order:
            o = ev[k]['operation']
            if o not in seen: seen.append(o)
            if o == i: rank = len(seen); break
        ranks.append(rank)
    n = len(ranks)
    return {'top1': sum(r == 1 for r in ranks), 'top5': sum(r <= 5 for r in ranks),
            'mrr': round(sum(1 / r for r in ranks) / n, 3), 'median_rank': statistics.median(ranks), 'of': n}
words = {'query': 'operation name', 'corpus': f'{len(ev)} earlier passages for the 58 operations',
         'citation_only (author, title, locator)': retrieval('locator'),
         'audit_comparison_text (written knowing the match)': retrieval('comparison'),
         'chance_mrr_over_58': round(sum(1 / r for r in range(1, 59)) / 58, 3)}

out = {'operations': 58, 'with_whole_precedent': sum(whole.values()),
       'labels_by_type': {c: tab[c] for c in cats}, 'joint_flag': sum(int(lab[i]['joint']) for i in ids),
       'wording_cross_check': wording, 'junctions': junction, 'precedent_age': age, 'words': words}
json.dump(out, open(out_path, 'w'), indent=1)
print(json.dumps(out, indent=1))
