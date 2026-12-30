"""Were the made-up worlds fair for two families of types? Registered judge (mjudge.judge, pooled), 12 types in two families of 6, 3 worlds together.
'listed': functions react to the listed traits, which one family lacks. 'one hidden': functions react only to ONE unlisted trait that family A lacks; listed traits also follow the family but no function reads them.
'none hidden': listed traits follow the family, functions react to traits spread evenly."""
import sys, os, numpy as np
from multiprocessing import Pool
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'); sys.path.insert(0, os.path.join(R, 'experiments', 'MISSING1'))
import mjudge as M
STRONG = len(sys.argv) > 1
def world(case, seed, K=12, each=70, nf=22, L=9):
    r = np.random.default_rng(seed); A = np.arange(K) < K // 2; P = r.uniform(.05, .6, (2 * L, K)); P[:, A] = np.where(r.random((2 * L, 1)) < .5, 0, P[:, A])   # a trait is missing in all of family A or in none
    if case == 'none hidden': P[L:] = r.uniform(.05, .5, L)[:, None]
    if case == 'one hidden': P[L:] = r.uniform(.05, .3, L)[:, None]; P[L] = np.where(A, 0, r.uniform(.4, .9, K))
    kind = np.repeat(np.arange(K), each); T, B = (r.random((2 * L, len(kind))) < P[:, kind] for _ in 'ab'); base = L if case != 'listed' else 0
    react = [set((r.choice(L, r.integers(1, 3), replace=False) + base).tolist()) | {-1 - int(r.integers(0, 5))} for _ in range(nf)]
    if case == 'one hidden': react = [x | ({L} if r.random() < (.9 if STRONG else .4) else set()) for x in react]
    val = r.integers(0, 50, (6, len(kind))); rows, parts = [], []
    for f in range(nf):
        for g in [-1] + list(range(nf)):
            s = react[f] | (react[g] if g >= 0 else set()); row = val[sorted(-x for x in s if x < 0)].sum(0)
            for t in sorted(x for x in s if x >= 0): row = np.where(B[t], row * 7 + 1000 * (t + 1), row)
            rows.append(row); parts.append((f, g))
    O, i = np.unique(np.array(rows), axis=0, return_index=True); return M.judge(O, kind, np.array(parts)[i], nf, T[:L], kind, r.dirichlet(np.ones(20), K), seed=seed)
if __name__ == '__main__':
    jobs = [(c, 900 + k) for c in ('listed', 'one hidden', 'none hidden') for k in range(36)]
    # argument 'strong': 90% of the functions read the hidden trait instead of 40%
    with Pool(6) as p: res = p.starmap(world, jobs, 3)
    for c in ('listed', 'one hidden', 'none hidden'):
        t = [x for (a, _), x in zip(jobs, res) if a == c]; q = [M.pooled(t[i:i + 3], i) for i in range(0, 36, 3)]; v = [x['verdict'] for x in q]; ok = [x for x in q if 'q' in x]
        print(c, '| three together', {x: v.count(x) for x in dict.fromkeys(v)}, '| p < .05 in', sum(x['p'] < .05 for x in ok), 'of', len(ok), '| flagged, difference (median)', *(np.round(np.median([(x['q'][0][0], x['q'][2][0]) for x in ok], 0), 2) if ok else ''), '| single worlds usable', sum(x['verdict'] != 'TOO FEW' for x in t), 'of 36')
