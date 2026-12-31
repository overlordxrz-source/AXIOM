"""PROPOSE1, the world. All 11,451 terms with up to three operations over x, y, z and three unknown operations on a small number world. A law is a pair of terms that always agree.
What FOLLOWS from the laws found (renaming, putting terms in, replacing equals inside, all within three operations) is free and counts as known. Price: one operation applied to one assignment = 1, values are kept; looking at one candidate = 1."""
import sys, numpy as np
from itertools import product, permutations
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import connected_components
sys.path.insert(0, __file__.replace('PROPOSE1', 'JUDGEROOM').rsplit('world.py', 1)[0])
from engine import LIB
OP, L, R, SIZE = [-1] * 3, [-1] * 3, [-1] * 3, [0] * 3
start = [0, 3]
for n in (1, 2, 3):
    for a in range(n):
        for o in range(3):
            for l in range(start[a], start[a + 1]):
                for r in range(start[n - 1 - a], start[n - a]): OP.append(o); L.append(l); R.append(r); SIZE.append(n)
    start.append(len(OP))
OP, L, R, SIZE = map(np.array, (OP, L, R, SIZE)); T = len(OP); IN = start[3]     # IN: terms with at most two operations, the only ones that can be inside another
TAB = np.full((3, IN, IN), -1); TAB[OP[3:], L[3:], R[3:]] = np.arange(3, T)
def put(t, sub):                                           # term t with arrays of terms for x, y, z; -1 where too long
    if t < 3: return sub[t]
    a, b = put(L[t], sub), put(R[t], sub); ok = (a >= 0) & (b >= 0) & (a < IN) & (b < IN); out = np.full(len(a), -1); out[ok] = TAB[OP[t], a[ok], b[ok]]; return out
def leaves(t): return np.bincount([t], minlength=3) if t < 3 else leaves(L[t]) + leaves(R[t])
def instances(s, t):
    ls, lt = leaves(s), leaves(t); used = np.flatnonzero(ls + lt); E = []
    for z in product(range(4), repeat=len(used)):
        zz = np.zeros(3, int); zz[used] = z
        if SIZE[s] + ls @ zz <= 3 and SIZE[t] + lt @ zz <= 3:
            g = np.meshgrid(*[np.arange(start[k], start[k + 1]) for k in z], indexing='ij'); sub = [np.zeros(g[0].size, int)] * 3
            for u, x in zip(used, g): sub[u] = x.ravel()
            E.append(np.stack([put(s, sub), put(t, sub)]))
    E = np.concatenate(E, 1); return E[:, (E >= 0).all(0)]
def close(cls, edges):                                     # smallest set of equals that holds the edges and is closed under replacing equals inside
    n = T; e = [np.stack([np.arange(n), cls]), edges]
    while True:
        E = np.concatenate(e, 1); k, c = connected_components(coo_matrix((np.ones(E.shape[1]), E), shape=(n, n)), directed=False); first = np.full(k, n); np.minimum.at(first, c, np.arange(n)); new = first[c]
        key = (OP[3:] * n + new[L[3:]]) * n + new[R[3:]]; _, i, inv = np.unique(key, return_index=True, return_inverse=True); extra = np.stack([np.arange(3, n), 3 + i[inv.ravel()]])
        if (new[extra[0]] == new[extra[1]]).all(): return new
        e = [np.stack([np.arange(n), new]), extra]
class World:
    def __init__(w, names, m, seed):
        a = np.arange(m); A = [LIB[x](a[:, None] * np.ones(m, int), a[None] * np.ones((m, 1), int), m).astype(int) for x in names]; r = np.random.default_rng(seed); w.names, w.N = names, m ** 3
        X = np.array(list(product(range(m), repeat=3)))[r.permutation(m ** 3)].T; V = np.zeros((T, w.N), np.int8); V[:3] = X
        for n in (1, 2, 3):
            s = slice(start[n], start[n + 1])
            for o in range(3): k = np.arange(s.start, s.stop)[OP[s] == o]; V[k] = A[o][V[L[k]], V[R[k]]]
        w.V = V; _, w.true = np.unique(V, axis=0, return_inverse=True); w.true = w.true.ravel(); w.goal = T - len(np.unique(w.true)); w.reset()
    def reset(w): w.depth = np.zeros(T, int); w.depth[:3] = w.N; w.bill = 0; w.cls = np.arange(T); w.laws = []; w.curve = [(0, 0)]; w.seen = set()
    def compute(w, t, d):                                  # values of t on the first d assignments; its parts first
        if w.depth[t] < d: w.compute(L[t], d); w.compute(R[t], d); w.bill += d - w.depth[t]; w.depth[t] = d
    def differ(w, s, t):                                   # number of assignments looked at until they differ; N if never
        x = w.V[s] != w.V[t]; return int(x.argmax()) + 1 if x.any() else w.N
    def learn(w, s, t):
        w.cls = close(w.cls, instances(s, t)); w.laws.append((s, t)); w.curve.append((w.bill, w.known()))
    def known(w): return (T - len(np.unique(w.cls))) / w.goal
    def ask(w, s, t):                                      # check one proposed law
        w.bill += 1
        if w.cls[s] == w.cls[t]: return None
        d = w.differ(s, t); w.compute(s, d); w.compute(t, d)
        if w.true[s] == w.true[t]: w.learn(s, t); return True
        return False
def sort_terms(w, order, target=1., note=None):            # the rival without proposals: put terms, one after another, in drawers by how they behave; two in one drawer to the end = a law
    reps = np.zeros(T, int); RV = np.zeros((T, w.N), np.int8); n = 0; w.seen = set(); have = w.known()
    for t in order:
        if have >= target: return
        w.bill += 1
        if w.cls[t] in w.seen: continue
        b0 = w.bill; hit = False
        if n:
            x = RV[:n] != w.V[t]; a = x.any(1); d = np.where(a, x.argmax(1) + 1, w.N); w.compute(t, int(d.max()))
            for i in np.flatnonzero(d > w.depth[reps[:n]]): w.compute(reps[i], int(d[i]))
            if not a.all(): hit = True; w.learn(reps[np.flatnonzero(~a)[0]], t); w.seen = set(w.cls[reps[:n]].tolist()); new = w.known()
        if note is not None: note(t, (new - have) if hit else 0., w.bill - b0)
        if hit: have = new; continue
        reps[n] = t; RV[n] = w.V[t]; n += 1; w.seen.add(int(w.cls[t]))
def show(t): return 'xyz'[t] if t < 3 else f'({show(L[t])}{"+*#"[OP[t]]}{show(R[t])})'
