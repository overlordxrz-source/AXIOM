import sys, numpy as np
sys.path.insert(0, 'experiments/lost')
import inside_rule as R
from inside import LAST
d = []
for k in ("ratio", "rest", "digit", "count"):
    z = np.load(f'scratch/lost2/read/real_{k}.npz', allow_pickle=True); g = lambda x: z[f"{k}/{x}"]
    y = g("y"); keep = y >= 0
    hit = lambda P: (P.argmax(1) == y).astype(float)
    d.append(hit(g("P")[LAST]) - hit(g("A"))); print(k, round(d[-1].mean(), 4), "n", len(y))
r = np.random.default_rng(0); B = [np.mean([x[r.integers(0, len(x), len(x))].mean() for x in d]) for _ in range(2000)]
print("pooled, equal weight:", round(np.mean([x.mean() for x in d]), 4), "range", np.percentile(B, [2.5, 97.5]).round(4))
