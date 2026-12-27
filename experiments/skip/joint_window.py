"""How large must a shelf be before clues that help only together pay?  Formula against whole games by lot, and the place of the jump of joint.py.   python3 joint_window.py
World: T topics of sort A (answer + u) and T of sort B (u); one of each belongs together.  The shelf holds m of each, by lot.  Looking at a note costs l, a finder lets a wrong pair through with share e, joining costs j, checking an answer 1, N answers.
Game: look at all, join and check the pairs let through one after another, skip answers refused before; if nothing fits, try the other answers by lot."""
import numpy as np, sys; sys.path[:0] = [__file__.rsplit("/", 1)[0]]; from joint import level
g = np.random.default_rng(5)
def gain(m, N, T, l, j, e): h = (m/T)**2; M = h + e*(m*m - h); D = N*(1 - np.exp(-e*m*m/N)); return h*(N - D)/2 - 2*m*l - j*((1 - h)*M + h*(M + 1)/2)
def game(m, N, T, l, j, e):
    there = g.random() < (m/T)**2; w = g.binomial(m*m - there, e); a = g.integers(0, N, w + there); y = g.integers(N); k = -1
    if there: k = g.integers(w + 1); a[k] = y
    hit = np.flatnonzero(a == y); s = hit[0] if len(hit) else len(a); tried = len(np.unique(a[:s])); b = 2*m*l + j*(s + (len(hit) > 0)) + tried
    return b + 1 if len(hit) else b + g.integers(1, N - tried + 1)
for N, T, l, j, e in ((1000, 100, .1, .01, .01), (1000, 100, .5, .01, .01), (1000, 300, .1, .01, .1), (1000, 300, .1, .01, .001)):
    lo = 4*l*T*T/N; hi = (N/e)**.5; print(f"N {N}, topics {T}, look {l}, join {j}, wrong pairs let through {e}: pays from about m = {lo:.0f}; wrong pairs as many as answers at m = {hi:.0f}")
    print("     m   gain in checks: formula, by lot"); 
    for m in (2, 5, 10, 20, 50, 100, 200, 300):
        if m <= T: R = [(N + 1)/2 - game(m, N, T, l, j, e) for _ in range(20000)]; print(f"  {m:4d}   {gain(m, N, T, l, j, e):8.1f}  {np.mean(R):8.1f} +- {2*np.std(R)/len(R)**.5:.1f}")
n = 200000; print("jump, two-premise notes, 5% known at the start (formula: 5.411)")
for c in (5, 5.2, 5.3, 5.5, 5.6, 5.8):
    o = []
    for _ in range(4):
        E = g.integers(0, n, (int(c*n), 3)); k = g.random(n) < .05; s = 0
        while k.sum() != s: s = k.sum(); k[E[k[E[:, 0]] & k[E[:, 1]], 2]] = True
        o.append(round(float(k.mean()), 3))
    print("  ", c, "formula", round(level(c, .05, 2), 3), "by lot", o)
