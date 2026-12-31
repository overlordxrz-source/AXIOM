"""Review control for the exploratory lead 'one more yes never hurts'. Training stocks of 560 problems, seeds 1-3, new test problems (seeds 8000+).
none = as in lead.py; none2 = no field, but always two results and all worlds possible; mixed = the same groups by lot as 'monotone', but in every group each
question asks for yes or no by lot (so questions pull both ways); monotone = as in lead.py; far3 / far4 = practice fields whose questions pull one way
(network, vote, rules) / the other four, 240 problems each. look = NO learning: ask the question that is cheapest if one goes on by the sum afterwards."""
import os, sys, time
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(H, ".."))
import numpy as np, torch
import learn
from world import grid
from fields_practice import PRACTICE, bits, lots
from fields_new import NEW, nofield
from learn import rows, train
from test import data, take
sys.stdout.reconfigure(line_buffering=True); t0 = time.time(); PER, TEST, STEPS = (int(a) for a in sys.argv[1:4])


def groups(r, turn):
    n = r.integers(7, 10); B = bits(n); F = np.zeros(1 << n, bool)
    for _ in range(r.integers(2, 12)):
        v = r.choice(n, r.integers(1, 6), replace=False); F |= (B[:, v] == (r.integers(0, 2, len(v)) if turn else 1)).all(1)
    return lots(r, n), F
def monotone(r): return groups(r, False)
def mixed(r): return groups(r, True)
def none2(r):
    n = r.integers(7, 10); B = bits(n)
    if r.random() < .3: return lots(r, n), r.integers(0, 2, 1 << n)
    F = np.zeros(1 << n, int)
    for _ in range(r.integers(3, 14)):
        v = r.choice(n, r.integers(1, 5), replace=False); F[(B[:, v] == r.integers(0, 2, len(v))).all(1)] = r.integers(0, 2)
    return lots(r, n), F


def oneway(A):
    if (A.W == 0).any() or A.F.max() > 1: return False
    x = np.arange(1 << A.n); return all(len(set(np.sign(A.F[x | 1 << i] - A.F[x & ~(1 << i)])) - {0}) <= 1 for i in range(A.n))
def look(A, sc):
    V = np.zeros(3 ** A.n); lev = grid(A.n)[2]; q = np.where(A.ok, sc, -np.inf).argmax(1)
    for k in range(1, A.n + 1):
        s = lev[k]; s = s[A.live[s]]
        if len(s): V[s] = A.M[s] + V[A.c0[s, q[s]]] + V[A.c1[s, q[s]]]
    return -(V[A.c0] + V[A.c1])


R0 = lambda k: np.random.default_rng(k); prac = {k: data(f, R0(1000 + j), PER) for j, (k, f) in enumerate(PRACTICE.items())}
stock = {"far": sum(prac.values(), []), "none": data(nofield, R0(2000), 7 * PER), "none2": data(none2, R0(2100), 7 * PER), "mixed": data(mixed, R0(2200), 7 * PER), "monotone": data(monotone, R0(2500), 7 * PER),
         "far3": prac["network"] + prac["vote"] + prac["rules"], "far4": [d for k in ("pattern", "arithmetic", "cells", "order") for d in prac[k][:3 * PER // 4]]}
nets = {k: [train(d, s, STEPS) for s in (1, 2, 3)] for k, d in stock.items()}; print(f"trained {time.time() - t0:.0f} s")
print(f"{'':20}  best  true oneway | by lot  best simple  look | " + " | ".join(nets)); M = {}; ONE = {}
for k, (name, f) in enumerate(dict(NEW, **{"T-monotone": monotone, "T-mixed": mixed}).items()):
    Z = []; o = []; bal = []
    for A in take(f, R0(8000 + k), TEST):
        T = A.traits(); b = A.V[-1] / 100; X = rows(A); learn.rows = lambda A, X=X: X; s = T["infl"] + T["gain"]
        Z.append([A.lot() / b - 100] + [A.follow(T[t]) / b - 100 for t in ("infl", "gain")] + [A.follow(s) / b - 100, A.follow(look(A, s)) / b - 100] + [A.follow(g(A)) / b - 100 for v in nets.values() for g in v] + [A.V[-1]]); o.append(oneway(A)); bal.append(A.W[A.F == A.F.max()].sum())
    learn.rows = rows; Z = np.array(Z); o = np.array(o)
    def show(title, Z):
        m = Z.mean(0); n3 = m[5:-1].reshape(-1, 3); M[title] = np.r_[m[1:4].min(), m[4], n3.mean(1)]
        print(f"{title:20} {m[-1]:.2f} {np.mean(bal):.2f} {o.mean():.2f} | {m[0]:.1f} {m[1:4].min():.2f} {m[4]:.2f} | " + " | ".join(f"{v.mean():.2f} ({' '.join(f'{x:.2f}' for x in v)})" for v in n3) + f"  {time.time() - t0:.0f} s")
    show(name, Z); ONE[name] = np.c_[Z, o]
    if .1 < o.mean() < .9: show("  one way only", Z[o]); show("  the rest", Z[~o])
four = ["board", "percolation", "machine", "jobs"]
for t, ix in (("all ten", list(NEW)), ("the four", four), ("the six others", [f for f in NEW if f not in four])): print(f"{t:15}", dict(zip(["best simple", "look"] + list(nets), np.round(np.mean([M[i] for i in ix], 0), 3).tolist())))
np.savez_compressed(os.path.join(H, "control.npz"), **ONE); print(f"{time.time() - t0:.0f} s")
