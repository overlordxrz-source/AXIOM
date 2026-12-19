"""F028: transfer of K=2 reading policies across domains (prereg research/preregistrations/F028.md).
Ground-truth tables L[i,j,v,w] (leaf loss of the class x_i=v, x_j=w) are computed for analysis only; costs charged
to each arm are the analytic row counts stated in the prereg."""
import sys, json, itertools
from math import comb
import numpy as np
sys.path.insert(0, 'experiments')
from f025_fakes import build_full
from f023_graphs import setup
G = 8


def f010_cell(n):
    X, C = build_full(n, G)
    return np.array(X, dtype=np.int64), (lambda m: int(C[m].max(axis=0).min(axis=1).max()))


def sp_cell(coupling):
    E, P, Q = setup('G2'); ix = {e: i for i, e in enumerate(E)}
    W = np.array(list(itertools.product(range(G + 1), repeat=len(E))), dtype=np.int64)
    a1, a2, b1, b2 = (W[:, ix[k]] for k in ('a1', 'a2', 'b1', 'b2'))
    cond = {'CAP': (a1 + a2 <= G) & (b1 + b2 <= G), 'CAP34': (4 * (a1 + a2) <= 3 * G) & (4 * (b1 + b2) <= 3 * G),
            'SUM': W.sum(1) == G * len(E) // 2, 'PAIR': a1 == b2, 'SUMA': a1 + a2 == G}[coupling]
    W = W[cond]; lens = W @ P.T; reg = lens - lens.min(axis=1, keepdims=True)
    return W, (lambda m: int(reg[m].max(axis=0).min()))


CELLS = {'S_F': lambda: f010_cell(4), 'T3': lambda: f010_cell(5), 'T1': lambda: sp_cell('CAP'), 'T2': lambda: sp_cell('CAP34'),
         'S_C': lambda: sp_cell('CAP'), 'S_S': lambda: sp_cell('SUM'), 'D1': lambda: sp_cell('PAIR'),
         'D2': lambda: sp_cell('SUMA'), 'D3': lambda: sp_cell('SUM')}


def table(X, leaf):
    n = X.shape[1]; L = np.full((n, n, G + 1, G + 1), -1, dtype=np.int64); cnt = np.zeros_like(L)
    for i in range(n):
        for j in range(n):
            if i == j: continue
            for v in range(G + 1):
                mv = X[:, i] == v
                if not mv.any(): continue
                for w in range(G + 1):
                    m = mv & (X[:, j] == w)
                    if m.any(): L[i, j, v, w] = leaf(m); cnt[i, j, v, w] = m.sum()
    return L, cnt


def tree_value(L, i0, br):
    n = L.shape[0]; best = 0; worst = None
    for v in range(G + 1):
        row = L[i0, br[v], v]
        if (row >= 0).any():
            k = int(row.max())
            if k > best or worst is None: best, worst = max(best, k), (v, int(row.argmax())) if k >= best else worst
    return best, worst


def optimal_tree(L):
    n = L.shape[0]; out = []
    for i0 in range(n):
        br = []; val = 0
        for v in range(G + 1):
            cands = [(int(L[i0, j, v].max()) if (L[i0, j, v] >= 0).any() else -1, j) for j in range(n) if j != i0]
            k, j = min(cands); br.append(j); val = max(val, k)
        out.append((val, i0, br))
    return min(out, key=lambda t: (t[0], t[1]))


def M_and_witness(X, L, cnt):
    n = X.shape[1]; pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    per = np.array([[L[i, j, x[i], x[j]] for i, j in pairs] for x in X])
    wcost = np.array([sum(cnt[i, j, x[i], x[j]] for i, j in pairs) for x in X])
    return int(per.min(axis=1).max()), per.min(axis=1), wcost


def analyse(Ln, X, L, cnt, A, M, trees):
    lb, wc = Ln
    rec = []
    for (i0, br) in trees:
        V, worst = tree_value(L, i0, br)
        cert = V == M; wit = None; wcost = 0
        if cert:
            v, w = worst
            cls = np.where((X[:, i0] == v) & (X[:, br[v]] == w))[0]
            wit = False
            for k, x in enumerate(cls):
                wcost += int(wc[x])
                if lb[x] == V: wit = True; break
        rec.append((V, cert, wit, wcost))
    return rec


if __name__ == '__main__':
    data = {}
    for name, mk in CELLS.items():
        X, leaf = mk(); L, cnt = table(X, leaf); M, lb, wc = M_and_witness(X, L, cnt)
        val, i0, br = optimal_tree(L)
        data[name] = dict(X=X, L=L, cnt=cnt, M=M, lb=lb, wc=wc, A=val, tree=(i0, br))
        print(json.dumps(dict(cell=name, n=X.shape[1], size=len(X), A_K2_tree=val, M=M, first_read=i0)), flush=True)
    rng = np.random.default_rng(20261219)
    targets = ['T1', 'T2', 'T3', 'D1', 'D2', 'D3']
    for t in targets:
        d = data[t]; n = d['X'].shape[1]
        trees = []
        for _ in range(5000):
            i0 = int(rng.integers(n)); trees.append((i0, [int(rng.choice([j for j in range(n) if j != i0])) for _ in range(G + 1)]))
        rec = analyse((d['lb'], d['wc']), d['X'], d['L'], d['cnt'], d['A'], d['M'], trees)
        print(json.dumps(dict(kind='null', target=t, trees=5000, certified=sum(r[1] for r in rec), optimal=sum(r[0] == d['A'] for r in rec))), flush=True)
    pairs = [('S_F', 'T1'), ('S_F', 'T2'), ('S_C', 'T3'), ('S_C', 'T2'), ('S_F', 'T3'), ('S_S', 'T1'), ('S_S', 'T2')] + \
            [(s, dd) for s in ('S_F', 'S_C', 'S_S') for dd in ('D1', 'D2', 'D3')]
    for s, t in pairs:
        ds, dt = data[s], data[t]; ns, nt = ds['X'].shape[1], dt['X'].shape[1]
        i0s, brs = ds['tree']; trees = []
        for sig in itertools.permutations(range(nt), ns):
            for flip in (0, 1):
                br = [sig[brs[(G - w) if flip else w]] for w in range(G + 1)]
                trees.append((sig[i0s], br))
        rec = analyse((dt['lb'], dt['wc']), dt['X'], dt['L'], dt['cnt'], dt['A'], dt['M'], trees)
        c = sum(r[1] for r in rec); size = len(dt['X']); exact = comb(nt, 2) * size
        Et = (len(trees) + 1) / (c + 1)
        wits = [r for r in rec if r[1]]
        wmean = float(np.mean([r[3] for r in wits])) if wits else 0.0
        cost = Et * size + wmean if c else len(trees) * size + exact
        print(json.dumps(dict(kind='transfer', source=s, target=t, maps=len(trees), distinct=len({(a, tuple(b)) for a, b in trees}),
                              certified=c, optimal=sum(r[0] == dt['A'] for r in rec), worse_than_A=sum(r[0] > dt['A'] for r in rec),
                              witness_hits=sum(bool(r[2]) for r in wits), E_tries=round(Et, 2), cost_rows=round(cost), exact_rows=exact,
                              ratio=round(cost / exact, 3))), flush=True)
