"""Reviewer's own checks for ONLINE_QUESTIONS.md (independent code; exact arithmetic modulo p = 2^61 - 1).
usage: python3 check.py A SEED SECONDS   Theorem 10 and the distance on small worlds by lot (infinite prices allowed, shared unknowns, dependent questions)
       python3 check.py B SEED           lemma of Theorem 9 by FULL search over all readings (t = 3 and n = 4 cases) + positive controls
       python3 check.py C SEED           online strategies on the bundle world (abstract model, validated against real readings)
       python3 check.py D SEED           worlds for the 'What it says' attack (single shared bundle; bundle world with t = 2, 3)"""
import itertools, random, sys, time
P = 2 ** 61 - 1
INF = float("inf")

def reduce(B, v):
    v = list(v)
    for p, r in B:
        c = v[p]
        if c: v = [(a - c * b) % P for a, b in zip(v, r)]
    return v

def add(B, v):
    v = reduce(B, v); p = next((i for i, x in enumerate(v) if x), None)
    if p is None: return False
    iv = pow(v[p], P - 2, P); B.append((p, [x * iv % P for x in v])); return True

def basis(vs):
    B = []
    for v in vs: add(B, v)
    return B

def inspan(B, v): return not any(reduce(B, v))

def price(rows, targets, free=(), cap=None):
    """fewest rows that together with `free` span every target; INF if impossible"""
    F = basis(free); R = [reduce(F, r) for r in rows]; T = [reduce(F, t) for t in targets]
    if not all(inspan(basis(R), t) for t in T): return INF
    if all(not any(t) for t in T): return 0
    for m in range(1, len(R) + 1):
        if cap is not None and m > cap: return None
        for S in itertools.combinations(R, m):
            B = basis(S)
            if all(inspan(B, t) for t in T): return m
    return INF

def greedy_all(rows, Q, order):
    """(min, max) total of greedy over every tie; INF if some question cannot be answered"""
    out = []
    def go(j, bought, tot):
        if j == len(order): out.append(tot); return
        q = Q[order[j]]; idx = [i for i in range(len(rows)) if i not in bought]; Bb = [rows[i] for i in bought]
        c = price([rows[i] for i in idx], [q], Bb)
        if c == INF: out.append(INF); return
        F = basis(Bb)
        for S in itertools.combinations(idx, c):
            B = list(F)
            for i in S: add(B, rows[i])
            if inspan(B, q): go(j + 1, bought | frozenset(S), tot + c)
    go(0, frozenset(), 0); return min(out), max(out)

def mst(d, T):
    seen = {0}; tot = 0
    while len(seen) < T:
        w, j = min((d[i][j], j) for i in seen for j in range(T) if j not in seen); seen.add(j); tot += w
    return tot

H = lambda r: sum(1 / i for i in range(1, r + 1))

