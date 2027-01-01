"""Exploratory, trial kinds and dev papers only: is trial 3's small gain (learned directions on top of the vectors as they are) more than widening any directions gives? Controls: ways shuffled among papers of the same subfield (3 draws); the broadest directions within subfields."""
import numpy as np; from core import *
S = Set("dev"); raw = unit(S.V); sizes = (1, 5); R = {n: [] for n in sizes}; K = []; rng = np.random.default_rng(11); Ys = []
for _ in range(3):
    Y = S.Y.copy()
    for x in set(S.sub): i = np.flatnonzero(S.sub == x); Y[i] = S.Y[rng.permutation(i)]
    Ys.append(Y)
def on(o, b, Y=None): return unit(S.V @ learned(S, o, 0, 60, b, Y))
e, U = np.linalg.eigh(S.C.T @ S.C / len(S.C)); P = U[:, -60:]; g = np.sqrt(e[-60:] / e[-1]); broad = lambda b: unit(S.V + S.V @ (P * (b * g)) @ P.T)
names = ["raw", "learned b=1.5", "learned b=4", "shuffled 1 b=1.5", "shuffled 2 b=1.5", "shuffled 3 b=1.5", "shuffled 1 b=4", "broadest b=1.5", "broadest b=4"]; br = [broad(1.5), broad(4)]
for q in TRIAL:
    o = [x for x in TRIAL if x != q]; Z = dict(zip(names, [raw, on(o, 1.5), on(o, 4)] + [on(o, 1.5, Y) for Y in Ys] + [on(o, 4, Ys[0])] + br))
    for n in sizes: r = bundles(S, Z, [q], n); R[n] += [v[1] for v in r.values()]; K += [q] * len(r) if n == 1 else []
    print(q, flush=True)
K = np.array(K); rng = np.random.default_rng(5); ks = sorted(set(K))
for n in sizes:
    A = np.array(R[n]); print(f"\n{n} papers a question, {len(A)} ways; difference to raw, 95% range over kinds; kinds above raw")
    B = np.array([np.concatenate([A[K == k] for k in rng.choice(ks, len(ks))]).mean(0) for _ in range(2000)])
    for i, m in enumerate(names): d = B[:, i] - B[:, 0]; print(f"  {m:20} {A[:, i].mean():.4f}  {A[:, i].mean() - A[:, 0].mean():+.4f} [{np.quantile(d, .025):+.4f}, {np.quantile(d, .975):+.4f}]  {sum(A[K == k, i].mean() > A[K == k, 0].mean() for k in ks)}/{len(ks)}")
