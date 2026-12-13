# Separate evaluation. Requires already committed frozen candidate order.
import json, mpmath as mp, time
from pathlib import Path
p=Path(__file__).resolve().parent
mp.mp.dps=100
start=time.monotonic()
frozen=json.loads((p/'FROZEN-CANDIDATES.json').read_text())
assert frozen['target_data_accessed'] is False
zeros=[mp.im(mp.zetazero(j)) for j in range(1,6)]
rows=[]
for r in frozen['candidates']:
 rows.append({'N':r['N'],'ordered_comparisons':[{'index':j,'component':label,'candidate':v,'target':mp.nstr(z,55),'signed_error':mp.nstr(mp.mpf(v)-z,24),'abs_error':mp.nstr(abs(mp.mpf(v)-z),24)} for j,((v,label),z) in enumerate(zip(r['values'],zeros),1)]})
print(json.dumps({'mpmath':mp.__version__,'dps':mp.mp.dps,'seconds':time.monotonic()-start,'rows':rows},indent=2))