def partA(seed, secs):
    r = random.Random(seed); t0 = time.time()
    c = dict(worlds=0, with_inf_cond=0, with_inf_q=0, dependent=0, orders=0, tri_broken=0, cond_tri_broken=0, a_max_broken=0, a_min_broken=0,
             b_broken=0, b_sharp_broken=0, greedy_inf_bound_finite=0, need_more_than_1tree=0, greedy_above_joint=0, dmin_tri_broken_ctrl=0, joint_above_sum_ctrl=0)
    worst_b = 0; worst_gap = 0; worst_loss = (0, None)
    while time.time() - t0 < secs:
        N = r.randint(4, 6); M = r.randint(5, 7)
        rows = []
        for _ in range(M):
            x = [0] * N
            for j in r.sample(range(N), r.randint(1, 3)): x[j] = r.randrange(1, P)
            rows.append(x)
        T = r.choice([2, 3, 3, 4, 4, 5]); Q = []
        for _ in range(T):
            q = [0] * N
            for j in r.sample(range(N), r.randint(1, 3)): q[j] = r.randrange(1, P)
            Q.append(q)
        dep = T >= 3 and r.random() < .25
        if dep: Q[-1] = [(a + b) % P for a, b in zip(Q[0], Q[1])]
        if T == 5 and M > 6: continue
        c["worlds"] += 1; c["dependent"] += dep
        f1 = [price(rows, [q]) for q in Q]; F = price(rows, Q)
        cond = [[0 if i == j else price(rows, [Q[i]], [Q[j]]) for j in range(T)] for i in range(T)]
        d = [[max(cond[i][j], cond[j][i]) for j in range(T)] for i in range(T)]
        dmin = [[min(cond[i][j], cond[j][i]) for j in range(T)] for i in range(T)]
        c["with_inf_q"] += INF in f1; c["with_inf_cond"] += any(INF in row for row in cond)
        for a, b, e in itertools.product(range(T), repeat=3):
            c["tri_broken"] += d[a][e] > d[a][b] + d[b][e]
            c["cond_tri_broken"] += cond[a][e] > cond[a][b] + cond[b][e]
            c["dmin_tri_broken_ctrl"] += dmin[a][e] > dmin[a][b] + dmin[b][e]
        c["joint_above_sum_ctrl"] += F < sum(f1)          # control: savings exist at all
        tr = mst(d, T)
        c["a_max_broken"] += F > max(f1) + tr; c["a_min_broken"] += F > min(f1) + tr
        for order in itertools.permutations(range(T)):
            lo, hi = greedy_all(rows, Q, order); c["orders"] += 1; q1 = f1[order[0]]
            bound = q1 + 2 * H(T - 1) * tr; sharp = q1 + 2 * (H(T) - 1) * tr
            c["b_broken"] += hi > bound + 1e-9; c["b_sharp_broken"] += hi > sharp + 1e-9
            c["greedy_inf_bound_finite"] += hi == INF and bound < INF
            if hi < INF and tr not in (0, INF):
                worst_b = max(worst_b, hi / bound); c["need_more_than_1tree"] += hi > q1 + tr
                worst_gap = max(worst_gap, (hi - q1) / tr)
            if hi < INF and F not in (0, INF):
                c["greedy_above_joint"] += hi > F
                if hi / F > worst_loss[0]: worst_loss = (hi / F, (F, hi, tr, T))
    print("A", c, "| largest greedy/bound", round(worst_b, 3), "| largest (greedy - f(q1))/Tree", round(worst_gap, 3), "| largest greedy/joint", round(worst_loss[0], 3), worst_loss[1], flush=True)

def bundle_world(k, t, n, r, degenerate_q=None):
    sets = list(itertools.combinations(range(k), t)); w = k + k * (n - 1) + len(sets) * (n - 1); rows = []; owner = []; at = k
    g = lambda: r.randrange(1, P)
    for q in range(k):
        priv = None
        for i in range(n):
            x = [0] * w; x[q] = g()
            if degenerate_q == q and i == 1 and priv is not None: p2 = priv          # reading 1 repeats reading 0's private part
            else: p2 = [g() for _ in range(n - 1)]
            if i == 0: priv = p2
            for j, v in enumerate(p2): x[at + j] = v
            rows.append(x); owner.append(("own", q))
        at += n - 1
    for s in sets:
        for _ in range(n + t - 1):
            x = [0] * w
            for q in s: x[q] = g()
            for cc in range(at, at + n - 1): x[cc] = g()
            rows.append(x); owner.append(("set", s))
        at += n - 1
    return rows, owner, w

def mine(o, q): return o == ("own", q) or (o[0] == "set" and q in o[1])

