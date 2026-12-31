"""Review: are rules of test problems among the 560 own training problems, or in other fields? Rules compared up to the order of the questions, turning them round, and naming of results (invariant fingerprint, odds ignored)."""
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, ".."))
import numpy as np
from fields_practice import PRACTICE
from fields_new import NEW, nofield
def key(W, F):
    """drop questions that never matter; fingerprint from uniform influences, pair influences and level sizes: equal rules always get equal keys, unequal rules nearly always differ"""
    W = np.asarray(W); F = np.unique(np.asarray(F).astype(int), return_inverse=True)[1]; n = int(np.log2(len(F))); x = np.arange(1 << n); ok = W > 0
    D = np.stack([(F != F[x ^ 1 << i]) & ok & ok[x ^ 1 << i] for i in range(n)], 1).astype(int); full = ok.all(); keep = [i for i in range(n) if D[:, i].any()] if full else range(n)
    D = D[:, list(keep)]; sc = 2 ** (n - D.shape[1]); C = D.T @ D // sc; s = D.sum(1); T = np.einsum('xi,xj,xk->ijk', D, D, D) // sc
    q = sorted((C[i, i], tuple(sorted(C[i])), tuple(sorted(T[i].ravel()))) for i in range(len(C))); return hash((D.shape[1], bool(full), tuple(np.sort(np.bincount(F[ok])) // (sc if full else 1)), tuple(np.bincount(s, minlength=10) // sc), tuple(q)))
def keys(f, seed, want):
    r = np.random.default_rng(seed); out = []
    while len(out) < want:
        W, F = f(r); u = np.asarray(F).astype(int)[np.asarray(W) > 0]
        if len(u) < 4 or np.bincount(u).max() / len(u) >= .97: continue
        out.append(key(W, F))
    return out
TR = {k: keys(f, 9000 + i, 560) for i, (k, f) in enumerate(NEW.items())}; PR = set(z for i, f in enumerate(PRACTICE.values()) for z in keys(f, 9100 + i, 80)); NO = set(keys(nofield, 9200, 560))
print("fresh draws of the same generators (price filter not applied)\nfield: different rules among 560 | share of 100 test rules seen in own training | in the 560 practice problems | in 560 no-field problems | in other new fields")
for i, (k, f) in enumerate(NEW.items()):
    t = keys(f, 9300 + i, 100); sh = lambda S: np.mean([z in S for z in t]); print(f"{k:11} {len(set(TR[k])):4d} | {sh(set(TR[k])):.2f} | {sh(PR):.2f} | {sh(NO):.2f} |", {j: float(round(sh(set(v)), 2)) for j, v in TR.items() if j != k and sh(set(v)) > 0})
