"""LOOK FOR ROOM before registering anything (all 17 fields seen so far; each field held out in turn, in five groups).
Same net, one extra input for the whole problem: nothing | told: share of questions that pull one way | also told: share of worlds possible, number of results | a random number (control)."""
import sys, time, pickle, os
import numpy as np, torch
from fields_practice import PRACTICE
from fields_new import NEW
from learn import rows, sample
from test import take
sys.stdout.reconfigure(line_buffering=True); torch.set_num_threads(6); t0 = time.time()
ALL = {**PRACTICE, **NEW}; names = list(ALL)


def oneway(A):
    x = np.arange(1 << A.n); c = 0
    for i in range(A.n):
        a, b = x | (1 << i), x & ~(1 << i); ok = (A.W[a] > 0) & (A.W[b] > 0); d = set(np.sign(A.F[a[ok]] - A.F[b[ok]])) - {0}; c += len(d) <= 1
    return c / A.n


def facts(A): return np.array([oneway(A), np.mean(A.W > 0), A.F.max() + 1], np.float32)


def net(d, h=64): return torch.nn.Sequential(torch.nn.Linear(d, h), torch.nn.GELU(), torch.nn.Linear(h, h), torch.nn.GELU(), torch.nn.Linear(h, 1))


def fit(S, C, seed, steps=4000, h=64):
    """S = list of samples (X, ok, L), C = extra inputs for each problem"""
    X, ok, L = (torch.tensor(np.concatenate(z)) for z in zip(*S)); c = torch.tensor(np.concatenate([np.repeat(v[None], len(s[0]), 0) for v, s in zip(C, S)]).astype(np.float32))
    mu, sd = X[ok].mean(0), X[ok].std(0) + 1e-6; cm, cs = c.mean(0), c.std(0) + 1e-6; torch.manual_seed(seed); N = net(X.shape[2] + c.shape[1], h)
    opt = torch.optim.AdamW(N.parameters(), 3e-3, weight_decay=1e-3); sch = torch.optim.lr_scheduler.CosineAnnealingLR(opt, steps)
    f = lambda X, c: N(torch.cat([(X - mu) / sd, ((c - cm) / cs)[:, None].expand(-1, X.shape[1], -1)], 2))[..., 0]
    for _ in range(steps):
        i = torch.randint(len(X), (1024,)); s = f(X[i], c[i]).masked_fill(~ok[i], -1e9); loss = (torch.softmax(s, 1) * L[i]).sum(1).mean(); opt.zero_grad(); loss.backward(); opt.step(); sch.step()

    def score(A, v):
        with torch.no_grad(): R = torch.tensor(rows(A)); return f(R, torch.tensor(v, dtype=torch.float32)[None].expand(len(R), -1)).numpy()
    return score


if __name__ == "__main__":
    S, C, T = {}, {}, {}
    for k, n in enumerate(names):
        P = take(ALL[n], np.random.default_rng(11000 + k), 80); r = np.random.default_rng(12000 + k); T[n] = P[:20]; S[n] = [sample(A, r) for A in P[20:]]; C[n] = [facts(A) for A in P[20:]]
    print(f"stock {time.time() - t0:.0f} s"); rr = np.random.default_rng(5)
    arms = {"nothing": lambda v: v[:0], "nothing, wider and longer": lambda v: v[:0], "told: one way": lambda v: v[:1], "told: all three": lambda v: v, "random number": None}
    E = {a: {} for a in arms}
    for g in range(5):
        out = names[g::5]; ins = [n for n in names if n not in out]; tr = [s for n in ins for s in S[n]]; co = [c for n in ins for c in C[n]]
        for a, f in arms.items():
            pick = f or (lambda v: rr.random(1).astype(np.float32)); q = [fit(tr, [pick(c) for c in co], s, *((10000, 128) if "wider" in a else ())) for s in (1, 2)]
            for n in out: E[a][n] = np.mean([[100 * (A.follow(m(A, pick(facts(A)))) / A.V[-1] - 1) for A in T[n]] for m in q])
        print(f"group {g} {out} {time.time() - t0:.0f} s")
    print("extra price over the best way, %, field held out:\n" + " " * 12 + " | ".join(arms))
    for n in names: print(f"{n:12}" + " | ".join(f"{E[a][n]:.2f}" for a in arms) + f"   one way: {np.mean([oneway(A) == 1 for A in T[n]]):.2f}")
    print("mean        " + " | ".join(f"{np.mean(list(E[a].values())):.3f}" for a in arms)); print(f"{time.time() - t0:.0f} s")
