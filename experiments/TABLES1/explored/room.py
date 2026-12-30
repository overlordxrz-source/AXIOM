import pickle, sys, numpy as np; sys.path.insert(0, '/Users/overlord/Projects/AXIOM-claude/experiments/TABLES1'); from ways import WAYS
D = [pickle.load(open(f'devc{p}.pkl', 'rb')) for p in (0, 1)]; G = np.array([m[0] for d in D for m in d[0]]); R = [r for d in D for r in d[2]]
gs = [g for g in sorted(set(G)) if (G == g).sum() >= 15]; fm = lambda v: np.mean([v[G == g].mean() for g in gs])
win = 7
tab = np.array([[r[h].mean(0) for h in (0, 1)] for r in R])   # tables x half x ways
one = tab[:, :, win].mean(1); own = np.mean([np.take_along_axis(tab[:, 1 - h], tab[:, h].argmin(1)[:, None], 1)[:, 0] for h in (0, 1)], 0)
col = np.array([np.mean([np.take_along_axis(r[1 - h], r[h].argmin(1)[:, None], 1).mean() for h in (0, 1)]) for r in R])
print('one way for all', fm(one).round(4), '| each table its own best (chosen on other hidings)', fm(own).round(4), '| each column its own best', fm(col).round(4))
print('share of tables whose own best is', {w: round(float(np.mean(tab.mean(1).argmin(1) == i)), 3) for i, w in enumerate(WAYS)})
