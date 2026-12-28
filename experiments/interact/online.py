"""online.py WORLDS SEED: questions that arrive one at a time (ONLINE in INTERACTING_QUESTIONS.md).   exact, modulo a large prime
1 worlds by lot: the solver answers each new question as cheaply as possible given what it has bought (every tie and every order tried).
  d(q, q') = max(f(q | q' known), f(q' | q known)); tree = cheapest tree joining the questions with these prices.
  Claim (Theorem 10): greedy <= f(first) + 2 H(T-1) * tree, H(r) = 1 + 1/2 + ... + 1/r.   Also: the joint price f(all) <= max f(q) + tree.
2 bundle world (Theorem 9): k questions, a private bundle of n readings for each, and for every set of t questions a bundle of n + t - 1 readings.
  Claim: a question none of whose bundles has been touched costs at least n, whatever else is known; t questions together cost n + t - 1."""
import itertools, random, sys, time
from realize import P, rank_basis
from shared import price, inspan
def greedy(rows, Q, order):
    """(cheapest, dearest) total over all ties of 'cheapest addition for the next question'"""
    out = []
    def go(j, bought, total):
        if j == len(order): out.append(total); return
        q = Q[order[j]]; rest = [r for i, r in enumerate(rows) if i not in bought]; c, _ = price(rest, [q], [rows[i] for i in bought])
        idx = [i for i in range(len(rows)) if i not in bought]
        for S in itertools.combinations(idx, c):
            B = rank_basis([rows[i] for i in bought] + [rows[i] for i in S])
            if inspan(B, q): go(j + 1, bought | set(S), total + c)
    go(0, frozenset(), 0); return min(out), max(out)
def tree(d, T):
    seen = {0}; tot = 0
    while len(seen) < T:
        w, j = min((d[i][j], j) for i in seen for j in range(T) if j not in seen); seen.add(j); tot += w
    return tot
def part1(T_worlds, r, t0):
    c = dict(worlds=0, orders=0, broken=0, joint_broken=0); worst = (0, None); vis = []
    while c["worlds"] < T_worlds and time.time() - t0 < 55:
        N = r.randint(5, 7); M = r.randint(7, 9); rows = []
        for _ in range(M): x = [0] * N; [x.__setitem__(j, r.randrange(1, P)) for j in r.sample(range(N), r.randint(2, 3))]; rows.append(x)
        T = r.randint(3, 4); Q = []
        for _ in range(T): q = [0] * N; [q.__setitem__(j, r.randrange(1, P)) for j in r.sample(range(N), r.randint(1, 2))]; Q.append(q)
        if None in [price(rows, [q])[0] for q in Q]: continue
        if len({tuple(q) for q in Q}) < T: continue
        f1 = [price(rows, [q])[0] for q in Q]; F = price(rows, Q)[0]; d = [[0 if i == j else max(price(rows, [Q[i]], [Q[j]])[0], price(rows, [Q[j]], [Q[i]])[0]) for j in range(T)] for i in range(T)]; tr = tree(d, T); H = sum(1 / k for k in range(1, T)); c["worlds"] += 1
        c["joint_broken"] += F > max(f1) + tr; vis.append(tr / F)
        for order in itertools.permutations(range(T)):
            lo, hi = greedy(rows, Q, order); c["orders"] += 1; c["broken"] += hi > f1[order[0]] + 2 * H * tr + 1e-9
            if hi / F > worst[0]: worst = (hi / F, (F, hi, tr, T))
    vis.sort(); print("1 ", c, "| largest greedy / joint price", round(worst[0], 2), "(joint, greedy, tree, T) =", worst[1], "| tree / joint: median", round(vis[len(vis) // 2], 2), "largest", round(vis[-1], 2), flush=True)
def part2(k, t, n, draws, r):
    sets = list(itertools.combinations(range(k), t)); w = k + k * (n - 1) + len(sets) * (n - 1); rows = []; owner = []; at = k
    g = lambda: r.randrange(1, P)
    for q in range(k):
        for _ in range(n): x = [0] * w; x[q] = g(); [x.__setitem__(c, g()) for c in range(at, at + n - 1)]; rows.append(x); owner.append(("own", q))
        at += n - 1
    for s in sets:
        for _ in range(n + t - 1): x = [0] * w; [x.__setitem__(q, g()) for q in s]; [x.__setitem__(c, g()) for c in range(at, at + n - 1)]; rows.append(x); owner.append(("set", s))
        at += n - 1
    e = lambda q: [int(c == q) for c in range(w)]; ok = 0; joint = 0
    for _ in range(draws):
        q = r.randrange(k); known = r.sample([p for p in range(k) if p != q], r.randint(0, k - 2))
        free = [x for x, o in zip(rows, owner) if o == ("own", known[0])] if known else []
        free += [e(p) for p in known] + [x for x, o in zip(rows, owner) if o[0] == "set" and q not in o[1] and r.random() < .5]
        mine = [x for x, o in zip(rows, owner) if (o == ("own", q)) or (o[0] == "set" and q in o[1])]
        c, _ = price(mine, [e(q)], free, cap=n); ok += c == n
    for s in r.sample(sets, 3): joint += price([x for x, o in zip(rows, owner) if o == ("set", s)], [e(q) for q in s])[0] == n + t - 1
    print(f"2  k = {k}, t = {t}, n = {n}: fresh question costs exactly n in {ok} of {draws} draws (other questions known, other bundles partly bought); {joint} of 3 groups of t cost n + t - 1 from their bundle", flush=True)
if __name__ == "__main__":
    T_worlds, seed = map(int, sys.argv[1:3]); r = random.Random(seed); t0 = time.time()
    if seed == 1: part2(5, 2, 2, 40, r); part2(6, 3, 3, 25, r)
    part1(T_worlds, r, t0); print(f"{time.time() - t0:.0f} s")
