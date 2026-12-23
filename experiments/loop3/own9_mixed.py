"""How mixed is OWN9's order? For each field and draw: rank correlation with library order; share of a problem's 20 predecessors (same field) from its own file;
rank correlation of position with depth (longest chain of needed facts below); for each scored problem the mean position (0..1) of the facts it needs. Reads results/X18/record.npz only."""
import numpy as np, heapq
R = np.load('results/X18/record.npz'); D, Dp, fam, copy, mod = (R[k] for k in ('D', 'Dp', 'fam', 'copy', 'mod')); n = len(fam); dep = [sorted(set(D[Dp[i]:Dp[i + 1]].tolist())) for i in range(n)]
depth = np.zeros(n, int)
for i in range(n): depth[i] = 1 + max((depth[j] for j in dep[i]), default=-1)
ch = [[] for _ in range(n)]
for i in range(n):
    for j in dep[i]: ch[j].append(i)
def mixed(seed):
    key = np.random.default_rng([9, seed]).random(n); need = np.array([len(d) for d in dep]); h = [(key[i], i) for i in range(n) if need[i] == 0]; heapq.heapify(h); o = []
    while h:
        _, i = heapq.heappop(h); o.append(i)
        for c in ch[i]:
            need[c] -= 1
            if need[c] == 0: heapq.heappush(h, (key[c], c))
    return np.array(o)
rk = lambda x: np.argsort(np.argsort(x, kind='stable'), kind='stable'); sp = lambda a, b: np.corrcoef(rk(a), rk(b))[0, 1]; out = []
for name, o in [('library', np.arange(n)), ('draw 1', mixed(1)), ('draw 2', mixed(2))]:
    for g, G in enumerate(['numbers', 'sequences', 'maps']):
        s = o[(fam[o] == g) & (copy[o] == 0)]; m = mod[s]; p = np.arange(len(s)); same = np.mean([(m[i - 20:i] == m[i]).mean() for i in range(20, len(s))]); base = (np.unique(m, return_counts=True)[1] ** 2).sum() / len(s) ** 2; t = len(s) // 3
        out.append(f'{name:8s} {G:10s} n {len(s):6d}  corr. with library {sp(p, s):+.2f}  with depth {sp(p, depth[s]):+.2f}  mean depth per third {depth[s[:t]].mean():.1f} {depth[s[t:2*t]].mean():.1f} {depth[s[2*t:]].mean():.1f}  same file among the last 20: {same:.0%} (chance {base:.0%})'); print(out[-1], flush=True)
open('results/LOOP3/own9_mixed.txt', 'w').write('\n'.join(out) + '\n')
