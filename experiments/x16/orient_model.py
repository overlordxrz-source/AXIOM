"""EXPLORATORY (written after gate 0 was scored). Which attribute is which: how often can 64 unlabelled readings of the TRUE attributes settle the orientation, for a reader that
  habit     reads every population as if it were the practised one (best of the 48 turns under the practised densities),
  informed  knows the changed population (the same, under its own densities): the best any method could do from the pools alone,
  paired    does not know the population, sees both pools, and takes the relative turn under which their distributions agree best.
Bends: each attribute t in (0, 1) is bent to t^g, log g normal with spread b, independently per surface; the readers integrate over g. Output: matching level if the rest were perfect. python orient_model.py [reps] > results/X16/orient_model.txt"""
import sys, json; sys.path.insert(0, 'experiments/x16'); sys.argv, av = sys.argv[:1], sys.argv[1:]; from g0 import *
from world import inv
REP = int(av[0]) if av else 300; BN = 60; GM = np.linspace(-2, 2, 9); wt = np.exp(-GM ** 2 / 2); wt /= wt.sum(); PM = [list(h[0]) for h in H]; SG = np.array([h[1] for h in H])
u01 = lambda x: np.clip((x - .05) / .9, 1e-6, 1 - 1e-6)
def logp(pop, b):
    """log density of each attribute and its mirror image on a grid, for every bend: [attribute][sign][bend][bin]"""
    x = u01(pop(np.random.default_rng(1610), 200000)); o = np.zeros((3, 2, len(GM), BN))
    for k in range(3):
        for s, v in enumerate((x[:, k], 1 - x[:, k])):
            for q, z in enumerate(GM): c = np.histogram(v ** np.exp(b * z), BN, (0, 1))[0] + 20.; o[k, s, q] = np.log(c / c.mean())
    return o
def scores(U, L, b):
    """U: pools [rep][n][3] as seen (already turned and bent). log likelihood of each of the 48 turns"""
    B = np.minimum((U * BN).astype(int), BN - 1); t = np.zeros((len(U), 3, 3, 2))          # seen attribute a comes from true attribute k with sign s
    for a in range(3):
        for k in range(3):
            for s in range(2): q = np.stack([L[k, s, z][B[:, :, a]].sum(1) for z in range(len(GM))], 1) + np.log(wt); m = q.max(1, keepdims=True); t[:, a, k, s] = (m + np.log(np.exp(q - m).sum(1, keepdims=True)))[:, 0]
    return np.stack([sum(t[:, a, PM[h][a], int(SG[h][a] < 0)] for a in range(3)) for h in range(48)], 1)
def compose_level(pop):
    """matching level of the true attributes when the partner is turned by h, for each h"""
    r = np.random.default_rng(1611); return np.mean([[ranks(x, act(h, x)).mean() for h in H] for x in (pop(r, 64) for _ in range(12))], 0)
IDX = {(tuple(p), tuple(s)): i for i, (p, s) in enumerate(H)}
def rel(h1, h2): a = act(H[h1], act(inv(H[h2]), E3)); return int(np.argmin([np.abs(act(h, E3) - a).sum() for h in H]))
E3 = np.random.default_rng(0).random((5, 3)); REL = np.array([[rel(i, j) for j in range(48)] for i in range(48)])
def qdist(U, V):
    """paired reader: total gap between sorted values, seen attribute a of U against attribute k of V, mirrored or not"""
    su, sv, sm = np.sort(U, 1), np.sort(V, 1), np.sort(1 - V, 1); t = np.stack([np.stack([np.abs(su[:, :, a, None] - w).mean(1) for w in (sv, sm)], -1) for a in range(3)], 1); return np.stack([sum(t[:, a, PM[h][a], int(SG[h][a] < 0)] for a in range(3)) for h in range(48)], 1)
def model(pop, b, n, seed=0, L0={}):
    r = np.random.default_rng([1612, seed]); L0.setdefault(b, logp(WORLD['asym'], b)); L1 = logp(pop, b); lv = compose_level(pop); bend = lambda x: x ** np.exp(b * np.clip(r.normal(size=(REP, 1, 3)), -2, 2)); U, V = [bend(u01(pop(r, REP * n)).reshape(REP, n, 3)) for _ in range(2)]; o = {}
    for nm, L in (('habit', L0[b]), ('informed', L1)): i, j = scores(U, L, b).argmax(1), scores(V, L, b).argmax(1); o[nm] = float(lv[REL[i, j]].mean()); o[nm + '_same'] = float(100 * (i == j).mean())
    k = qdist(U, V).argmin(1); o['paired'] = float(lv[k].mean()); o['paired_same'] = float(100 * (k == HID).mean()); return o
if __name__ == '__main__':
    assert REL[5, 5] == HID and (np.diag(REL) == HID).all(); P = {'practised': WORLD['asym'], **{f'new{i}': WORLD[f'new{i}'] for i in range(6)}, **{j: anypop(j) for j in range(60)}}; O = {}
    print('matching level (and % of pairs oriented alike) if everything but the orientation were perfect; pools of n unlabelled true attributes')
    for b in (0., .2, .4):
        for n in (64, 1024):
            O[b, n] = {k: model(p, b, n, 0) for k, p in P.items() if n == 64 or not isinstance(k, int)}; ro = lambda d: ' '.join(f'{m} {d[m]:5.1f} ({d[m + "_same"]:3.0f}%)' for m in ('habit', 'informed', 'paired')); print(f'\nbend {b}, n {n}'); [print(f'  {k:10s}', ro(O[b, n][k])) for k in list(P)[:7]]; q = [O[b, n][f'new{i}'] for i in range(6)]; print('  mean of new0-5', ro({k: np.mean([v[k] for v in q]) for k in q[0]}))
    rec = {s: json.load(open(f'results/X16/pred_{s}.json')) for s in ('fit', 'test')}; print('\nDoes the habit model, with no fitted number, say how well the network does on the 60 fresh populations? Level = 50 + (level on the practised population - 50) x (model share)')
    sw = [json.load(open(f'results/X16/swap_{s}.json')) for s in range(6)]; c = np.mean([np.mean([e['cell']['true'][0][0][0][0] for e in w if e['grp'] == 'new']) for w in sw]); R2 = lambda y, p: 1 - ((y - p) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    for b in (0., .2, .4):
        for s, rg in (('fit', range(30)), ('test', range(30, 60))):
            y = np.array([np.mean([e['true'] for e in rec[s] if e['pop'] == j]) for j in rg]); cov = np.array([[e['coverage'] for e in rec[s] if e['pop'] == j][0] for j in rg]); odd = np.array([j % 2 == 1 for j in rg])
            for m in ('habit', 'informed', 'paired'): p = np.array([50 + (c - 50) * (O[b, 64][j][m] - 50) / (O[b, 64]['practised'][m] - 50) for j in rg]); print(f'  bend {b} {s:4s} {m:9s} R2 {R2(y, p):+.2f}  correlation {np.corrcoef(y, p)[0, 1]:+.2f}  mean predicted {p.mean():.1f} actual {y.mean():.1f} | only the 15 populations not pulled toward the practised one: correlation {np.corrcoef(y[odd], p[odd])[0, 1]:+.2f} (coverage {np.corrcoef(y[odd], cov[odd])[0, 1]:+.2f}) | all, coverage {np.corrcoef(y, cov)[0, 1]:+.2f}')
