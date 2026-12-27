"""'trying all orders': the program does not count, it uses sum_{k<d} b^k + b^d/2 (one word of length d reaches the goal, on average half way). Count it: words by length, then in dictionary order, operations by lot."""
import numpy as np
r = np.random.default_rng(7)
print("parts x ops, depth | formula of the note | counted mean first hit | words of length d that reach the goal, mean | formula/counted")
for g, h, e, s, W in ((2, 3, 1, 40, 200), (2, 3, 2, 40, 200), (3, 4, 1, 60, 200), (2, 3, 4, 200, 20), (3, 4, 2, 60, 12)):
    b = g*h; d = g*e; tot = hits = 0; n = 0
    while n < W:
        own = r.permutation(np.repeat(np.arange(g), h)); tab = np.array([r.permutation(s) for _ in range(b)]); st = r.integers(0, s, g); goal = []
        for q in range(g):
            lay = {int(st[q])}; seen = set(lay)
            for _ in range(e): lay = {int(tab[o][x]) for x in lay for o in range(b) if own[o] == q} - seen; seen |= lay
            goal.append(int(r.choice(sorted(lay))) if lay else -1)
        if -1 in goal: continue
        S = st[None, :].copy(); c = 0
        for k in range(1, d + 1):
            N = np.repeat(S, b, axis=0); 
            for o in range(b): N[o::b, own[o]] = tab[o][N[o::b, own[o]]]
            ok = np.flatnonzero((N == np.array(goal)).all(1))
            if len(ok): c += int(ok[0]) + 1; break
            c += len(N); S = N
        tot += c; hits += len(ok); n += 1
    F = sum(b**k for k in range(1, d)) + b**d/2; print(f"{g} x {h}, {d} | {F:.3g} | {tot/W:.3g} | {hits/W:.1f} | {F/(tot/W):.1f}", flush=True)
