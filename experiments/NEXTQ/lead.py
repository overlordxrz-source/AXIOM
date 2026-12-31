"""EXPLORATORY, after the registered run. Lead: what far fields have over 'no field' is one shared property, 'one more yes never hurts' (monotone rules).
The nets are trained again with seeds 1, 2, 3; new problems (60 for each field, seeds 7000+). New training stock: rules by lot from no field, but monotone.
Forecast written before running: on the four monotone fields (board, percolation, machine, jobs) the monotone no-field net is at least as good as the far-fields net
(mean extra at most 1.1 times its), 65%; on the six others it is worse than the plain no-field net, 80%; C3 goes above and below .75 with the seed, 50%."""
import sys, time
import numpy as np
from fields_practice import PRACTICE, bits, lots
from fields_new import NEW, nofield
from learn import train
from test import data, take
sys.stdout.reconfigure(line_buffering=True); t0 = time.time()


def monotone(r):
    """rule by lot, one more yes never hurts: true if one of some groups is all yes"""
    n = r.integers(7, 10); B = bits(n); F = np.zeros(1 << n, bool)
    for _ in range(r.integers(2, 12)): F |= B[:, r.choice(n, r.integers(1, 6), replace=False)].all(1)
    return lots(r, n), F


def share_monotone(f, r, k=40):
    """share of problems of a field in which no yes ever hurts, or always hurts, each question for itself (two results, all worlds possible)"""
    c = 0
    for _ in range(k):
        W, F = f(r); W = np.asarray(W); F = np.asarray(F).astype(int); n = int(np.log2(len(W))); x = np.arange(1 << n)
        if (W == 0).any() or F.max() > 1: continue
        c += all(len(set(np.sign(F[x | (1 << i)] - F[x & ~(1 << i)])) - {0}) <= 1 for i in range(n))
    return c / k


print("share of problems in which every question pulls one way only:")
print("  practice", {k: share_monotone(f, np.random.default_rng(1)) for k, f in PRACTICE.items()}); print("  new", {k: share_monotone(f, np.random.default_rng(1)) for k, f in NEW.items()})
print("  no field", share_monotone(nofield, np.random.default_rng(1), 200))
stock = {"far": [d for k, f in enumerate(PRACTICE.values()) for d in data(f, np.random.default_rng(1000 + k), 80)], "none": data(nofield, np.random.default_rng(2000), 560),
         "monotone": data(monotone, np.random.default_rng(2500), 560)}
stock["half none, half monotone"] = stock["none"][:280] + stock["monotone"][:280]
nets = {k: [train(d, s, 3000) for s in (1, 2, 3)] for k, d in stock.items()}; print(f"trained {time.time() - t0:.0f} s")
R = {}
for k, (name, f) in enumerate(NEW.items()):
    N = dict(nets, own=[train(data(f, np.random.default_rng(4000 + k), 560), s, 3000) for s in (1, 2, 3)]); Z = []
    for A in take(f, np.random.default_rng(7000 + k), 60):
        T = A.traits(); b = A.V[-1] / 100
        Z.append([A.follow(T["infl"]) / b - 100, A.follow(T["gain"]) / b - 100, A.follow(T["infl"] + T["gain"]) / b - 100] + [A.follow(g(A)) / b - 100 for v in N.values() for g in v])
    m = np.mean(Z, 0); R[name] = np.r_[m[:3].min(), m[3:]]; print(f"{name:11} best simple {m[:3].min():.2f} | " + " | ".join(f"{c} " + " ".join(f"{x:.2f}" for x in m[3 + 3 * i:6 + 3 * i]) for i, c in enumerate(N)) + f"  {time.time() - t0:.0f} s")
names = list(nets) + ["own"]; M = np.array(list(R.values())); mono = [list(NEW).index(f) for f in ("board", "percolation", "machine", "jobs")]; rest = [i for i in range(10) if i not in mono]
for title, ix in (("all ten", range(10)), ("the four monotone", mono), ("the six others", rest)):
    m = M[list(ix)].mean(0); print(f"{title}: best simple {m[0]:.2f} | " + " | ".join(f"{c} {m[1 + 3 * i:4 + 3 * i].mean():.3f} ({' '.join(f'{x:.2f}' for x in m[1 + 3 * i:4 + 3 * i])})" for i, c in enumerate(names)))
m = M.mean(0); g = {c: m[0] - m[1 + 3 * i:4 + 3 * i] for i, c in enumerate(names)}
print("C3 (far/own) by seed:", np.round(g["far"] / g["own"], 2), "| C4 (none/far) by seed:", np.round(g["none"] / g["far"], 2), "| (half and half)/own:", np.round(g["half none, half monotone"] / g["own"], 2))
print(f"{time.time() - t0:.0f} s")
