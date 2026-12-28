"""Reviewer's extra checks: counting bound, 12(b) counterexample, 12(c) reduction and a one-unknown gadget,
adversarial search for saving pairs with dist = f12.   usage: python3 extras.py PART [SEED SECONDS]"""
import itertools, math, random, sys, time
from rev import P, spans, sup, price, dist, H_adj, connected_sets, tree_count, weight

def part_count():
    # (i) tree count against (e(D-1))^(n-1), exactly enough (floats in logs, margin reported)
    worst = -1e9; bad = []
    for D in range(2, 61):
        for n in range(1, 121):
            t = tree_count(n, D)
            lhs = math.log(t) if t > 0 else -math.inf
            rhs = (n - 1) * (1 + math.log(D - 1)) if D > 2 else (n - 1) * 1.0
            worst = max(worst, lhs - rhs)
            if lhs > rhs + 1e-12:
                bad.append((n, D))
    print('count: tree count <= (e(D-1))^(n-1) for D 2..60, n 1..120; violations', bad[:5], 'largest log(lhs/rhs)', round(worst, 6))
    print('count: D = 1 (an edge q-r): sets with one reading = 1, bound (e*0)^1 = 0 -> bound needs D >= 2')
    # (ii) brute-force counts in random graphs of max degree D against tree_count
    r = random.Random(5); over = 0; tests = 0; best = 0
    for _ in range(300):
        n = r.randint(6, 14); D = r.randint(2, 5); adj = {i: set() for i in range(n)}
        for _ in range(3 * n):
            a, b = r.sample(range(n), 2)
            if len(adj[a]) < D and len(adj[b]) < D:
                adj[a].add(b); adj[b].add(a)
        Dm = max(max(len(v) for v in adj.values()), 2)
        by = connected_sets(adj, 0, min(n - 1, 7))
        for k, sets in by.items():
            tests += 1; tb = tree_count(k + 1, Dm); over += len(sets) > tb
            if tb: best = max(best, len(sets) / tb)
    # infinite-tree check: a finite D-regular tree of depth 8 attains the tree count for small k
    D = 3; adj = {0: set()}; nxt = 1; frontier = [0]
    for depth in range(8):
        nf = []
        for v in frontier:
            for _ in range(D - (1 if v else 0)):
                adj[nxt] = {v}; adj[v].add(nxt); nf.append(nxt); nxt += 1
        frontier = nf
    by = connected_sets(adj, 0, 6)
    print('count: random graphs', tests, 'size classes, count above tree count', over, '| largest count/tree count', round(best, 3),
          '| 3-regular tree, sets of 1..7 nodes at the root:', [len(by[k]) for k in range(7)], 'formula', [tree_count(k + 1, 3) for k in range(7)])

def part_partners():
    # 12(b): n questions x0 + y_i, readings x0 and each y_i alone: w = 1, d = 1, a = 2, but every pair saves
    for n in (4, 6):
        N = n + 1; rows = [[int(j == 0) for j in range(N)]] + [[int(j == i) for j in range(N)] for i in range(1, N)]
        qs = [[1 if j in (0, i) else 0 for j in range(N)] for i in range(1, N)]
        f1 = [price(rows, [q])[0] for q in qs]; saving = 0
        for a, b in itertools.combinations(range(n), 2):
            saving += price(rows, [qs[a], qs[b]])[0] < f1[a] + f1[b]
        print(f'12b: n = {n} questions, single prices {set(f1)}, saving pairs {saving} of {n * (n - 1) // 2}; w = 1, d = 1, (wd)^(2a) = 1')

def x3c(r, B):
    while True:
        pts = [v for v in range(3 * B) for _ in range(3)]; r.shuffle(pts)
        tri = [tuple(sorted(pts[3 * i:3 * i + 3])) for i in range(3 * B)]
        if all(len(set(t)) == 3 for t in tri) and len(set(tri)) == 3 * B:
            return tri

