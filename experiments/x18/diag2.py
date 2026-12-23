"""X18, post hoc diagnosis of the failed control: do the signals foretell HOW MUCH dearer L is than the better of C and S? Regression, judged on files (and on families) never fitted. No policy, no claim."""
import sys; sys.path.insert(0, 'experiments/x18'); from score import *
out = []; say = lambda s: (out.append(s), print(s, flush=True)); one = lambda D, k: np.maximum.reduceat(D.P[:, k], D.ptr[:-1])
def r2(y, p): return 1 - ((y - p) ** 2).mean() / y.var()
def cv(X, y, grp, k=5, seed=0):
    g = np.random.default_rng(seed).permutation(np.unique(grp)); fold = {f: i % k for i, f in enumerate(g)}; f = np.array([fold[a] for a in grp]); p = np.zeros(len(y))
    for i in range(k):
        a, b = f != i, f == i; mu, sd = X[a].mean(0), X[a].std(0) + 1e-9; F = lambda Z: np.c_[np.ones(len(Z)), Z, Z ** 2]; A = F(np.clip((X[a] - mu) / sd, -3, 3)); w = np.linalg.solve(A.T @ A + 10 * np.eye(A.shape[1]), A.T @ y[a]); p[b] = F(np.clip((X[b] - mu) / sd, -3, 3)) @ w
    return p
for kind, rec, pre in (('planted, informative', f'{sys.argv[1]}/plant_informative.npz', f'{sys.argv[1]}/pl_informative'), ('planted, coin', f'{sys.argv[1]}/plant_blind.npz', f'{sys.argv[1]}/pl_blind'), ('record', 'results/X18/record.npz', f'{sys.argv[1]}/real/p')):
    d = Data(rec, pre, 'clean'); y = one(d, 2) - np.minimum(one(d, 0), one(d, 1)); y = np.clip(y, -6, 6); m = np.arange(d.n) >= 1000; rec30 = np.array([y[max(0, i - 30):i].mean() if i else 0. for i in range(d.n)])
    for t in 'abc': say(f'{kind}, signals {t}: explained variance of the disadvantage of L, new files {r2(y[m], cv(d.Z[m][:, TIER[t]], y[m], d.file[m])):.3f}, new families {r2(y[m], cv(d.Z[m][:, TIER[t]], y[m], d.fam[m], 3)):.3f}')
    say(f'{kind}, outcomes of the last 30 problems only: new files {r2(y[m], cv(rec30[m][:, None], y[m], d.file[m])):.3f}; with signals c: {r2(y[m], cv(np.c_[d.Z, rec30][m], y[m], d.file[m])):.3f}; sd of the disadvantage {y[m].std():.2f} doublings')
open('results/X18/diag2.txt', 'w').write('\n'.join(out) + '\n')