def partB(seed):
    r = random.Random(seed); e = lambda q, w: [int(c == q) for c in range(w)]
    for k, t, n in ((5, 3, 2), (5, 3, 3), (4, 2, 4), (4, 3, 4)):
        t0 = time.time(); rows, owner, w = bundle_world(k, t, n, r); res = dict(kmax_exact_n=0, kmax_cases=0, rand_exact_n=0, rand_cases=0, max_candidates=0)
        for q in range(k):     # strongest knowledge: every reading outside q's bundles and every other answer is free
            K = [x for x, o in zip(rows, owner) if not mine(o, q)] + [e(p, w) for p in range(k) if p != q]
            cand = [x for x, o in zip(rows, owner) if mine(o, q)]
            res["kmax_cases"] += 1; res["kmax_exact_n"] += price(cand, [e(q, w)], K) == n
        for _ in range(6):     # partial knowledge, search over ALL readings that are not known
            q = r.randrange(k); known = r.sample([p for p in range(k) if p != q], r.randint(0, k - 1))
            inK = [not mine(o, q) and r.random() < .5 for o in owner]
            K = [x for x, b in zip(rows, inK) if b] + [e(p, w) for p in known]
            cand = [x for x, b in zip(rows, inK) if not b]; res["max_candidates"] = max(res["max_candidates"], len(cand))
            c = price(cand, [e(q, w)], K, cap=n); res["rand_cases"] += 1; res["rand_exact_n"] += c == n
        # positive control 1: one reading of q's own bundle already bought -> must cost n - 1
        q = 0; K = [rows[owner.index(("own", q))]]; cand = rows[:]; cand.remove(K[0]); pc1 = price(cand, [e(q, w)], K, cap=n)
        # positive control 2: all n-1 private unknowns present in every reading, but two readings share their private part -> 2 < n if n >= 3
        rows2, owner2, w2 = bundle_world(k, t, n, r, degenerate_q=0); pc2 = price(rows2, [e(0, w2)], [], cap=n)
        print(f"B k={k} t={t} n={n} readings={len(rows)}: K_max {res['kmax_exact_n']}/{res['kmax_cases']} cost exactly n; random K (search over up to {res['max_candidates']} readings) {res['rand_exact_n']}/{res['rand_cases']} exactly n; control touched -> {pc1} (expect {n-1}); control non-generic own bundle -> {pc2} (expect {min(2, n)}); {time.time()-t0:.0f} s", flush=True)
    # VC point 2: is any own-bundle reading part of a cheapest plan for a group?   (k=4, t=2, n=3 and n=1)
    for k, t, n in ((4, 2, 3), (3, 2, 1)):
        rows, owner, w = bundle_world(k, t, n, r); s = (0, 1); tg = [e(q, w) for q in s]; best = price(rows, tg)
        uses_own = 0; plans = 0
        for S in itertools.combinations(range(len(rows)), best):
            B = basis([rows[i] for i in S])
            if all(inspan(B, x) for x in tg): plans += 1; uses_own += any(owner[i][0] == "own" for i in S)
        print(f"B point 2, k={k} t={t} n={n}: group price {best} (n+t-1 = {n+t-1}); cheapest plans {plans}, of which use an own-bundle reading: {uses_own}", flush=True)

class Abstract:
    """bundle world by counts: from c readings of a bundle, c-(n-1) generic clean mixtures of its questions (proved: private unknowns are disjoint)"""
    def __init__(s, k, t, n, r):
        s.k, s.t, s.n = k, t, n; s.sets = list(itertools.combinations(range(k), t)); s.cnt = {}; s.r = r
        s.mix = {S: [[r.randrange(1, P) for _ in range(t)] for _ in range(t)] for S in s.sets}
        s.by_q = {q: [S for S in s.sets if q in S] for q in range(k)}
    def vecs(s):
        out = []
        for b, c in s.cnt.items():
            m = c - (s.n - 1)
            if m <= 0: continue
            if b[0] == "own": out.append([int(i == b[1]) for i in range(s.k)])
            else:
                for row in s.mix[b[1]][:m]:
                    v = [0] * s.k
                    for q, a in zip(b[1], row): v[q] = a
                    out.append(v)
        return out
    def answered(s):
        B = basis(s.vecs()); return {q for q in range(s.k) if inspan(B, [int(i == q) for i in range(s.k)])}
    def touched(s):
        out = set()
        for b, c in s.cnt.items():
            if c > 0: out |= {b[1]} if b[0] == "own" else set(b[1])
        return out
    def buy(s, b, c): s.cnt[b] = s.cnt.get(b, 0) + c; return c
    def copy(s):
        o = Abstract.__new__(Abstract); o.__dict__ = dict(s.__dict__); o.cnt = dict(s.cnt); return o

