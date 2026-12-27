"""Check of the proved half of the step law: with a fixed set K of k open parts (all other parts right and left alone), the mean number of places from which
the goal can be reached inside that set is at most 1/(1 - mu), mu = k h [(1-e) + e(k-1)/(g-1)], for every s, if mu < 1. Above mu = 1 it must grow with s (control)."""
import random, sys
def basin(g, h, e, k, s, r, cap=20000):
    ops = [(q, i) for q in range(k) for i in range(h)]; inv = {}
    for o in ops:
        t = r.sample(range(s), s); inv[o] = [0]*s
        for a, b in enumerate(t): inv[o][b] = a
    draw = {}
    def what(o, x):                                   # clean: None; else (part thrown, new value), any of the g parts
        if (o, x) not in draw:
            if r.random() >= e: draw[o, x] = None
            else:
                z = r.randrange(g - 1); z += z >= o[0]; u = x[z] if z < k else 0; n = r.randrange(s - 1); n += n >= u; draw[o, x] = (z, n)
        return draw[o, x]
    G = tuple(r.randrange(s) for _ in range(k)); seen = {G}; todo = [G]
    while todo and len(seen) < cap:
        y = todo.pop()
        for o in ops:
            q = o[0]; x0 = y[:q] + (inv[o][y[q]],) + y[q + 1:]
            if x0 not in seen and what(o, x0) is None: seen.add(x0); todo.append(x0)
            for z in range(k):
                if z == q: continue
                for u in range(s):
                    x = x0[:z] + (u,) + x0[z + 1:]
                    if u != y[z] and x not in seen and what(o, x) == (z, y[z]): seen.add(x); todo.append(x)
    return len(seen)
r = random.Random(1)
for g, h, e, k, sizes, n in ((5, 1, .8, 1, (11, 101, 1001), 3000), (5, 1, .8, 2, (11, 31, 101), 1500), (3, 2, .7, 1, (11, 101, 1001), 3000), (4, 3, .9, 1, (11, 101, 1001), 3000), (8, 1, .9, 2, (11, 31, 101), 1500), (5, 3, .9, 2, (11, 31), 60)):
    mu = k*h*((1 - e) + e*(k - 1)/(g - 1)); print(f"g={g} h={h} e={e} k={k}: mu {mu:.3f}, bound {1/(1 - mu) if mu < 1 else float('inf'):.2f} | " + "; ".join(f"s={s}: mean {sum(basin(g, h, e, k, s, r) for _ in range(n))/n:.2f}" for s in sizes), flush=True)
