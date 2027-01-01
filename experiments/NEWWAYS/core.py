"""NEWWAYS: a second space, learned from pairs 'same way of working, other field', tested on kinds of ways it never saw."""
import numpy as np, pickle, pathlib, sys
H = pathlib.Path(__file__).resolve(); R = H.parents[2] / "scratch"; sys.path.insert(0, str(H.parent))
from ways2 import KIND, NAME
KINDS = sorted(set(KIND)); _o = np.random.default_rng(20270103).permutation(len(KINDS)); TRIAL = [KINDS[i] for i in _o[::2]]; TEST = [KINDS[i] for i in _o[1::2]]
unit = lambda A: A / (np.linalg.norm(A, axis=1, keepdims=True) + 1e-9)
class Set:
    def __init__(s, name):
        K = pickle.load(open(R / f"newways_{name}_kept.pkl", "rb")); s.V = np.load(R / f"newways_{name}.npy").astype(np.float64); s.f = np.array([r[1] for r in K]); s.sub = np.array([r[2] for r in K]); s.text = [r[4] for r in K]
        s.Y = np.zeros((len(K), len(NAME)), bool)
        for i, r in enumerate(K): s.Y[i, r[3]] = True
        s.Kd = np.stack([s.Y[:, [j for j, k in enumerate(KIND) if k == q]].any(1) for q in KINDS], 1)
        s.C = s.V.copy()
        for x in set(s.sub): i = s.sub == x; s.C[i] -= s.V[i].mean(0) * i.sum() / (i.sum() + 10) + s.V[s.f == s.f[i][0]].mean(0) * 10 / (i.sum() + 10)
def white(C, a):  # a = 0: nothing, a = 1: every direction equally wide
    e, U = np.linalg.eigh(C.T @ C / len(C)); return U * (np.maximum(e, e.max() * 1e-4) ** (-a / 2)) @ U.T
def learned(S, kinds, a, k, b, Y=None):
    """ways of the kinds given; means of each way in each field; directions in which the means of one way agree between fields. k directions widened by b."""
    Y = S.Y if Y is None else Y; W = white(S.C, a); Z = S.C @ W; F = sorted(set(S.f)); B = np.zeros((Z.shape[1],) * 2); tot = 0
    for j, q in enumerate(KIND):
        if q not in kinds: continue
        M, n = [], []
        for f in F:
            i = Y[:, j] & (S.f == f)
            if i.sum() >= 10: M.append(Z[i].mean(0)); n.append(i.sum())
        if len(M) >= 2:
            M = np.array(M); s = M.sum(0); B += (np.outer(s, s) - M.T @ M) / len(M) / (len(M) - 1); tot += 1
    e, U = np.linalg.eigh(B / tot); o = np.argsort(-e)[:k]; P = U[:, o]; g = np.sqrt(np.maximum(e[o], 0) / max(e[o[0]], 1e-12)); return W @ (np.eye(len(W)) + P * (b * g) @ P.T)
def score(S, M, kinds, A=None, queries=60, seed=0):
    """for a paper (way m, field f) and every other field g: how often does a paper of g with way m stand nearer than one of the same subfield of g with no way of that kind"""
    Z = unit((S.C if A is None else A) @ M) if M is not None else unit(S.V if A is None else A); rng = np.random.default_rng(seed); F = sorted(set(S.f)); out = {}
    for j, q in enumerate(KIND):
        if q not in kinds: continue
        neg = ~S.Kd[:, KINDS.index(q)]; c = []
        for g in F:
            G = np.flatnonzero(S.f == g); p = G[S.Y[G, j]]
            if len(p) < 15: continue
            T = [(p[S.sub[p] == x], G[neg[G] & (S.sub[G] == x)]) for x in sorted(set(S.sub[p]))]; T = [(a, b) for a, b in T if len(b) >= 10]; n = sum(len(a) for a, _ in T)
            if n < 15: continue
            for f in F:
                u = np.flatnonzero((S.f == f) & S.Y[:, j])
                if f == g or len(u) < 15: continue
                u = rng.choice(u, min(queries, len(u)), replace=False); r = 0
                for a, b in T:
                    sb = np.sort(Z[u] @ Z[b].T, 1); sa = Z[u] @ Z[a].T; r += sum(np.searchsorted(x, y).sum() for x, y in zip(sb, sa)) / len(b) / len(u)
                c.append(r / n)
        if c: out[NAME[j]] = (q, float(np.mean(c)), len(c))
    return out

def bundles(S, Zs, kinds, size=20, draws=5, seed=0, base=True):
    """Zs: name -> vectors. From SIZE papers of one field that use a way (against the mean of their field): are papers of another field with that way ranked before papers of the same subfield without that kind? Same draws for every arm."""
    rng = np.random.default_rng(seed); F = sorted(set(S.f)); out = {}; mean = {(a, f): Z[S.f == f].mean(0) for a, Z in Zs.items() for f in F}
    for j, q in enumerate(KIND):
        if q not in kinds: continue
        neg = ~S.Kd[:, KINDS.index(q)]; c = []
        for g in F:
            G = np.flatnonzero(S.f == g); p = G[S.Y[G, j]]
            if len(p) < 15: continue
            T = [(p[S.sub[p] == x], G[neg[G] & (S.sub[G] == x)]) for x in sorted(set(S.sub[p]))]; T = [(a, b) for a, b in T if len(b) >= 10]; n = sum(len(a) for a, _ in T)
            if n < 15: continue
            for f in F:
                u = np.flatnonzero((S.f == f) & S.Y[:, j])
                if f == g or len(u) < max(15, size): continue
                U = [rng.choice(u, size, replace=False) for _ in range(draws)]; row = []
                for a, Z in Zs.items():
                    P = np.array([Z[x].mean(0) - (mean[a, f] if base else 0) for x in U]); r = 0
                    for A_, B_ in T:
                        sb = np.sort(P @ Z[B_].T, 1); sa = P @ Z[A_].T; r += sum((np.searchsorted(x, y) + np.searchsorted(x, y, "right")).sum() / 2 for x, y in zip(sb, sa)) / len(B_) / len(P)
                    row.append(r / n)
                c.append(row)
        if c: out[NAME[j]] = (q, np.mean(c, 0), len(c))
    return out
def folds(S, kinds, a, k, b, Y=None, pool=None):
    """vectors for each tested kind, the map learned without that kind"""
    return {q: unit(S.C @ learned(S, [x for x in (pool or kinds) if x != q], a, k, b, Y)) for q in kinds}
