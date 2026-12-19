"""Summary of memory_compute.py over seeds: t 95% intervals over seeds; gains against the cell's best conventional arm are in score_primary.txt."""
import json, sys, numpy as np; from scipy import stats
D = [json.load(open(f)) for f in sys.argv[1:]]; h = lambda v: stats.t.ppf(.975, len(v) - 1) * np.std(v, ddof=1) / len(v) ** .5; print('fit cpu s', [round(d['fit_s']) for d in D])
for k in D[0]:
    if k != 'fit_s': v = np.array([d[k] for d in D]); g = v[:, 2] - v[:, 0]; print(f'{k:28s} large memory {v[:, 0].mean():5.1f}  stored memory {v[:, 1].mean():5.1f}  network+raw {v[:, 2].mean():5.1f}  network - large {g.mean():+5.2f} +- {h(g):.2f} ({(g > 0).sum()}/{len(g)})  large - stored {(v[:, 0] - v[:, 1]).mean():+5.2f}')
