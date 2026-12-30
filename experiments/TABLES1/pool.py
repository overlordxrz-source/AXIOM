"""usage: pool.py out_prefix parts in.pkl... [cap=600] [least=0] : at most 600 tables of each field, in hash order, dealt into parts. Counts only."""
import sys, pickle
from collections import Counter
opt = dict(a.split('=') for a in sys.argv[3:] if '=' in a); cap = int(opt.get('cap', 600)); least = int(opt.get('least', 0))
rs = [r for f in sys.argv[3:] if '=' not in f for r in pickle.load(open(f, 'rb'))]; rs.sort(key=lambda r: r['h']); seen = set(); c = Counter(); keep = []; twice = 0
for r in rs:
    if r['h'] in seen: twice += 1; continue
    seen.add(r['h'])
    if c[r['group']] < cap: c[r['group']] += 1; keep.append(r)
keep = [r for r in keep if c[r['group']] >= least]; c = {g: n for g, n in c.items() if n >= least}
k = int(sys.argv[2])
for p in range(k): pickle.dump(keep[p::k], open(f'{sys.argv[1]}{p}.pkl', 'wb'))
print('papers', len(rs), 'same numbers twice', twice, 'kept', len(keep), dict(c))
