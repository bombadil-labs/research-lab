"""Blind relabel analysis, following PREREG_blind_relabel.md.

Usage: python3 -I blind_analysis.py ATLAS_DATA_DIR MY_LABELS KEYS_DIR OUT_DIR_OF_ANNOTATIONS OUT_JSON
"""
import csv, json, sys, collections, math
csv.field_size_limit(10 ** 9)
data, mine_path, keys, ann, out_path = sys.argv[1:6]
ops = [o for o in csv.DictReader(open(f'{data}/operations.csv', encoding='utf-8'))
       if o['route'] == 'original' and 'subsequent' not in o['historical_status']]
ids = [o['id'] for o in ops]
whole = {o['id']: o['historical_status'].startswith('whole') for o in ops}
name = {o['id']: o['name'] for o in ops}
mine = {r['id']: r['primary'] for r in csv.DictReader(open(mine_path))}
CATS = ['REP', 'KER', 'SIG', 'COST', 'GRD', 'CASE', 'CON', 'MEAS', 'NONE']
unprec = [i for i in ids if not whole[i]]

A = {}
cond = {}
for k in range(1, 7):
    meta = json.load(open(f'{keys}/key_{k}.json')); cond[k] = meta['condition']
    A[k] = {meta['key'][r['code']]: r['primary'] for r in csv.DictReader(open(f'{ann}/a{k}.csv'))}
    assert set(A[k]) == set(ids) and all(v in CATS for v in A[k].values())


def fleiss(raters):
    n = len(raters); N = len(ids)
    counts = [[sum(A[r][i] == c for r in raters) for c in CATS] for i in ids]
    p = [sum(row[j] for row in counts) / (N * n) for j in range(len(CATS))]
    P = [(sum(x * x for x in row) - n) / (n * (n - 1)) for row in counts]
    Pbar, Pe = sum(P) / N, sum(x * x for x in p)
    return round((Pbar - Pe) / (1 - Pe), 3)


def cohen(a, b, items):
    n = len(items); po = sum(a[i] == b[i] for i in items) / n
    ca, cb = collections.Counter(a[i] for i in items), collections.Counter(b[i] for i in items)
    pe = sum(ca[c] * cb[c] for c in CATS) / (n * n)
    return round((po - pe) / (1 - pe), 3), round(po, 3)


def majority(raters):
    out = {}
    for i in ids:
        c, v = collections.Counter(A[r][i] for r in raters).most_common(1)[0]
        out[i] = c if v > len(raters) / 2 else None
    return out


def hyper_at_most(k_bad, k_drawn, bad=10, total=58):
    """P(X <= k_bad) drawing k_drawn items without replacement from total with `bad` marked."""
    return round(sum(math.comb(bad, x) * math.comb(total - bad, k_drawn - x) for x in range(0, k_bad + 1))
                 / math.comb(total, k_drawn), 4)


def rep_view(label):
    rep = [i for i in ids if label[i] == 'REP']
    bad = [i for i in rep if not whole[i]]
    return {'rep_items': len(rep), 'rep_without_whole_precedent': bad,
            'chance_of_that_few_or_fewer': hyper_at_most(len(bad), len(rep))}


res = {'unprecedented_ops': unprec}
groups = {'N (name only)': [1, 2, 3], 'F (name + first sentence)': [4, 5, 6], 'all six': [1, 2, 3, 4, 5, 6]}
for g, rs in groups.items():
    m = majority(rs)
    resolved = [i for i in ids if m[i]]
    k, po = cohen(m, mine, resolved)
    res[g] = {'fleiss_kappa': fleiss(rs), 'unresolved_items': [i for i in ids if not m[i]],
              'majority_vs_mine': {'cohen_kappa': k, 'raw_agreement': po, 'on_items': len(resolved)},
              'majority_label_counts': dict(collections.Counter(v for v in m.values() if v)),
              'primary_test': rep_view(m),
              'reverse_view': {'unprecedented_given_REP_by_majority': [i for i in unprec if m[i] == 'REP'],
                               'unprecedented_given_REP_by_any_annotator': [i for i in unprec if any(A[r][i] == 'REP' for r in rs)]},
              'no_precedent_rate_by_majority_label': {c: f"{sum(1 for i in ids if m[i] == c and not whole[i])}/{sum(1 for i in ids if m[i] == c)}" for c in CATS if any(m[i] == c for i in ids)}}
res['per_annotator'] = {f'a{k} ({cond[k]})': {**rep_view(A[k]), 'agreement_with_mine': cohen(A[k], mine, ids)[1]} for k in A}
res['mine'] = rep_view(mine)
res['unprecedented_detail'] = {i: {'name': name[i], 'mine': mine[i], 'labels': [A[k][i] for k in range(1, 7)]} for i in unprec}
# where the blind majority (all six) disagrees with me
m6 = majority([1, 2, 3, 4, 5, 6])
res['disagreements_with_mine_all_six'] = {i: {'name': name[i], 'mine': mine[i], 'majority': m6[i], 'labels': [A[k][i] for k in range(1, 7)]}
                                          for i in ids if m6[i] != mine[i]}
bothN, bothF = res['N (name only)']['primary_test'], res['F (name + first sentence)']['primary_test']
worst = max(len(bothN['rep_without_whole_precedent']), len(bothF['rep_without_whole_precedent']))
res['preregistered_reading'] = 'survives' if worst <= 1 else 'fails' if worst >= 3 else 'weakened'
json.dump(res, open(out_path, 'w'), indent=1)
show = {k: v for k, v in res.items() if k not in ('disagreements_with_mine_all_six',)}
print(json.dumps(show, indent=1))
print('DISAGREEMENTS', len(res['disagreements_with_mine_all_six']))
for i, d in res['disagreements_with_mine_all_six'].items():
    print(' ', i, d['mine'], '->', d['majority'], d['labels'], '|', d['name'][:60])
