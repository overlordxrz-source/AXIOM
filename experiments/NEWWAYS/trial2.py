"""Exploratory, trial kinds and dev papers only: single papers against bundles; what the query's field alone does."""
import numpy as np, sys; from core import *
S = Set("dev"); raw = unit(S.V); C = unit(S.C); sizes = (1, 5, 20)
grid = [(0, 20, 3), (0, 60, 3), (.5, 20, 3), (.5, 60, 3), (.5, 60, 10)]
W5, W1 = unit(S.C @ white(S.C, .5)), unit(S.C @ white(S.C, 1)); R = {n: [] for n in sizes}; 
def themes(A, k=2048, keep=2, rounds=12, seed=0):  # rival: unlearned themes, as in Astra's library: every paper keeps its strongest two of 2,048
    r = np.random.default_rng(seed); T = A[r.choice(len(A), k, replace=False)].astype(np.float32); A = A.astype(np.float32)
    for _ in range(rounds):
        i = np.concatenate([(A[j:j + 4096] @ T.T).argmax(1) for j in range(0, len(A), 4096)]); N = np.zeros_like(T); np.add.at(N, i, A); n = np.bincount(i, minlength=k); N[n == 0] = A[r.choice(len(A), (n == 0).sum())]; T = unit(N)
    return T
T = themes(raw); 
def sparse(A):
    O = np.zeros((len(A), len(T)), np.float32)
    for j in range(0, len(A), 4096): s = A[j:j + 4096].astype(np.float32) @ T.T; i = np.argpartition(-s, 2, 1)[:, :2]; np.put_along_axis(O[j:j + 4096], i, np.take_along_axis(s, i, 1), 1)
    return O
TH = sparse(raw) @ T  # a paper rebuilt from its two themes
names = ["themes", "raw", "centred", "wide .5", "wide 1"] + [f"learned {g}" for g in grid] + ["by lot (.5,20,3)"]
rng = np.random.default_rng(1); Y = S.Y.copy()
for x in set(S.sub): i = np.flatnonzero(S.sub == x); Y[i] = S.Y[rng.permutation(i)]
for q in TRIAL:
    o = [x for x in TRIAL if x != q]; Z = dict(zip(names, [TH, raw, C, W5, W1] + [unit(S.C @ learned(S, o, *g)) for g in grid] + [unit(S.C @ learned(S, o, .5, 20, 3, Y))]))
    for n in sizes: R[n] += [v[1] for v in bundles(S, Z, [q], n).values()]
    print(q, flush=True)
for n in sizes:
    A = np.array(R[n]); print(f"\n{n} papers a question, {len(A)} ways"); [print(f"  {m:24} {x:.4f}") for m, x in zip(names, A.mean(0))]
