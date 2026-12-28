"""inside.py ANSWERS.jsonl STATES_DIR OUT.npz MODE KIND ...     python3 (numpy, scipy)
Can a reader, fitted on other questions, get more about the right answer from an inner step than from the output (A), and is it still there at the end?  research/preregistrations/LOST2.md
MODE real | null (right answers drawn from A's own chances) | lost (null, and the right answer planted in steps 22 to 39 of some attempts) | said (null, planted in steps 22 to 44)
KIND ... : the kinds scored; every kind in ANSWERS helps to fit the reader that is carried over."""
import glob, json, sys, time, os; sys.path[:0] = [os.path.dirname(os.path.abspath(__file__))]
import numpy as np, read
from scipy.optimize import minimize
STEPS = [8, 22, 29, 33, 36, 39, 41, 43, 44]; CAND = [1, 2, 3, 4, 5]; LAST = 8
KS = ((0, 1e-3), (20, 1e-2), (20, 1e-1), (60, 3e-2), (60, 3e-1), (150, 1e-1), (150, 1.), (-1, 1e-2), (-1, 1e-1))      # directions kept and ridge; -1: the whole state as it lies, so that a weak direction is not cut away
def load(ans, sdir):
    L = {}
    for k, D in read.load(ans).items():
        m = {}
        for q in sorted(glob.glob(f"{sdir}/{k}_*.npz")): w = np.load(q); m.update(zip(w["seed"].tolist(), w["X"]))
        miss = [d["seed"] for d in D if d["seed"] not in m]; assert not miss, f"{k}: {len(miss)} questions without inner state"
        dig = lambda x: x.strip("\u2581 ") in list("0123456789"); keep = [d for d in D if dig(d["top"][0][0])]; z = np.array([d["z2"] for d in keep]); mass = np.exp(z).sum(1).clip(1e-6, 1 - 1e-6); other = np.array([max([v for w, v in d["top"] if not dig(w)] or [d["top"][-1][1]]) for d in keep])
        L[k] = dict(n=len(D), z=z, s=np.array([d["s"] for d in keep], int).reshape(len(keep), -1), y=np.array([d["y"] for d in keep]), g=np.array([d["g"] for d in keep]), u=np.c_[np.log(mass / (1 - mass)) / 5, other / 10], W=z.argmax(1), X=np.stack([m[d["seed"]] for d in keep]))
    return L
def fit2(P, C, y, h, w=None):
    """scores = P[question, digit] . t + C[question] . B[digit]; ridge 1e-3 on t, h on B"""
    n, p, k = len(y), P.shape[2], C.shape[1]; I = np.arange(n); w = np.full(n, 1 / n, np.float32) if w is None else w.astype(np.float32); C = np.ascontiguousarray(C, np.float32); Q = np.ascontiguousarray(P, np.float32).reshape(n * 10, p)
    def f(v):
        v = v.astype(np.float32); t, B = v[:p], v[p:].reshape(k, 10); s = (Q @ t).reshape(n, 10) + C @ B; s -= s.max(1, keepdims=True); q = np.exp(s); z = q.sum(1, keepdims=True); l = -(w * (s[I, y] - np.log(z[:, 0]))).sum(dtype=np.float64); q /= z; q[I, y] -= 1; q *= w[:, None]
        return l + 5e-4 * float(t @ t) + h / 2 * float((B * B).sum()), np.concatenate([Q.T @ q.ravel() + 1e-3 * t, (C.T @ q + h * B).ravel()]).astype(np.float64)
    v = minimize(f, np.zeros(p + 10 * k), jac=True, method="L-BFGS-B", options=dict(maxiter=100, ftol=1e-7)).x; return v[:p], v[p:].reshape(k, 10)
class Axes:
    """strongest directions of a set of states, and the states along them"""
    def __init__(s, X):
        X = X.astype(np.float32); s.mu, s.sd = X.mean(0), X.std(0) + 1e-3; Q = (X - s.mu) / s.sd; w, V = np.linalg.eigh(Q @ Q.T); o = np.argsort(-w)[:-1]; w = np.maximum(w[o], 1e-6); s.V = Q.T @ (V[:, o] / np.sqrt(w)); s.sc = np.sqrt(w / len(X)); s.al = np.sqrt((s.sc ** 2).sum())
    def __call__(s, X, k): r = (X.astype(np.float32) - s.mu) / s.sd @ (s.V if k < 0 else s.V[:, :k]); return r / s.al * 10 if k < 0 else r / s.sc[:k]
