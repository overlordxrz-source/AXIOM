"""C5b. Negative controls for C5, same world and seeds. (C5: the blind-order forecast missed, 25 checks against over 50 expected.)
`hidden types`: memory is kept as in C5, but the names of the operations are reshuffled for every problem, so a step's kind cannot be recognised from one problem to the next.
`gap`: one operation is wrong in every reasoner; only problems that use it are counted.
Forecast: with hidden types the last 100 problems need as many checks as blind order, within 20% (.85); with a gap no problem is solved except by accident, under 25% (.7)."""
import itertools, numpy as np
Q, L, m, N, S = 12, 6, 3, 400, 97; out = []
for seed in range(6):
    r = np.random.default_rng(seed); op = np.stack([r.permutation(S) for _ in range(Q)]); ok = np.zeros((m, Q), bool)
    while not (ok.any(0).all() and (ok.sum(1) >= 4).all() and (ok.sum(0) < m).sum() >= 9): ok = r.random((m, Q)) < .5
    f = np.stack([[op[q] if ok[s, q] else r.permutation(S) for q in range(Q)] for s in range(m)]); P = []
    while len(P) < N:
        x, c = r.integers(S), r.integers(Q, size=L); y = x; t = [x] * m
        for q in c: y = op[q][y]; t = [f[s, q][t[s]] for s in range(m)]
        if all(z != y for z in t): P.append((x, c, y, t))
    combos = np.array(list(itertools.product(range(m), repeat=L))); cnt = np.ones((m, Q)); neg = np.ones((m, Q)); A = dict(vote=[], state=[], major=[], blind=[], memory=[], base=[])
    real = [c.copy() for _, c, _, _ in P]; names = [r.permutation(Q) for _ in P]
    for (x, c, y, t), nm in zip(P, names):
        A['vote'].append(max(set(t), key=t.count) == y); tr = np.zeros((m, L + 1), int); tr[:, 0] = x
        for k, q in enumerate(c): tr[:, k + 1] = [f[s, q][tr[s, k]] for s in range(m)]
        hit = False
        for s in range(m):
            for k in range(L):
                z = tr[s, k]
                for q in c[k:]: z = f[s, q][z]
                hit |= z == y
        A['state'].append(hit); z = x
        for q in c: v = [f[s, q][z] for s in range(m)]; z = max(set(v), key=v.count)
        A['major'].append(z == y); val = np.full(len(combos), x)
        for k, q in enumerate(c): val = f[combos[:, k], q, val]
        def checks(order):
            seen = set()
            for j in order:
                if val[j] in seen: continue
                seen.add(val[j])
                if val[j] == y: return len(seen), j, seen
            return len(seen), None, seen
        A['blind'].append(checks(r.permutation(len(combos)))[0]); p = cnt / (cnt + neg); score = np.log(p[combos, nm[c][None]]).sum(1) + 1e-6 * r.random(len(combos)); n, j, seen = checks(np.argsort(-score)); A['memory'].append(n)
        same = val == y; w = np.exp(score - score[same].max()) * same; w /= w.sum()       # every combination that reproduces the accepted answer shares the credit
        for k, q in enumerate(nm[c]):
            for s in range(m): g = w[combos[:, k] == s].sum(); cnt[s, q] += g; neg[s, q] += (1 - g) * (g < .5)
        A['base'].append(len(set(val)))
    out.append([100 * np.mean(A['vote']), 100 * np.mean(A['state']), 100 * np.mean(A['major']), np.mean(A['blind']), np.mean(A['memory'][:25]), np.mean(A['memory'][-100:]), np.median(A['memory'][-100:]), (S + 1) / 2])
o = np.array(out); f = lambda j: f'{o[:, j].mean():.1f} ({o[:, j].min():.1f} to {o[:, j].max():.1f})'
G = []
for seed in range(6):
    r = np.random.default_rng(100 + seed); op = np.stack([r.permutation(S) for _ in range(Q)]); ok = np.zeros((m, Q), bool)
    while not (ok[:, 1:].any(0).all() and (ok.sum(1) >= 4).all()): ok = r.random((m, Q)) < .5; ok[:, 0] = False
    F = np.stack([[op[q] if ok[s, q] else r.permutation(S) for q in range(Q)] for s in range(m)]); cb = np.array(list(itertools.product(range(m), repeat=L))); h = tot = 0
    while tot < N:
        x, c = r.integers(S), r.integers(Q, size=L); c[r.integers(L)] = 0; y = x; v = np.full(len(cb), x)
        for k, q in enumerate(c): y = op[q][y]; v = F[cb[:, k], q, v]
        tot += 1; h += (v == y).any()
    G.append(100 * h / tot)
T = [f'C5b: checks until solved, blind order {f(3)} | memory with operation names reshuffled for every problem, last 100 problems {f(5)}', f'One operation wrong in every reasoner: some combination hits the right final answer by accident in {np.mean(G):.1f}% ({min(G):.1f} to {max(G):.1f})']
open('results/ASSESS/c5b.txt', 'w').write('\n'.join(T) + '\n'); print('\n'.join(T))
