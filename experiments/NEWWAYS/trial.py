"""Exploratory: trial kinds only, dev papers only. Map for a kind is learned from the other trial kinds."""
import sys, numpy as np; from core import *
S = Set("dev"); print(len(S.V), "papers; trial kinds:", TRIAL)
def line(name, res):
    v = np.array([x[1] for x in res.values()]); q = np.array([x[0] for x in res.values()]); print(f"{name:34} {v.mean():.4f}  by kinds {np.mean([v[q == k].mean() for k in set(q)]):.4f}  ways {len(v)}", flush=True); return res
line("as it is", score(S, None, TRIAL)); 
for a in (0, .5, 1): line(f"field out, widths {a}", score(S, white(S.C, a), TRIAL))
def folds(a, k, b, Y=None, A=None):
    r = {}
    for q in TRIAL: r |= score(S, learned(S, [x for x in TRIAL if x != q], a, k, b, Y), [q], A)
    return r
for a in (.5, 1):
    for k in (8, 20, 60):
        for b in (1, 3, 10): line(f"learned a={a} k={k} b={b}", folds(a, k, b))
rng = np.random.default_rng(1); Y = S.Y.copy()
for x in set(S.sub): i = np.flatnonzero(S.sub == x); Y[i] = S.Y[rng.permutation(i)]
line("ways by lot a=.5 k=20 b=3", folds(.5, 20, 3, Y))
