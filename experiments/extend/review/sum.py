import sys, re, numpy as np
from collections import defaultdict
ref = sys.argv[1]; D = defaultdict(dict); N = {}
for f in sys.argv[2:]:
    for l in open(f):
        t = l.split(); D[t[2]][int(t[1])] = [int(x) for x in t[3:7]]; N[t[2], int(t[1])] = l
fs = sorted(set.intersection(*[set(d) for d in D.values()])); print(len(fs), 'fields; reference', ref)
R = np.array([D[ref][f] for f in fs], float)
for a in D:
    x = np.array([D[a][f] for f in fs], float); d = R[:, 0] - x[:, 0]; e = 1.96 * d.std(ddof=1) / len(d) ** .5
    q = [int(m[1]) for f in fs if (m := re.search(r' q (\d+)', N[a, f]))]
    print(f'{a:18s} solved {x[:,0].mean():6.2f} | with h {x[:,1].sum()/max(1,x[:,2].sum()):.2f} without {(x[:,0]-x[:,1]).sum()/(20*len(x)-x[:,2].sum()):.2f} | used mean {x[:,3].mean():.0f} max {x[:,3].max():.0f} | {ref} minus this {d.mean():+.2f} [{d.mean()-e:+.2f}, {d.mean()+e:+.2f}]' + (f' | questions {np.mean(q):.0f}' if q else ''))
