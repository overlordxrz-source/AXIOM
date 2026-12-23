"""OWN12, see OWN12.md. Reads results/LOOP3/own11_FIELD.npz (win_*, near_*, third per draw) and the stream orders (seeds [10, draw])."""
import numpy as np
R = np.load('results/X18/record.npz'); mod = R['mod']; out = []
def say(s): out.append(s); print(s, flush=True)
for F in ('numbers', 'sequences', 'maps'):
    Z = np.load(f'results/LOOP3/own11_{F}.npz'); P, sc = Z['P'], Z['scored']; n = len(P); f = mod[P]; u, k = np.unique(f, return_inverse=True); I = np.random.default_rng(1).integers(0, len(u), (4000, len(u))); L, N, V = Z['win_links'], Z['win_none'], Z['near_links']; W = sc.sum()
    def ci(e, m): E_, Q = np.bincount(k, e.sum(0), len(u)), np.bincount(k, m.sum(0).astype(float), len(u)); v = 100 * E_[I].sum(1) / np.maximum(Q[I].sum(1), 1e-9); return f'{100 * E_.sum() / Q.sum():+.2f} [{np.percentile(v, 2.5):+.2f}, {np.percentile(v, 97.5):+.2f}]', np.percentile(v, 2.5)
    say(f'{F}: scored closable problems {W}, three draws'); g = (L - N) * sc; say(f'   per draw memory wins {(g > 0).sum() / 3:.0f} problems and loses {(g < 0).sum() / 3:.0f}; perfect foresight would add {100 * (g < 0).sum() / 3 / W:.1f} per 100 to always using links')
    m = np.broadcast_to(sc, V.shape); q = np.quantile(V[m], [.2, .4, .6, .8]); b = np.digitize(V, q)
    for j in range(5): s = m & (b == j); say(f'   nearness fifth {j + 1} (mean {V[s].mean():.2f}): wins {(g[s] > 0).sum() / 3:.0f}, losses {(g[s] < 0).sum() / 3:.0f}, gain per 100 {ci(g * s, s)[0]}')
    gate, rnd = np.zeros((3, n)), np.zeros((3, n)); use = []; C = np.r_[0, np.linspace(.2, 1, 17), 2]
    for d in range(3):
        st = np.random.default_rng([10, d + 1]).permutation(n); rr = np.random.default_rng([12, d]); hv, hg, dec = [], [], np.zeros(n, bool)
        for x in st:
            if len(hv) >= 100: a, e = np.array(hv[-1000:]), np.array(hg[-1000:]); c = C[np.argmax([e[a >= c].sum() for c in C])]
            else: c = 0
            dec[x] = V[d, x] >= c; hv.append(V[d, x]); hg.append(L[d, x] - N[d, x])
        gate[d] = np.where(dec, L[d], N[d]); p = dec[sc].mean(); use.append(p); rnd[d] = p * L[d] + (1 - p) * N[d]
    say(f'   the rule uses memory on {np.mean(use):.0%} of the problems; closed per draw: never {(N * sc).sum() / 3:.0f}, always {(L * sc).sum() / 3:.0f}, rule {(gate * sc).sum() / 3:.0f}, random gate {(rnd * sc).sum() / 3:.0f}'); say(f'   rule - always {ci((gate - L) * sc, m)[0]}; rule - random gate {ci((gate - rnd) * sc, m)[0]}; rule - never {ci((gate - N) * sc, m)[0]}')
open('results/LOOP3/own12.txt', 'w').write('\n'.join(out) + '\n')
