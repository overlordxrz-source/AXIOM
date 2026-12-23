"""Shape of the record only: sizes, order, families, copies. No arm, no score."""
import sys, re, collections as C, numpy as np
raw = [l.rstrip('\n').split('\t') for l in open(sys.argv[1])]; T = {r[3]: r for r in raw}
sel = lambda r: r[4] == 'false' and int(r[2]) > 0 and (r[1].startswith('Init.Data.') or r[1].startswith('Std.Data.'))
P = sorted((r for r in raw if sel(r)), key=lambda r: (int(r[0]), int(r[2]), r[3])); pos = {r[3]: i for i, r in enumerate(P)}
import functools; sys.setrecursionlimit(100000)
@functools.lru_cache(None)
def need(n):   # store facts used by theorem n, looking through internal helpers
    o = set()
    for c in T[n][7].split(',') if n in T else ():
        if c in pos: o.add(c)
        elif c in T and T[c][4] == 'true' and c != n: o |= need(c)
    return frozenset(o - {n})
D = [[pos[c] for c in need(r[3])] for r in P]; late = sum(j >= i for i, d in enumerate(D) for j in d); print(len(P), 'theorems in the store; uses', sum(map(len, D)), '; uses pointing forward', late)
fam = lambda m: (m.split('.')[2]); F = C.Counter(fam(r[1]) for r in P); print(F.most_common(45))
sig = lambda r: (r[3].split('.')[-1], tuple(sorted(int(x.split('*')[1]) for x in r[6].split(',') if x))); seen = set(); copy = []
for r in P: s = sig(r); copy.append(s in seen); seen.add(s)
n = np.array([len(d) for d in D]); copy = np.array(copy); print('copies', copy.sum(), '; needs 0/1/2/3-5/6+', [(int(((n >= a) & (n <= b)).sum()), int(((n >= a) & (n <= b) & ~copy).sum())) for a, b in ((0, 0), (1, 1), (2, 2), (3, 5), (6, 999))])
print('problems (2 or more needs, no copy) by field', C.Counter(fam(P[i][1]) for i in range(len(P)) if n[i] >= 2 and not copy[i]).most_common(45))
use = C.Counter(j for d in D for j in d); print('facts used at least once', len(use), 'top shares', [round(v / sum(use.values()), 4) for _, v in use.most_common(5)], [P[j][3] for j, _ in use.most_common(8)])
