"""read.py ANSWERS.jsonl [KIND ...] [--states DIR] [--controls]     python3 (numpy, scipy)
Does the answer after round one (draft G) tell more than the output, set right on other questions (A)?  research/foundations/DING/REACHED_AND_LOST.md, research/preregistrations/LOST1.md"""
import glob, json, sys
import numpy as np
from scipy.optimize import minimize
soft = lambda s: (lambda e: e / e.sum(1, keepdims=True))(np.exp(s - s.max(1, keepdims=True))); eye = np.eye(10)
def fit(P, y, ridge, off=None):
    """chances proportional to exp(off + P[question, digit] . theta)"""
    n = len(y); I = np.arange(n); off = 0 if off is None else off
    def f(t): s = off + P @ t; q = soft(s); l = -np.log(q[I, y] + 1e-300).mean(); q[I, y] -= 1; return l + ridge * (t @ t) / 2, np.einsum("nk,nkp->p", q, P) / n + ridge * t
    return minimize(f, np.zeros(P.shape[2]), jac=True, method="L-BFGS-B", options=dict(maxiter=400)).x
def rank(z): return (-z).argsort(1).argsort(1)
def shape(z):
    """what a score table shows about each digit: its score, its square, first, second, third place, the scores of its neighbours"""
    z = np.maximum(z - z.max(1, keepdims=True), -15.) / 5; r = rank(z); lo = np.full((len(z), 1), z.min()); return np.stack([z, z ** 2, r == 0, r == 1, r == 2, np.c_[lo, z[:, :-1]], np.c_[z[:, 1:], lo]], 2).astype(float)
def simple(z, s, u=None):
    """u: further numbers seen in the output (chance of any digit, of the likeliest other word), each with a weight of its own for every digit"""
    n = len(z); return np.concatenate([shape(z), np.broadcast_to(eye, (n, 10, 10))] + [eye[s[:, j]][:, :, None] for j in range(s.shape[1])] + ([] if u is None else [np.einsum("ij,nk->nijk", eye, u).reshape(n, 10, 10 * u.shape[1])]), 2)
def full(z, s, u=None):
    n = len(z); c = np.maximum(z - z.max(1, keepdims=True), -15.) / 5; return np.concatenate([simple(z, s, u), np.einsum("ij,nk->nijk", eye, c).reshape(n, 10, 100)], 2)
def folds(g, k, seed): u = np.unique(g); np.random.RandomState(seed).shuffle(u); m = {x: i % k for i, x in enumerate(u)}; return np.array([m[x] for x in g])
nll = lambda p, y: -np.log(p[np.arange(len(y)), y] + 1e-12)
def setright(z, s, y, g, u=None, seed=0):
    """chances for every question from a reader fitted on the other questions; the reader's form is picked on fitting questions only"""
    V = [(simple(z, s), r) for r in (1e-4, 1e-3, 1e-2)] + ([] if u is None else [(simple(z, s, u), r) for r in (1e-3, 1e-2)]) + [(full(z, s, u), r) for r in (1e-3, 1e-2, 1e-1)]; F = folds(g, 5, seed); p = np.zeros((len(y), 10)); pick = []
    for f in range(5):
        tr, te = F != f, F == f; J = folds(g[tr], 4, seed + 1); L = [nll(soft(z[tr]), y[tr]).mean()]
        for P, r in V: Q = P[tr]; L.append(np.mean([nll(soft(Q[J == j] @ fit(Q[J != j], y[tr][J != j], r)), y[tr][J == j]).mean() for j in range(4)]))
        b = int(np.argmin(L)); pick.append(b); p[te] = soft(z[te]) if b == 0 else soft(V[b - 1][0][te] @ fit(V[b - 1][0][tr], y[tr], V[b - 1][1]))
    return p, F, pick
def mean(v, g):
    """mean and its standard error; questions of one group count together"""
    u, i = np.unique(g, return_inverse=True); w = np.bincount(i, v - v.mean()); return v.mean(), np.sqrt((w ** 2).sum()) / len(v) * np.sqrt(len(u) / max(1, len(u) - 1))
def dial(p, G, d, y, F):
    """one number for the draft's answer where the machine changes its mind, fitted on the other questions"""
    q = p.copy(); P = (eye[G] * d[:, None])[:, :, None]; m = []
    for f in range(5): t = fit(P[F != f], y[F != f], 1e-6, np.log(p[F != f] + 1e-12)); m.append(t[0]); q[F == f] = soft(np.log(p[F == f] + 1e-12) + P[F == f] @ t)
    return q, np.mean(m)
