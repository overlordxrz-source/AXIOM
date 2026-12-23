"""Room among the four-state machines (exploratory, 23 December 2026): what does a proof cost if the right automaton is told, if automata are tried small first, and if they are tried in an order learned on OTHER branches? Cost = abstract moves, failed checks included."""
import sys, numpy as np; z = np.load('scratch/never/count0/count0.npz'); O = np.unpackbits(z['ok'], axis=1)[:, :int(z['nd'])].astype(bool); V = z['moves'].astype(float); size, br = z['size'], z['branch']
any_ = O.any(1); O, V, br = O[any_], V[any_], br[any_]; rng = np.random.default_rng(0); print('machines', len(O), 'branches', len(set(br)))
oracle = np.where(O, V, np.inf).min(1)
def bill(order, rows):   # tries and moves until the first proof when the automata are tried in this order
    o, v = O[rows][:, order], V[rows][:, order]; f = o.argmax(1); c = np.cumsum(v, 1)[np.arange(len(rows)), f]; return f + 1, c
small = np.argsort(size, kind='stable'); t, c = bill(small, np.arange(len(O)))
print(f'told: median {np.median(oracle):.0f}, mean {oracle.mean():.0f} moves | small first: tries median {np.median(t):.0f} mean {t.mean():.1f}, moves median {np.median(c):.0f} mean {c.mean():.0f}')
ub = np.unique(br); fold = dict(zip(ub.tolist(), rng.integers(0, 5, len(ub)).tolist())); f = np.array([fold[b] for b in br]); T, C = np.zeros(len(O)), np.zeros(len(O))
def learn(rows, steps=60):   # greedy: the automaton that proves most of what is still open per move spent; rest small first
    left = np.ones(len(rows), bool); o, v = O[rows], V[rows]; seq = []
    while left.any() and len(seq) < steps:
        g = o[left].sum(0) / v[left].mean(0); j = int(g.argmax())
        if not o[left][:, j].any(): break
        seq.append(j); left &= ~o[:, j]
    s = set(seq); return np.array(seq + [j for j in small if j not in s])
for k in range(5):
    te = np.where(f == k)[0]; order = learn(np.where(f != k)[0]); T[te], C[te] = bill(order, te)
print(f'order learned on other branches: tries median {np.median(T):.0f} mean {T.mean():.2f}, moves median {np.median(C):.0f} mean {C.mean():.0f}')
gap = c.mean() - oracle.mean(); print(f'room (1 - told/small first) in mean moves: {1 - oracle.mean() / c.mean():.2f}; share of that gap closed by the learned fixed order: {(c.mean() - C.mean()) / gap:.3f}')
hard = size[np.where(O, np.arange(O.shape[1])[None], 10**6).argmin(1)] >= 3
need = np.where(O, size[None], 99).min(1)
for q in (1, 2, 3, 4): r = need == q; print(f'needs {q} classes: {r.sum()} machines; told {oracle[r].mean():.0f}, small first {c[r].mean():.0f}, learned order {C[r].mean():.0f} moves (tries {t[r].mean():.0f} -> {T[r].mean():.1f})')
