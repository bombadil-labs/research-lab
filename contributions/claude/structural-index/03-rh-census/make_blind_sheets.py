"""Regenerate the six blind annotation sheets and their keys from the audit's atlas.

Usage: python3 -I make_blind_sheets.py ATLAS_DATA_DIR OUT_SHEETS_DIR OUT_KEYS_DIR
The sheets contain the atlas's own operation names and notes, so they are not stored here.
Annotators 1-3 see names only; 4-6 also see the first sentence of the note.
"""
import csv, json, random, re, sys
csv.field_size_limit(10 ** 9)
data, sheets, keys = sys.argv[1:4]
ops = [o for o in csv.DictReader(open(f'{data}/operations.csv', encoding='utf-8'))
       if o['route'] == 'original' and 'subsequent' not in o['historical_status']]
assert len(ops) == 58

def first_sentence(t):
    m = re.match(r'(.+?[.!?])(\s|$)', t.strip())
    return m.group(1) if m else t.strip()

DEFS = """REP  - Change of representation: the move re-expresses an object or quantity as a different one by a known rule (a transform, duality, transfer or dictionary), so that work continues in the new form.
KER  - Keep: the move is chosen because a named thing stays fixed, visible or recoverable while something else is dropped, averaged away or allowed to vary.
SIG  - Known implication: the move applies an established theorem or lemma whose hypotheses and conclusion match what is in hand and what is needed.
COST - Budget: the move chooses or tunes parameters by accounting for losses, or balances competing costs.
GRD  - Guard: the move checks a condition that must hold before something is used, or requires a single auxiliary object to satisfy several conditions at once.
CASE - Case split: the move divides into cases and treats each one separately.
CON  - Construction: the move builds or selects an object that meets a stated specification.
MEAS - Two measures: the move plays two measures of one object against each other, such as size against divisibility.
NONE - none of the above fits."""
for k in range(1, 7):
    cond = 'N' if k <= 3 else 'F'
    rng = random.Random(20261204 + k); order = ops[:]; rng.shuffle(order)
    codes = rng.sample(range(100, 1000), 58); key = {}; lines = []
    for c, o in zip(codes, order):
        key[f'item-{c}'] = o['id']
        txt = o['name'] if cond == 'N' else f"{o['name']}. Note: {first_sentence(o['hypothesis_check'])}"
        lines.append(f"item-{c}: {txt}")
    open(f'{sheets}/task_{k}.txt', 'w').write(
        "Each item below is a short description of one step in a long mathematical proof.\nAssign each item exactly one primary label from this list, and optionally a second-choice label.\n\n"
        + DEFS + "\n\nItems:\n" + '\n'.join(lines) + "\n")
    json.dump({'condition': cond, 'key': key}, open(f'{keys}/key_{k}.json', 'w'))