def one(D, y=None, G=None, seed=0, d=None):
    z2 = np.array([d["z2"] for d in D]); z1 = np.array([d["z1"] for d in D]); y = np.array([d["y"] for d in D]) if y is None else y; s = np.array([d["s"] for d in D], int).reshape(len(D), -1); g = np.array([d["g"] for d in D]); I = np.arange(len(D))
    W = np.array([x["said"] for x in D]) if "said" in D[0] else z2.argmax(1); G = z1.argmax(1) if G is None else G; d = (G != W) if d is None else d; p, F, pick = setright(z2, s, y, g, seed=seed); q, mu = dial(p, G, d, y, F); a = p.argmax(1)
    return dict(n=len(D), y=y, G=G, W=W, d=d, p=p, F=F, g=g, s=s, z1=z1, z2=z2, pick=pick, mu=mu, D=d.mean(), draft=(G == y).mean(), out=(W == y).mean(), A=(a == y).mean(), second=(rank(z2)[I, y] == 1)[W != y].mean(), surf=[(s[:, j] == y).mean() for j in range(s.shape[1])], const=np.bincount(y).max() / len(y),
                lost=((G == y) & d).mean(), found=((W == y) & d).mean(), foretold=(p[I, G] * d).mean(), E=mean(d * ((G == y) - p[I, G]), g), gain=mean(nll(p, y) - nll(q, y), g), right=mean((q.argmax(1) == y) * 1. - (a == y), g))
def state(r, X, share=1., seed=0):
    """output set right AND a reader of an inner state (its strongest directions, found and fitted on the other questions; their number and the ridge picked there too). share: use only this part of the fitting questions"""
    y, F, base = r["y"], r["F"], simple(r["z2"], r["s"]); p = np.zeros((r["n"], 10)); R = np.random.RandomState(seed); X = X.astype(np.float32)
    for f in range(5):
        tr = np.where(F != f)[0]; te = np.where(F == f)[0]; u = np.unique(r["g"][tr]); tr = tr[np.isin(r["g"][tr], R.choice(u, max(10, int(share * len(u))), replace=False))] if share < 1 else tr; mu = X[tr].mean(0); U, S, V = np.linalg.svd(X[tr] - mu, full_matrices=False); J = folds(r["g"][tr], 3, seed + 2); best = (9e9,)
        def make(rows, k): c = (X[rows] - mu) @ V[:k].T / (S[:k] / len(tr) ** .5 + 1e-6); return np.concatenate([base[rows], np.einsum("ij,nk->nijk", eye, c).reshape(len(rows), 10, 10 * k)], 2)
        for k, H in ((0, (1e-3, 1e-2)), (20, (1e-2, 3e-2, 1e-1, 3e-1, 1.)), (60, (3e-2, 1e-1, 3e-1, 1.))):
            P = make(tr, k)
            for h in H:
                l = np.mean([nll(soft(P[J == j] @ fit(P[J != j], y[tr][J != j], h)), y[tr][J == j]).mean() for j in range(3)]); best = min(best, (l, k, h))
        p[te] = soft(make(te, best[1]) @ fit(make(tr, best[1]), y[tr], best[2]))
    return p
def recover(r, X):
    """the draft's ten scores guessed from the last state by a straight-line rule fitted on other questions (no right answers used): what the last state still shows of the draft"""
    X = X.astype(np.float64); Y = r["z1"] - r["z1"].mean(1, keepdims=True); out = np.zeros_like(Y)
    for f in range(5):
        tr, te = r["F"] != f, r["F"] == f; mu, sd, my = X[tr].mean(0), X[tr].std(0) + 1e-6, Y[tr].mean(0); U, S, V = np.linalg.svd((X[tr] - mu) / sd, full_matrices=False); T = U.T @ (Y[tr] - my); n = tr.sum(); best = min(((((Y[tr] - my - U @ ((S ** 2 / (S ** 2 + a))[:, None] * T)) ** 2).mean() / (1 - (S ** 2 / (S ** 2 + a)).sum() / n) ** 2, a) for a in 10. ** np.arange(0, 8)))[1]
        out[te] = my + (X[te] - mu) / sd @ (V.T @ ((S / (S ** 2 + best))[:, None] * T))
    return out, 1 - ((Y - out) ** 2).sum() / ((Y - Y.mean(0)) ** 2).sum()
def last_state(name, r, X44, X22):
    """is the draft's surplus still there once a reader sees the last state? and does the state after round one tell more than the last one?"""
    a = nll(r["p"], r["y"]); c = [(s, mean(a - nll(state(r, X44, s), r["y"]), r["g"])) for s in (.25, .5)]; p = state(r, X44); c.append((1., mean(a - nll(p, r["y"]), r["g"]))); q, m = dial(p, r["G"], r["d"], r["y"], r["F"]); I = np.arange(r["n"]); e = state(r, X22); zr, R2 = recover(r, X44); Gr = zr.argmax(1); dr = Gr != r["W"]; pr, mr = dial(r["p"], Gr, dr, r["y"], r["F"]); qr, m2 = dial(pr, r["G"], r["d"], r["y"], r["F"])
    out = dict(back=mean(nll(r["p"], r["y"]) - nll(pr, r["y"]), r["g"]), rest=mean(nll(pr, r["y"]) - nll(qr, r["y"]), r["g"]), restE=mean(r["d"] * ((r["G"] == r["y"]) - pr[I, r["G"]]), r["g"]), E=mean(r["d"] * ((r["G"] == r["y"]) - p[I, r["G"]]), r["g"]), gain=mean(nll(p, r["y"]) - nll(q, r["y"]), r["g"]), early=mean(nll(p, r["y"]) - nll(e, r["y"]), r["g"]))
    print(f"    {name}, reader of the last state: log loss gained over the output with 1/4, 1/2, all of the questions " + ", ".join(rng(x) for _, x in c) + f" | right {(p.argmax(1) == r['y']).mean():.3f} | draft beyond it: excess {rng(out['E'])}, dial {m:+.2f}, log loss gained {rng(out['gain'])} | reader of the state after round one against reader of the last state: {rng(out['early'])}")
    print(f"    {name}, draft guessed back from the last state: {R2:.0%} of its scores, same digit in {(Gr == r['G']).mean():.2f} | log loss gained by the guessed draft {rng(out['back'])}, by the real one beyond it {rng(out['rest'])}, excess beyond it {rng(out['restE'])}", flush=True); return out