def ridge(C, R, a): return np.linalg.solve(C.T @ C + a * len(C) * np.eye(C.shape[1], dtype=C.dtype), C.T @ R)
def guess(R, C, Ce, J):
    """guess the reader's ten scores R from the last state C, no right answers used -> guesses for the same questions (each from the others), for new ones, and the share explained"""
    f = lambda a: sum((J == i)[:, None] * (C @ ridge(C[J != i], R[J != i], a)) for i in range(3)); a = min((1e-4, 1e-3, 1e-2, 1e-1), key=lambda a: ((R - f(a)) ** 2).sum()); G = f(a); return G, Ce @ ridge(C, R, a), 1 - ((R - G) ** 2).sum() / max(1e-9, ((R - R.mean(0)) ** 2).sum())
def within(d, y, base, F, half):
    """reader fitted on the same kind"""
    S = d["X"].shape[1]; n = len(y); P = np.zeros((S, n, 10)); H = np.zeros((n, 10)); inner = np.zeros((5, S)); ks = np.zeros((5, S), int); real, back = np.zeros((n, 10)), np.zeros((n, 10)); r2 = []
    for f in range(5):
        tr, te = np.where(F != f)[0], np.where(F == f)[0]; J = read.folds(d["g"][tr], 3, 7); keep = {}
        for j in range(S):
            ax = Axes(d["X"][tr, j]); L = []; part = {}
            for b, (k, h) in enumerate(KS):
                c = ax(d["X"][tr, j], k); l = 0; q = np.zeros((len(tr), 10))
                for i in range(3): t, B = fit2(base[tr][J != i], c[J != i], y[tr][J != i], h); q[J == i] = c[J == i] @ B; l += read.nll(read.soft(base[tr][J == i] @ t + q[J == i]), y[tr][J == i]).sum()
                L.append(l / len(tr)); part[b] = q
            b = int(np.argmin(L)); inner[f, j], ks[f, j] = L[b], b; k, h = KS[b]; t, B = fit2(base[tr], ax(d["X"][tr, j], k), y[tr], h); e = ax(d["X"][te, j], k) @ B; P[j, te] = read.soft(base[te] @ t + e); keep[j] = (part[b], e)
            if j == LAST: al = ax; a = np.random.RandomState(f).rand(len(tr)) < .5; t, B = fit2(base[tr][a], ax(d["X"][tr, j], k)[a], y[tr][a], h); H[te] = read.soft(base[te] @ t + ax(d["X"][te, j], k) @ B)
        s = CAND[int(np.argmin(inner[f, CAND]))]; R, Re = keep[s]; R, Re = R - R.mean(1, keepdims=True), Re - Re.mean(1, keepdims=True); G, Ge, e = guess(R, al(d["X"][tr, LAST], -1), al(d["X"][te, LAST], -1), J); r2.append(e)
        for out, a, b in ((real, R, Re), (back, G, Ge)): ft = lambda B, x: np.concatenate([B, x[:, :, None], (read.rank(x) == 0)[:, :, None] * 1.], 2); out[te] = read.soft(ft(base[te], b) @ read.fit(ft(base[tr], a), y[tr], 1e-4))
    return dict(P=P, half=H, inner=inner, ks=ks, real=real, back=back, r2=np.array(r2))
