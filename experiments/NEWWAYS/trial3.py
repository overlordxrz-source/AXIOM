"""Exploratory, trial kinds and dev papers only: the learned directions on top of the vectors as they are (trial 2 took the field out first, which cost more than learning gave). Positive control: a map that did see the tested kind."""
import numpy as np; from core import *
S = Set("dev"); raw = unit(S.V); X = S.V - S.V.mean(0); sizes = (1, 20); R = {n: [] for n in sizes}; K = []
def onraw(kinds, k, b): return unit(S.V @ learned(S, kinds, 0, k, b))
names = ["raw", "raw, mean out", "k=20 b=.5", "k=20 b=1.5", "k=60 b=1.5", "k=60 b=4", "saw the kind, k=60 b=1.5", "saw the kind, k=60 b=4"]
for q in TRIAL:
    o = [x for x in TRIAL if x != q]
    Z = dict(zip(names, [raw, unit(X), onraw(o, 20, .5), onraw(o, 20, 1.5), onraw(o, 60, 1.5), onraw(o, 60, 4), onraw(TRIAL, 60, 1.5), onraw(TRIAL, 60, 4)]))
    for n in sizes: r = bundles(S, Z, [q], n); R[n] += [v[1] for v in r.values()]; K += [q] * len(r) if n == 1 else []
    print(q, flush=True)
K = np.array(K); rng = np.random.default_rng(5); ks = sorted(set(K))
for n in sizes:
    A = np.array(R[n]); print(f"\n{n} papers a question, {len(A)} ways; difference to raw, 95% range over kinds")
    B = np.array([np.concatenate([A[K == k] for k in rng.choice(ks, len(ks))]).mean(0) for _ in range(2000)])
    for i, m in enumerate(names): d = B[:, i] - B[:, 0]; print(f"  {m:26} {A[:, i].mean():.4f}  {A[:, i].mean() - A[:, 0].mean():+.4f} [{np.quantile(d, .025):+.4f}, {np.quantile(d, .975):+.4f}]")