def pool(R, k): m = np.array([r[k][0] for r in R]); e = np.array([r[k][1] for r in R]); return m.mean(), np.sqrt((e ** 2).sum()) / len(R)
rng = lambda x, k=1.: f"{k * x[0]:+.4f} [{k * (x[0] - 1.96 * x[1]):+.4f}, {k * (x[0] + 1.96 * x[1]):+.4f}]"
def say(name, r): print(f"{name}: {r['n']} questions | right: draft {r['draft']:.3f}, output {r['out']:.3f}, output set right {r['A']:.3f} (always the commonest digit {r['const']:.3f}; surface guesses {[round(float(x), 3) for x in r['surf']]}) | second choice right in {r['second']:.2f} of the wrong ones | changes its mind {r['D']:.3f} | LOST {r['lost']:.4f}, foretold {r['foretold']:.4f}, found {r['found']:.4f} | excess {rng(r['E'])} | dial {r['mu']:+.2f}, log loss gained {rng(r['gain'])}, right answers gained {rng(r['right'])} | form picked {r['pick']}", flush=True)
def beyond(r):
    """does the draft carry anything beyond commonest digit and surface guesses? log chance gained on other questions, output not used"""
    z0 = np.zeros((r["n"], 10)); P = simple(z0, r["s"])[:, :, 7:]; Q = np.concatenate([P, eye[r["G"]][:, :, None]], 2); v = np.zeros(r["n"])
    for f in range(5): a, b = r["F"] != f, r["F"] == f; v[b] = nll(soft(P[b] @ fit(P[a], r["y"][a], 1e-3)), r["y"][b]) - nll(soft(Q[b] @ fit(Q[a], r["y"][a], 1e-3)), r["y"][b])
    return mean(v, r["g"])
def load(f): L = {}; [L.setdefault(d["kind"], []).append(d) for d in map(json.loads, open(f))]; return L
if __name__ == "__main__":
    a = sys.argv[1:]; sdir = a.pop(a.index("--states") + 1) if "--states" in a else None; a = [x for x in a if x != "--states"]; ctl = "--controls" in a; a = [x for x in a if x != "--controls"]; L = load(a[0]); K = a[1:] or list(L); R = {k: one(L[k]) for k in K}
    for k in K: say(k, R[k]); print("    draft beyond surface, log chance gained:", rng(beyond(R[k])))
    for k, n in (("E", "excess"), ("gain", "log loss gained"), ("right", "right answers gained")): print("ALL KINDS, equal weight,", n, rng(pool(list(R.values()), k)))
    if sdir:
        O = []
        for k in K:
            m = {}; [m.update({int(s): x for s, x in zip(z["seed"], z["X"])}) for z in map(np.load, sorted(glob.glob(f"{sdir}/{k}_*.npz")))]; X = np.stack([m[d["seed"]] for d in L[k]]); O.append(last_state(k, R[k], X[:, 2], X[:, 0]))
        for n, w in (("E", "excess of the draft over the reader of the last state"), ("gain", "log loss gained by the draft over it"), ("early", "state after round one against last state"), ("back", "log loss gained by the draft guessed back from the last state"), ("rest", "log loss gained by the real draft beyond the guessed one"), ("restE", "excess beyond the guessed draft")): print("ALL KINDS, equal weight,", w, rng(pool(O, n)))
    if ctl:
        r = np.random.RandomState(4); T = []
        for i in range(10): T.append(pool([one(L[k], y=(R[k]["p"].cumsum(1) > r.rand(R[k]["n"], 1)).argmax(1), seed=i) for k in K], "E"))
        print("control, right answers drawn from the output's own chances (excess must be 0): mean %+.4f, spread %.4f, standard error claimed %.4f, outside the 95%% range %d of 10" % (np.mean([t[0] for t in T]), np.std([t[0] for t in T]), np.mean([t[1] for t in T]), sum(abs(t[0]) > 1.96 * t[1] for t in T)))
        for share in (.02, .05): X = [one(L[k], G=np.where(r.rand(R[k]["n"]) < share, R[k]["y"], R[k]["G"])) for k in K]; print(f"control, draft replaced by the truth in {share:.0%} of the attempts: excess", rng(pool(X, "E")), "| log loss gained", rng(pool(X, "gain")))
