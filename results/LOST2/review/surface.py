"""Reviewer's check: how much of A (output set right) comes from the output's scores and how much from question-surface digits and the kind's prior.
Own softmax regression, 5 random folds, one ridge. Light."""
import json
import numpy as np
from scipy.optimize import minimize

R = "/Users/overlord/Projects/AXIOM"
D = [json.loads(l) for l in open(f"{R}/results/LOST2/run.jsonl")]
eye = np.eye(10)
dig = lambda x: x.strip("\u2581 ") in list("0123456789")


def soft(s):
    s = s - s.max(1, keepdims=True); e = np.exp(s); return e / e.sum(1, keepdims=True)


def fitpred(Xtr, ytr, Xte, lam=1e-3):
    n, _, p = Xtr.shape; I = np.arange(n)
    def f(t):
        q = soft(Xtr @ t); l = -np.log(q[I, ytr] + 1e-300).mean(); q[I, ytr] -= 1
        return l + lam * t @ t / 2, np.einsum("nk,nkp->p", q, Xtr) / n + lam * t
    t = minimize(f, np.zeros(p), jac=True, method="L-BFGS-B", options=dict(maxiter=500)).x
    return soft(Xte @ t)


for k in ["ratio", "rest", "digit", "count"]:
    K = [d for d in D if d["kind"] == k and dig(d["top"][0][0])]
    z = np.array([d["z2"] for d in K]); y = np.array([d["y"] for d in K]); s = np.array([d["s"] for d in K], int)
    zz = np.maximum(z - z.max(1, keepdims=True), -15.) / 5; rk = (-zz).argsort(1).argsort(1)
    out = np.stack([zz, zz ** 2, rk == 0, rk == 1, rk == 2], 2).astype(float)
    bias = np.broadcast_to(eye, (len(y), 10, 10))
    surf = np.concatenate([eye[s[:, j]][:, :, None] for j in range(s.shape[1])], 2)
    V = {"prior only": bias, "prior+surface": np.concatenate([bias, surf], 2), "output only (no prior)": out,
         "output+prior": np.concatenate([out, bias], 2), "output+prior+surface": np.concatenate([out, bias, surf], 2)}
    F = np.random.RandomState(0).permutation(len(y)) % 5
    res = {}
    for name, X in V.items():
        p = np.zeros((len(y), 10))
        for f in range(5): p[F == f] = fitpred(X[F != f], y[F != f], X[F == f])
        res[name] = (p.argmax(1) == y).mean()
    print(k, "written", round((z.argmax(1) == y).mean(), 3), {a: round(b, 3) for a, b in res.items()})