def topup(W, q, S):
    """fewest readings of set bundle S that answer q now (None if more than n + t - 1 needed)"""
    have = W.cnt.get(("set", S), 0)
    for extra in range(0, W.n + W.t):
        if have + extra > W.n + W.t - 1: return None
        X = W.copy(); X.buy(("set", S), extra)
        if q in X.answered(): return extra
    return None

def strategy(name):
    def own(W, q, ctx): return W.buy(("own", q), W.n - W.cnt.get(("own", q), 0))
    def group(W, q, ctx):
        known = W.answered() | ctx["asked"]
        S = max(W.by_q[q], key=lambda S: (sum(p not in known for p in S), W.r.random()))
        return W.buy(("set", S), W.n + W.t - 1 - W.cnt.get(("set", S), 0))
    def smart(W, q, ctx):      # cheapest of: own bundle, top-up of any set bundle; ties go to the set bundle (it may reveal more)
        best = (W.n - W.cnt.get(("own", q), 0), 1, ("own", q)); ans = W.answered()
        for S in W.by_q[q]:
            if W.cnt.get(("set", S), 0) == 0 and not any(p in ans for p in S if p != q): continue   # an untouched bundle with no answered partner cannot beat n
            x = topup(W, q, S)
            if x is not None and (x, 0) < best[:2]: best = (x, 0, ("set", S))
        return W.buy(best[2], best[0])
    def lookahead(W, q, ctx):  # policy improvement over 'own' against random draws: group-buy if expected future savings exceed the extra price
        j, k, t, n = ctx["j"], W.k, W.t, W.n; known = W.answered() | ctx["asked"]
        S = max(W.by_q[q], key=lambda S: (sum(p not in known for p in S), W.r.random())); new = sum(p not in known and p != q for p in S)
        extra = (n + t - 1 - W.cnt.get(("set", S), 0)) - (n - W.cnt.get(("own", q), 0)); left = t - j - 1; pool = k - j - 1
        if pool > 0 and n * left * new / pool > extra: return W.buy(("set", S), n + t - 1 - W.cnt.get(("set", S), 0))
        return smart(W, q, ctx)
    def group_first(W, q, ctx): return group(W, q, ctx) if ctx["j"] == 0 else smart(W, q, ctx)
    return dict(own=own, group=group, smart=smart, lookahead=lookahead, group_first=group_first)[name]

def play(k, t, n, strat, opponent, r):
    W = Abstract(k, t, n, r); paid = 0; asked = set(); f = strategy(strat)
    for j in range(t):
        rest = [p for p in range(k) if p not in asked]
        if opponent == "random": q = r.choice(rest)
        else:
            fresh = [p for p in rest if p not in W.touched()]
            if fresh: q = r.choice(fresh)
            else:      # no untouched question left: ask the one dearest for this solver now
                def cost(p):
                    X = W.copy(); return 0 if p in X.answered() else f(X, p, dict(j=j, asked=asked | {p}))
                q = max(rest, key=cost)
        if q not in W.answered(): paid += f(W, q, dict(j=j, asked=asked | {q}))
        assert q in W.answered(); asked.add(q)
    return paid

def validate(k, t, n, r, draws):
    """abstract model against real readings: same answered set for random purchases"""
    rows, owner, w = bundle_world(k, t, n, r); W = Abstract(k, t, n, r); ok = 0
    for _ in range(draws):
        cnt = {}
        for b in set(owner): cnt[b] = r.choice([0, 0, 0, n - 1, n, n + t - 1]) if b[0] == "set" else r.choice([0, 0, n - 1, n])
        chosen = []
        for b, c in cnt.items(): chosen += [x for x, o in zip(rows, owner) if o == b][:c]
        B = basis(chosen); real = {q for q in range(k) if inspan(B, [int(i == q) for i in range(w)])}
        W.cnt = {(b[0], b[1]): c for b, c in cnt.items()}; ok += real == W.answered()
    return ok

