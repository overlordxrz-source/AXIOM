"""X18, post hoc: can the signals tell that a problem's neighbours are bad (a), and does that tell how dear L is (b)? Regressions judged on files never fitted."""
import sys; sys.path.insert(0, 'experiments/x18'); src = open('experiments/x18/diag2.py').read().split('for kind, rec, pre in')[0]; exec(src)
def auc(y, p): r = np.argsort(np.argsort(p)); a, b = y.sum(), (~y).sum(); return (r[y].sum() - a * (a - 1) / 2) / a / b
out = []
for kind in ('noise', 'coh'):
    d = Data('results/X18/record.npz', sys.argv[1], kind); c = Data('results/X18/record.npz', sys.argv[1], 'clean'); y = np.clip(one(d, 2) - np.minimum(one(d, 0), one(d, 1)), -6, 6); extra = one(d, 2) - one(c, 2); m = (np.arange(d.n) >= 1000) & ((d.badw > .5) | (d.badw < .5)); bad = d.badw > .5
    for t in 'bc':
        p = cv(d.Z[m][:, TIER[t]], bad[m].astype(float), d.file[m]); say(f'{kind}, signals {t}: bad neighbours recognised, area under curve {auc(bad[m], p):.3f}; disadvantage of L explained {r2(y[m], cv(d.Z[m][:, TIER[t]], y[m], d.file[m])):.3f}; extra cost of L caused by the bad links explained {r2(np.clip(extra[m], -6, 6), cv(d.Z[m][:, TIER[t]], np.clip(extra[m], -6, 6), d.file[m])):.3f}')
    say(f'{kind}: if told outright which neighbours are bad: disadvantage of L explained {r2(y[m], cv(d.badw[m][:, None], y[m], d.file[m])):.3f}')
open('results/X18/seen.txt', 'w').write('\n'.join(out) + '\n')