def part_reduction(seed, T):
    r = random.Random(seed); t0 = time.time(); res = {}
    # (i) the note's reduction, own code
    for B, draws in ((2, 40), (3, 30)):
        ok = cov = 0
        for _ in range(draws):
            tri = x3c(r, B); N = 3 * B
            rows = [[int(v in t) for v in range(N)] for t in tri]; t = [1] * N
            cover = any(len(set().union(*[tri[i] for i in S])) == N for S in itertools.combinations(range(len(tri)), B))
            f, _ = price(rows, [t], cap=N); cov += cover
            ok += ((f == B) == cover) and (f is None or f >= B)
        res[('note', B)] = (ok, draws, cov)
    print('12c note reduction (own code): B -> (agree, instances, with cover):', res, flush=True)
    # (ii) one-unknown gadget: binary tree of extra unknowns z over the 3B element unknowns, readings z_j - z_left - z_right
    out = {}
    for B in (2, 3):
        ok = n = cov = 0; maxdeg = 0; maxw = 0
        while time.time() - t0 < T and n < (40 if B == 2 else 24):
            tri = x3c(r, B); E = 3 * B; Z = E - 1; N = E + Z
            rows = [[int(v in t) for v in range(E)] + [0] * Z for t in tri]
            nodes = list(range(E)); nid = E
            while len(nodes) > 1:
                a, b = nodes.pop(0), nodes.pop(0); x = [0] * N; x[nid] = 1; x[a] = (-1) % P; x[b] = (-1) % P
                rows.append(x); nodes.append(nid); nid += 1
            root = nodes[0]; q = [int(j == root) for j in range(N)]
            maxdeg = max(maxdeg, max(sum(1 for x in rows if x[j]) for j in range(N))); maxw = max(maxw, max(len(sup(x)) for x in rows))
            cover = any(len(set().union(*[tri[i] for i in S])) == E for S in itertools.combinations(range(len(tri)), B))
            f, _ = price(rows, [q], cap=4 * B - 1); cov += cover; n += 1
            ok += (f == 4 * B - 1) == cover and (f is None or f >= 4 * B - 1)
        out[B] = dict(agree=ok, instances=n, with_cover=cov, unknown_in_at_most=maxdeg, reading_size_at_most=maxw)
    print('12c one-unknown gadget, f(z_root) = 4B - 1 exactly when a cover exists, never below:', out, f'{time.time() - t0:.0f} s', flush=True)

def part_far(seed, T):
    """adversarial: sparse worlds built to put q1, q2 far apart; hill-climb on dist - f12 among saving pairs"""
    r = random.Random(seed); t0 = time.time(); best = (-99, None); tried = saving = eq = 0; hist = {}
    def score(N, rows, q1, q2):
        f1 = price(rows, [q1], cap=9)[0]; f2 = price(rows, [q2], cap=9)[0]
        if f1 is None or f2 is None:
            return None
        f12 = price(rows, [q1, q2], cap=f1 + f2 - 1)[0]
        if f12 is None:
            return (False, f1, f2, None, None)
        return (True, f1, f2, f12, dist(rows, sup(q1), sup(q2)))
    while time.time() - t0 < T:
        N = r.randint(6, 10); mode = r.choice(['pm1', 'gen', 'small']); rows = []
        for i in range(N - 1):                       # a backbone path so things are far
            x = [0] * N; x[i] = weight(r, mode); x[i + 1] = weight(r, mode)
            if r.random() < .3 and i + 2 < N: x[i + 2] = weight(r, mode)
            rows.append(x)
        for _ in range(r.randint(1, 4)):
            x = [0] * N
            for j in r.sample(range(N), r.choice([1, 1, 2, 3])): x[j] = weight(r, mode)
            rows.append(x)
        q1 = [0] * N; q2 = [0] * N
        for j in r.sample(range(0, 2), r.choice([1, 2])): q1[j] = weight(r, 'pm1')
        for j in r.sample(range(N - 2, N), r.choice([1, 2])): q2[j] = weight(r, 'pm1')
        cur = score(N, rows, q1, q2)
        for step in range(12):                       # local mutations that keep the world if the gap does not drop
            if time.time() - t0 > T: break
            rows2 = [list(x) for x in rows]; m = r.random(); i = r.randrange(len(rows2))
            if m < .3: rows2.pop(i)
            elif m < .6:
                j = r.randrange(N); rows2[i][j] = 0 if rows2[i][j] else weight(r, mode)
                if not any(rows2[i]): rows2.pop(i)
            else:
                x = [0] * N
                for j in r.sample(range(N), r.choice([1, 2, 3])): x[j] = weight(r, mode)
                rows2.append(x)
            s = score(N, rows2, q1, q2); tried += 1
            if s is None: continue
            if s[0]:
                saving += 1; g = s[4] - s[3]; eq += g >= 0; hist[g] = hist.get(g, 0) + 1
                if g > best[0]: best = (g, dict(f1=s[1], f2=s[2], f12=s[3], dist=s[4], mode=mode))
                if cur is None or not cur[0] or g >= cur[4] - cur[3]: rows, cur = rows2, s
            elif cur is None or not cur[0]: rows, cur = rows2, s
    print('far search:', dict(worlds_tried=tried, saving=saving, dist_ge_f12=eq), '| histogram of dist - f12:', dict(sorted(hist.items())),
          '| best:', best, f'{time.time() - t0:.0f} s', flush=True)

if __name__ == '__main__':
    part = sys.argv[1]
    if part == 'count': part_count()
    if part == 'partners': part_partners()
    if part == 'reduction': part_reduction(int(sys.argv[2]), float(sys.argv[3]))
    if part == 'far': part_far(int(sys.argv[2]), float(sys.argv[3]))