def partC(seed):
    r = random.Random(seed)
    print("C abstract model = real readings:", validate(4, 2, 2, r, 60), "of 60 (k=4,t=2,n=2);", validate(5, 3, 2, r, 60), "of 60 (k=5,t=3,n=2)", flush=True)
    for t, n, k, reps in ((2, 2, 2, 20), (2, 2, 3, 200), (2, 2, 10, 200), (3, 3, 4, 200), (3, 3, 5, 200), (3, 3, 10, 200), (3, 2, 21, 60), (3, 3, 30, 30), (4, 2, 6, 100)):
        t0 = time.time(); line = []
        for s in ("own", "smart", "group", "group_first", "lookahead"):
            adv = min(play(k, t, n, s, "adaptive", r) for _ in range(max(3, reps // 20)))
            rnd = [play(k, t, n, s, "random", r) for _ in range(reps)]
            line.append(f"{s}: adaptive min {adv}, random mean {sum(rnd)/len(rnd):.2f} min {min(rnd)}")
        lb = t * n * (1 - t * t * n / (k - t)) if k > t else float("nan")
        print(f"C t={t} n={n} k={k} (theorem's k = {t*t*n+t}): t n = {t*n}, group price {n+t-1}, lots bound {lb:.2f} || " + " | ".join(line) + f" ({time.time()-t0:.0f} s)", flush=True)

def partD(seed):
    r = random.Random(seed)
    for k, n in ((3, 4), (4, 5), (5, 6)):       # one bundle: n readings mixing all k questions and n - k private unknowns
        w = n; rows = []
        for _ in range(n): rows.append([r.randrange(1, P) for _ in range(w)])
        Q = [[int(c == q) for c in range(w)] for q in range(k)]
        f1 = [price(rows, [q]) for q in Q]; F = price(rows, Q)
        cond = [[0 if i == j else price(rows, [Q[i]], [Q[j]]) for j in range(k)] for i in range(k)]; d = [[max(cond[i][j], cond[j][i]) for j in range(k)] for i in range(k)]
        tr = mst(d, k); pair = price(rows, Q[:2])
        g = [greedy_all(rows, Q, o) for o in itertools.permutations(range(k))]
        print(f"D one bundle k={k} n={n}: f(q) {set(f1)}, f(pair) {pair}, f(Q) {F}, d {set(d[i][j] for i in range(k) for j in range(k) if i != j)}, Tree {tr}, Tree/f(Q) {tr/F:.2f}; greedy over all orders and ties: {min(x[0] for x in g)}..{max(x[1] for x in g)}", flush=True)
    for k, t, n in ((3, 2, 3), (4, 3, 3), (4, 3, 5)):     # Theorem 9's bundles for one group
        rows, owner, w = bundle_world(k, t, n, r); s = tuple(range(t)); Q = [[int(c == q) for c in range(w)] for q in s]
        cond = [[0 if i == j else price(rows, [Q[i]], [Q[j]], cap=n + t) for j in range(t)] for i in range(t)]; d = [[max(cond[i][j], cond[j][i]) for j in range(t)] for i in range(t)]
        F = price(rows, Q, cap=n + t); tr = mst(d, t)
        print(f"D bundle world k={k} t={t} n={n}: group price {F}, d {set(d[i][j] for i in range(t) for j in range(t) if i != j)}, Tree {tr}, Tree/f {tr/F:.2f}; every solver pays t n = {t*n} when k >= t^2 n + t: loss {t*n/F:.2f}; Theorem 10 allows {(n + 2*H(t-1)*tr)/F:.2f}", flush=True)

if __name__ == "__main__":
    part = sys.argv[1]; seed = int(sys.argv[2]); t0 = time.time()
    if part == "A": partA(seed, float(sys.argv[3]))
    if part == "B": partB(seed)
    if part == "C": partC(seed)
    if part == "D": partD(seed)
    print(f"{time.time()-t0:.0f} s")
