"""Reviewer: the 38 sampled kinds of the PRICERULE review (same draws; seed = argument), matched to the 188 kinds; and how large the plain-price losses are"""
import json, random, numpy as np
from collections import Counter
from profiles import HERE, W, LOOK, tab, up, level, SETS
K = {d["f"]: d for d in map(json.loads, open(HERE / "kinds.jsonl"))}; keys, vals = [], []
for f in K:
    t = np.unique(tab(np.array([f >> x & 1 for x in range(32)]), LOOK)); t = np.unique(np.r_[t, (1 << 32) - 1 - t]); keys.append(t); vals.append(np.full(len(t), f))
keys, vals = np.concatenate(keys), np.concatenate(vals); o = np.argsort(keys); keys, vals = keys[o], vals[o]
def kind(f): T = tab(f, W); i = np.searchsorted(keys, T).clip(0, len(keys) - 1); h = vals[i[keys[i] == T]]; assert len(set(h.tolist())) == 1; return int(h[0]), T
Q = [lambda d: d, lambda d: d * d, lambda d: 2 ** d, lambda d: d + 1000 * (d > 4), lambda d: d ** .5, lambda d: 50 ** d]; rng = random.Random(int(__import__("sys").argv[1])); seen = []; C = Counter(); X = Counter()
for trial in range(220):
    terms = rng.sample([s for s in range(1, 32) if s.bit_count() > 1], rng.randint(1, 7)); f = np.array([sum(w & s == s for s in terms) & 1 for w in range(32)])
    if trial % 3 == 0: k = rng.randint(3, 16); f = np.zeros(32, int); f[rng.sample(range(32), k)] = 1
    if not f.any() or f.all(): continue
    k, T = kind(f); ids = up(level, 5, T); u, n = np.unique(ids, return_counts=True); B = []; c = Counter()
    for i, m in zip(u, n): c[min(sum(2 ** d * a for d, a in enumerate(p)) for p in SETS[i])] += int(m)
    key = (int(f.sum()), tuple(c[v] for v in sorted(c)))      # their key: yes worlds and how often each 2^d price occurs (first try with my own exact kinds gave another 38)
    if key in seen: continue
    seen.append(key)
    for q in Q: v = np.array([min(sum((q(d + 1) - q(d)) * a for d, a in enumerate(p)) for p in SETS[i]) for i in u], float); B.append(v <= v.min() * (1 + 1e-12))
    v = "CLASH" if not np.logical_and.reduce(B).any() else "same" if all((b == B[0]).all() for b in B) else "overlap"; C[v] += 1; d = K[k]; X[(v, "champion" if d["champion"] else "clash" if d["clash"] else "one view, way changes")] += 1
    if len(seen) == 38: break
print("trials", trial + 1, "kinds", len(seen), dict(C)); print(dict(X))
F = [d for d in K.values() if d["rank"] == 5]; S = [d for d in F if d["clash"]]; Z = sum(d["size"] for d in F)
for j, t in enumerate(("lucky", "unlucky")): print(t, {c: (sum(d["natloss"][j] > c for d in S), sum(d["natloss"][j] > c for d in F), round(sum(d["size"] for d in F if d["natloss"][j] > c) / Z, 3)) for c in (.001, .01, .05, .1)}, "(clash kinds, all kinds, by lot) with plain-price loss above")
