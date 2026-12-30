"""Checks: answers recomputed by chain name; the one trait behind bytes; shuffled kinds with exact chances; how many different pairs stand behind the pair counts; power of the registered judge at the case numbers of the real worlds."""
import sys, os, collections, time, numpy as np
from own import *
R0 = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..')); sys.path[:0] = [os.path.join(R0, 'experiments', 'OTHERKIND'), os.path.join(R0, 'experiments', 'SWITCH1')]
import worlds as V, judge as Jd
S = sys.argv[1]; r = np.random.default_rng(3)
def run(O, kind, keep, s, T=60, sel=None, weight='start'):
    ks, I, J, C, n = counts(O, kind); st = starts(O, kind, ks, I, J, C, n, s, T, np.random.default_rng(5), keep(I, J, C) if keep else None); x = summary(st, sel and [ks.index(k) for k in sel], weight)
    return 'none left' if x is None else f'worth {x[2]:.1f} (one other {x[0]:.2f}, ten home {x[1][3]:.2f}, starts {x[4]:.2f})'
for w in ('lines', 'bytes', 'orders', 'tables'):
    d, O, inv = load(S, w); F = V.FUN[w]; o = d['obj']; seen = {}
    for i in r.choice(len(d['names']), 60, replace=False):
        fs = d['names'][i].split(' of ')[::-1]; y = o
        for f in fs: y = [F[f](x) for x in y]
        seen[i] = tuple(y)
    ids = list(seen); good = all((seen[a] == seen[b]) == (inv[a] == inv[b]) for a in ids for b in ids); same = collections.Counter(x for k in set(d['kind']) for x in {o[j] for j in np.flatnonzero(d['kind'] == k)}); print(w, 'answers recomputed by name agree with the merged classes:', good, '; objects that occur in two or more kinds:', sum(v > 1 for v in same.values()))
    sh = np.random.default_rng(9).permutation(d['kind']); T = 12 if w == 'lines' else 60; print('   kinds shuffled, exact:', *[f'after {s}: {run(O, sh, None, s, T)};' for s in (5, 30)])
d, O, inv = load(S, 'bytes'); kind = d['kind']; hi = np.array([max(x) > 127 for x in d['obj']]); C0 = lambda I, J: sum((O[I, j] != O[J, j]).astype(int) for j in np.flatnonzero(~hi))
rest = lambda I, J, C: np.flatnonzero(C0(I, J) > 0); only = lambda I, J, C: np.flatnonzero(C0(I, J) == 0)
ks, I, J, C, n = counts(O, kind); print('bytes: pairs refuted only by objects with a byte over 127:', len(only(I, J, C)), 'of', len(I))
for s in (5, 30): print(f'  bytes after {s}: all {run(O, kind, None, s)}; without the pairs only a byte over 127 refutes: {run(O, kind, rest, s)}; those alone: {run(O, kind, only, s)}')
for w in ('lines', 'bytes', 'orders'):
    d, O, inv = load(S, w); kind = d['kind']; ks, I, J, C, n = counts(O, kind); g = np.random.default_rng(1)
    for s in (5, 30):
        cnt = np.zeros(len(I), int)
        for t in range(240):
            q = np.arange(len(I))
            for j in g.permutation(np.flatnonzero(kind == ks[t % len(ks)]))[:s]: q = q[O[I[q], j] == O[J[q], j]]
            cnt[q] += 1
        t = np.sort(cnt)[::-1]; print(f'  {w} after {s}: {cnt.sum()} pairs counted in 240 starts, {(cnt > 0).sum()} different ones; the 150 most frequent make up {t[:150].sum() / cnt.sum():.0%}')
print('power of the registered judge in small made-up worlds (real: bytes 7,436 pairs after 30, 11,910 after 5; orders 3,723)')
for n, tr in ((60, 60), (60, 10), (30, 10)):
    for st in (1, 2):
        for t in (5, 30):
            v = [Jd.test(*Jd.made_up(st, np.random.default_rng(500 + k), n=n, traits=tr), seed=k, START=t) for k in range(8)]; print(f'  chains {n}, traits {tr}, difference {st}, after {t}: median pairs {np.median([x["pairs"] for x in v]):.0f}; worth', ' '.join(f"{x['worth'][0]:.0f}" for x in v), dict(collections.Counter(Jd.verdict(x) for x in v)), flush=True)
