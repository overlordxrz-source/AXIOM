"""Two planted records to test the scorer. informative: half of the topics have true links, visible as agreement. blind: every problem follows its topic with probability 1/2, a coin that leaves no trace beforehand.
Problems that do not follow their topic need two of six facts that are "in use" for a while (recency finds them, links mislead)."""
import sys, numpy as np
kind, path = sys.argv[1], sys.argv[2]; r = np.random.default_rng(7); N, TOP = 9000, 180; base = 3 * TOP; S, D, fam, mod = [], [], [], []
pool = {}; hot = r.integers(0, 1200, (N // 100 + 1, 6)); linked = r.random(TOP) < .5; tf = r.integers(0, 3, TOP)
order = np.repeat(np.arange(N // 25), 25)
for i in range(N):
    t = r.integers(0, TOP); fam.append(tf[t]); mod.append(int(order[i]) * 3 + tf[t]); s = {t * 3, t * 3 + int(r.integers(1, 3)), base + int(r.integers(0, 6)), base + int(r.integers(0, 6)), base + 6 + int(r.integers(0, 300))}; S.append(sorted(s))
    if i < 1200: D.append([]); continue
    if t not in pool: pool[t] = r.integers(0, 1200, 5)
    hit = linked[t] if kind == 'informative' else r.random() < .5
    D.append(sorted(set(r.choice(pool[t], 2, replace=False).tolist() if hit else r.choice(hot[i // 100], 2, replace=False).tolist())))
f = lambda L: (np.concatenate([np.array(x, np.int32) for x in L]), np.cumsum([0] + [len(x) for x in L])); a, b = f(S); c, d = f(D)
np.savez_compressed(path, S=a, Sp=b, D=c, Dp=d, fam=np.array(fam, np.int8), mod=np.array(mod, np.int32), copy=np.zeros(N, bool), samename=np.zeros(N, bool))