def carried(L, Y, kind, A, F, steps):
    """reader fitted on all OTHER kinds only; on this kind it gets two numbers (how far to trust its scores and its first choice), fitted on the other questions"""
    O = [k for k in L if k != kind]; y = Y[kind]; T = {}; none = lambda n: np.zeros((n, 10, 1))
    for j in steps:
        Q = np.concatenate([(L[k]["X"][:, j].astype(np.float32) - L[k]["X"][:, j].astype(np.float32).mean(0)) for k in O]); sd = Q.std(0) + 1e-3; Q = Q / sd / 16; yy = np.concatenate([Y[k] for k in O]); w = np.concatenate([np.full(len(Y[k]), 1 / len(Y[k]) / len(O)) for k in O]); X = L[kind]["X"][:, j].astype(np.float32); X = (X - X.mean(0)) / sd / 16; bias = np.broadcast_to(read.eye, (len(yy), 10, 10))
        for h in (1e-4, 1e-3): t, B = fit2(bias, Q, yy, h, w); T[j, h] = X @ B
    off = np.log(A + 1e-12); ft = lambda x: np.stack([x - x.mean(1, keepdims=True), (read.rank(x) == 0) * 1.], 2); out = {}
    C = Axes(L[kind]["X"][:, LAST])(L[kind]["X"][:, LAST], -1); J = lambda tr: read.folds(L[kind]["g"][tr], 3, 7)
    def go(keys, again=False):
        p = np.zeros((len(y), 10)); q = np.zeros((len(y), 10)); used = []
        for f in range(5):
            tr, te = np.where(F != f)[0], np.where(F == f)[0]; th = {c: read.fit(ft(T[c])[tr], y[tr], 1e-5, off[tr]) for c in keys}; c = min(keys, key=lambda c: read.nll(read.soft(off[tr] + ft(T[c])[tr] @ th[c]), y[tr]).mean()); used.append(STEPS[c[0]]); p[te] = read.soft(off[te] + ft(T[c])[te] @ th[c])
            if again: R = T[c] - T[c].mean(1, keepdims=True); G, Ge, _ = guess(R[tr], C[tr], C[te], J(tr)); q[te] = read.soft(off[te] + ft(Ge) @ read.fit(ft(G), y[tr], 1e-5, off[tr]))      # the same scores, guessed back from the last state
        return p, used, q
    out["in"], used, out["back"] = go([c for c in T if c[0] in CAND], True); out["last"] = go([c for c in T if c[0] == LAST])[0]; out["early"] = go([c for c in T if c[0] == 0])[0]; raw = {STEPS[j]: float((T[j, 1e-3].argmax(1) == y).mean()) for j in steps}; return out, used, raw
def plant(L, Y, steps, share, size, seed=3):
    r = np.random.RandomState(seed); V = r.normal(size=(10, next(iter(L.values()))["X"].shape[2])).astype(np.float32)
    for k, d in L.items():
        on = (r.rand(len(Y[k])) < share)[:, None]
        for j in steps: x = d["X"][:, j].astype(np.float32); d["X"][:, j] = (x + on * V[Y[k]] * x.std(0) * size).astype(np.float16)
if __name__ == "__main__":
    a = sys.argv; L = load(a[1], a[2]); mode = a[4]; R = {}; t0 = time.time(); Y = {k: d["y"] for k, d in L.items()}; right = {k: read.setright(d["z"], d["s"], Y[k], d["g"], d["u"])[0] for k, d in L.items()}
    if mode != "real":
        r = np.random.RandomState(11); Y = {k: (p.cumsum(1) > r.rand(len(p), 1)).argmax(1) for k, p in right.items()}
        if mode in ("lost", "said"): plant(L, Y, CAND if mode == "lost" else range(1, 9), float(os.environ.get("SHARE", .08)), float(os.environ.get("SIZE", .5)))
    for k in a[5:]:
        d, y = L[k], Y[k]; A, F, pick = read.setright(d["z"], d["s"], y, d["g"], d["u"]); base = read.simple(d["z"], d["s"], d["u"]); w = within(d, y, base, F, None); c, used, raw = carried(L, Y, k, A, F, (0, *CAND, LAST)); R.update({f"{k}/{n}": v for n, v in dict(w, A=A, F=F, y=y, g=d["g"], W=d["W"], asked=d["n"], c_in=c["in"], c_last=c["last"], c_early=c["early"], c_back=c["back"], c_steps=np.array(used), c_raw=np.array(list(raw.values()))).items()}); print(mode, k, len(y), "of", d["n"], "wrote a digit |", round(time.time() - t0), "s", flush=True)
    np.savez_compressed(a[3], **R)
