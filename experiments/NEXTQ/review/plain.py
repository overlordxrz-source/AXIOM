"""Review, no learning, the registered test problems themselves (seeds 6000+): 'look' with each simple measure; by lot among ALL open questions with both answers possible; a list that never changes."""
import os, sys; H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, ".."))
import json, numpy as np
from world import Asked, grid
from fields_new import NEW
from test import take
D = json.load(open(os.path.join(H, "../../../results/NEXTQ/test.json")))
def price(A, sc, lot=False):
    V = np.zeros(3 ** A.n); lev = grid(A.n)[2]; q = np.where(A.ok, sc, -np.inf).argmax(1)
    for k in range(1, A.n + 1):
        s = lev[k]; s = s[A.live[s]]
        if len(s): V[s] = A.M[s] + ((A.ok[s] * (V[A.c0[s]] + V[A.c1[s]])).sum(1) / A.ok[s].sum(1) if lot else V[A.c0[s, q[s]]] + V[A.c1[s, q[s]]])
    return V
look = lambda A, sc: price(A, -(lambda V: V[A.c0] + V[A.c1])(price(A, sc)))[-1]
print("extra %: field | look after decides, tells, sum | by lot as registered, by lot among all | list as registered, order truly fixed (only useless questions skipped) | share of (state mass) where a question that splits the worlds has 'decides' 0 but not all have")
R = []
for k, (f, g) in enumerate(NEW.items()):
    Z = []; old = np.array(D["res"][f], float)
    for j, A in enumerate(take(g, np.random.default_rng(6000 + k), 100)):
        assert abs(A.V[-1] - old[j, 0]) < 1e-9; T = A.traits(); b = A.V[-1] / 100; s = T["infl"] + T["gain"]
        d = A.infl > 1e-15; part = (A.live & (A.ok & d).any(1) & (A.ok & ~d).any(1)); w = A.M * A.live
        Z.append([look(A, T["infl"]) / b - 100, look(A, T["gain"]) / b - 100, look(A, s) / b - 100, old[j, 1] / b - 100, price(A, s, True)[-1] / b - 100, old[j, 6] / b - 100, price(A, np.broadcast_to(s[-1], A.op.shape))[-1] / b - 100, 100 * w[part].sum() / w.sum()])
    m = np.mean(Z, 0); R.append(m); print(f"{f:11}", " | ".join(f"{v:.3f}" for v in m), flush=True)
print(f"{'mean':11}", " | ".join(f"{v:.3f}" for v in np.mean(R, 0)))
