"""Review: own recursion (no arrays of states) against world.py on small random problems; turning questions round must not change the traits."""
import sys, math, os; sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np
from functools import lru_cache
from world import Asked, grid
r = np.random.default_rng(77); worst = {}; many = 0
def note(k, a, b): worst[k] = max(worst.get(k, 0), abs(a - b))
for t in range(400):
    n = int(r.integers(2, 6)); N = 1 << n; W = r.random(N) * (r.random(N) < r.choice([1, .7, .3])); F = r.integers(0, r.choice([2, 2, 3, 5]), N)
    if (W > 0).sum() < 2: continue
    W /= W.sum(); A = Asked(W, F); score = r.random((3 ** n, n)); dig = grid(n)[0]
    def ws(st): return [x for x in range(N) if W[x] > 0 and all(d == 2 or d == ((x >> i) & 1) for i, d in enumerate(st))]
    num = lambda st: sum(d * 3 ** i for i, d in enumerate(st))
    def put(st, q, v): return st[:q] + (v,) + st[q + 1:]
    def good(st): return [q for q in range(n) if st[q] == 2 and ws(put(st, q, 0)) and ws(put(st, q, 1))]
    done = lambda st: len({F[x] for x in ws(st)}) <= 1
    mass = lambda st: sum(W[x] for x in ws(st))
    dec = lambda st, q: sum(W[x] for x in ws(st) if W[x ^ (1 << q)] > 0 and F[x] != F[x ^ (1 << q)])
    def H(st):
        m = mass(st); p = {}
        for x in ws(st): p[F[x]] = p.get(F[x], 0) + W[x] / m
        return -sum(v * math.log2(v) for v in p.values())
    @lru_cache(None)
    def best(st): return 0.0 if done(st) else mass(st) + min(best(put(st, q, 0)) + best(put(st, q, 1)) for q in good(st))
    @lru_cache(None)
    def fol(st):
        if done(st): return 0.0
        q = max(good(st), key=lambda q: score[num(st), q]); return mass(st) + fol(put(st, q, 0)) + fol(put(st, q, 1))
    @lru_cache(None)
    def lot(st):
        if done(st): return 0.0
        g = good(st); u = [q for q in g if dec(st, q) > 1e-15] or g; return mass(st) + np.mean([lot(put(st, q, 0)) + lot(put(st, q, 1)) for q in u])
    @lru_cache(None)
    def lotall(st):
        if done(st): return 0.0
        g = good(st); return mass(st) + np.mean([lotall(put(st, q, 0)) + lotall(put(st, q, 1)) for q in g])
    top = (2,) * n
    if done(top): continue
    many += 1; note("best", best(top), A.V[-1]); note("follow", fol(top), A.follow(score)); note("lot", lot(top), A.lot())
    T = A.traits(); L = A.loss()
    for _ in range(10):
        st = tuple(int(z) for z in r.integers(0, 3, n))
        if not ws(st) or done(st): continue
        for q in good(st):
            a, b = put(st, q, 0), put(st, q, 1); m = mass(st)
            note("loss", (m + best(a) + best(b) - best(st)) / m, L[num(st), q]); note("decides", dec(st, q) / m, T["infl"][num(st), q])
            note("tells", H(st) - mass(a) / m * H(a) - mass(b) / m * H(b), T["gain"][num(st), q])
    # turn some questions round: same traits, state for state
    fl = int(r.integers(1, N)); y = np.arange(N) ^ fl; B = Asked(W[y], F[y]); U = B.traits(); s = np.arange(3 ** n); d2 = dig.copy()
    for i in range(n):
        if fl >> i & 1: d2[:, i] = np.where(dig[:, i] == 2, 2, 1 - dig[:, i])
    s2 = d2 @ (3 ** np.arange(n))
    for k in T: worst["round " + k] = max(worst.get("round " + k, 0), np.abs((T[k] - U[k][s2])[A.live] * A.ok[A.live]).max())
print(many, "problems; largest difference", {k: float(f"{v:.1e}") for k, v in worst.items()})
